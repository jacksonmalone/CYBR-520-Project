"""Step 11: combine the original-feature and host-feature forests on left-out attacks.

Usage:
    python 11_combine_detectors.py       # writes results/combined_detectors/

Rule (README, "Combined detector", recorded 2026-12-08 before any combined result):
    Forests only. For each left-out class and each forest type (balanced,
    unweighted), the original-feature forest and the host-feature forest, both
    trained without that class, are combined: a flow is flagged if either
    forest's score 1 - P(BENIGN) exceeds that forest's threshold. Both thresholds
    are set at the same per-forest weighted benign false-positive rate q on
    validation, with q the largest value for which the combined benign
    false-positive rate on validation is at most the target (0.1% and 1%).
    Recall on every row of the left-out class is compared with each forest
    alone at the same target.

Inputs (from 08_leave_one_attack_out.py --skip-lr --save-scores):
    results/leave_one_attack_out_scores/scores/<class>.npz        original features
    results/host_leave_one_attack_out_scores/scores/<class>.npz   host features
    Scores are in file order: all val rows, then the left-out rows (train rows
    of the class, then its val rows). Both data folders hold the same rows in the
    same order (10_host_features.py writes them so).

Single-forest recall is recomputed from the saved scores and must equal the
recall in the same run's JSON. The thresholds are chosen on validation, so the
rates are not final. test.parquet is never opened.
"""
import importlib.util
import json
from pathlib import Path

import duckdb
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("train", HERE / "03_train.py")
train = importlib.util.module_from_spec(spec)
spec.loader.exec_module(train)

ORIGINAL = Path("results/leave_one_attack_out_scores")
HOST = Path("results/host_leave_one_attack_out_scores")
OUT = Path("results/combined_detectors")
FORESTS = {"random_forest_balanced": "RF bal", "random_forest_unweighted": "RF unw"}
TARGETS = train.FPR_TARGETS
BENIGN = train.BENIGN
SEARCH_STEPS = 50


def val_columns(path: Path, columns: str) -> dict:
    return duckdb.sql(f"""SELECT {columns} FROM read_parquet('{path}', file_row_number = true)
                          ORDER BY file_row_number""").fetchnumpy()


def weighted_fpr(flagged, benign, weight) -> float:
    return train.ratio(weight[benign & flagged].sum(), weight[benign].sum())


