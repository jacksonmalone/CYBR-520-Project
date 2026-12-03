"""Step 2: deduplicate, split by time, purge boundaries, and sample benign flows.

Usage:
    python 02_prepare.py                      # 5% of benign flows, seed 520
    python 02_prepare.py --benign-rate 0.02 --seed 520 --gap-seconds 60
    python 02_prepare.py --gap-seconds 0 --out-dir data/prepared_gap0

Reads data/parquet/*.parquet and writes to --out-dir (default data/prepared/):
    train.parquet, val.parquet, test.parquet
    attempted.parquet   all "Attempted" flows, for separate scoring only
    features.json       the only columns that may be used as model inputs
    split_counts.csv    population, sample size and weight per day/split/window,
                        after the purge
    dedup_report.csv    flows before and after deduplication
    purge_counts.csv    flows before and after the purge, per day/label/split
    ablation_overlap.csv
                        val and test rows whose features exactly match a
                        training row after each ablation's columns are removed
    date_check.csv      flows whose timestamp date differs from the filename date
    config.json         settings used for this run
A folder holding a run with a different gap is never overwritten.

Rules:
    * "Attempted" flows are removed before anything else.
    * Duplicates are flows with the same label and identical values in every
      feature. The earliest copy is kept, across all days.
    * Attack flows are all retained. Each attack window (one day and label, with
      no gap over 30 minutes) is split by time into train, validation, test.
    * Benign flows are split by time within each day.
    * A time gap is purged at each boundary, within each day, label and window.
      Validation flows at or before the last training timestamp plus the gap are
      dropped. Test flows at or before the last validation timestamp (taken
      before purging; the last training timestamp if there is no validation flow)
      plus the gap are dropped. A short window can lose all of its validation or
      test flows.
    * Benign flows are sampled after the purge, at the same rate in every split.
    * `weight` restores the class balance of the data after deduplication and
      purging, without Attempted flows. Use it for evaluation metrics.
    * Overlap and date checks only report. They do not drop or alter rows.
      Overlap compares the written (sampled) files and counts unweighted rows;
      a null matches a null.
    * Nothing is scaled or imputed here. Fit preprocessing on train.parquet only.
"""
import argparse
import csv
import json
import math
import shutil
import tempfile
from datetime import date, datetime
from pathlib import Path

import duckdb

SOURCE = Path("data/parquet")
OUT = Path("data/prepared")

TRAIN_END = 0.70  # fraction of each window (attack) or day (benign)
VAL_END = 0.85    # the remainder is test
WINDOW_GAP_MINUTES = 30
SPLITS = ("train", "val", "test")

# Identifiers and labelling metadata that must never be model inputs
NOT_FEATURES = {
    "id", "Flow ID", "Src IP", "Dst IP", "Src Port", "Timestamp",
    "Label", "Attempted Category",
}
ABLATIONS = {
    "no_dst_port": ["Dst Port"],
    "no_init_window": ["FWD Init Win Bytes", "Bwd Init Win Bytes"],
    "no_dst_port_or_init_window": ["Dst Port", "FWD Init Win Bytes", "Bwd Init Win Bytes"],
}


