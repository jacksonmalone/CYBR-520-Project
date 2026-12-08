"""Step 5: sensitivity analysis. Score the primary models on the 0-second gap split.

Usage:
    python 05_score_gap0.py

Declared before training (README, 2026-11-29): the models trained on the
60-second split are scored, unchanged, on the validation set of the 0-second
split. Nothing is retrained. The script stops unless train.parquet is
byte-identical in both folders and matches the hash the models were trained on.

Reads results/primary/models/*.joblib and data/prepared_gap0/val.parquet.
Writes results/sensitivity_gap0/:
    metrics.json, <model>_per_class.csv, <model>_confusion_*.csv,
    <model>_val_predictions.npz, comparison.md, settings.json
Only train and validation files are opened. Neither test set is ever loaded.
"""
import hashlib
import importlib.util
import json
from pathlib import Path

import joblib
import numpy as np

spec = importlib.util.spec_from_file_location(
    "train", Path(__file__).resolve().parent / "03_train.py")
train = importlib.util.module_from_spec(spec)
spec.loader.exec_module(train)

PRIMARY_DATA = Path("data/prepared")
GAP0_DATA = Path("data/prepared_gap0")
PRIMARY = Path("results/primary")
OUT = Path("results/sensitivity_gap0")
MODELS = ("logistic_regression", "random_forest_balanced", "random_forest_unweighted")


def sha(path: Path) -> str:
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def main() -> None:
    settings = json.loads((PRIMARY / "settings.json").read_text())
    trained_on = settings["data_sha256"]["train"]
    hashes = {str(p): sha(p) for p in (PRIMARY_DATA / "train.parquet",
                                       GAP0_DATA / "train.parquet")}
    if set(hashes.values()) != {trained_on}:
        raise SystemExit(f"train.parquet differs from the models' training data: {hashes}")
    if settings["sample_frac"] != 1.0:
        raise SystemExit("results/primary was not trained on the full data")

    timer = train.Timer()
    data = train.Data(GAP0_DATA, 1.0, settings["seed"])
    if data.features != settings["features"]:
        raise SystemExit("features.json in the gap-0 folder differs from the models' features")
    X_raw, labels, weight = data.load("val")
    classes = settings["classes"]
    unseen = set(labels) - set(classes)
    if unseen:
        raise SystemExit(f"Validation classes missing from train: {unseen}")
    code = {c: i for i, c in enumerate(classes)}
    y = np.array([code[c] for c in labels], dtype=np.int64)
    match = data.matches_train_without(["Dst Port"])
    timer.mark("load data")
    print(f"gap-0 validation {len(y):,} rows "
          f"(primary validation {settings['validation_rows']:,})")

    OUT.mkdir(parents=True, exist_ok=True)
    results = {}
    for name in MODELS:
        bundle = joblib.load(PRIMARY / "models" / f"{name}.joblib")
        assert bundle["features"] == data.features and bundle["classes"] == classes
        X = bundle["imputer"].transform(X_raw.copy())
        if bundle["scaler"] is not None:
            X = bundle["scaler"].transform(X)
        probability = bundle["model"].predict_proba(X)
        predicted = probability.argmax(axis=1)
        score = 1.0 - probability[:, 0].astype(np.float64)
        results[name] = train.evaluate(y, predicted, score, weight, classes, match)
        train.write_tables(OUT, name, results[name], classes)
        np.savez_compressed(OUT / f"{name}_val_predictions.npz", y_true=y,
                            y_pred=predicted, attack_score=score, weight=weight)
        train.print_summary(f"{name}: gap-0 validation", results[name])
        timer.mark(f"{name}: score")

    primary = json.loads((PRIMARY / "metrics.json").read_text())
    rows_primary = {c["class"]: c["rows"] for c in primary[MODELS[0]]["per_class"]}
    rows_gap0 = {c["class"]: c["rows"] for c in results[MODELS[0]]["per_class"]}
    lines = ["# Sensitivity analysis: 0-second gap vs 60-second gap (validation)", "",
             "The same trained models (results/primary/models) score both validation "
             "sets. Only the purge gap differs. FPR and precision are weighted.", "",
             "## Validation rows by class", "",
             "| Class | 60 s gap | 0 s gap | Added |", "|---|---:|---:|---:|"]
    for c in classes:
        a, b = rows_primary.get(c, 0), rows_gap0.get(c, 0)
        lines.append(f"| {c} | {a:,} | {b:,} | {b - a:+,} |")
    for name in MODELS:
        p, g = primary[name], results[name]
        lines += ["", f"## {name}", "",
                  "| Measure | 60 s gap | 0 s gap | Change |", "|---|---:|---:|---:|"]
        measures = [
            ("Macro-F1", p["macro_f1"], g["macro_f1"], 4),
            ("Binary recall", p["binary"]["recall"], g["binary"]["recall"], 4),
            ("Binary precision", p["binary"]["precision_weighted"],
             g["binary"]["precision_weighted"], 4),
            ("Benign FPR", p["binary"]["false_positive_rate_weighted"],
             g["binary"]["false_positive_rate_weighted"], 6),
            ("PR-AUC", p["binary"]["pr_auc_weighted"], g["binary"]["pr_auc_weighted"], 4),
            ("Recall @ FPR<=0.1%", p["recall_at_fixed_fpr"][0]["recall"],
             g["recall_at_fixed_fpr"][0]["recall"], 4),
        ]
        for label, a, b, digits in measures:
            lines.append(f"| {label} | {a:.{digits}f} | {b:.{digits}f} | {b - a:+.{digits}f} |")
        lines += ["", "| Class | F1 60 s | F1 0 s | Change |", "|---|---:|---:|---:|"]
        for a, b in zip(p["per_class"], g["per_class"]):
            assert a["class"] == b["class"]
            lines.append(f"| {a['class']} | {a['f1']:.4f} | {b['f1']:.4f} | "
                         f"{b['f1'] - a['f1']:+.4f} |")
    lines += ["", train.NOT_FINAL, ""]
    (OUT / "comparison.md").write_text("\n".join(lines))

    (OUT / "metrics.json").write_text(json.dumps(results, indent=2) + "\n")
    (OUT / "settings.json").write_text(json.dumps({
        "models_from": str(PRIMARY / "models"),
        "data_dir": str(GAP0_DATA),
        "data_sha256": {"train": trained_on, "val": sha(data.paths["val"])},
        "train_identical_to": hashes,
        "splits_loaded": ["val"],
        "validation_rows": len(y),
        "runtimes": timer.stages,
    }, indent=2) + "\n")
    print("\n".join(lines))
    print(f"Outputs in {OUT}/")


if __name__ == "__main__":
    main()
