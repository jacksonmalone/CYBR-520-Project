"""Step 10: add per-host traffic-pattern features to the prepared data.

Usage:
    python 10_host_features.py                       # train and val -> data/prepared_host/
    python 10_host_features.py --splits test         # at model freeze only
    python 10_host_features.py --days Wednesday-28-02-2018 \
        --out-dir /tmp/host_trial                    # quick check on one day

Decisions (README, "Host-feature experiment", recorded 2026-12-08 before any
feature was computed):
    * 8 features over a trailing 60-second window. The window holds the current
      flow and earlier flows of the same group; flows with the same timestamp are
      excluded, so a flow never sees a flow that is not strictly earlier.
    * Windows are computed over every raw flow in data/parquet/ (duplicates and
      Attempted flows included). Labels are never used for a feature. The group
      always includes the file's day.
    * The rows, their order and the split are those of data/prepared/. Only the 8
      feature columns and one evaluation tag are added.

    group (day, Src IP):
        src_flows_60s             flows sent
        src_unique_dst_ip_60s     distinct destination IPs
        src_unique_dst_port_60s   distinct destination ports
        src_rst_syn_ratio_60s     sum of RST flag counts / (sum of SYN flag counts + 1)
        src_pcr_60s               (fwd bytes - bwd bytes) / (fwd bytes + bwd bytes + 1e-6)
    group (day, Src IP, Dst IP, Dst Port):
        pair_flows_60s            flows to the same destination IP and port
        pair_fwd_bytes_std_60s    population std of forward bytes of those flows
    group (day, Dst IP):
        dst_unique_src_60s        distinct source IPs contacting the destination

Evaluation tag (not a feature, not in features.json):
    src_sends_attacks   the row's source IP sends at least one non-BENIGN flow
                        (Attempted included) that day. Used only to report
                        false-positive rates without benign flows of such hosts.

The window is no longer than the 60-second purge gap, so the window of a
validation or test flow contains no flow from an earlier split of its own day,
label and attack window. The script checks this on the prepared rows.

test.parquet is read only with --splits test, which is run when the models are
frozen.
"""
import argparse
import json
import shutil
from pathlib import Path

import duckdb

SOURCE = Path("data/parquet")
PREPARED = Path("data/prepared")
WINDOW_SECONDS = 60
FEATURES = [
    "src_flows_60s", "src_unique_dst_ip_60s", "src_unique_dst_port_60s",
    "src_rst_syn_ratio_60s", "src_pcr_60s",
    "pair_flows_60s", "pair_fwd_bytes_std_60s",
    "dst_unique_src_60s",
]
TAG = "src_sends_attacks"


def literal(value) -> str:
    return "'" + str(value).replace("'", "''") + "'"


def num(column: str) -> str:
    """A raw numeric column as DOUBLE, with non-finite values as NULL."""
    return (f'CASE WHEN isfinite(TRY_CAST("{column}" AS DOUBLE)) '
            f'THEN TRY_CAST("{column}" AS DOUBLE) END')


def flows_sql(path: Path, day: str) -> str:
    """The columns the features need, from one raw day file."""
    return f"""
        SELECT {literal(day)} AS day, id, Timestamp AS ts,
               "Src IP" AS src, "Dst IP" AS dst, TRY_CAST("Dst Port" AS BIGINT) AS dport,
               coalesce({num('Total Length of Fwd Packet')}, 0) AS fwd_bytes,
               coalesce({num('Total Length of Bwd Packet')}, 0) AS bwd_bytes,
               coalesce({num('SYN Flag Count')}, 0) AS syn,
               coalesce({num('RST Flag Count')}, 0) AS rst,
               Label <> 'BENIGN' AS attack_label
        FROM read_parquet({literal(path)})
        WHERE Timestamp IS NOT NULL"""