def ident(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def literal(value: object) -> str:
    return "'" + str(value).replace("'", "''") + "'"


def file_date(stem: str) -> date:
    """Date in a name such as Friday-16-02-2018."""
    return datetime.strptime(stem.split("-", 1)[1], "%d-%m-%Y").date()


def main(benign_rate: float, seed: int, gap_seconds: float = 60,
         out_dir: Path = OUT) -> None:
    gap = f"to_microseconds({round(gap_seconds * 1_000_000)})"
    days = sorted(SOURCE.glob("*.parquet"))
    if not days:
        raise SystemExit(f"No Parquet files in {SOURCE}. Run 01_convert.py first.")
    previous = out_dir / "config.json"
    if previous.exists():
        old_gap = json.loads(previous.read_text()).get("gap_seconds")
        if old_gap != gap_seconds:
            raise SystemExit(
                f"{out_dir} holds a run with gap_seconds={old_gap}. "
                "Choose another --out-dir or remove that folder first.")
    out_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(dir=out_dir.parent) as tmp_name:
        tmp = Path(tmp_name)
        con = duckdb.connect(str(tmp / "work.duckdb"))

        def run(sql: str) -> list:
            return con.execute(sql).fetchall()

        run("SET enable_progress_bar = false")
        run(f"SET temp_directory = {literal(tmp / 'spill')}")
        run("SET preserve_insertion_order = false")

        # Every day must have the same columns
        schemas = {
            p.stem: [r[0] for r in run(f"DESCRIBE SELECT * FROM {literal(p)}")]
            for p in days
        }
        columns = schemas[days[0].stem]
        for day, found in schemas.items():
            if set(found) != set(columns):
                raise SystemExit(f"{day} has different columns from {days[0].stem}")
        features = [c for c in columns if c not in NOT_FEATURES]

        # One numeric type for all days; infinity and NaN become NULL
        clean = {
            c: f"CASE WHEN isfinite(CAST({ident(c)} AS DOUBLE)) "
               f"THEN CAST({ident(c)} AS DOUBLE) END"
            for c in features
        }
        feature_select = ", ".join(f"{clean[c]} AS {ident(c)}" for c in features)
        # 128-bit hash of all feature values, so duplicates can be found cheaply
        feature_key = "md5_number(concat_ws('|', {}))".format(
            ", ".join(f"coalesce(CAST({clean[c]} AS VARCHAR), '')" for c in features)
        )

        # 1. Narrow table of every non-Attempted flow, loaded one day at a time
        run("""CREATE TABLE flows (day VARCHAR, id BIGINT, ts TIMESTAMP,
                                   label VARCHAR, key UHUGEINT)""")
        date_rows = []
        for p in days:
            print(f"Reading {p.stem}", flush=True)
            expected_date = file_date(p.stem)
            day_literal = f"DATE '{expected_date.isoformat()}'"
            counts_by_date = run(f"""
                SELECT COUNT(*),
                       COUNT(*) FILTER (WHERE CAST(Timestamp AS DATE)
                                        IS DISTINCT FROM {day_literal}),
                       COUNT(*) FILTER (WHERE CAST(Timestamp AS DATE) < {day_literal}),
                       COUNT(*) FILTER (WHERE CAST(Timestamp AS DATE) > {day_literal}),
                       COUNT(*) FILTER (WHERE Timestamp IS NULL)
                FROM {literal(p)}""")[0]
            date_rows.append((p.name, expected_date, *counts_by_date))
            n, distinct_ids = run(f"SELECT COUNT(*), COUNT(DISTINCT id) FROM {literal(p)}")[0]
            if n != distinct_ids:
                raise SystemExit(f"{p.stem}: id is not unique")
            run(f"""INSERT INTO flows
                    SELECT {literal(p.stem)}, id, Timestamp, Label, {feature_key}
                    FROM {literal(p)}
                    WHERE Label NOT LIKE '%Attempted'""")

        # 2. Remove duplicates, keeping the earliest copy
        print("Removing duplicates", flush=True)
        run("""CREATE TABLE uniq AS
               SELECT * FROM flows
               QUALIFY row_number() OVER (
                   PARTITION BY key, label ORDER BY ts, day, id) = 1""")
        conflicts = run("""SELECT COUNT(*) FROM (
                               SELECT key FROM uniq GROUP BY key
                               HAVING COUNT(*) > 1)""")[0][0]
        run(f"""COPY (
                    SELECT day, label AS Label, raw, kept, raw - kept AS removed
                    FROM (SELECT day, label, COUNT(*) AS raw FROM flows GROUP BY ALL)
                    JOIN (SELECT day, label, COUNT(*) AS kept FROM uniq GROUP BY ALL)
                    USING (day, label)
                    ORDER BY day, Label
                ) TO {literal(tmp / 'dedup_report.csv')} (HEADER)""")

        # 3. Time-ordered split. Benign: one group per day. Attacks: one per window.
        print("Splitting by time", flush=True)
        run(f"""CREATE TABLE windowed AS
                WITH marked AS (
                    SELECT *, CASE WHEN label <> 'BENIGN' AND
                        ts - lag(ts) OVER (PARTITION BY day, label ORDER BY ts, id)
                            > INTERVAL {WINDOW_GAP_MINUTES} MINUTE
                        THEN 1 ELSE 0 END AS new_window
                    FROM uniq)
                SELECT day, id, ts, label,
                    CAST(SUM(new_window) OVER (
                        PARTITION BY day, label ORDER BY ts, id
                        ROWS UNBOUNDED PRECEDING) AS INTEGER) AS attack_window
                FROM marked""")
        run(f"""CREATE TABLE assigned AS
                SELECT *, CASE WHEN position < {TRAIN_END} THEN 'train'
                               WHEN position < {VAL_END} THEN 'val'
                               ELSE 'test' END AS split
                FROM (
                    SELECT *,
                        (row_number() OVER (
                             PARTITION BY day, label, attack_window ORDER BY ts, id) - 1)
                        / COUNT(*) OVER (PARTITION BY day, label, attack_window)
                        AS position
                    FROM windowed)""")

        # 4. Purge a time gap after each boundary. Boundaries come from the
        #    unpurged splits.
        print(f"Purging {gap_seconds:g} s at split boundaries", flush=True)
        run(f"""CREATE TABLE flagged AS
                WITH bounds AS (
                    SELECT day, label, attack_window,
                           MAX(ts) FILTER (WHERE split = 'train') AS train_last,
                           MAX(ts) FILTER (WHERE split = 'val') AS val_last
                    FROM assigned GROUP BY ALL)
                SELECT a.*, b.train_last, b.val_last,
                       CASE a.split
                           WHEN 'val' THEN a.ts <= b.train_last + {gap}
                           WHEN 'test' THEN
                               a.ts <= coalesce(b.val_last, b.train_last) + {gap}
                           ELSE false
                       END AS purged
                FROM assigned a JOIN bounds b USING (day, label, attack_window)""")
        run("CREATE VIEW remaining AS SELECT * FROM flagged WHERE NOT purged")
        run(f"""COPY (
                    SELECT * FROM (
                        SELECT day, split, label AS Label,
                               COUNT(*) AS before_purge,
                               COUNT(*) FILTER (WHERE purged) AS purged,
                               COUNT(*) FILTER (WHERE NOT purged) AS kept
                        FROM flagged GROUP BY ALL)
                    ORDER BY day, Label,
                             list_position(['train', 'val', 'test'], split)
                ) TO {literal(tmp / 'purge_counts.csv')} (HEADER)""")

        # 5. Keep all remaining attacks; sample benign flows within day and split
        print("Sampling benign flows", flush=True)
        run(f"""CREATE TABLE selected AS
                SELECT day, id, label, attack_window, split, 1.0 AS weight
                FROM remaining WHERE label <> 'BENIGN'
                UNION ALL
                SELECT day, id, label, attack_window, split,
                       population / ceil(population * {benign_rate}) AS weight
                FROM (
                    SELECT *,
                        COUNT(*) OVER (PARTITION BY day, split) AS population,
                        row_number() OVER (
                            PARTITION BY day, split
                            ORDER BY md5(concat_ws(':', {seed}, day, id)), id) AS draw
                    FROM remaining WHERE label = 'BENIGN')
                WHERE draw <= ceil(population * {benign_rate})""")

        run(f"""COPY (
                    SELECT day, split, label AS Label, attack_window,
                           population, sampled, population / sampled AS weight,
                           first_flow, last_flow
                    FROM (SELECT day, split, label, attack_window,
                                 COUNT(*) AS population,
                                 MIN(ts) AS first_flow, MAX(ts) AS last_flow
                          FROM remaining GROUP BY ALL)
                    JOIN (SELECT day, split, label, attack_window, COUNT(*) AS sampled
                          FROM selected GROUP BY ALL)
                    USING (day, split, label, attack_window)
                    ORDER BY day, Label, attack_window, first_flow
                ) TO {literal(tmp / 'split_counts.csv')} (HEADER)""")

        # 6. Fetch features for the selected flows, one day at a time
        for p in days:
            print(f"Writing {p.stem}", flush=True)
            for split in SPLITS:
                run(f"""COPY (
                            SELECT s.day, d.id, d.Timestamp, s.attack_window,
                                   s.label AS Label,
                                   CAST(s.label <> 'BENIGN' AS TINYINT) AS is_attack,
                                   s.weight, d.* EXCLUDE (id, Timestamp)
                            FROM (SELECT id, Timestamp, {feature_select}
                                  FROM {literal(p)}) d
                            JOIN selected s ON s.id = d.id
                            WHERE s.day = {literal(p.stem)} AND s.split = '{split}'
                        ) TO {literal(tmp / f'{split}__{p.stem}.parquet')}
                        (FORMAT parquet, COMPRESSION zstd)""")

        for split in SPLITS:
            run(f"""COPY (
                        SELECT * FROM read_parquet({literal(tmp / f'{split}__*.parquet')})
                        ORDER BY day, Timestamp, id
                    ) TO {literal(tmp / f'{split}.parquet')}
                    (FORMAT parquet, COMPRESSION zstd)""")

        attempted = " UNION ALL ".join(
            f"""SELECT {literal(p.stem)} AS day, id, Timestamp, Label,
                       "Attempted Category", {feature_select}
                FROM {literal(p)} WHERE Label LIKE '%Attempted'"""
            for p in days
        )
        run(f"""COPY (SELECT * FROM ({attempted}) ORDER BY day, Timestamp, id)
                TO {literal(tmp / 'attempted.parquet')}
                (FORMAT parquet, COMPRESSION zstd)""")

        # 7. Report val/test rows that repeat a training row once columns are removed
        run("""CREATE TABLE overlap (ablation VARCHAR, split VARCHAR, label VARCHAR,
                                     n_rows BIGINT, matching BIGINT)""")
        for name, dropped in ABLATIONS.items():
            print(f"Checking train overlap: {name}", flush=True)
            if not set(dropped) <= set(features):
                raise SystemExit(f"{name}: columns to drop are not all features")
            # adding 0 turns -0.0 into 0.0, so equal values hash equally
            key = "md5_number(concat_ws('|', {}))".format(", ".join(
                f"coalesce(CAST({ident(c)} + 0 AS VARCHAR), '')"
                for c in features if c not in dropped))
            run(f"""CREATE OR REPLACE TABLE train_keys AS
                    SELECT DISTINCT {key} AS key
                    FROM {literal(tmp / 'train.parquet')}""")
            for split in ("val", "test"):
                run(f"""INSERT INTO overlap
                        SELECT {literal(name)}, '{split}', e.Label,
                               COUNT(*), COUNT(t.key)
                        FROM (SELECT Label, {key} AS key
                              FROM {literal(tmp / f'{split}.parquet')}) e
                        LEFT JOIN train_keys t USING (key)
                        GROUP BY e.Label""")
        run(f"""COPY (
                    SELECT ablation, split, label AS Label, n_rows AS "rows",
                           matching AS matching_train_rows
                    FROM overlap
                    ORDER BY ablation, Label, list_position(['val', 'test'], split)
                ) TO {literal(tmp / 'ablation_overlap.csv')} (HEADER)""")

        with open(tmp / "date_check.csv", "w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["file", "expected_date", "rows", "mismatched",
                             "earlier_date", "later_date", "missing_timestamp"])
            writer.writerows(date_rows)

        # 8. Checks. Any failure stops the run before outputs are replaced.
        expected = dict(run("SELECT split, COUNT(*) FROM selected GROUP BY split"))
        for split in SPLITS:
            written = run(f"SELECT COUNT(*) FROM {literal(tmp / f'{split}.parquet')}")[0][0]
            assert written == expected.get(split, 0), f"{split}: row count mismatch"
        attacks_kept = run("SELECT COUNT(*) FROM selected WHERE label <> 'BENIGN'")[0][0]
        attacks_purged = run("""SELECT COUNT(*) FROM flagged
                                WHERE purged AND label <> 'BENIGN'""")[0][0]
        attacks_unique = run("SELECT COUNT(*) FROM uniq WHERE label <> 'BENIGN'")[0][0]
        assert attacks_unique == attacks_kept + attacks_purged, "attack flows were lost"
        wrong_weight = run("""
            SELECT * FROM
                (SELECT day, split, label, COUNT(*) AS population
                 FROM remaining GROUP BY ALL)
                FULL JOIN
                (SELECT day, split, label, SUM(weight) AS weighted
                 FROM selected GROUP BY ALL)
                USING (day, split, label)
            WHERE weighted IS NULL OR population IS NULL
               OR abs(weighted - population) > 1e-6 * population""")
        assert not wrong_weight, f"weights do not restore the balance: {wrong_weight}"
        too_close = run(f"""
            SELECT COUNT(*) FROM remaining
            WHERE (split = 'val' AND ts <= train_last + {gap})
               OR (split = 'test' AND ts <= coalesce(val_last, train_last) + {gap})""")[0][0]
        assert too_close == 0, "a flow is inside the purge gap"
        out_of_order = run("""
            SELECT COUNT(*) FROM (
                SELECT MAX(ts) FILTER (WHERE split = 'train') AS train_last,
                       MIN(ts) FILTER (WHERE split = 'val') AS val_first,
                       MAX(ts) FILTER (WHERE split = 'val') AS val_last,
                       MIN(ts) FILTER (WHERE split = 'test') AS test_first
                FROM remaining GROUP BY day, label, attack_window)
            WHERE train_last >= val_first OR val_last >= test_first
               OR train_last >= test_first""")[0][0]
        assert out_of_order == 0, "splits overlap in time"
        incomplete = run("""
            SELECT day, label, attack_window,
                   string_agg(DISTINCT split, ', ') FILTER (WHERE NOT purged)
            FROM flagged GROUP BY ALL
            HAVING COUNT(DISTINCT split) FILTER (WHERE NOT purged) < 3
            ORDER BY ALL""")
        for day, label, window, present in incomplete:
            print(f"WARNING: {day} / {label} / window {window} "
                  f"has flows only in: {present}")

        (tmp / "features.json").write_text(json.dumps(
            {"features": features, "ablations_drop": ABLATIONS}, indent=2) + "\n")
        (tmp / "config.json").write_text(json.dumps({
            "seed": seed,
            "benign_rate": benign_rate,
            "split_fractions": {"train": TRAIN_END,
                                "val": round(VAL_END - TRAIN_END, 2),
                                "test": round(1 - VAL_END, 2)},
            "window_gap_minutes": WINDOW_GAP_MINUTES,
            "gap_seconds": gap_seconds,
            "feature_count": len(features),
            "feature_vectors_with_more_than_one_label": conflicts,
            "duckdb_version": duckdb.__version__,
        }, indent=2) + "\n")

        summary = run("""SELECT split, label, COUNT(*) FROM selected
                         GROUP BY ALL ORDER BY label, split""")
        purge_summary = run("""
            SELECT * FROM (
                SELECT day, label, split, COUNT(*), COUNT(*) FILTER (WHERE purged)
                FROM flagged WHERE split <> 'train' GROUP BY ALL)
            ORDER BY day, label, list_position(['val', 'test'], split)""")
        con.close()

        outputs = [f"{s}.parquet" for s in SPLITS] + [
            "attempted.parquet", "features.json", "config.json",
            "split_counts.csv", "dedup_report.csv", "purge_counts.csv",
            "ablation_overlap.csv", "date_check.csv",
        ]
        for name in outputs:
            shutil.move(tmp / name, out_dir / name)

    print("\nPurged flows (before benign sampling):")
    print(f"  {'Day':22}{'Label':46}{'split':>6}{'before':>11}{'purged':>9}")
    for day, label, split, before, purged in purge_summary:
        print(f"  {day:22}{label:46}{split:>6}{before:>11,}{purged:>9,}")

    print("\nTimestamp date differs from filename date:")
    for name, _, total, mismatched, *_ in date_rows:
        print(f"  {name:36}{mismatched:>8,} of {total:,}")

    print("\nRows written per split:")
    counts: dict = {}
    for split, label, n in summary:
        counts.setdefault(label, {})[split] = n
    print(f"  {'Label':46}" + "".join(f"{s:>11}" for s in SPLITS))
    for label, by_split in counts.items():
        print(f"  {label:46}" + "".join(f"{by_split.get(s, 0):>11,}" for s in SPLITS))
    print(f"\n{len(features)} features. "
          f"Feature vectors with more than one label: {conflicts:,}")
    print(f"Outputs in {out_dir}/")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--benign-rate", type=float, default=0.05,
                        help="fraction of unique benign flows to keep (default 0.05)")
    parser.add_argument("--seed", type=int, default=520)
    parser.add_argument("--gap-seconds", type=float, default=60,
                        help="time purged after each split boundary (default 60)")
    parser.add_argument("--out-dir", type=Path, default=OUT,
                        help=f"output folder (default {OUT})")
    args = parser.parse_args()
    if not 0 < args.benign_rate <= 1:
        parser.error("--benign-rate must be in (0, 1]")
    if not (math.isfinite(args.gap_seconds) and args.gap_seconds >= 0):
        parser.error("--gap-seconds must be zero or more")
    main(args.benign_rate, args.seed, args.gap_seconds, args.out_dir)
