"""Synthetic-data tests for the window features in 10_host_features.py.

Usage:
    python tests/test_host_features.py

Real data is not touched.
"""
import importlib.util
from datetime import datetime, timedelta
from pathlib import Path

import duckdb
import numpy as np

spec = importlib.util.spec_from_file_location(
    "host", Path(__file__).resolve().parent.parent / "10_host_features.py")
host = importlib.util.module_from_spec(spec)
spec.loader.exec_module(host)
FEATURES = host.FEATURES
T0 = datetime(2018, 2, 28, 10, 0, 0)


def compute(rows: list) -> dict:
    """rows: (day, id, seconds, src, dst, dport, fwd, bwd, syn, rst). Returns id -> features."""
    con = duckdb.connect()
    con.execute("""CREATE TABLE flows (day VARCHAR, id BIGINT, ts TIMESTAMP, src VARCHAR,
                   dst VARCHAR, dport BIGINT, fwd_bytes DOUBLE, bwd_bytes DOUBLE,
                   syn DOUBLE, rst DOUBLE, attack_label BOOLEAN)""")
    con.executemany("INSERT INTO flows VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, false)",
                    [(d, i, T0 + timedelta(seconds=s), *rest) for d, i, s, *rest in rows])
    out = con.execute(host.feature_sql("flows")).fetchall()
    return {r[1]: dict(zip(FEATURES, r[2:])) for r in out}


# 1. Hand-calculated values
rows = [
    # day, id, seconds, src, dst, dport, fwd, bwd, syn, rst
    ("D", 1, 0.0, "A", "X", 22, 100, 300, 1, 0),
    ("D", 2, 10.0, "A", "X", 22, 200, 0, 1, 1),
    ("D", 3, 20.0, "A", "Y", 80, 50, 50, 1, 1),
    ("D", 4, 30.0, "B", "X", 22, 10, 0, 0, 0),
]
f = compute(rows)
assert f[1]["src_flows_60s"] == 1
assert f[3]["src_flows_60s"] == 3
assert f[3]["src_unique_dst_ip_60s"] == 2
assert f[3]["src_unique_dst_port_60s"] == 2
assert abs(f[3]["src_rst_syn_ratio_60s"] - 2 / (3 + 1)) < 1e-12
assert abs(f[3]["src_pcr_60s"] - ((350 - 350) / (700 + 1e-6))) < 1e-12
assert abs(f[1]["src_pcr_60s"] - (-200 / (400 + 1e-6))) < 1e-12
assert f[2]["pair_flows_60s"] == 2 and f[3]["pair_flows_60s"] == 1
assert abs(f[2]["pair_fwd_bytes_std_60s"] - 50.0) < 1e-12      # std of (100, 200)
assert f[1]["pair_fwd_bytes_std_60s"] == 0.0
assert f[4]["dst_unique_src_60s"] == 2                          # A (ids 1, 2) and B
assert f[4]["src_flows_60s"] == 1                               # B's own first flow
print("hand-calculated values: ok")

# 2. Window edge: a flow exactly 60 s earlier is inside, 60.000001 s earlier is not
f = compute([("D", 1, 0.0, "A", "X", 1, 1, 1, 0, 0),
             ("D", 2, 60.0, "A", "X", 1, 1, 1, 0, 0),
             ("D", 3, 120.000001, "A", "X", 1, 1, 1, 0, 0)])
assert f[2]["src_flows_60s"] == 2
assert f[3]["src_flows_60s"] == 1           # id 2 is 60.000001 s earlier: outside
print("window edge: ok")

# 3. Same timestamp: flows never see each other
f = compute([("D", 1, 5.0, "A", "X", 1, 1, 1, 0, 0),
             ("D", 2, 5.0, "A", "Y", 2, 1, 1, 0, 0)])
assert f[1]["src_flows_60s"] == 1 and f[2]["src_flows_60s"] == 1
assert f[1]["src_unique_dst_ip_60s"] == 1 and f[2]["src_unique_dst_ip_60s"] == 1
print("ties excluded: ok")

# 4. Groups: other days and other sources are not counted
f = compute([("D", 1, 0.0, "A", "X", 1, 1, 1, 0, 0),
             ("E", 2, 1.0, "A", "X", 1, 1, 1, 0, 0),
             ("D", 3, 2.0, "B", "X", 1, 1, 1, 0, 0)])
