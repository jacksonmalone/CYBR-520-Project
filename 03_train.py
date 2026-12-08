"""Step 3: train multiclass logistic regression and Random Forests; evaluate on validation.

Usage:
    python 03_train.py --sample-frac 0.05      # small trial run
    python 03_train.py                         # full run, writes results/primary/
    python 03_train.py --ablation no_dst_port  # writes results/ablation_no_dst_port/

Only train.parquet and val.parquet are opened. Neither test set is ever loaded.

Targets:
    13 classes. The web attack subtypes are merged into "Web Attack".
    Binary attack/benign results come from the same multiclass predictions:
    "attack" means the predicted class is not BENIGN.

Inputs:
    Only the columns listed in features.json, minus the columns of --ablation
    (named in features.json under "ablations_drop"). Median imputation is fit on train
    for both models. Standard scaling is fit on train and used by logistic
    regression only.

Models:
    logistic_regression, random_forest_balanced, random_forest_unweighted.
    The two forests differ only in class_weight ("balanced" or None).

Class imbalance:
    class_weight="balanced" in logistic regression and the balanced forest,
    computed from training row counts (n_rows / (n_classes * class_rows)). The benign sampling weight is NOT used
    in training. Logistic regression applies the weights in its loss. In this
    scikit-learn version Random Forest uses them as bootstrap draw probabilities,
    so each tree draws about the same number of rows from every class, with
    repeats for rare classes. The unweighted forest draws rows uniformly.
    Predicted probabilities of all three models are not calibrated to real class
    frequencies (benign flows are downsampled in train.parquet).

Metrics (validation):
    Precision, PR-AUC (average precision) and false-positive rate use `weight`.
    Recall, counts and the confusion matrix count rows. F1 combines weighted
    precision with recall.
    Recall at a fixed weighted false-positive rate uses score = 1 - P(benign),
    with "attack" meaning score > threshold. Thresholds are chosen on validation,
    so recall measured on validation is NOT a final estimate.
"""
import argparse
import csv
import hashlib
import importlib.metadata
import json
import resource
import sys
import time
import warnings
from pathlib import Path

import duckdb
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

BENIGN = "BENIGN"
PORTSCAN = "Infiltration - NMAP Portscan"
FPR_TARGETS = (0.001, 0.01)
NEAR_PERFECT = 0.99       # F1 at or above this triggers the leakage checks
CHUNK = 250_000
MIN_PER_CLASS = 20        # floor per class in sample runs
FORESTS = ("random_forest_balanced", "random_forest_unweighted")
QUANTILES = (0, 0.01, 0.25, 0.5, 0.75, 0.99, 1)
REPORT_TOP = 5            # features per ranking shown in leakage_report.md
NOT_FINAL = ("Thresholds were chosen on this same validation set. "
             "These recall values are not final estimates.")


