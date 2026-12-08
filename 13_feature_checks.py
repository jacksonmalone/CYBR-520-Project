"""Step 13: identifier-shortcut checks, precision and recall at each threshold, top features.

Usage:
    python 13_feature_checks.py                 # writes results/feature_checks/
    python 13_feature_checks.py --summary-only  # rewrite summary.md from checks.json

1. Identifier columns. Lists the raw columns that are not model inputs and checks
   that no feature name is an identifier (IP, source port, flow ID, timestamp,
   row id, day). Dst Port and the TCP initial window sizes are kept as features
   but can act as tool fingerprints, so:
2. Suspect-columns-only forests. Random Forests trained on train using only
   (a) Dst Port, (b) Protocol and Dst Port, (c) the two initial window sizes,
   (d) all three, scored on validation. High scores mean those columns alone
   identify a class. Settings as 03_train.py except the tree count (--trees).
3. Precision and recall at each threshold for every frozen model: argmax, the
   frozen 0.1% and 1% thresholds (validation and the existing test metrics),
   and a sweep of fixed score cutoffs on validation.
4. Top features: impurity importance (forests) and permutation importance
   (all six models) on a class-stratified validation sample, metric macro-F1.

Opens train and val only. Test numbers are read from
results/test_evaluation/metrics.json; test.parquet is not opened again.
"""
import argparse
import importlib.util
import json
import re
from pathlib import Path

import duckdb
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import f1_score

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("train", HERE / "03_train.py")
train = importlib.util.module_from_spec(spec)
spec.loader.exec_module(train)

OUT = Path("results/feature_checks")
SETS = {"original": (Path("data/prepared"), Path("results/primary")),
        "host": (Path("data/prepared_host"), Path("results/host_primary"))}
MODELS = ("logistic_regression", "random_forest_balanced", "random_forest_unweighted")
SHORT = {"logistic_regression": "LR", "random_forest_balanced": "RF bal",
         "random_forest_unweighted": "RF unw"}
IDENTIFIER = re.compile(r"\b(ip|src port|source port|flow id|timestamp|id|day|date)\b",
                        re.IGNORECASE)
SUBSETS = {
    "Dst Port only": ["Dst Port"],
    "Protocol + Dst Port": ["Protocol", "Dst Port"],
    "Init window sizes only": ["FWD Init Win Bytes", "Bwd Init Win Bytes"],
    "Dst Port + init window sizes": ["Dst Port", "FWD Init Win Bytes", "Bwd Init Win Bytes"],
}
CUTOFFS = (0.05, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99)
PER_CLASS_SAMPLE = 5_000
REPEATS = 3


def identifier_audit() -> dict:
    raw = [c[0] for c in duckdb.sql(
        "DESCRIBE SELECT * FROM read_parquet('data/parquet/*.parquet')").fetchall()]
    prepared = [c[0] for c in duckdb.sql(
        "DESCRIBE SELECT * FROM 'data/prepared/val.parquet'").fetchall()]
    out = {}
    for name, (data, _) in SETS.items():
        features = json.loads((data / "features.json").read_text())["features"]
        out[name] = {
            "features": len(features),
            "identifier_like_features": [f for f in features if IDENTIFIER.search(f)],
            "port_features": [f for f in features if "port" in f.lower()],
        }
    out["raw_columns_not_features"] = [c for c in raw if c not in
                                       json.loads((SETS["original"][0] /
                                                   "features.json").read_text())["features"]]
    out["prepared_columns_not_features"] = [c for c in prepared if c not in json.loads(
        (SETS["original"][0] / "features.json").read_text())["features"]]
    return out


def suspect_forests(trees: int) -> dict:
    data = train.Data(SETS["original"][0], 1.0, 520)
    X_tr, l_tr, _ = data.load("train")
    X_va, l_va, w_va = data.load("val")
    classes = [train.BENIGN] + sorted(set(l_tr) - {train.BENIGN})
    code = {c: i for i, c in enumerate(classes)}
    y_tr = np.array([code[c] for c in l_tr])
    y_va = np.array([code[c] for c in l_va])
    out = {"classes": classes, "trees": trees, "subsets": {}}
    for name, columns in SUBSETS.items():
        idx = [data.features.index(c) for c in columns]
        imputer = SimpleImputer(strategy="median", keep_empty_features=True)
        a, b = imputer.fit_transform(X_tr[:, idx]), imputer.transform(X_va[:, idx])
        forest = RandomForestClassifier(n_estimators=trees, max_features="sqrt",
                                        class_weight="balanced", n_jobs=-1, random_state=520)
        forest.fit(a, y_tr)
        p = forest.predict_proba(b)
        result = train.evaluate(y_va, p.argmax(axis=1), 1 - p[:, 0], w_va, classes,
                                np.zeros(len(y_va), dtype=bool))
        out["subsets"][name] = {
            "columns": columns, "macro_f1": result["macro_f1"],
            "binary": result["binary"],
            "f1_by_class": {c["class"]: c["f1"] for c in result["per_class"]},
        }
        print(f"{name}: macro-F1 {result['macro_f1']:.3f}", flush=True)
    return out