assert f[2]["src_flows_60s"] == 1 and f[3]["src_flows_60s"] == 1
assert f[2]["dst_unique_src_60s"] == 1 and f[3]["dst_unique_src_60s"] == 2
print("grouping: ok")

# 5. Causality: changing or adding later flows never changes an earlier flow's features
rng = np.random.default_rng(0)
for trial in range(30):
    n = int(rng.integers(5, 60))
    seconds = np.sort(rng.choice(np.arange(0, 200, 0.5), n, replace=True))
    base = [("D", i, float(seconds[i]), f"s{rng.integers(3)}", f"d{rng.integers(4)}",
             int(rng.integers(3)), float(rng.integers(0, 500)), float(rng.integers(0, 500)),
             float(rng.integers(0, 2)), float(rng.integers(0, 2))) for i in range(n)]
    cut = float(seconds[n // 2])
    before = compute(base)
    changed = [r if r[2] <= cut else
               (r[0], r[1], r[2], f"s{rng.integers(3)}", f"d{rng.integers(4)}",
                int(rng.integers(3)), float(rng.integers(0, 500)), 0.0, 1.0, 1.0)
               for r in base]
    changed.append(("D", 10_000, cut, "s0", "d0", 0, 1.0, 1.0, 1.0, 1.0))  # same-time flow
    after = compute(changed)
    for r in base:
        if r[2] <= cut:
            for k in FEATURES:
                a, b = before[r[1]][k], after[r[1]][k]
                assert (a is None and b is None) or abs(a - b) < 1e-9, (trial, r, k, a, b)
print("causality: ok")

# 6. The fast formulation equals a direct EXCLUDE TIES window, with many ties and NULLs
REFERENCE = """
    SELECT day, id,
        CAST(COUNT(*) {s} AS DOUBLE), CAST(COUNT(DISTINCT dst) {s} AS DOUBLE),
        CAST(COUNT(DISTINCT dport) {s} AS DOUBLE), SUM(rst) {s} / (SUM(syn) {s} + 1.0),
        (SUM(fwd_bytes) {s} - SUM(bwd_bytes) {s}) / (SUM(fwd_bytes) {s} + SUM(bwd_bytes) {s} + 1e-6),
        CAST(COUNT(*) {p} AS DOUBLE), STDDEV_POP(fwd_bytes) {p},
        CAST(COUNT(DISTINCT src) {d} AS DOUBLE)
    FROM flows"""
frame = "ORDER BY ts RANGE BETWEEN INTERVAL 60 SECONDS PRECEDING AND CURRENT ROW EXCLUDE TIES"
reference = REFERENCE.format(s=f"OVER (PARTITION BY day, src {frame})",
                             p=f"OVER (PARTITION BY day, src, dst, dport {frame})",
                             d=f"OVER (PARTITION BY day, dst {frame})")
for trial in range(40):
    n = int(rng.integers(20, 300))
    con = duckdb.connect()
    con.execute("""CREATE TABLE flows (day VARCHAR, id BIGINT, ts TIMESTAMP, src VARCHAR,
                   dst VARCHAR, dport BIGINT, fwd_bytes DOUBLE, bwd_bytes DOUBLE,
                   syn DOUBLE, rst DOUBLE, attack_label BOOLEAN)""")
    seconds = rng.choice(np.arange(0, 300, 0.25), n)          # many exact ties
    con.executemany("INSERT INTO flows VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, false)", [
        (f"D{rng.integers(2)}", i, T0 + timedelta(seconds=float(seconds[i])),
         f"s{rng.integers(4)}", f"d{rng.integers(5)}",
         None if rng.random() < 0.1 else int(rng.integers(4)),
         float(rng.integers(0, 2000)), float(rng.integers(0, 2000)),
         float(rng.integers(0, 3)), float(rng.integers(0, 3))) for i in range(n)])
    fast = {r[1]: r[2:] for r in con.execute(host.feature_sql("flows")).fetchall()}
    slow = {r[1]: r[2:] for r in con.execute(reference).fetchall()}
    for i in slow:
        for k, a, b in zip(FEATURES, fast[i], slow[i]):
            assert abs(a - b) < 1e-6 * max(1.0, abs(b)), (trial, i, k, a, b)
print("fast formulation matches EXCLUDE TIES: ok")
print("All host-feature tests passed.")
