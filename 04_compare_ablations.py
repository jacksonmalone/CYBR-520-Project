"""Step 4: compare feature-ablation runs with the primary run (validation only).

Usage:
    python 04_compare_ablations.py

Reads results/primary/metrics.json and results/ablation_*/metrics.json and
writes results/ablation_comparison.md. Thresholds were chosen on validation, so
recall at a fixed false-positive rate is not a final estimate.
"""
import json
from pathlib import Path

RESULTS = Path("results")
RUNS = ["primary", "ablation_no_dst_port", "ablation_no_init_window",
        "ablation_no_dst_port_or_init_window"]
MODELS = ["logistic_regression", "random_forest_balanced", "random_forest_unweighted"]


def load(run):
    path = RESULTS / run / "metrics.json"
    return json.loads(path.read_text()) if path.exists() else None


def main() -> None:
    runs = {r: load(r) for r in RUNS}
    runs = {r: m for r, m in runs.items() if m}
    dropped = {r: (json.loads((RESULTS / r / "settings.json").read_text())
                   .get("dropped_features") or []) for r in runs}
    lines = ["# Feature ablations vs primary (validation)", "",
             "Same split, seed and settings; only the listed columns are removed. "
             "FPR and precision are weighted.", ""]
    for r in runs:
        lines.append(f"- `{r}`: drops {', '.join(dropped[r]) or 'nothing'}")
    for model in MODELS:
        lines += ["", f"## {model}", "",
                  "| Run | Macro-F1 | Binary recall | Benign FPR | FP rows | "
                  "Missed attack rows | PR-AUC | Recall @ FPR<=0.1% |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|"]
        for r, m in runs.items():
            res = m[model]
            b = res["binary"]
            at = res["recall_at_fixed_fpr"][0]["recall"]
            lines.append(
                f"| {r} | {res['macro_f1']:.4f} | {b['recall']:.4f} | "
                f"{b['false_positive_rate_weighted']:.6f} | {b['false_positive_rows']:,} | "
                f"{b['missed_attack_rows']:,} | {b['pr_auc_weighted']:.4f} | {at:.4f} |")
        classes = [c["class"] for c in runs["primary"][model]["per_class"]]
        lines += ["", f"### {model}: F1 by class", "",
                  "| Class | " + " | ".join(runs) + " |",
                  "|---|" + "---:|" * len(runs)]
        for i, c in enumerate(classes):
            cells = [f"{m[model]['per_class'][i]['f1']:.4f}" for m in runs.values()]
            lines.append(f"| {c} | " + " | ".join(cells) + " |")
    lines += ["", "Thresholds were chosen on this same validation set. "
              "These recall values are not final estimates.", ""]
    out = RESULTS / "ablation_comparison.md"
    out.write_text("\n".join(lines))
    print("\n".join(lines))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
