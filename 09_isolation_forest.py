"""Step 9: anomaly-detection comparison. Does an isolation forest trained only on
benign traffic catch the attacks the supervised models miss when left out?

Usage:
    python 09_isolation_forest.py                     # writes results/isolation_forest/
    python 09_isolation_forest.py --transform log     # writes results/isolation_forest_log/
    python 09_isolation_forest.py --data-dir data/prepared_host \
        --primary-dir results/host_primary --loao-dir results/host_leave_one_attack_out \
        --feature-set compact --out-dir results/host_isolation_forest
                                                      # host-feature experiment
    python 09_isolation_forest.py --trees 10 \
        --out-dir results/isolation_forest_trial      # quick check

Model:
    scikit-learn IsolationForest, fit on the BENIGN rows of train.parquet only.
    No attack row is used, so every attack class is unknown to it. Median
    imputation is fit on those benign rows. Benign sampling weights are nearly
    constant (about 20), so the fit is unweighted.
    --transform log applies sign(x) * log1p(|x|) to every feature first. Isolation
    trees split uniformly between a feature's minimum and maximum, so heavy-tailed
    flow features can matter more than their spread among normal flows suggests.

Scoring:
    anomaly score = -score_samples (higher means more anomalous). Thresholds give
    a 0.1% and 1% weighted benign false-positive rate on val.parquet, chosen the
    same way as in 08_leave_one_attack_out.py, so they are not final estimates.
    Recall for each attack class counts all its rows in train.parquet and
    val.parquet (none was used in fitting), and its val rows alone.

Features:
    --feature-set all uses every feature in the data folder's features.json.
    --feature-set compact uses the 8 host features plus Flow Duration, Total Fwd
    Packet, Total Bwd packets, SYN Flag Count and RST Flag Count (README,
    host-feature decisions).
    With data/prepared_host/, the benign false-positive rate is also reported
    without benign flows whose source IP sends attack flows that day.

Comparison:
    Reads results/leave_one_attack_out/<class>.json and sets the isolation
    forest beside each supervised model on the same rows with the same threshold
    rule: recall of class A when the supervised model was trained without A.
    Run 08_leave_one_attack_out.py first.

Recall counts rows; precision, PR-AUC and false-positive rate use `weight`.
test.parquet is never opened.
"""
import argparse
import importlib.util
import json
import time
from pathlib import Path

import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.impute import SimpleImputer
from sklearn.metrics import average_precision_score

HERE = Path(__file__).resolve().parent


def load_module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


train = load_module("train", "03_train.py")
loao = load_module("loao", "08_leave_one_attack_out.py")

DATA = Path("data/prepared")
PRIMARY = Path("results/primary")
LOAO_DIR = Path("results/leave_one_attack_out")
HOST_FEATURES = ["src_flows_60s", "src_unique_dst_ip_60s", "src_unique_dst_port_60s",
                 "src_rst_syn_ratio_60s", "src_pcr_60s", "pair_flows_60s",
                 "pair_fwd_bytes_std_60s", "dst_unique_src_60s"]
COMPACT = HOST_FEATURES + ["Flow Duration", "Total Fwd Packet", "Total Bwd packets",
                           "SYN Flag Count", "RST Flag Count"]
BENIGN = train.BENIGN
FPR_TARGETS = train.FPR_TARGETS
SHORT = loao.SHORT


def signed_log(X: np.ndarray) -> np.ndarray:
    return np.sign(X) * np.log1p(np.abs(X))


