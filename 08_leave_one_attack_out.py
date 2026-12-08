"""Step 8: leave-one-attack-out experiment. Is an attack class never seen in training
flagged as an attack at all?

Usage:
    python 08_leave_one_attack_out.py                  # all 12 folds, writes
                                                       # results/leave_one_attack_out/
    python 08_leave_one_attack_out.py --classes "DDoS-LOIC-UDP" --trees 5 --skip-lr \
        --out-dir results/leave_one_attack_out_trial   # quick check
    python 08_leave_one_attack_out.py --summary-only   # rewrite summary.md from the JSON

Folds: each of the 12 attack classes is left out in turn.

For a left-out class A:
    training rows   train.parquet rows of every class except A, from every day
    left-out rows   every A row in train.parquet and val.parquet. None was used
                    in training, so all of them count as unseen.
    val rows        all of val.parquet, scored by the fold's models. Shows whether
                    benign false positives and the other classes change.
    baseline        the primary models (results/primary/models), which were
                    trained on A, scored on val.parquet. Computed once.

A left-out row can only be reported as flagged as an attack (predicted class is
not BENIGN), never as its own class. Two ways to flag:
    argmax          the predicted class is not BENIGN (as in 06_holdout_day.py)
    at FPR 0.1%/1%  score = 1 - P(BENIGN) above the threshold that gives that
                    weighted benign false-positive rate on the fold's val rows.
                    Thresholds are chosen on validation, so these rates are not
                    final estimates.

Same models and settings as 03_train.py (seed 520, 100 trees). Imputation and
scaling are refit on each fold's training rows. Recall counts rows; precision
and false-positive rate use `weight`. test.parquet is never opened.
"""
import argparse
import importlib.util
import json
import re
import time
from collections import Counter
from pathlib import Path

import joblib
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).resolve().parent


def load_module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


train = load_module("train", "03_train.py")
holdout = load_module("holdout", "06_holdout_day.py")

DATA = Path("data/prepared")
PRIMARY = Path("results/primary")
BENIGN = train.BENIGN
MODELS = holdout.MODELS
SHORT = {"logistic_regression": "LR", "random_forest_balanced": "RF bal",
         "random_forest_unweighted": "RF unw"}
FPR_TARGETS = train.FPR_TARGETS