def feature_sql(relation: str) -> str:
    """Window features for every row of `relation` (day, id, ts, src, dst, dport,
    fwd_bytes, bwd_bytes, syn, rst). attack_label is not read here."""
    # Equivalent to a window of [ts - 60 s, ts] with same-timestamp flows excluded,
    # but computed as "strictly earlier flows" (a plain RANGE frame ending 1
    # microsecond before ts, which DuckDB evaluates fast) plus the current flow.
    # EXCLUDE TIES gives the same values but is about 20 times slower.
    # Timestamps have microsecond resolution.
    earlier = (f"ORDER BY ts RANGE BETWEEN INTERVAL {WINDOW_SECONDS} SECONDS PRECEDING "
               "AND INTERVAL 1 MICROSECOND PRECEDING")
    before = "ORDER BY ts RANGE BETWEEN UNBOUNDED PRECEDING AND INTERVAL 1 MICROSECOND PRECEDING"
    src = f"OVER (PARTITION BY day, src {earlier})"
    pair = f"OVER (PARTITION BY day, src, dst, dport {earlier})"
    dst = f"OVER (PARTITION BY day, dst {earlier})"

    def last_seen(value: str, group: str) -> str:
        """Latest strictly earlier timestamp of this value in the group."""
        return f"MAX(ts) OVER (PARTITION BY day, {group}, {value} {before})"

    def new_value(value: str, last: str) -> str:
        """1 if the current flow's value is not already in its earlier window."""
        return (f"CASE WHEN {value} IS NOT NULL AND ({last} IS NULL OR "
                f"{last} < ts - INTERVAL {WINDOW_SECONDS} SECONDS) THEN 1 ELSE 0 END")

    return f"""
        WITH w AS (
            SELECT day, id, ts, dst, dport, src, fwd_bytes, bwd_bytes, syn, rst,
                COUNT(*) {src} AS src_n,
                COUNT(DISTINCT dst) {src} AS src_dst_n,
                COUNT(DISTINCT dport) {src} AS src_port_n,
                coalesce(SUM(rst) {src}, 0) AS src_rst, coalesce(SUM(syn) {src}, 0) AS src_syn,
                coalesce(SUM(fwd_bytes) {src}, 0) AS src_fwd,
                coalesce(SUM(bwd_bytes) {src}, 0) AS src_bwd,
                {last_seen('dst', 'src')} AS last_src_dst,
                {last_seen('dport', 'src')} AS last_src_port,
                COUNT(*) {pair} AS pair_n,
                coalesce(SUM(fwd_bytes) {pair}, 0) AS pair_s1,
                coalesce(SUM(fwd_bytes * fwd_bytes) {pair}, 0) AS pair_s2,
                COUNT(DISTINCT src) {dst} AS dst_src_n,
                {last_seen('src', 'dst')} AS last_dst_src
            FROM {relation}
        ), v AS (
            SELECT day, id,
                src_n + 1 AS n_src,
                src_dst_n + {new_value('dst', 'last_src_dst')} AS n_dst,
                src_port_n + {new_value('dport', 'last_src_port')} AS n_port,
                src_rst + rst AS s_rst, src_syn + syn AS s_syn,
                src_fwd + fwd_bytes AS s_fwd, src_bwd + bwd_bytes AS s_bwd,
                pair_n + 1 AS n_pair,
                (pair_s1 + fwd_bytes) / (pair_n + 1) AS pair_mean,
                (pair_s2 + fwd_bytes * fwd_bytes) / (pair_n + 1) AS pair_mean_sq,
                dst_src_n + {new_value('src', 'last_dst_src')} AS n_src_of_dst
            FROM w
        )
        SELECT day, id,
            CAST(n_src AS DOUBLE) AS src_flows_60s,
            CAST(n_dst AS DOUBLE) AS src_unique_dst_ip_60s,
            CAST(n_port AS DOUBLE) AS src_unique_dst_port_60s,
            s_rst / (s_syn + 1.0) AS src_rst_syn_ratio_60s,
            (s_fwd - s_bwd) / (s_fwd + s_bwd + 1e-6) AS src_pcr_60s,
            CAST(n_pair AS DOUBLE) AS pair_flows_60s,
            sqrt(greatest(pair_mean_sq - pair_mean * pair_mean, 0)) AS pair_fwd_bytes_std_60s,
            CAST(n_src_of_dst AS DOUBLE) AS dst_unique_src_60s
        FROM v"""


