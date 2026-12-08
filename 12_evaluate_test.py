"""Step 12: freeze the test-set detectors, then evaluate them once on the test set.

Usage:
    python 12_evaluate_test.py --freeze        # before the host test split exists
    python 10_host_features.py --splits test   # build data/prepared_host/test.parquet
    python 12_evaluate_test.py                 # the single test-set evaluation
    python 12_evaluate_test.py --summary-only  # rewrite summary.md from metrics.json

Decisions (README, "Freeze for the test set", recorded 2026-12-08):
    * Models: results/primary/models/ (original features) and
      results/host_primary/models/ (host features), unchanged. Their SHA-256
      hashes, and those of both thresholds.json files, are checked against the
      values recorded in the README.
    * Single-model thresholds: argmax, plus the validation thresholds for 0.1%
      and 1% weighted benign false-positive rate in thresholds.json.
    * Combined detector: original-feature and host-feature forest of the same
      type; flag if either score 1 - P(BENIGN) exceeds its threshold; both
      thresholds at the same per-forest benign FPR q on validation, the largest
      q with combined benign FPR on validation <= target (rule of
      11_combine_detectors.py, applied to the primary models' validation scores).
    * Chosen detectors: combined at 0.1%, host-feature forest alone at 1%.
      Every model is reported as well.

--freeze writes results/test_evaluation/freeze.json and refuses to run once
data/prepared_host/test.parquet exists. The evaluation refuses to run without
freeze.json, if any hash differs, or if metrics.json already exists: the test
set is evaluated once. No threshold or model is chosen on the test set.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import duckdb
import joblib
import numpy as np

HERE = Path(__file__).resolve().parent


def load_module(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


train = load_module("train", "03_train.py")
combine_mod = load_module("combine", "11_combine_detectors.py")

OUT = Path("results/test_evaluation")
FEATURE_SETS = {
    "original": {"results": Path("results/primary"), "data": Path("data/prepared")},
    "host": {"results": Path("results/host_primary"), "data": Path("data/prepared_host")},
}
MODELS = ("logistic_regression", "random_forest_balanced", "random_forest_unweighted")
SHORT = {"logistic_regression": "LR", "random_forest_balanced": "RF bal",
         "random_forest_unweighted": "RF unw"}
FORESTS = train.FORESTS
TARGETS = train.FPR_TARGETS
BENIGN = train.BENIGN
TAG = "src_sends_attacks"
# SHA-256 prefixes recorded in the README freeze table before the test split was built
RECORDED = {
    "results/primary/models/logistic_regression.joblib": "34f562b1",
    "results/primary/models/random_forest_balanced.joblib": "3ea35b35",
    "results/primary/models/random_forest_unweighted.joblib": "27015ecf",
    "results/host_primary/models/logistic_regression.joblib": "62f9788b",
    "results/host_primary/models/random_forest_balanced.joblib": "547a3d1b",
    "results/host_primary/models/random_forest_unweighted.joblib": "7c00d6a6",
    "results/primary/thresholds.json": "29fea998",
    "results/host_primary/thresholds.json": "0142a8f1",
}


def sha(path) -> str:
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def check_hashes() -> dict:
    found = {p: sha(p) for p in RECORDED}
    wrong = [p for p, h in found.items() if not h.startswith(RECORDED[p])]
    if wrong:
        raise SystemExit(f"Files differ from the recorded freeze: {wrong}")
    return found


def stored_thresholds(feature_set: str) -> dict:
    spec = json.loads((FEATURE_SETS[feature_set]["results"] / "thresholds.json").read_text())
    return {m: {f"{e['target_fpr_weighted']:g}": e["threshold"] for e in entries}
            for m, entries in spec["models"].items()}


# ---------------------------------------------------------------- freeze

def freeze() -> None:
    if (FEATURE_SETS["host"]["data"] / "test.parquet").exists():
        raise SystemExit("data/prepared_host/test.parquet exists: freeze must come first")
    hashes = check_hashes()
    val = {fs: {m: np.load(cfg["results"] / f"{m}_val_predictions.npz") for m in MODELS}
           for fs, cfg in FEATURE_SETS.items()}
    ref = val["original"]["logistic_regression"]
    for fs in val:
        for m in MODELS:
            assert np.array_equal(val[fs][m]["y_true"], ref["y_true"])
            assert np.array_equal(val[fs][m]["weight"], ref["weight"])
    is_attack = ref["y_true"] != 0          # class 0 is BENIGN in every model
    weight = ref["weight"]

    single = {fs: stored_thresholds(fs) for fs in FEATURE_SETS}
    for fs in FEATURE_SETS:                 # the stored thresholds match the saved scores
        for m in MODELS:
            for target in TARGETS:
                t = train.threshold_at_fpr(val[fs][m]["attack_score"], is_attack, weight, target)
                assert t == single[fs][m][f"{target:g}"], (fs, m, target)

    combined = {}
    for forest in FORESTS:
        s_o = val["original"][forest]["attack_score"]
        s_h = val["host"][forest]["attack_score"]
        combined[forest] = {}
        for target in TARGETS:
            q, t_o, t_h = combine_mod.combine(s_o, s_h, is_attack, weight, target)
            flagged = (s_o > t_o) | (s_h > t_h)
            combined[forest][f"{target:g}"] = {
                "per_forest_fpr_q": q, "threshold_original": t_o, "threshold_host": t_h,
                "val_benign_fpr": combine_mod.weighted_fpr(flagged, ~is_attack, weight),
                "val_recall": train.ratio((flagged & is_attack).sum(), is_attack.sum()),
            }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "freeze.json").write_text(json.dumps({
        "note": "Written before data/prepared_host/test.parquet existed. All thresholds "
                "were chosen on validation.",
        "file_sha256": hashes,
        "single_thresholds": single,
        "combined_thresholds": combined,
        "chosen": {"0.001": "combined (each forest type)",
                   "0.01": "host-feature forest alone (each forest type)"},
    }, indent=2) + "\n")
    print(f"Wrote {OUT / 'freeze.json'}")
    for forest, entries in combined.items():
        for key, e in entries.items():
            print(f"{forest} {key}: q {e['per_forest_fpr_q']:.6f}, "
                  f"val FPR {e['val_benign_fpr']:.6f}, val recall {e['val_recall']:.4f}")


# ---------------------------------------------------------------- evaluation

def load_test(path: Path, features: list, extra: str = "") -> dict:
    columns = ", ".join(f"CAST({train.ident(c)} AS FLOAT) AS f{i}"
                        for i, c in enumerate(features))
    data = duckdb.sql(f"""SELECT {columns}, Label, weight {extra}
                          FROM read_parquet('{path}', file_row_number = true)
                          ORDER BY file_row_number""").fetchnumpy()
    X = np.empty((len(data["weight"]), len(features)), dtype=np.float32)
    for i in range(len(features)):
        column = data[f"f{i}"]
        X[:, i] = column.filled(np.nan) if np.ma.isMaskedArray(column) else column
    data["X"] = X
    return data


def fixed_metrics(flagged, y, weight, classes, untagged) -> dict:
    is_attack, benign = y != 0, y == 0
    return {
        "benign_fpr": train.ratio(weight[benign & flagged].sum(), weight[benign].sum()),
        "benign_fpr_untagged": train.ratio(weight[untagged & flagged].sum(),
                                           weight[untagged].sum()),
        "precision_weighted": train.ratio(weight[is_attack & flagged].sum(),
                                          weight[flagged].sum()),
        "recall": train.ratio((is_attack & flagged).sum(), is_attack.sum()),
        "missed_attack_rows": int((is_attack & ~flagged).sum()),
        "recall_by_class": {c: train.ratio((flagged & (y == i)).sum(), (y == i).sum())
                            for i, c in enumerate(classes) if i != 0},
    }


def evaluate() -> None:
    if not (OUT / "freeze.json").exists():
        raise SystemExit("Run --freeze first")
    if (OUT / "metrics.json").exists():
        raise SystemExit(f"{OUT / 'metrics.json'} exists: the test set is evaluated once")
    frozen = json.loads((OUT / "freeze.json").read_text())
    hashes = check_hashes()
    assert hashes == frozen["file_sha256"], "files changed since the freeze"

    scores, classes, y, weight, untagged, rows = {}, None, None, None, None, None
    tag = None
    for fs, cfg in FEATURE_SETS.items():
        for m in MODELS:
            bundle = joblib.load(cfg["results"] / "models" / f"{m}.joblib")
            if classes is None:
                classes = bundle["classes"]
            assert bundle["classes"] == classes and classes[0] == BENIGN
            path = cfg["data"] / "test.parquet"
            data = load_test(path, bundle["features"], f", {TAG}" if fs == "host" else "")
            labels = np.array([train.merge_label(v) for v in data["Label"]], dtype=object)
            unknown = set(labels) - set(classes)
            if unknown:
                raise SystemExit(f"Test classes missing from training: {unknown}")
            code = {c: i for i, c in enumerate(classes)}
            y_m = np.array([code[c] for c in labels], dtype=np.int64)
            w_m = np.asarray(data["weight"], dtype=np.float64)
            if y is None:
                y, weight = y_m, w_m
            assert np.array_equal(y, y_m) and np.array_equal(weight, w_m)
            if fs == "host" and tag is None:
                tag = np.asarray(data[TAG], dtype=bool)
            X = bundle["imputer"].transform(data["X"])
            if bundle["scaler"] is not None:
                X = bundle["scaler"].transform(X)
            probability = bundle["model"].predict_proba(X)
            scores[(fs, m)] = (probability.argmax(axis=1),
                               1.0 - probability[:, 0].astype(np.float64))
            print(f"{fs} {m}: scored {len(y):,} test rows", flush=True)
    untagged = (y == 0) & ~tag
    no_match = np.zeros(len(y), dtype=bool)  # the portscan train-match table is not used

    results = {"rows": int(len(y)),
               "rows_by_class": {c: int((y == i).sum()) for i, c in enumerate(classes)},
               "untagged_benign_rows": int(untagged.sum()),
               "models": {}, "combined": {}}
    for (fs, m), (predicted, score) in scores.items():
        full = train.evaluate(y, predicted, score, weight, classes, no_match)
        argmax = {k: full[k] for k in ("per_class", "macro_f1", "binary",
                                       "infiltration_combined", "confusion_counts",
                                       "confusion_weighted")}
        flagged = predicted != 0
        argmax["benign_fpr_untagged"] = train.ratio(weight[untagged & flagged].sum(),
                                                    weight[untagged].sum())
        at = {}
        for key, t in frozen["single_thresholds"][fs][m].items():
            at[key] = {"threshold": t, **fixed_metrics(score > t, y, weight, classes, untagged)}
        results["models"][f"{fs}__{m}"] = {"argmax": argmax, "at_frozen_threshold": at}
    for forest, entries in frozen["combined_thresholds"].items():
        s_o, s_h = scores[("original", forest)][1], scores[("host", forest)][1]
        results["combined"][forest] = {
            key: {**e, **fixed_metrics((s_o > e["threshold_original"]) |
                                       (s_h > e["threshold_host"]),
                                       y, weight, classes, untagged)}
            for key, e in entries.items()}
    results["classes"] = classes
    (OUT / "metrics.json").write_text(json.dumps(results, indent=2) + "\n")
    (OUT / "settings.json").write_text(json.dumps({
        "freeze": str(OUT / "freeze.json"), "file_sha256": hashes,
        "test_sha256": {fs: sha(cfg["data"] / "test.parquet")
                        for fs, cfg in FEATURE_SETS.items()},
        "splits_loaded": ["test (scored)", "val (only through freeze.json and "
                          "results/*/metrics.json)"],
    }, indent=2) + "\n")
    write_summary(results, frozen)


# ---------------------------------------------------------------- summary

def write_summary(results: dict, frozen: dict) -> None:
    pct = lambda x, d=1: f"{100 * x:.{d}f}%"
    val = {fs: json.loads((cfg["results"] / "metrics.json").read_text())
           for fs, cfg in FEATURE_SETS.items()}
    classes = results["classes"]
    lines = [
        "# Test-set evaluation (single run)",
        "",
        f"{results['rows']:,} test rows. Models, thresholds and the detector choice were "
        "frozen on validation before the host-feature test split was built "
        "(`freeze.json`); nothing was tuned on the test set. False-positive rates are "
        "weighted; *untagged* leaves out benign flows from source IPs that also send attacks "
        f"that day ({results['untagged_benign_rows']:,} of "
        f"{results['rows_by_class'][BENIGN]:,} benign rows remain). Recall counts rows. "
        "The test set holds the same attack classes as training, so it measures known-attack "
        "detection over later time.",
        "",
        "## Chosen detectors",
        "",
        "| Target | Detector | Forest | Val recall | Test recall | Val FPR | Test FPR (untagged) |",
        "|---|---|---|---:|---:|---:|---:|",
    ]
    for forest in FORESTS:
        c = results["combined"][forest]["0.001"]
        lines.append(f"| 0.1% | Combined | {SHORT[forest]} | {pct(c['val_recall'], 2)} | "
                     f"{pct(c['recall'], 2)} | {pct(c['val_benign_fpr'], 3)} | "
                     f"{pct(c['benign_fpr'], 3)} ({pct(c['benign_fpr_untagged'], 3)}) |")
    for forest in FORESTS:
        v = next(e for e in val["host"][forest]["recall_at_fixed_fpr"]
                 if e["target_fpr_weighted"] == 0.01)
        t = results["models"][f"host__{forest}"]["at_frozen_threshold"]["0.01"]
        lines.append(f"| 1% | Host-feature forest | {SHORT[forest]} | {pct(v['recall'], 2)} | "
                     f"{pct(t['recall'], 2)} | {pct(v['achieved_fpr_weighted'], 3)} | "
                     f"{pct(t['benign_fpr'], 3)} ({pct(t['benign_fpr_untagged'], 3)}) |")

    lines += ["", "## Argmax (predicted class)", "",
              "| Features | Model | Macro-F1 val → test | Recall val → test | "
              "Precision val → test | FPR val → test (untagged) | PR-AUC val → test |",
              "|---|---|---:|---:|---:|---:|---:|"]
    for fs in FEATURE_SETS:
        for m in MODELS:
            v, t = val[fs][m], results["models"][f"{fs}__{m}"]["argmax"]
            vb, tb = v["binary"], t["binary"]
            lines.append(
                f"| {fs} | {SHORT[m]} | {v['macro_f1']:.3f} → {t['macro_f1']:.3f} | "
                f"{pct(vb['recall'], 2)} → {pct(tb['recall'], 2)} | "
                f"{pct(vb['precision_weighted'], 2)} → {pct(tb['precision_weighted'], 2)} | "
                f"{pct(vb['false_positive_rate_weighted'], 3)} → "
                f"{pct(tb['false_positive_rate_weighted'], 3)} "
                f"({pct(t['benign_fpr_untagged'], 3)}) | "
                f"{vb['pr_auc_weighted']:.4f} → {tb['pr_auc_weighted']:.4f} |")

    lines += ["", "## Frozen validation thresholds, single models", "",
              "| Target | Features | Model | Recall val → test | FPR val → test (untagged) |",
              "|---|---|---|---:|---:|"]
    for key, label in (("0.001", "0.1%"), ("0.01", "1%")):
        for fs in FEATURE_SETS:
            for m in MODELS:
                v = next(e for e in val[fs][m]["recall_at_fixed_fpr"]
                         if f"{e['target_fpr_weighted']:g}" == key)
                t = results["models"][f"{fs}__{m}"]["at_frozen_threshold"][key]
                lines.append(f"| {label} | {fs} | {SHORT[m]} | {pct(v['recall'], 2)} → "
                             f"{pct(t['recall'], 2)} | {pct(v['achieved_fpr_weighted'], 3)} → "
                             f"{pct(t['benign_fpr'], 3)} ({pct(t['benign_fpr_untagged'], 3)}) |")
    for key, label in (("0.01", "1%"),):
        for forest in FORESTS:
            c = results["combined"][forest][key]
            lines.append(f"| {label} | combined | {SHORT[forest]} | "
                         f"{pct(c['val_recall'], 2)} → {pct(c['recall'], 2)} | "
                         f"{pct(c['val_benign_fpr'], 3)} → {pct(c['benign_fpr'], 3)} "
                         f"({pct(c['benign_fpr_untagged'], 3)}) |")

    attack_classes = [c for c in classes if c != BENIGN]
    lines += ["", "## Test recall by class at the chosen detectors", "",
              "| Class | Test rows | Combined 0.1% RF bal | Combined 0.1% RF unw | "
              "Host 1% RF bal | Host 1% RF unw |", "|---|---:|---:|---:|---:|---:|"]
    for c in attack_classes:
        cells = [pct(results["combined"][f]["0.001"]["recall_by_class"][c]) for f in FORESTS]
        cells += [pct(results["models"][f"host__{f}"]["at_frozen_threshold"]["0.01"]
                      ["recall_by_class"][c]) for f in FORESTS]
        lines.append(f"| {c} | {results['rows_by_class'][c]:,} | " + " | ".join(cells) + " |")

    lines += ["", "## Test F1 by class at argmax", "",
              "| Class | Test rows | " + " | ".join(f"{fs} {SHORT[m]}" for fs in FEATURE_SETS
                                                   for m in MODELS) + " |",
              "|---|---:|" + "---:|" * 6]
    for i, c in enumerate(classes):
        cells = [f"{results['models'][f'{fs}__{m}']['argmax']['per_class'][i]['f1']:.3f}"
                 for fs in FEATURE_SETS for m in MODELS]
        lines.append(f"| {c} | {results['rows_by_class'][c]:,} | " + " | ".join(cells) + " |")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    print(f"Wrote {OUT / 'summary.md'}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--freeze", action="store_true",
                       help="write freeze.json from validation (before the host test split)")
    group.add_argument("--summary-only", action="store_true",
                       help="rewrite summary.md from metrics.json")
    args = parser.parse_args()
    if args.freeze:
        freeze()
    elif args.summary_only:
        write_summary(json.loads((OUT / "metrics.json").read_text()),
                      json.loads((OUT / "freeze.json").read_text()))
    else:
        evaluate()


if __name__ == "__main__":
    main()