def combine(s_o, s_h, is_attack, weight, target):
    """Largest q with combined benign FPR <= target; returns q and both thresholds."""
    benign = ~is_attack

    def thresholds(q):
        return (train.threshold_at_fpr(s_o, is_attack, weight, q),
                train.threshold_at_fpr(s_h, is_attack, weight, q))

    def fpr(q):
        t_o, t_h = thresholds(q)
        return weighted_fpr((s_o > t_o) | (s_h > t_h), benign, weight)

    lo, hi = 0.0, target          # fpr(0) is 0; fpr grows with q
    if fpr(hi) <= target:
        lo = hi
    else:
        for _ in range(SEARCH_STEPS):
            mid = (lo + hi) / 2
            if fpr(mid) <= target:
                lo = mid
            else:
                hi = mid
    return lo, *thresholds(lo)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    val = val_columns(Path("data/prepared/val.parquet"), "Label, weight")
    host_val = val_columns(Path("data/prepared_host/val.parquet"),
                           "Label, weight, src_sends_attacks")
    assert np.array_equal(val["Label"], host_val["Label"])
    assert np.array_equal(val["weight"], host_val["weight"])
    is_attack = np.asarray(val["Label"] != BENIGN)
    weight = np.asarray(val["weight"], dtype=np.float64)
    tag = np.asarray(host_val["src_sends_attacks"], dtype=bool)
    benign, untagged = ~is_attack, ~is_attack & ~tag

    results = []
    for path in sorted((ORIGINAL / "scores").glob("*.npz")):
        host_path = HOST / "scores" / path.name
        if not host_path.exists():
            print(f"skip {path.stem}: no host-feature scores")
            continue
        o, h = np.load(path), np.load(host_path)
        o_json = json.loads((ORIGINAL / f"{path.stem}.json").read_text())
        h_json = json.loads((HOST / f"{path.stem}.json").read_text())
        entry = {"left_out": o_json["left_out"], "forests": {}}
        for forest in FORESTS:
            so_v, sh_v = o[f"{forest}__val"], h[f"{forest}__val"]
            so_l, sh_l = o[f"{forest}__left"], h[f"{forest}__left"]
            assert len(so_v) == len(sh_v) == len(weight) and len(so_l) == len(sh_l)
            entry["rows"] = int(len(so_l))
            out = {}
            for target in TARGETS:
                key = f"{target:g}"
                t_o = train.threshold_at_fpr(so_v, is_attack, weight, target)
                t_h = train.threshold_at_fpr(sh_v, is_attack, weight, target)
                single_o = train.ratio((so_l > t_o).sum(), len(so_l))
                single_h = train.ratio((sh_l > t_h).sum(), len(sh_l))
                for name, value, js in (("original", single_o, o_json),
                                        ("host", single_h, h_json)):
                    recorded = (js["models"][forest]["left_out_all_rows"]["at_fpr"][key]
                                ["recall_as_any_attack"])
                    assert abs(value - recorded) < 1e-12, (path.stem, forest, name, key)
                q, c_o, c_h = combine(so_v, sh_v, is_attack, weight, target)
                flagged_val = (so_v > c_o) | (sh_v > c_h)
                flagged_left = (so_l > c_o) | (sh_l > c_h)
                out[key] = {
                    "original_alone": single_o, "host_alone": single_h,
                    "combined": train.ratio(flagged_left.sum(), len(so_l)),
                    "combined_caught_by_original_only": train.ratio(
                        ((so_l > c_o) & ~(sh_l > c_h)).sum(), len(so_l)),
                    "combined_caught_by_host_only": train.ratio(
                        (~(so_l > c_o) & (sh_l > c_h)).sum(), len(so_l)),
                    "per_forest_fpr_q": q,
                    "thresholds": {"original": c_o, "host": c_h},
                    "combined_benign_fpr": weighted_fpr(flagged_val, benign, weight),
                    "combined_benign_fpr_untagged": weighted_fpr(flagged_val, untagged, weight),
                }
            entry["forests"][forest] = out
        results.append(entry)
        print(f"{entry['left_out']}: done", flush=True)

    (OUT / "metrics.json").write_text(json.dumps(results, indent=2) + "\n")
    (OUT / "settings.json").write_text(json.dumps({
        "rule": "flag if either forest's score exceeds its threshold; both thresholds at "
                "the same per-forest benign FPR q, the largest q with combined benign FPR "
                "on validation <= target",
        "targets": list(TARGETS), "original_scores": str(ORIGINAL), "host_scores": str(HOST),
        "search_steps": SEARCH_STEPS, "splits_loaded": ["val (labels, weights, tag)"],
    }, indent=2) + "\n")
    write_summary(results)


def write_summary(results: list) -> None:
    pct = lambda x, d=1: f"{100 * x:.{d}f}%"
    lines = [
        "# Combined detector: original-feature and host-feature forests (validation data only)",
        "",
        "Both forests of each type were trained without the left-out class. **Combined** flags "
        "a flow if either forest's score 1 − P(BENIGN) exceeds its threshold; both thresholds "
        "sit at the same per-forest benign false-positive rate *q*, the largest for which the "
        "combined rate on validation stays within the target. Recall counts every row of the "
        "left-out class. Thresholds are chosen on validation, so the rates are not final. The "
        "test set was never opened.",
    ]
    for key, label in (("0.001", "0.1%"), ("0.01", "1%")):
        lines += [
            "",
            f"## Recall at a {label} combined benign false-positive rate",
            "",
            "| Left-out class | Rows | Forest | Original alone | Host alone | **Combined** | "
            "Per-forest *q* | Combined FPR (untagged) |",
            "|---|---:|---|---:|---:|---:|---:|---:|",
        ]
        for r in results:
            for forest, short in FORESTS.items():
                e = r["forests"][forest][key]
                lines.append(
                    f"| {r['left_out']} | {r['rows']:,} | {short} | {pct(e['original_alone'])} | "
                    f"{pct(e['host_alone'])} | **{pct(e['combined'])}** | "
                    f"{pct(e['per_forest_fpr_q'], 3)} | {pct(e['combined_benign_fpr'], 3)} "
                    f"({pct(e['combined_benign_fpr_untagged'], 3)}) |")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    print(f"Wrote {OUT / 'summary.md'}")


if __name__ == "__main__":
    main()
