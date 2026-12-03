"""Checks for the metric code in 03_train.py.

Usage:
    python tests/test_train.py
"""
import importlib.util
from pathlib import Path

import numpy as np
from sklearn.metrics import precision_score, recall_score

spec = importlib.util.spec_from_file_location(
    "train", Path(__file__).resolve().parent.parent / "03_train.py")
train = importlib.util.module_from_spec(spec)
spec.loader.exec_module(train)
rng = np.random.default_rng(0)

# Thresholds against a brute-force search, with many tied scores
for trial in range(2000):
    n = int(rng.integers(2, 60))
    score = rng.integers(0, 8, n) / 7
    attack = rng.random(n) < 0.4
    attack[0] = False
    weight = rng.choice([1.0, 20.0, 19.9], n)
    target = float(rng.choice([0.001, 0.01, 0.1, 0.5]))

    def fpr(t):
        return weight[~attack & (score > t)].sum() / weight[~attack].sum()

    # every threshold between benign scores behaves like one of these
    best = min(t for t in np.unique(score[~attack]) if fpr(t) <= target * (1 + 1e-12))
    found = train.threshold_at_fpr(score, attack, weight, target)
    assert found == best, (trial, found, best)
print("ok  thresholds match brute force in 2000 random cases")

classes = ["BENIGN", "Infiltration - Dropbox Download", train.PORTSCAN, "Web Attack"]
y_true = rng.integers(0, 4, 5000)
y_pred = np.where(rng.random(5000) < 0.7, y_true, rng.integers(0, 4, 5000))
weight = np.where(y_true == 0, 20.0, 1.0)
match = rng.random(5000) < 0.5
result = train.evaluate(y_true, y_pred, rng.random(5000), weight, classes, match)

precision = precision_score(y_true, y_pred, average=None, sample_weight=weight)
recall = recall_score(y_true, y_pred, average=None)
assert np.allclose([c["precision_weighted"] for c in result["per_class"]], precision)
assert np.allclose([c["recall"] for c in result["per_class"]], recall)
assert np.isclose(result["macro_f1"],
                  np.mean(2 * precision * recall / (precision + recall)))
print("ok  weighted precision, recall and macro-F1 match scikit-learn")

benign = y_true == 0
assert np.isclose(result["binary"]["false_positive_rate_weighted"],
                  weight[benign & (y_pred != 0)].sum() / weight[benign].sum())
infiltration = np.isin(y_true, [1, 2])
assert np.isclose(result["infiltration_combined"]["recall"],
                  np.isin(y_pred[infiltration], [1, 2]).mean())
for key, group in (("matches_train_without_dst_port", match),
                   ("no_match_without_dst_port", ~match)):
    rows = (y_true == 2) & group
    assert result["portscan_by_train_match"][key]["rows"] == rows.sum()
    assert np.isclose(result["portscan_by_train_match"][key]["recall_as_portscan"],
                      (y_pred[rows] == 2).mean())
print("ok  false-positive rate, combined Infiltration and portscan groups")
assert train.merge_label("Web Attack - SQL") == "Web Attack"
assert "test" not in train.Data.__init__.__code__.co_consts
print("\nAll checks passed.")