def pr_point(flagged, is_attack, weight) -> dict:
    return {"precision": train.ratio(weight[is_attack & flagged].sum(), weight[flagged].sum()),
            "recall": train.ratio((is_attack & flagged).sum(), is_attack.sum()),
            "fpr": train.ratio(weight[~is_attack & flagged].sum(), weight[~is_attack].sum())}


def thresholds_table() -> dict:
    test = json.loads(Path("results/test_evaluation/metrics.json").read_text())
    freeze = json.loads(Path("results/test_evaluation/freeze.json").read_text())
    out = {}
    scores = {}
    for fs, (_, results) in SETS.items():
        for m in MODELS:
            d = np.load(results / f"{m}_val_predictions.npz")
            is_attack, w, s = d["y_true"] != 0, d["weight"], d["attack_score"]
            scores[(fs, m)] = s
            t = test["models"][f"{fs}__{m}"]
            entry = {"argmax": {"val": pr_point(d["y_pred"] != 0, is_attack, w),
                                "test": {"precision": t["argmax"]["binary"]["precision_weighted"],
                                         "recall": t["argmax"]["binary"]["recall"],
                                         "fpr": t["argmax"]["binary"]
                                         ["false_positive_rate_weighted"]}}}
            for key, thr in freeze["single_thresholds"][fs][m].items():
                tt = t["at_frozen_threshold"][key]
                entry[f"frozen {key}"] = {
                    "threshold": thr, "val": pr_point(s > thr, is_attack, w),
                    "test": {"precision": tt["precision_weighted"], "recall": tt["recall"],
                             "fpr": tt["benign_fpr"]}}
            entry["sweep_val"] = {f"{c:g}": pr_point(s > c, is_attack, w) for c in CUTOFFS}
            out[f"{fs}__{m}"] = entry
    for forest, entries in freeze["combined_thresholds"].items():
        d = np.load(SETS["original"][1] / f"{forest}_val_predictions.npz")
        is_attack, w = d["y_true"] != 0, d["weight"]
        out[f"combined__{forest}"] = {}
        for key, e in entries.items():
            flagged = ((scores[("original", forest)] > e["threshold_original"]) |
                       (scores[("host", forest)] > e["threshold_host"]))
            tt = test["combined"][forest][key]
            out[f"combined__{forest}"][f"frozen {key}"] = {
                "val": pr_point(flagged, is_attack, w),
                "test": {"precision": tt["precision_weighted"], "recall": tt["recall"],
                         "fpr": tt["benign_fpr"]}}
    return out


def top_features() -> dict:
    out = {}
    for fs, (data_dir, results) in SETS.items():
        data = train.Data(data_dir, 1.0, 520)
        X, labels, _ = data.load("val")
        bundle0 = joblib.load(results / "models" / "logistic_regression.joblib")
        classes = bundle0["classes"]
        code = {c: i for i, c in enumerate(classes)}
        y = np.array([code[c] for c in labels])
        rng = np.random.default_rng(520)
        pick = np.sort(np.concatenate([
            rng.choice(np.flatnonzero(y == k), min(PER_CLASS_SAMPLE, (y == k).sum()),
                       replace=False) for k in range(len(classes))]))
        Xs, ys = X[pick], y[pick]
        for m in MODELS:
            b = joblib.load(results / "models" / f"{m}.joblib")
            assert b["features"] == data.features
            Xi = b["imputer"].transform(Xs.copy())

            def predict(A):
                return b["model"].predict(b["scaler"].transform(A) if b["scaler"] else A)

            base = f1_score(ys, predict(Xi), average="macro")
            drops = np.zeros(len(data.features))
            for j in range(len(data.features)):
                for r in range(REPEATS):
                    A = Xi.copy()
                    A[:, j] = np.random.default_rng(1000 * r + j).permutation(A[:, j])
                    drops[j] += (base - f1_score(ys, predict(A), average="macro")) / REPEATS
            order = np.argsort(-drops)
            entry = {"sample_rows": int(len(ys)), "baseline_macro_f1": float(base),
                     "permutation_top": [{"feature": data.features[j],
                                          "macro_f1_drop": float(drops[j])}
                                         for j in order[:10]]}
            if m != "logistic_regression":
                imp = b["model"].feature_importances_
                entry["impurity_top"] = [{"feature": data.features[j],
                                          "importance": float(imp[j])}
                                         for j in np.argsort(-imp)[:10]]
            out[f"{fs}__{m}"] = entry
            print(f"{fs} {m}: top {[e['feature'] for e in entry['permutation_top'][:5]]}",
                  flush=True)
    return out