def run(args) -> None:
    settings = json.loads((args.primary_dir / "settings.json").read_text())
    attacks = [c for c in settings["classes"] if c != BENIGN]
    args.out_dir.mkdir(parents=True, exist_ok=True)

    timer = train.Timer()
    data = train.Data(args.data_dir, 1.0, args.seed)
    assert data.features == settings["features"]
    if args.feature_set == "compact":
        missing = set(COMPACT) - set(data.features)
        if missing:
            raise SystemExit(f"--feature-set compact needs {missing}; use data/prepared_host")
        data.features = COMPACT
    X_tr, y_tr, _ = data.load("train")
    X_va, y_va, w_va = data.load("val")
    tag_va = loao.src_sends_attacks(data.paths["val"])
    timer.mark("load data")

    benign_tr = y_tr == BENIGN
    imputer = SimpleImputer(strategy="median", keep_empty_features=True)
    X_fit = imputer.fit_transform(X_tr[benign_tr])
    if args.transform == "log":
        X_fit = signed_log(X_fit)
    model = IsolationForest(n_estimators=args.trees, max_samples=args.max_samples,
                            max_features=1.0, bootstrap=False, n_jobs=-1,
                            random_state=args.seed)
    started = time.perf_counter()
    model.fit(X_fit)
    fit_seconds = round(time.perf_counter() - started, 1)
    del X_fit
    timer.mark("fit")

    def anomaly(X):
        X = imputer.transform(X)
        if args.transform == "log":
            X = signed_log(X)
        return -model.score_samples(X).astype(np.float64)

    score_va = anomaly(X_va)
    is_attack = y_va != BENIGN
    thresholds = {f"{t:g}": train.threshold_at_fpr(score_va, is_attack, w_va, t)
                  for t in FPR_TARGETS}
    attack_tr = ~benign_tr
    score_attack_tr = anomaly(X_tr[attack_tr])
    y_attack_tr = y_tr[attack_tr]
    timer.mark("score")

    benign_va = ~is_attack
    result = {
        "fit_rows": int(benign_tr.sum()),
        "fit_seconds": fit_seconds,
        "thresholds": thresholds,
        "val_benign_fpr_weighted": {
            k: train.ratio(w_va[benign_va & (score_va > t)].sum(), w_va[benign_va].sum())
            for k, t in thresholds.items()},
        "val_pr_auc_weighted": float(average_precision_score(is_attack, score_va,
                                                             sample_weight=w_va)),
        "per_class": {},
    }
    for c in attacks:
        s_val = score_va[y_va == c]
        s_all = np.concatenate([score_attack_tr[y_attack_tr == c], s_val])
        result["per_class"][c] = {
            "rows": {"all": int(len(s_all)), "val": int(len(s_val))},
            "all_rows": {k: train.ratio((s_all > t).sum(), len(s_all))
                         for k, t in thresholds.items()},
            "val_rows": {k: train.ratio((s_val > t).sum(), len(s_val))
                         for k, t in thresholds.items()},
            "median_anomaly_score": float(np.median(s_all)),
        }
    if tag_va is not None:
        untagged = benign_va & ~tag_va
        result["val_benign_fpr_untagged_weighted"] = {
            k: train.ratio(w_va[untagged & (score_va > t)].sum(), w_va[untagged].sum())
            for k, t in thresholds.items()}
        result["tagged_benign_val_rows"] = int((benign_va & tag_va).sum())
    result["median_benign_val_anomaly_score"] = float(np.median(score_va[benign_va]))
    (args.out_dir / "metrics.json").write_text(json.dumps(result, indent=2) + "\n")

    (args.out_dir / "settings.json").write_text(json.dumps({
        "model": "IsolationForest", "trees": args.trees, "max_samples": args.max_samples,
        "max_features": 1.0, "bootstrap": False, "seed": args.seed,
        "transform": args.transform, "feature_set": args.feature_set,
        "features": data.features, "loao_dir": str(args.loao_dir), "fit_on": "BENIGN rows of train.parquet, unweighted",
        "imputation": "median, fit on the benign training rows",
        "fpr_targets": list(FPR_TARGETS), "data_dir": str(args.data_dir),
        "splits_loaded": ["train", "val"], "runtimes": timer.stages,
    }, indent=2) + "\n")


# ---------------------------------------------------------------- summary