def check_boundaries(con, prepared: Path, splits: list) -> list:
    """For each day, label and attack window: every later-split row must start its
    window after the last row of each earlier split. Returns the violations."""
    order = ["train", "val", "test"]
    present = [s for s in order if s != "test" or "test" in splits]
    union = " UNION ALL ".join(
        f"SELECT '{s}' AS split, day, Label, attack_window, Timestamp AS ts "
        f"FROM read_parquet({literal(prepared / f'{s}.parquet')})" for s in present)
    return con.execute(f"""
        WITH r AS ({union}),
        b AS (SELECT split, day, Label, attack_window, min(ts) AS first, max(ts) AS last
              FROM r GROUP BY ALL)
        SELECT later.split, later.day, later.Label, later.attack_window
        FROM b later JOIN b earlier
          ON later.day = earlier.day AND later.Label = earlier.Label
         AND later.attack_window IS NOT DISTINCT FROM earlier.attack_window
         AND (later.split, earlier.split) IN (('val', 'train'), ('test', 'train'),
                                              ('test', 'val'))
        WHERE later.first - INTERVAL {WINDOW_SECONDS} SECONDS <= earlier.last
    """).fetchall()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--splits", nargs="+", default=["train", "val"],
                        choices=["train", "val", "test"])
    parser.add_argument("--days", nargs="+", help="raw day files to use (default: all)")
    parser.add_argument("--out-dir", type=Path, default=Path("data/prepared_host"))
    parser.add_argument("--memory-limit", default="14GB")
    args = parser.parse_args()

    days = sorted(SOURCE.glob("*.parquet"))
    if args.days:
        missing = set(args.days) - {p.stem for p in days}
        if missing:
            parser.error(f"unknown days {missing}")
        days = [p for p in days if p.stem in args.days]
    args.out_dir.mkdir(parents=True, exist_ok=True)
    tmp = args.out_dir / ".tmp_host"
    tmp.mkdir(exist_ok=True)

    con = duckdb.connect()
    con.execute("SET enable_progress_bar = false")
    con.execute(f"SET memory_limit = {literal(args.memory_limit)}")
    con.execute(f"SET temp_directory = {literal(tmp / 'spill')}")
    con.execute("SET preserve_insertion_order = false")

    violations = check_boundaries(con, PREPARED, args.splits)
    if violations:
        raise SystemExit(f"window would cross a split boundary: {violations[:5]}")
    print("Boundary check passed", flush=True)

    for p in days:
        out = tmp / f"{p.stem}.parquet"
        if out.exists():
            print(f"{p.stem}: already computed", flush=True)
            continue
        print(f"{p.stem}: computing", flush=True)
        con.execute(f"CREATE OR REPLACE TEMP TABLE flows AS {flows_sql(p, p.stem)}")
        n, ids = con.execute("SELECT COUNT(*), COUNT(DISTINCT id) FROM flows").fetchone()
        if n != ids:
            raise SystemExit(f"{p.stem}: id is not unique")
        con.execute(f"""
            COPY (
                SELECT f.*, coalesce(t.{TAG}, false) AS {TAG}
                FROM ({feature_sql('flows')}) f
                JOIN flows USING (day, id)
                LEFT JOIN (SELECT src, bool_or(attack_label) AS {TAG}
                           FROM flows GROUP BY src) t ON t.src IS NOT DISTINCT FROM flows.src
            ) TO {literal(out.with_suffix('.partial'))} (FORMAT parquet, COMPRESSION zstd)""")
        out.with_suffix(".partial").rename(out)

    day_filter = ("" if not args.days else
                  "WHERE p.day IN (" + ", ".join(literal(d) for d in args.days) + ")")
    for split in args.splits:
        source = PREPARED / f"{split}.parquet"
        target = args.out_dir / f"{split}.parquet"
        print(f"Writing {target}", flush=True)
        con.execute(f"""
            COPY (
                SELECT p.* EXCLUDE (file_row_number), {', '.join('h.' + c for c in FEATURES)},
                       h.{TAG}
                FROM read_parquet({literal(source)}, file_row_number = true) p
                LEFT JOIN read_parquet({literal(tmp / '*.parquet')}) h USING (day, id)
                {day_filter}
                ORDER BY p.file_row_number
            ) TO {literal(target)} (FORMAT parquet, COMPRESSION zstd)""")
        rows, missing = con.execute(f"""
            SELECT COUNT(*), COUNT(*) FILTER (WHERE src_flows_60s IS NULL)
            FROM read_parquet({literal(target)})""").fetchone()
        expected = con.execute(f"""
            SELECT COUNT(*) FROM read_parquet({literal(source)}) p {day_filter}""").fetchone()[0]
        if rows != expected or missing:
            raise SystemExit(f"{split}: {rows} rows (expected {expected}), "
                             f"{missing} without host features")
        print(f"  {rows:,} rows, all with host features", flush=True)

    spec = json.loads((PREPARED / "features.json").read_text())
    spec["features"] = spec["features"] + FEATURES
    spec["host_features"] = FEATURES
    (args.out_dir / "features.json").write_text(json.dumps(spec, indent=2) + "\n")
    config = json.loads((PREPARED / "config.json").read_text())
    previous = args.out_dir / "config.json"     # keep the record of splits built earlier
    written = (json.loads(previous.read_text()).get("host_features", {})
               .get("splits_written", []) if previous.exists() else [])
    config["host_features"] = {
        "features": FEATURES, "window_seconds": WINDOW_SECONDS,
        "window": "trailing, current flow included, same-timestamp flows excluded",
        "source": str(SOURCE), "days": [p.stem for p in days],
        "evaluation_tag": TAG,
        "splits_written": [s for s in ("train", "val", "test") if s in written + args.splits],
        "duckdb_version": duckdb.__version__,
    }
    (args.out_dir / "config.json").write_text(json.dumps(config, indent=2) + "\n")
    if (tmp / "spill").exists():
        shutil.rmtree(tmp / "spill")
    print(f"Done. Per-day features are kept in {tmp}/ so --splits test can reuse them.")


if __name__ == "__main__":
    main()