def slug(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_")


def flagged_at_fpr(score_val, y_val, w_val, score_rows) -> dict:
    """Share of score_rows above each FPR threshold set on the val benign rows."""
    is_attack = y_val != BENIGN
    out = {}
    for target in FPR_TARGETS:
        t = train.threshold_at_fpr(score_val, is_attack, w_val, target)
        out[f"{target:g}"] = {"threshold": t,
                              "recall_as_any_attack": train.ratio((score_rows > t).sum(),
                                                                  len(score_rows))}
    return out


def left_out_detail(names, p_benign, score_val, y_val, w_val) -> dict:
    flagged = names != BENIGN
    return {
        "rows": int(len(names)),
        "recall_as_any_attack": train.ratio(flagged.sum(), len(names)),
        "predicted_as": dict(Counter(names.tolist()).most_common()),
        "at_fpr": flagged_at_fpr(score_val, y_val, w_val, 1.0 - p_benign),
    }


def run(args) -> None:
    settings = json.loads((PRIMARY / "settings.json").read_text())
    attacks = [c for c in settings["classes"] if c != BENIGN]
    unknown = set(args.classes or []) - set(attacks)
    if unknown:
        raise SystemExit(f"unknown classes {unknown}; choose from {attacks}")
    folds = args.classes or attacks
    args.out_dir.mkdir(parents=True, exist_ok=True)

    timer = train.Timer()
    data = train.Data(DATA, 1.0, args.seed)
    assert data.features == settings["features"]
    X_tr, y_tr, _ = data.load("train")
    X_va, y_va, w_va = data.load("val")
    timer.mark("load data")

    # Baseline: primary models on val, once.
    baseline = {}
    for name in MODELS:
        if args.skip_lr and name == "logistic_regression":
            continue
        m = joblib.load(PRIMARY / "models" / f"{name}.joblib")
        names, p_benign = holdout.predict(m["model"], m["scaler"], m["imputer"],
                                          X_va, m["classes"])
        baseline[name] = {"names": names, "p_benign": p_benign,
                          "score": 1.0 - p_benign}
    timer.mark("baseline predictions")

    for left_out in folds:
        print(f"\n===== left-out class {left_out} =====", flush=True)
        fit_rows = y_tr != left_out
        X_fit, y_fit = X_tr[fit_rows], y_tr[fit_rows]
        classes = [BENIGN] + sorted(set(y_fit) - {BENIGN})
        assert left_out not in classes
        code = {c: i for i, c in enumerate(classes)}
        y_fit_code = np.array([code[c] for c in y_fit], dtype=np.int64)

        X_left = np.concatenate([X_tr[~fit_rows], X_va[y_va == left_out]])
        in_val = y_va == left_out
        print(f"training rows {len(y_fit):,}; left-out rows {len(X_left):,} "
              f"({(~fit_rows).sum():,} train, {in_val.sum():,} val)", flush=True)

        imputer = SimpleImputer(strategy="median", keep_empty_features=True)
        X_fit_imp = imputer.fit_transform(X_fit)
        scaler = StandardScaler().fit(X_fit_imp)
        timer.mark(f"{left_out}: prepare")

        result = {"left_out": left_out, "training_rows": int(len(y_fit)),
                  "left_out_rows": {"train": int((~fit_rows).sum()), "val": int(in_val.sum())},
                  "models": {}}
        for name, model in holdout.make_models(args.trees, args.seed, args.skip_lr).items():
            linear = name == "logistic_regression"
            started = time.perf_counter()
            model.fit(scaler.transform(X_fit_imp) if linear else X_fit_imp, y_fit_code)
            assert list(model.classes_) == list(range(len(classes)))
            fold_scaler = scaler if linear else None
            names_val, pb_val = holdout.predict(model, fold_scaler, imputer, X_va, classes)
            names_left, pb_left = holdout.predict(model, fold_scaler, imputer, X_left, classes)
            score_val = 1.0 - pb_val

            base = baseline[name]
            base_left = in_val
            result["models"][name] = {
                "train_seconds": round(time.perf_counter() - started, 1),
                "left_out_all_rows": left_out_detail(names_left, pb_left,
                                                     score_val, y_va, w_va),
                "left_out_val_rows": left_out_detail(names_val[in_val], pb_val[in_val],
                                                     score_val, y_va, w_va),
                "baseline_left_out_val_rows": {
                    **left_out_detail(base["names"][base_left], base["p_benign"][base_left],
                                      base["score"], y_va, w_va),
                    "recall_as_class": train.ratio(
                        (base["names"][base_left] == left_out).sum(), base_left.sum()),
                },
                "val_rows": holdout.score_rows(y_va, names_val, pb_val, w_va, classes),
                "baseline_val_rows": holdout.score_rows(y_va, base["names"], base["p_benign"],
                                                        w_va, classes),
            }
            timer.mark(f"{left_out}: {name}")
        (args.out_dir / f"{slug(left_out)}.json").write_text(json.dumps(result, indent=2) + "\n")
        del X_fit, X_fit_imp, X_left

    (args.out_dir / "settings.json").write_text(json.dumps({
        "folds": folds, "trees": args.trees, "seed": args.seed, "skip_lr": args.skip_lr,
        "fpr_targets": list(FPR_TARGETS), "data_dir": str(DATA),
        "baseline_models": str(PRIMARY), "splits_loaded": ["train", "val"],
        "runtimes": timer.stages,
    }, indent=2) + "\n")


# ---------------------------------------------------------------- summary

def pct(x, digits: int = 1) -> str:
    return "n/a" if x is None else f"{100 * x:.{digits}f}%"


def top_predictions(counts: dict, rows: int, n: int = 2) -> str:
    return ", ".join(f"{c} {pct(k / rows)}" for c, k in list(counts.items())[:n])


def write_summary(out_dir: Path) -> None:
    results = [json.loads(p.read_text()) for p in sorted(out_dir.glob("*.json"))
               if p.name != "settings.json"]
    results.sort(key=lambda r: r["left_out"])
    lines = [
        "# Leave-one-attack-out experiment (validation data only)",
        "",
        "Each fold retrains the models without one attack class and scores every row of "
        "that class (train and validation; none was used in training). A left-out row can "
        "only be flagged as *some* attack. **Baseline**: the primary models, trained on the "
        "class, on its validation rows. **Argmax**: predicted class is not BENIGN. "
        "**At FPR 0.1%**: score 1 − P(BENIGN) above the threshold giving a 0.1% weighted "
        "benign false-positive rate on validation (chosen on validation, so not final). "
        "Recall counts rows. The test set was never opened.",
        "",
        "## Left-out class: share flagged as an attack",
        "",
        "| Left-out class | Rows (all / val) | Model | Baseline, val: as class | "
        "Baseline, val: any attack | Left out, all rows: argmax | "
        "Left out, all rows: at FPR 0.1% | Left out, all rows: at FPR 1% | "
        "Most common predictions |",
        "|---|---:|---|---:|---:|---:|---:|---:|---|",
    ]
    for r in results:
        for name, m in r["models"].items():
            left, base = m["left_out_all_rows"], m["baseline_left_out_val_rows"]
            lines.append(
                f"| {r['left_out']} | {left['rows']:,} / {r['left_out_rows']['val']:,} | "
                f"{SHORT[name]} | {pct(base['recall_as_class'])} | "
                f"{pct(base['recall_as_any_attack'])} | {pct(left['recall_as_any_attack'])} | "
                f"{pct(left['at_fpr']['0.001']['recall_as_any_attack'])} | "
                f"{pct(left['at_fpr']['0.01']['recall_as_any_attack'])} | "
                f"{top_predictions(left['predicted_as'], left['rows'])} |")
    lines += [
        "",
        "## Other traffic in each fold (validation rows)",
        "",
        "Benign false-positive rate (weighted) and recall of the remaining attack "
        "classes as any attack, against the primary models on the same rows.",
        "",
        "| Left-out class | Model | Benign FPR: baseline | Benign FPR: fold | "
        "Other attacks, any-attack recall: baseline | Other attacks: fold |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for r in results:
        for name, m in r["models"].items():
            fold, base = m["val_rows"], m["baseline_val_rows"]
            lines.append(
                f"| {r['left_out']} | {SHORT[name]} | "
                f"{pct(base['per_class'][BENIGN]['false_positive_rate_weighted'], 3)} | "
                f"{pct(fold['per_class'][BENIGN]['false_positive_rate_weighted'], 3)} | "
                f"{pct(base['binary_seen_classes']['recall'])} | "
                f"{pct(fold['binary_seen_classes']['recall'])} |")
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n")
    print(f"Wrote {out_dir / 'summary.md'}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--classes", nargs="+", help="attack classes to leave out "
                        "(default: all 12)")
    parser.add_argument("--trees", type=int, default=100)
    parser.add_argument("--seed", type=int, default=520)
    parser.add_argument("--skip-lr", action="store_true")
    parser.add_argument("--out-dir", type=Path, default=Path("results/leave_one_attack_out"))
    parser.add_argument("--summary-only", action="store_true",
                        help="only rewrite summary.md from the fold JSON files")
    args = parser.parse_args()
    if not args.summary_only:
        run(args)
    write_summary(args.out_dir)


if __name__ == "__main__":
    main()
