"""Checks for the threshold search in 11_combine_detectors.py.

Usage:
    python tests/test_combine.py
"""
import importlib.util
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location(
    "combine", Path(__file__).resolve().parent.parent / "11_combine_detectors.py")
combine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(combine)
rng = np.random.default_rng(0)


def fpr(s_o, s_h, t_o, t_h, is_attack, weight):
    return combine.weighted_fpr((s_o > t_o) | (s_h > t_h), ~is_attack, weight)


for trial in range(200):
    n = int(rng.integers(200, 3000))
    is_attack = rng.random(n) < 0.3
    weight = np.where(is_attack, 1.0, rng.choice([19.99, 20.0], n))
    # forest-like scores: multiples of 0.01, many ties
    s_o = np.round(rng.beta(0.3, 3, n) + is_attack * rng.random(n) * 0.5, 2).clip(0, 1)
    s_h = np.round(rng.beta(0.3, 3, n) + is_attack * rng.random(n) * 0.5, 2).clip(0, 1)
    for target in (0.001, 0.01, 0.05):
        q, t_o, t_h = combine.combine(s_o, s_h, is_attack, weight, target)
        assert 0 <= q <= target
        got = fpr(s_o, s_h, t_o, t_h, is_attack, weight)
        assert got <= target * (1 + 1e-9), (trial, target, got)
        # maximal: any clearly larger q would exceed the target (unless q is already the target)
        if q < target:
            bigger = min(target, q + max(1e-6, q * 1e-3))
            b_o = combine.train.threshold_at_fpr(s_o, is_attack, weight, bigger)
            b_h = combine.train.threshold_at_fpr(s_h, is_attack, weight, bigger)
            assert (fpr(s_o, s_h, b_o, b_h, is_attack, weight) > target
                    or (b_o, b_h) == (t_o, t_h)), (trial, target)
        # identical forests: combined equals the single forest at the target
        q2, u_o, u_h = combine.combine(s_o, s_o, is_attack, weight, target)
        single = combine.train.threshold_at_fpr(s_o, is_attack, weight, target)
        assert u_o == u_h == single, (trial, target)
print("All combination checks passed.")