def write_summary(c: dict) -> None:
    pct = lambda x, d=1: f"{100 * x:.{d}f}%"
    a = c["identifiers"]
    lines = ["# Identifier-shortcut checks, precision–recall by threshold, top features", "",
             "Train and validation only, except test columns read from "
             "`results/test_evaluation/metrics.json` (the test set was not opened again). "
             "Precision and false-positive rate are weighted; recall counts rows.", "",
             "## 1. Identifier columns", "",
             f"- Raw columns that are not model inputs: {', '.join(a['raw_columns_not_features'])}.",
             f"- Identifier-like feature names: original "
             f"{a['original']['identifier_like_features'] or 'none'}, host "
             f"{a['host']['identifier_like_features'] or 'none'}.",
             f"- Port features: {', '.join(a['original']['port_features'])} (no source port).",
             "- The host features are counts and ratios computed per source IP; the IP value "
             "itself is not a feature.", "",
             "## 2. Forests trained on suspect columns only (validation)", "",
             f"{c['suspect']['trees']} trees, class-balanced. Compare with the full original-"
             "feature forest (macro-F1 0.977).", "",
             "| Columns | Macro-F1 | Attack recall | Benign FPR | " +
             " | ".join(cl.replace("Infiltration - ", "Inf. ") for cl in c["suspect"]["classes"]) +
             " |", "|---|---:|---:|---:|" + "---:|" * len(c["suspect"]["classes"])]
    for name, s in c["suspect"]["subsets"].items():
        lines.append(f"| {name} | {s['macro_f1']:.3f} | {pct(s['binary']['recall'])} | "
                     f"{pct(s['binary']['false_positive_rate_weighted'], 2)} | " +
                     " | ".join(f"{s['f1_by_class'][cl]:.2f}" for cl in c["suspect"]["classes"])
                     + " |")
    lines += ["", "## 3. Precision and recall by threshold", "",
              "Frozen thresholds were chosen on validation; test is the single evaluation.", "",
              "| Model | Threshold | Val precision | Val recall | Val FPR | "
              "Test precision | Test recall | Test FPR |",
              "|---|---|---:|---:|---:|---:|---:|---:|"]
    for key, entry in c["thresholds"].items():
        fs, m = key.split("__")
        label = f"{fs} {SHORT[m]}"
        for t, e in entry.items():
            if t == "sweep_val":
                continue
            name = t.replace("frozen 0.001", "0.1% (frozen)").replace("frozen 0.01", "1% (frozen)")
            lines.append(f"| {label} | {name} | {pct(e['val']['precision'], 2)} | "
                         f"{pct(e['val']['recall'], 2)} | {pct(e['val']['fpr'], 3)} | "
                         f"{pct(e['test']['precision'], 2)} | {pct(e['test']['recall'], 2)} | "
                         f"{pct(e['test']['fpr'], 3)} |")
    lines += ["", "### Score-cutoff sweep, validation (attack if 1 − P(BENIGN) > cutoff)", "",
              "| Model | " + " | ".join(f"> {x:g}" for x in CUTOFFS) + " |",
              "|---|" + "---|" * len(CUTOFFS)]
    for key, entry in c["thresholds"].items():
        if "sweep_val" not in entry:
            continue
        fs, m = key.split("__")
        lines.append(f"| {fs} {SHORT[m]} | " + " | ".join(
            f"P {pct(e['precision'])} / R {pct(e['recall'], 2)}"
            for e in entry["sweep_val"].values()) + " |")
    lines += ["", "## 4. Top 5 features", "",
              f"Permutation: drop in macro-F1 when one feature is shuffled, on a validation "
              f"sample of up to {PER_CLASS_SAMPLE:,} rows per class, mean of {REPEATS} "
              "shuffles. Impurity: the forest's own split importance (biased toward features "
              "with many distinct values).", "",
              "| Model | Permutation top 5 (macro-F1 drop) | Impurity top 5 |", "|---|---|---|"]
    for key, e in c["top"].items():
        fs, m = key.split("__")
        perm = ", ".join(f"{x['feature']} ({x['macro_f1_drop']:.3f})"
                         for x in e["permutation_top"][:5])
        imp = (", ".join(f"{x['feature']} ({x['importance']:.3f})" for x in e["impurity_top"][:5])
               if "impurity_top" in e else "n/a")
        lines.append(f"| {fs} {SHORT[m]} | {perm} | {imp} |")
    (OUT / "summary.md").write_text("\n".join(lines) + "\n")
    print(f"Wrote {OUT / 'summary.md'}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--trees", type=int, default=50)
    parser.add_argument("--summary-only", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if args.summary_only:
        write_summary(json.loads((OUT / "checks.json").read_text()))
        return
    checks = {"identifiers": identifier_audit()}
    checks["thresholds"] = thresholds_table()
    checks["suspect"] = suspect_forests(args.trees)
    checks["top"] = top_features()
    (OUT / "checks.json").write_text(json.dumps(checks, indent=2) + "\n")
    write_summary(checks)


if __name__ == "__main__":
    main()
