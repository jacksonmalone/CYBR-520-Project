"""Step 7: summarize the held-out-day experiment.

Usage:
    python 07_summarize_holdout.py [results/holdout_day]

Reads <dir>/<day>.json written by 06_holdout_day.py and writes <dir>/summary.md.
"""
import json
import sys
from pathlib import Path

BENIGN = "BENIGN"
MODELS = ("logistic_regression", "random_forest_balanced", "random_forest_unweighted")
SHORT = {"logistic_regression": "LR", "random_forest_balanced": "RF bal",
         "random_forest_unweighted": "RF unw"}


def pct(x):
    return "n/a" if x is None else f"{100 * x:.1f}%"


def fpr(x):
    return "n/a" if x is None else f"{100 * x:.4f}%"


def main() -> None:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("results/holdout_day")
    folds = [json.loads(p.read_text()) for p in sorted(folder.glob("*-2018.json"))]
    folds.sort(key=lambda f: f["day"].split("-")[2] + f["day"].split("-")[1]
               + f["day"].split("-")[0])
    lines = ["# Held-out-day experiment (validation data only)", "",
             "Each fold trains on every other day's training rows and scores the held-out "
             "day. **Baseline**: the primary models (trained with that day's training "
             "portion) on the day's validation rows. **Held out, val rows**: the fold's "
             "models on the same validation rows. **Held out, all rows**: the fold's models "
             "on the day's training and validation rows. Recall counts rows; false-positive "
             "rate (FPR) is weighted. The test set was never opened.", "",
             "## Attack classes: recall as the correct class", "",
             "| Held-out day | Class | Seen in training? | Rows (val / all) | Model | "
             "Baseline | Held out, val rows | Held out, all rows | "
             "Held out, all rows: flagged as any attack |",
             "|---|---|---|---:|---|---:|---:|---:|---:|"]
    for f in folds:
        for name in MODELS:
            if name not in f["models"]:
                continue
            m = f["models"][name]
            classes = [c for c in m["holdout_all_rows"]["per_class"] if c != BENIGN]
            for c in classes:
                seen = c not in f["unseen_classes"]
                base = m["baseline_val_rows"]["per_class"].get(c)
                val = m["holdout_val_rows"]["per_class"].get(c)
                full = m["holdout_all_rows"]["per_class"][c]
                lines.append(
                    f"| {f['day']} | {c} | {'yes' if seen else '**no**'} | "
                    f"{val['rows'] if val else 0:,} / {full['rows']:,} | {SHORT[name]} | "
                    f"{pct(base['recall_as_class']) if base else 'n/a'} | "
                    f"{pct(val['recall_as_class']) if (val and seen) else 'n/a'} | "
                    f"{pct(full['recall_as_class']) if seen else 'n/a'} | "
                    f"{pct(full['recall_as_any_attack'])} |")
    lines += ["", "## Benign traffic on the held-out day", "",
              "| Held-out day | Model | Benign rows (val / all) | FPR baseline | "
              "FPR held out, val rows | FPR held out, all rows |",
              "|---|---|---:|---:|---:|---:|"]
    for f in folds:
        for name in MODELS:
            if name not in f["models"]:
                continue
            m = f["models"][name]
            b, v, a = (m[k]["per_class"][BENIGN] for k in
                       ("baseline_val_rows", "holdout_val_rows", "holdout_all_rows"))
            lines.append(f"| {f['day']} | {SHORT[name]} | {v['rows']:,} / {a['rows']:,} | "
                         f"{fpr(b['false_positive_rate_weighted'])} | "
                         f"{fpr(v['false_positive_rate_weighted'])} | "
                         f"{fpr(a['false_positive_rate_weighted'])} |")
    lines += ["", "## Attack vs benign, classes seen in training only", "",
              "| Held-out day | Model | Recall baseline | Recall held out (val) | "
              "Recall held out (all) | PR-AUC baseline | PR-AUC held out (all) |",
              "|---|---|---:|---:|---:|---:|---:|"]
    for f in folds:
        for name in MODELS:
            if name not in f["models"]:
                continue
            m = f["models"][name]
            b, v, a = (m[k]["binary_seen_classes"] for k in
                       ("baseline_val_rows", "holdout_val_rows", "holdout_all_rows"))
            auc = lambda r: "n/a" if r["pr_auc_weighted"] is None else f"{r['pr_auc_weighted']:.4f}"
            lines.append(f"| {f['day']} | {SHORT[name]} | {pct(b['recall'])} | "
                         f"{pct(v['recall'])} | {pct(a['recall'])} | {auc(b)} | {auc(a)} |")
    lines += ["", "Training rows per class for each fold are in the fold's JSON file.", ""]
    out = folder / "summary.md"
    out.write_text("\n".join(lines))
    print("\n".join(lines))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