def ident(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def merge_label(label: str) -> str:
    return "Web Attack" if label.startswith("Web Attack") else label


def peak_memory_gb() -> float:
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return peak / (1e9 if sys.platform == "darwin" else 1e6)


class Timer:
    def __init__(self) -> None:
        self.stages: dict = {}
        self.last = time.perf_counter()

    def mark(self, name: str) -> None:
        now = time.perf_counter()
        self.stages[name] = {"seconds": round(now - self.last, 1),
                             "peak_memory_gb_so_far": round(peak_memory_gb(), 2)}
        self.last = now
        print(f"[{name}] {self.stages[name]['seconds']} s, "
              f"peak memory {self.stages[name]['peak_memory_gb_so_far']} GB", flush=True)


# ---------------------------------------------------------------- data

class Data:
    """Reads the train and validation files. Test files cannot be requested."""

    def __init__(self, folder: Path, sample_frac: float, seed: int,
                 ablation: str | None = None) -> None:
        self.paths = {s: folder / f"{s}.parquet" for s in ("train", "val")}
        spec = json.loads((folder / "features.json").read_text())
        self.features = spec["features"]
        self.dropped = []
        if ablation:
            choices = spec.get("ablations_drop", {})
            if ablation not in choices:
                raise SystemExit(f"Unknown ablation {ablation!r}; choose from {sorted(choices)}")
            self.dropped = choices[ablation]
            missing = set(self.dropped) - set(self.features)
            if missing:
                raise SystemExit(f"Ablation columns not in features: {missing}")
            self.features = [c for c in self.features if c not in self.dropped]
        self.con = duckdb.connect()
        self.con.execute("SET enable_progress_bar = false")
        for split, path in self.paths.items():
            keep = "1.0"
            if sample_frac < 1:
                keep = (f"greatest(ceil(class_rows * {sample_frac}), "
                        f"least(class_rows, {MIN_PER_CLASS}))")
            # factor scales weights so a sample still represents the full split
            self.con.execute(f"""
                CREATE TABLE pick_{split} AS
                SELECT file_row_number AS rn,
                       CASE WHEN {sample_frac} < 1 THEN class_rows / {keep}
                            ELSE 1.0 END AS factor
                FROM (SELECT file_row_number,
                             COUNT(*) OVER (PARTITION BY Label) AS class_rows,
                             row_number() OVER (
                                 PARTITION BY Label
                                 ORDER BY md5(concat_ws(':', {seed}, day, id))) AS draw
                      FROM read_parquet('{path}', file_row_number = true))
                WHERE {sample_frac} >= 1 OR draw <= {keep}""")

    def load(self, split: str):
        """Return X (float32), labels and weights in file order."""
        path = self.paths[split]
        total = self.con.execute(f"SELECT COUNT(*) FROM '{path}'").fetchone()[0]
        rows = self.con.execute(f"SELECT COUNT(*) FROM pick_{split}").fetchone()[0]
        X = np.empty((rows, len(self.features)), dtype=np.float32)
        labels = np.empty(rows, dtype=object)
        weights = np.empty(rows, dtype=np.float64)
        columns = ", ".join(f"CAST(t.{ident(c)} AS FLOAT) AS f{i}"
                            for i, c in enumerate(self.features))
        at = 0
        for start in range(0, total, CHUNK):
            chunk = self.con.execute(f"""
                SELECT {columns}, t.Label AS label, t.weight * p.factor AS w
                FROM read_parquet('{path}', file_row_number = true) t
                JOIN pick_{split} p ON p.rn = t.file_row_number
                WHERE t.file_row_number >= {start} AND t.file_row_number < {start + CHUNK}
                  AND p.rn >= {start} AND p.rn < {start + CHUNK}
                ORDER BY t.file_row_number""").fetchnumpy()
            n = len(chunk["w"])
            for i in range(len(self.features)):
                column = chunk[f"f{i}"]
                if np.ma.isMaskedArray(column):
                    column = column.filled(np.nan)
                X[at:at + n, i] = column
            labels[at:at + n] = [merge_label(v) for v in chunk["label"]]
            weights[at:at + n] = chunk["w"]
            at += n
        assert at == rows, f"{split}: read {at} rows, expected {rows}"
        return X, labels, weights

    def matches_train_without(self, dropped: list) -> np.ndarray:
        """For each validation row: do its other features equal a training row's?"""
        key = "md5_number(concat_ws('|', {}))".format(", ".join(
            f"coalesce(CAST(t.{ident(c)} + 0 AS VARCHAR), '')"
            for c in self.features if c not in dropped))

        def rows(split):
            return (f"SELECT t.file_row_number AS rn, {key} AS key "
                    f"FROM read_parquet('{self.paths[split]}', file_row_number = true) t "
                    f"JOIN pick_{split} p ON p.rn = t.file_row_number")

        result = self.con.execute(f"""
            SELECT v.rn, v.key IN (SELECT key FROM ({rows('train')})) AS hit
            FROM ({rows('val')}) v ORDER BY v.rn""").fetchnumpy()
        return np.asarray(result["hit"], dtype=bool)


# ---------------------------------------------------------------- metrics

def ratio(top: float, bottom: float) -> float:
    return float(top / bottom) if bottom else 0.0


def threshold_at_fpr(score, is_attack, weight, target: float) -> float:
    """Smallest threshold t with weighted share of benign flows scoring > t <= target."""
    benign_score = score[~is_attack]
    benign_weight = weight[~is_attack]
    order = np.argsort(-benign_score, kind="stable")
    ranked, cumulative = benign_score[order], np.cumsum(benign_weight[order])
    # distinct benign scores, highest first, and benign weight strictly above each
    last = np.flatnonzero(np.r_[ranked[1:] != ranked[:-1], True])
    values = ranked[last]
    above = np.r_[0.0, cumulative[last][:-1]]
    allowed = np.flatnonzero(above <= target * cumulative[-1] * (1 + 1e-12))
    return float(values[allowed[-1]])


def evaluate(y_true, y_pred, score, weight, classes, portscan_match) -> dict:
    k = len(classes)
    counts = np.zeros((k, k), dtype=np.int64)
    weighted = np.zeros((k, k))
    np.add.at(counts, (y_true, y_pred), 1)
    np.add.at(weighted, (y_true, y_pred), weight)

    per_class = []
    for i, name in enumerate(classes):
        precision = ratio(weighted[i, i], weighted[:, i].sum())
        recall = ratio(counts[i, i], counts[i].sum())
        per_class.append({
            "class": name, "precision_weighted": precision, "recall": recall,
            "f1": ratio(2 * precision * recall, precision + recall),
            "rows": int(counts[i].sum()), "weighted_rows": float(weighted[i].sum()),
            "predicted_rows": int(counts[:, i].sum()), "correct_rows": int(counts[i, i]),
        })

    benign = classes.index(BENIGN)
    attack, flagged = y_true != benign, y_pred != benign
    precision = ratio(weight[attack & flagged].sum(), weight[flagged].sum())
    recall = ratio((attack & flagged).sum(), attack.sum())
    binary = {
        "precision_weighted": precision, "recall": recall,
        "f1": ratio(2 * precision * recall, precision + recall),
        "false_positive_rate_weighted": ratio(weight[~attack & flagged].sum(),
                                              weight[~attack].sum()),
        "pr_auc_weighted": float(average_precision_score(attack, score,
                                                         sample_weight=weight)),
        "attack_rows": int(attack.sum()), "benign_rows": int((~attack).sum()),
        "false_positive_rows": int((~attack & flagged).sum()),
        "missed_attack_rows": int((attack & ~flagged).sum()),
    }

    infiltration = [i for i, c in enumerate(classes) if c.startswith("Infiltration")]
    inside = np.isin(y_true, infiltration)
    combined = {"rows": int(inside.sum()),
                "recall": ratio((inside & np.isin(y_pred, infiltration)).sum(),
                                inside.sum())}

    portscan = {}
    scan = classes.index(PORTSCAN)
    for name, group in (("matches_train_without_dst_port", portscan_match),
                        ("no_match_without_dst_port", ~portscan_match)):
        rows = (y_true == scan) & group
        portscan[name] = {
            "rows": int(rows.sum()),
            "recall_as_portscan": ratio((y_pred[rows] == scan).sum(), rows.sum()),
            "recall_as_any_attack": ratio(flagged[rows].sum(), rows.sum()),
        }

    fixed = []
    for target in FPR_TARGETS:
        t = threshold_at_fpr(score, attack, weight, target)
        over = score > t
        fixed.append({
            "target_fpr_weighted": target, "threshold": t,
            "rule": "attack if 1 - P(BENIGN) > threshold",
            "achieved_fpr_weighted": ratio(weight[~attack & over].sum(),
                                           weight[~attack].sum()),
            "recall": ratio((attack & over).sum(), attack.sum()),
            "recall_by_class": {c: ratio((over & (y_true == i)).sum(),
                                         (y_true == i).sum())
                                for i, c in enumerate(classes) if i != benign},
        })

    return {
        "per_class": per_class,
        "macro_f1": float(np.mean([c["f1"] for c in per_class])),
        "binary": binary,
        "infiltration_combined": combined,
        "portscan_by_train_match": portscan,
        "recall_at_fixed_fpr": fixed,
        "recall_at_fixed_fpr_note": NOT_FINAL,
        "confusion_counts": counts.tolist(),
        "confusion_weighted": weighted.tolist(),
    }


def write_tables(out: Path, name: str, result: dict, classes: list) -> None:
    with open(out / f"{name}_per_class.csv", "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(result["per_class"][0]))
        writer.writeheader()
        writer.writerows(result["per_class"])
    for kind in ("counts", "weighted"):
        with open(out / f"{name}_confusion_{kind}.csv", "w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["true \\ predicted", *classes])
            for label, row in zip(classes, result[f"confusion_{kind}"]):
                writer.writerow([label, *row])


def print_summary(name: str, result: dict) -> None:
    print(f"\n=== {name}: validation ===")
    print(f"{'class':46}{'precision':>10}{'recall':>8}{'f1':>8}{'rows':>9}")
    for c in result["per_class"]:
        print(f"{c['class']:46}{c['precision_weighted']:10.4f}{c['recall']:8.4f}"
              f"{c['f1']:8.4f}{c['rows']:9,}")
    b = result["binary"]
    print(f"macro-F1 {result['macro_f1']:.4f}")
    print(f"binary: precision {b['precision_weighted']:.4f}  recall {b['recall']:.4f}  "
          f"f1 {b['f1']:.4f}  FPR {b['false_positive_rate_weighted']:.5f}  "
          f"PR-AUC {b['pr_auc_weighted']:.4f}")
    c = result["infiltration_combined"]
    print(f"combined Infiltration recall {c['recall']:.4f} ({c['rows']:,} rows)")
    for group, p in result["portscan_by_train_match"].items():
        print(f"portscan, {group}: as portscan {p['recall_as_portscan']:.4f}, "
              f"as any attack {p['recall_as_any_attack']:.4f} ({p['rows']:,} rows)")
    for f in result["recall_at_fixed_fpr"]:
        print(f"recall at weighted FPR <= {f['target_fpr_weighted']:.1%}: "
              f"{f['recall']:.4f} (threshold {f['threshold']:.6g}, achieved FPR "
              f"{f['achieved_fpr_weighted']:.5f})")
    print(NOT_FINAL)


# ---------------------------------------------------------------- leakage checks

def leakage_checks(results, models, classes, features, train, val, match, seed) -> dict:
    """For classes scoring near-perfectly: influential features and shortcut tests."""
    flagged = {
        c: [m for m in results if results[m]["per_class"][i]["f1"] >= NEAR_PERFECT]
        for i, c in enumerate(classes)
    }
    flagged = {c: m for c, m in flagged.items() if m}
    report: dict = {"threshold_f1": NEAR_PERFECT, "classes": {}}
    if not flagged:
        return report
    (X_train, y_train), (X_val, y_val, w_val, X_val_scaled) = train, val
    rng = np.random.default_rng(seed)

    for forest_name in FORESTS:
        importance = models[forest_name].feature_importances_
        top = np.argsort(-importance)[:15]
        report[f"{forest_name}_impurity_importance"] = [
            {"feature": features[i], "importance": float(importance[i])} for i in top]

    def pick(rows, limit):
        return rows if len(rows) <= limit else rng.choice(rows, limit, replace=False)

    for name, near in flagged.items():
        index = classes.index(name)
        print(f"Leakage checks: {name} (near-perfect in {', '.join(near)})", flush=True)
        here = y_val == index
        entry: dict = {
            "near_perfect_in": near,
            "validation_rows": int(here.sum()),
            "share_matching_a_train_row_without_dst_port": ratio(match[here].sum(),
                                                                 here.sum()),
        }

        # How well can one feature alone identify the class? (depth-3 tree)
        pos_all = np.flatnonzero(y_train == index)
        neg_all = np.flatnonzero(y_train != index)
        pos, neg = pick(pos_all, 50_000), pick(neg_all, 200_000)
        rows = np.r_[pos, neg]
        target = y_train[rows] == index
        # weights restore the class proportions of the training file
        fit_weight = np.where(target, len(pos_all) / len(pos), len(neg_all) / len(neg))

        def single(j):
            tree = DecisionTreeClassifier(max_depth=3, random_state=seed)
            tree.fit(X_train[rows, j:j + 1], target, sample_weight=fit_weight)
            predicted = tree.predict(X_val[:, j:j + 1]).astype(bool)
            precision = ratio(w_val[predicted & here].sum(), w_val[predicted].sum())
            recall = ratio((predicted & here).sum(), here.sum())
            return {"feature": features[j], "precision_weighted": precision,
                    "recall": recall,
                    "f1": ratio(2 * precision * recall, precision + recall)}

        scores = joblib.Parallel(n_jobs=-1, prefer="threads")(
            joblib.delayed(single)(j) for j in range(len(features)))
        entry["best_single_features"] = sorted(scores, key=lambda s: -s["f1"])[:8]

        for forest_name in (f for f in FORESTS if f in near):
            forest = models[forest_name]
            subset = np.r_[pick(np.flatnonzero(here), 2000),
                           pick(np.flatnonzero(~here), 5000)]
            block, truth = X_val[subset].copy(), y_val[subset] == index

            def f1_now():
                predicted = forest.predict(block) == index
                hit = (predicted & truth).sum()
                return ratio(2 * hit, predicted.sum() + truth.sum())

            base = f1_now()
            drops = []
            for j in range(len(features)):
                saved = block[:, j].copy()
                block[:, j] = rng.permutation(saved)
                drops.append(base - f1_now())
                block[:, j] = saved
            entry[f"{forest_name}_permutation"] = {
                "note": "Drop in F1 on a validation subsample when one feature is "
                        "shuffled. Correlated features can hide each other.",
                "baseline_f1": base,
                "top": [{"feature": features[j], "f1_drop": float(drops[j])}
                        for j in np.argsort(drops)[::-1][:10]]}

        if "logistic_regression" in near:
            model = models["logistic_regression"]
            row = list(model.classes_).index(index)
            weights = model.coef_[row]
            entry["logistic_regression_coefficients"] = [
                {"feature": features[j], "standardized_coefficient": float(weights[j])}
                for j in np.argsort(-np.abs(weights))[:10]]
        report["classes"][name] = entry
    return report


# ---------------------------------------------------------------- reports

def direction(feature: str) -> str:
    """CICFlowMeter direction: forward is from the host that started the flow."""
    words = feature.lower().split()
    if "fwd" in words:
        return "forward"
    if "bwd" in words:
        return "backward"
    return "not direction-specific"


def distributions(splits: dict, features: list, classes: list) -> list:
    """Quantiles of every feature by class, for train and validation."""
    rows = []
    for split, (X, y) in splits.items():
        for i, name in enumerate(classes):
            block = X[y == i]
            if not len(block):
                continue
            q = np.quantile(block, QUANTILES, axis=0)
            zero = (block == 0).mean(axis=0)
            for j, feature in enumerate(features):
                rows.append({
                    "feature": feature, "direction": direction(feature),
                    "split": split, "class": name, "rows": len(block),
                    **{f"q{int(v * 100)}": float(q[k, j])
                       for k, v in enumerate(QUANTILES)},
                    "share_zero": float(zero[j])})
    return rows


def top_features(entry: dict) -> dict:
    """The features listed for one class, keyed by ranking."""
    listed = {"single feature": [s["feature"]
                                 for s in entry["best_single_features"][:REPORT_TOP]]}
    for forest in FORESTS:
        if f"{forest}_permutation" in entry:
            listed[f"{forest} permutation"] = [
                t["feature"] for t in entry[f"{forest}_permutation"]["top"][:REPORT_TOP]
                if t["f1_drop"] > 0]
    if "logistic_regression_coefficients" in entry:
        listed["logistic_regression coefficient"] = [
            t["feature"] for t in
            entry["logistic_regression_coefficients"][:REPORT_TOP]]
    return listed


def write_leakage_report(path: Path, leakage: dict, table: list, classes: list) -> None:
    lookup = {(r["feature"], r["split"], r["class"]): r for r in table}
    lines = ["# Checks on near-perfect classes (train and validation only)", "",
             f"Classes with F1 >= {NEAR_PERFECT} in at least one model.",
             "Forward means sent by the host that started the flow, which is not "
             "always the attacker.", "Impute-filled values are included.", ""]
    for name, entry in leakage["classes"].items():
        lines += [f"## {name}", "",
                  f"- Near-perfect in: {', '.join(entry['near_perfect_in'])}",
                  f"- Validation rows: {entry['validation_rows']:,}",
                  "- Share matching a training row without Dst Port: "
                  f"{entry['share_matching_a_train_row_without_dst_port']:.1%}", "",
                  "### One feature alone (depth-3 tree)", "",
                  "| Feature | Direction | Precision | Recall | F1 |",
                  "|---|---|---:|---:|---:|"]
        lines += [f"| {s['feature']} | {direction(s['feature'])} | "
                  f"{s['precision_weighted']:.4f} | {s['recall']:.4f} | {s['f1']:.4f} |"
                  for s in entry["best_single_features"]]
        listed = top_features(entry)
        lines += ["", "### Top features", ""]
        lines += [f"- **{k}:** {', '.join(v) if v else 'no feature lowered F1'}"
                  for k, v in listed.items()]
        for feature in dict.fromkeys(f for v in listed.values() for f in v):
            lines += ["", f"### {name}: distribution of {feature} "
                          f"({direction(feature)})", "",
                      "| Class | Split | Rows | Min | P1 | P25 | Median | P75 | P99 "
                      "| Max | Zero |",
                      "|---|---|" + "---:|" * 9]
            for other in classes:
                for split in ("train", "validation"):
                    r = lookup.get((feature, split, other))
                    if r:
                        values = " | ".join(f"{r[f'q{int(v * 100)}']:.6g}"
                                            for v in QUANTILES)
                        mark = f"**{other}**" if other == name else other
                        lines.append(f"| {mark} | {split} | {r['rows']:,} | {values} "
                                     f"| {r['share_zero']:.1%} |")
        lines.append("")
    path.write_text("\n".join(lines) + "\n")


def write_forest_comparison(path: Path, results: dict) -> str:
    a, b = (results[f] for f in FORESTS)
    lines = ["# Random Forest: balanced vs unweighted (validation)", "",
             "Declared before the full results. Precision and FPR are weighted.", "",
             "| Class | Rows | Predicted bal / unw | Correct bal / unw "
             "| Precision bal / unw | Recall bal / unw | F1 bal / unw |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for x, y in zip(a["per_class"], b["per_class"]):
        lines.append(
            f"| {x['class']} | {x['rows']:,} | {x['predicted_rows']:,} / "
            f"{y['predicted_rows']:,} | {x['correct_rows']:,} / {y['correct_rows']:,} | "
            f"{x['precision_weighted']:.4f} / {y['precision_weighted']:.4f} | "
            f"{x['recall']:.4f} / {y['recall']:.4f} | {x['f1']:.4f} / {y['f1']:.4f} |")
    lines += ["", "| Measure | Balanced | Unweighted |", "|---|---:|---:|",
              f"| Macro-F1 | {a['macro_f1']:.4f} | {b['macro_f1']:.4f} |"]
    for key, title, form in (
            ("false_positive_rate_weighted", "Benign false-positive rate (argmax)", ".6f"),
            ("false_positive_rows", "Benign false-positive rows (argmax)", ",d"),
            ("missed_attack_rows", "Missed attack rows (argmax)", ",d"),
            ("recall", "Binary recall (argmax)", ".6f"),
            ("precision_weighted", "Binary precision (argmax)", ".6f"),
            ("pr_auc_weighted", "Binary PR-AUC", ".6f")):
        lines.append(f"| {title} | {a['binary'][key]:{form}} | {b['binary'][key]:{form}} |")
    for x, y in zip(a["recall_at_fixed_fpr"], b["recall_at_fixed_fpr"]):
        target = f"{x['target_fpr_weighted']:.1%}"
        for key, title in (("recall", "Recall"), ("achieved_fpr_weighted", "Achieved FPR"),
                           ("threshold", "Threshold")):
            lines.append(f"| {title} at FPR <= {target} | {x[key]:.6f} | {y[key]:.6f} |")
    lines += ["", "## Recall by class at fixed false-positive rate", "",
              "| Class | Rows | 0.1% bal / unw | 1% bal / unw |", "|---|---:|---:|---:|"]
    rows = {c["class"]: c["rows"] for c in a["per_class"]}
    for name in a["recall_at_fixed_fpr"][0]["recall_by_class"]:
        cells = [f"{a['recall_at_fixed_fpr'][i]['recall_by_class'][name]:.4f} / "
                 f"{b['recall_at_fixed_fpr'][i]['recall_by_class'][name]:.4f}"
                 for i in range(len(FPR_TARGETS))]
        lines.append(f"| {name} | {rows[name]:,} | {' | '.join(cells)} |")
    lines += ["", NOT_FINAL]
    text = "\n".join(lines) + "\n"
    path.write_text(text)
    return text


# ---------------------------------------------------------------- main

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data-dir", type=Path, default=Path("data/prepared"))
    parser.add_argument("--out-dir", type=Path, help="default results/primary, or "
                        "results/sample_<frac> for a sample run")
    parser.add_argument("--sample-frac", type=float, default=1.0)
    parser.add_argument("--seed", type=int, default=520)
    parser.add_argument("--trees", type=int, default=100)
    parser.add_argument("--max-samples", type=float,
                        help="Random Forest bootstrap fraction (default: all rows)")
    parser.add_argument("--lr-max-iter", type=int, default=1000)
    parser.add_argument("--jobs", type=int, default=-1)
    parser.add_argument("--ablation", help="drop the columns listed under this name "
                        "in features.json's ablations_drop")
    args = parser.parse_args()
    if not 0 < args.sample_frac <= 1:
        parser.error("--sample-frac must be in (0, 1]")
    out = args.out_dir or Path("results") / (
        ("primary" if args.sample_frac == 1 else f"sample_{args.sample_frac:g}")
        if not args.ablation else
        f"ablation_{args.ablation}" + ("" if args.sample_frac == 1
                                       else f"_sample_{args.sample_frac:g}"))
    (out / "models").mkdir(parents=True, exist_ok=True)

    timer = Timer()
    data = Data(args.data_dir, args.sample_frac, args.seed, args.ablation)
    X_train, train_labels, _ = data.load("train")
    X_val, val_labels, w_val = data.load("val")
    classes = [BENIGN] + sorted(set(train_labels) - {BENIGN})
    unseen = set(val_labels) - set(classes)
    if unseen:
        raise SystemExit(f"Validation classes missing from train: {unseen}")
    code = {c: i for i, c in enumerate(classes)}
    y_train = np.array([code[c] for c in train_labels], dtype=np.int64)
    y_val = np.array([code[c] for c in val_labels], dtype=np.int64)
    del train_labels, val_labels
    match = data.matches_train_without(["Dst Port"])
    timer.mark("load data")
    print(f"train {len(y_train):,} rows, validation {len(y_val):,} rows, "
          f"{len(data.features)} features, {len(classes)} classes")

    imputer = SimpleImputer(strategy="median", keep_empty_features=True, copy=False)
    X_train = imputer.fit_transform(X_train)
    X_val = imputer.transform(X_val)
    scaler = StandardScaler()
    train_scaled = scaler.fit_transform(X_train)
    val_scaled = scaler.transform(X_val)
    timer.mark("impute and scale")

    results, models, convergence = {}, {}, {}
    specs = {
        "logistic_regression": LogisticRegression(
            C=1.0, solver="lbfgs", max_iter=args.lr_max_iter, class_weight="balanced"),
    }
    for forest_name, class_weight in zip(FORESTS, ("balanced", None)):
        specs[forest_name] = RandomForestClassifier(
            n_estimators=args.trees, max_features="sqrt", min_samples_leaf=1,
            max_depth=None, class_weight=class_weight, bootstrap=True,
            max_samples=args.max_samples, n_jobs=args.jobs, random_state=args.seed)
    for name, model in specs.items():
        linear = name == "logistic_regression"
        print(f"Training {name}", flush=True)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always", ConvergenceWarning)
            model.fit(train_scaled if linear else X_train, y_train)
        timer.mark(f"{name}: train")
        if linear:
            convergence = {
                "iterations": int(model.n_iter_.max()), "max_iter": args.lr_max_iter,
                "converged": not any(issubclass(w.category, ConvergenceWarning)
                                     for w in caught)}
            print(convergence)
            if not convergence["converged"]:
                print(f"WARNING: logistic regression DID NOT CONVERGE "
                      f"within {args.lr_max_iter} iterations")
            train_scaled = None  # free memory before the forest
        assert list(model.classes_) == list(range(len(classes)))
        probability = model.predict_proba(val_scaled if linear else X_val)
        predicted = probability.argmax(axis=1)
        score = 1.0 - probability[:, 0].astype(np.float64)
        timer.mark(f"{name}: predict validation")
        results[name] = evaluate(y_val, predicted, score, w_val, classes, match)
        write_tables(out, name, results[name], classes)
        np.savez_compressed(out / f"{name}_val_predictions.npz",
                            y_true=y_val, y_pred=predicted, attack_score=score,
                            weight=w_val)
        joblib.dump({"model": model, "imputer": imputer,
                     "scaler": scaler if linear else None,
                     "features": data.features, "classes": classes},
                    out / "models" / f"{name}.joblib", compress=3)
        models[name] = model
        timer.mark(f"{name}: metrics and save")

    leakage = leakage_checks(results, models, classes, data.features,
                             (X_train, y_train), (X_val, y_val, w_val, val_scaled),
                             match, args.seed)
    timer.mark("leakage checks")
    table = distributions({"train": (X_train, y_train), "validation": (X_val, y_val)},
                          data.features, classes)
    with open(out / "feature_distributions.csv", "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(table[0]))
        writer.writeheader()
        writer.writerows(table)
    write_leakage_report(out / "leakage_report.md", leakage, table, classes)
    comparison = write_forest_comparison(out / "random_forest_comparison.md", results)
    timer.mark("distributions and reports")

    def sha(path):
        with open(path, "rb") as handle:
            return hashlib.file_digest(handle, "sha256").hexdigest()

    save = lambda name, value: (out / name).write_text(json.dumps(value, indent=2) + "\n")
    save("metrics.json", results)
    save("thresholds.json", {
        "note": NOT_FINAL,
        "models": {m: [{k: v for k, v in f.items() if k != "recall_by_class"}
                       for f in r["recall_at_fixed_fpr"]] for m, r in results.items()}})
    save("leakage_checks.json", leakage)
    save("settings.json", {
        "seed": args.seed, "sample_frac": args.sample_frac,
        "data_dir": str(args.data_dir),
        "data_sha256": {s: sha(p) for s, p in data.paths.items()},
        "splits_loaded": sorted(data.paths),
        "train_rows": len(y_train), "validation_rows": len(y_val),
        "classes": classes,
        "train_rows_per_class": dict(zip(classes, np.bincount(y_train).tolist())),
        "ablation": args.ablation, "dropped_features": data.dropped,
        "features": data.features,
        "imputation": "median, fit on train",
        "scaling": "standard, fit on train, logistic regression only",
        "class_imbalance": 'logistic_regression and random_forest_balanced use '
                           'class_weight="balanced" from training row counts (the '
                           "forest through weighted bootstrap draws); "
                           "random_forest_unweighted uses class_weight=None; "
                           "sampling weights are not used in training",
        "models": {n: m.get_params() for n, m in specs.items()},
        "logistic_regression_convergence": convergence,
        "versions": {p: importlib.metadata.version(p)
                     for p in ("duckdb", "numpy", "scikit-learn", "scipy", "joblib")}
                    | {"python": sys.version.split()[0]},
        "all_installed_packages": dict(sorted(
            (d.metadata["Name"], d.version) for d in importlib.metadata.distributions())),
    })
    nodes = {f: int(sum(t.tree_.node_count for t in models[f].estimators_))
             for f in FORESTS}
    save("runtimes.json", {
        "stages": timer.stages,
        "total_seconds": round(sum(s["seconds"] for s in timer.stages.values()), 1),
        "peak_memory_gb": round(peak_memory_gb(), 2),
        "random_forest_total_nodes": nodes,
        "logistic_regression_convergence": convergence,
        "model_file_mb": {n: round((out / "models" / f"{n}.joblib").stat().st_size / 1e6, 1)
                          for n in models},
    })

    for name, result in results.items():
        print_summary(name, result)
    print("\n" + comparison)
    if leakage["classes"]:
        print("\nNear-perfect classes (see leakage_checks.json before trusting them):")
        for c, entry in leakage["classes"].items():
            best = entry["best_single_features"][0]
            print(f"  {c}: {', '.join(entry['near_perfect_in'])}; best single feature "
                  f"{best['feature']} f1 {best['f1']:.3f}")
    print(f"\nPeak memory {peak_memory_gb():.2f} GB. Outputs in {out}/")


if __name__ == "__main__":
    main()
