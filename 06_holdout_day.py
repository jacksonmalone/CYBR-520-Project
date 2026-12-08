"""Step 6: held-out-day experiment. Does detection carry over to a day never trained on?

Usage:
    python 06_holdout_day.py                        # all folds, writes results/holdout_day/
    python 06_holdout_day.py --folds Tuesday-20-02-2018 --trees 5 --skip-lr \
        --out-dir results/holdout_day_trial         # quick check

Folds: each day that shares an attack class with another day is held out in
turn (DDoS-LOIC-UDP: Feb 20/21; Web Attack: Feb 22/23; the three Infiltration
classes: Feb 28/Mar 1).

For a held-out day D:
    training rows   train.parquet rows from every other day
    scored rows     D's rows from train.parquet and val.parquet ("all rows"),
                    and D's val.parquet rows alone ("val rows")
    baseline        the primary models (results/primary/models), which were
                    trained on D's training portion, scored on D's val rows.
                    Comparing on the same val rows isolates the effect of
                    never having seen day D.
Classes that exist only on D (DDoS-LOIC-HTTP on Feb 20, DDoS-HOIC on Feb 21)
are unseen in that fold. They can only be reported as detected as any attack.

Same models and settings as 03_train.py (seed 520, 100 trees). Imputation and
scaling are refit on each fold's training rows. Metrics use the argmax class.
Recall counts rows; precision and false-positive rate use `weight`.
test.parquet is never opened.
"""
import argparse
import importlib.util
import json
import time
from pathlib import Path

import duckdb
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.preprocessing import StandardScaler

spec = importlib.util.spec_from_file_location(
    "train", Path(__file__).resolve().parent / "03_train.py")
train = importlib.util.module_from_spec(spec)
spec.loader.exec_module(train)

DATA = Path("data/prepared")
PRIMARY = Path("results/primary")
BENIGN = train.BENIGN
FOLDS = ("Tuesday-20-02-2018", "Wednesday-21-02-2018", "Thursday-22-02-2018",
         "Friday-23-02-2018", "Wednesday-28-02-2018", "Thursday-01-03-2018")
MODELS = ("logistic_regression", "random_forest_balanced", "random_forest_unweighted")


def days(path: Path) -> np.ndarray:
    """The day column, in file order (the order Data.load returns rows in)."""
    out = duckdb.sql(f"""SELECT day FROM read_parquet('{path}', file_row_number = true)
                         ORDER BY file_row_number""").fetchnumpy()["day"]
    return np.asarray(out, dtype=object)


def make_models(trees: int, seed: int, skip_lr: bool) -> dict:
    specs = {}
    if not skip_lr:
        specs["logistic_regression"] = LogisticRegression(
            C=1.0, solver="lbfgs", max_iter=1000, class_weight="balanced")
    for name, class_weight in zip(train.FORESTS, ("balanced", None)):
        specs[name] = RandomForestClassifier(
            n_estimators=trees, max_features="sqrt", min_samples_leaf=1, max_depth=None,
            class_weight=class_weight, bootstrap=True, n_jobs=-1, random_state=seed)
    return specs


def binary(labels, flagged, score, weight) -> dict:
    attack = labels != BENIGN
    return {
        "recall": train.ratio((attack & flagged).sum(), attack.sum()),
        "precision_weighted": train.ratio(weight[attack & flagged].sum(),
                                          weight[flagged].sum()),
        "false_positive_rate_weighted": train.ratio(weight[~attack & flagged].sum(),
                                                    weight[~attack].sum()),
        "missed_attack_rows": int((attack & ~flagged).sum()),
        "pr_auc_weighted": (float(average_precision_score(attack, score, sample_weight=weight))
                            if attack.any() and (~attack).any() else None),
    }


def score_rows(labels, pred_names, p_benign, weight, seen) -> dict:
    """Metrics for one model on one set of rows. pred_names are predicted class names.
    binary_seen_classes leaves out rows of classes the model was not trained on."""
    attack = labels != BENIGN
    flagged = pred_names != BENIGN
    score = 1.0 - p_benign
    out = {"rows": int(len(labels)), "per_class": {}}
    for c in sorted(set(labels)):
        mine = labels == c
        entry = {"rows": int(mine.sum())}
        if c == BENIGN:
            entry["false_positive_rate_weighted"] = train.ratio(
                weight[mine & flagged].sum(), weight[mine].sum())
            entry["false_positive_rows"] = int((mine & flagged).sum())
        else:
            predicted_as = pred_names == c
            precision = train.ratio(weight[mine & predicted_as].sum(),
                                    weight[predicted_as].sum())
            recall = train.ratio((mine & predicted_as).sum(), mine.sum())
            entry.update({
                "recall_as_class": recall,
                "recall_as_any_attack": train.ratio((mine & flagged).sum(), mine.sum()),
                "precision_weighted": precision,
                "f1": train.ratio(2 * precision * recall, precision + recall),
            })
        out["per_class"][c] = entry
    out["binary"] = binary(labels, flagged, score, weight)
    keep = np.isin(labels, list(seen))
    out["binary_seen_classes"] = binary(labels[keep], flagged[keep], score[keep], weight[keep])
    return out