def write_summary(out_dir: Path) -> None:
    pct = loao.pct
    result = json.loads((out_dir / "metrics.json").read_text())
    settings = json.loads((out_dir / "settings.json").read_text())
    lines = [
        "# Isolation forest against left-out supervised models (validation data only)",
        "",
        f"Isolation forest: {settings['trees']} trees, max_samples={settings['max_samples']}, "
        f"transform={settings['transform']}, "
        + (f"{len(settings['features'])} features ({settings['feature_set']}), "
           if settings.get("features") else "")
        + f"fit on {result['fit_rows']:,} benign training "
        "rows. No attack row was used, so every class is unknown to it. **Supervised** "
        "columns: each model retrained without that class (08_leave_one_attack_out.py), "
        "scored by 1 − P(BENIGN). All models are scored on the same rows (every row of the "
        "class in train and validation) with thresholds set to the same weighted benign "
        "false-positive rate on validation, so the thresholds are not final. Recall counts "
        "rows. The test set was never opened.",
        "",
        f"Isolation forest, validation: weighted PR-AUC (benign vs all attacks) "
        f"{result['val_pr_auc_weighted']:.3f}; benign false-positive rate "
        f"{pct(result['val_benign_fpr_weighted']['0.001'], 3)} at the 0.1% threshold and "
        f"{pct(result['val_benign_fpr_weighted']['0.01'], 3)} at the 1% threshold.",
    ]
    if "val_benign_fpr_untagged_weighted" in result:
        lines += [
            "",
            "Without benign flows whose source IP sends attack flows that day "
            f"({result['tagged_benign_val_rows']:,} rows), the benign false-positive rate is "
            f"{pct(result['val_benign_fpr_untagged_weighted']['0.001'], 3)} at the 0.1% "
            f"threshold and {pct(result['val_benign_fpr_untagged_weighted']['0.01'], 3)} "
            "at the 1% threshold.",
        ]
    for target, label in (("0.001", "0.1%"), ("0.01", "1%")):
        lines += [
            "",
            f"## Recall of each class at a {label} benign false-positive rate",
            "",
            "| Class | Rows | Isolation forest | Supervised, left out: LR | RF bal | RF unw |",
            "|---|---:|---:|---:|---:|---:|",
        ]
        for c, entry in result["per_class"].items():
            path = Path(settings.get("loao_dir", LOAO_DIR)) / f"{loao.slug(c)}.json"
            supervised = {}
            if path.exists():
                fold = json.loads(path.read_text())
                for name, m in fold["models"].items():
                    left = m["left_out_all_rows"]
                    assert left["rows"] == entry["rows"]["all"], (c, name)
                    supervised[name] = left["at_fpr"][target]["recall_as_any_attack"]
            cells = [pct(supervised.get(n)) for n in loao.MODELS]
            lines.append(f"| {c} | {entry['rows']['all']:,} | "
                         f"**{pct(entry['all_rows'][target])}** | " + " | ".join(cells) + " |")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n")
    print(f"Wrote {out_dir / 'summary.md'}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--trees", type=int, default=100)
    parser.add_argument("--max-samples", default="auto",
                        help="rows per tree: 'auto' (256), an int, or a fraction")
    parser.add_argument("--seed", type=int, default=520)
    parser.add_argument("--transform", choices=("none", "log"), default="none")
    parser.add_argument("--feature-set", choices=("all", "compact"), default="all")
    parser.add_argument("--data-dir", type=Path, default=DATA)
    parser.add_argument("--primary-dir", type=Path, default=PRIMARY)
    parser.add_argument("--loao-dir", type=Path, default=LOAO_DIR,
                        help="leave-one-attack-out results to compare with")
    parser.add_argument("--out-dir", type=Path,
                        help="default results/isolation_forest[_log]")
    parser.add_argument("--summary-only", action="store_true",
                        help="only rewrite summary.md from metrics.json")
    args = parser.parse_args()
    if args.max_samples != "auto":
        value = float(args.max_samples)
        args.max_samples = int(value) if value > 1 else value
    if args.out_dir is None:
        suffix = "_log" if args.transform == "log" else ""
        args.out_dir = Path(f"results/isolation_forest{suffix}")
    if not args.summary_only:
        run(args)
    write_summary(args.out_dir)


if __name__ == "__main__":
    main()