def predict(model, scaler, imputer, X, classes):
    X = imputer.transform(X.copy())
    if scaler is not None:
        X = scaler.transform(X)
    probability = model.predict_proba(X)
    names = np.asarray(classes, dtype=object)[probability.argmax(axis=1)]
    return names, probability[:, 0].astype(np.float64)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--folds", nargs="+", default=list(FOLDS))
    parser.add_argument("--trees", type=int, default=100)
    parser.add_argument("--seed", type=int, default=520)
    parser.add_argument("--skip-lr", action="store_true")
    parser.add_argument("--out-dir", type=Path, default=Path("results/holdout_day"))
    args = parser.parse_args()
    unknown = set(args.folds) - set(FOLDS)
    if unknown:
        parser.error(f"unknown folds {unknown}; choose from {FOLDS}")
    args.out_dir.mkdir(parents=True, exist_ok=True)

    settings = json.loads((PRIMARY / "settings.json").read_text())
    timer = train.Timer()
    data = train.Data(DATA, 1.0, args.seed)
    assert data.features == settings["features"]
    X_tr, y_tr, w_tr = data.load("train")
    X_va, y_va, w_va = data.load("val")
    d_tr, d_va = days(data.paths["train"]), days(data.paths["val"])
    assert len(d_tr) == len(y_tr) and len(d_va) == len(y_va)
    timer.mark("load data")

    primary = {m: joblib.load(PRIMARY / "models" / f"{m}.joblib") for m in MODELS}

    for day in args.folds:
        print(f"\n===== held-out day {day} =====", flush=True)
        fit_rows = d_tr != day
        X_fit, y_fit = X_tr[fit_rows], y_tr[fit_rows]
        classes = [BENIGN] + sorted(set(y_fit) - {BENIGN})
        code = {c: i for i, c in enumerate(classes)}
        y_fit_code = np.array([code[c] for c in y_fit], dtype=np.int64)

        held_tr, held_va = d_tr == day, d_va == day
        X_all = np.concatenate([X_tr[held_tr], X_va[held_va]])
        y_all = np.concatenate([y_tr[held_tr], y_va[held_va]])
        w_all = np.concatenate([w_tr[held_tr], w_va[held_va]])
        X_val, y_val, w_val = X_va[held_va], y_va[held_va], w_va[held_va]
        unseen = sorted(set(y_all) - set(classes))
        print(f"training rows {len(y_fit):,}; scored rows {len(y_all):,} "
              f"(val rows {len(y_val):,}); unseen classes {unseen}", flush=True)

        imputer = SimpleImputer(strategy="median", keep_empty_features=True)
        X_fit_imp = imputer.fit_transform(X_fit)
        scaler = StandardScaler().fit(X_fit_imp)
        timer.mark(f"{day}: prepare")

        result = {"day": day, "training_rows": int(len(y_fit)),
                  "training_rows_per_class": {c: int((y_fit == c).sum()) for c in classes},
                  "unseen_classes": unseen, "models": {}}
        for name, model in make_models(args.trees, args.seed, args.skip_lr).items():
            linear = name == "logistic_regression"
            started = time.perf_counter()
            model.fit(scaler.transform(X_fit_imp) if linear else X_fit_imp, y_fit_code)
            assert list(model.classes_) == list(range(len(classes)))
            fold_scaler = scaler if linear else None
            names_all, pb_all = predict(model, fold_scaler, imputer, X_all, classes)
            names_val, pb_val = predict(model, fold_scaler, imputer, X_val, classes)
            base = primary[name]
            names_base, pb_base = predict(base["model"], base["scaler"], base["imputer"],
                                          X_val, base["classes"])
            result["models"][name] = {
                "train_seconds": round(time.perf_counter() - started, 1),
                "holdout_all_rows": score_rows(y_all, names_all, pb_all, w_all, classes),
                "holdout_val_rows": score_rows(y_val, names_val, pb_val, w_val, classes),
                "baseline_val_rows": score_rows(y_val, names_base, pb_base, w_val, classes),
            }
            timer.mark(f"{day}: {name}")
        (args.out_dir / f"{day}.json").write_text(json.dumps(result, indent=2) + "\n")
        del X_fit, X_fit_imp

    (args.out_dir / "settings.json").write_text(json.dumps({
        "folds": args.folds, "trees": args.trees, "seed": args.seed,
        "skip_lr": args.skip_lr, "data_dir": str(DATA), "baseline_models": str(PRIMARY),
        "splits_loaded": ["train", "val"], "runtimes": timer.stages,
    }, indent=2) + "\n")
    print(f"Outputs in {args.out_dir}/")


if __name__ == "__main__":
    main()
