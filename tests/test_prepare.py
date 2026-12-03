"""Synthetic-data tests for 02_prepare.py.

Usage:
    python tests/test_prepare.py

Builds small Parquet files in a temporary folder, runs the script there, and
compares the outputs with hand-calculated expectations. Real data is not touched.
"""
import contextlib
import csv
import importlib.util
import io
import json
import math
import os
import random
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

import duckdb

SCRIPT = Path(__file__).resolve().parent.parent / "02_prepare.py"
DAY1, DAY2 = "Monday-01-01-2018", "Tuesday-02-01-2018"
START = {DAY1: datetime(2018, 1, 1, 8), DAY2: datetime(2018, 1, 2, 8)}


class Data:
    def __init__(self) -> None:
        self.rows: dict = {DAY1: [], DAY2: []}
        self.unique = 0

    def add(self, day, label, seconds, **override) -> int:
        """Add a flow. Its features are unique unless overridden."""
        self.unique += 1
        row = {
            "id": len(self.rows[day]) + 1, "Flow ID": "f", "Src IP": "a", "Src Port": 1,
            "Dst IP": "b", "Dst Port": 80, "Timestamp": START[day] + timedelta(seconds=seconds),
            "FWD Init Win Bytes": 100, "Bwd Init Win Bytes": 200,
            "X": float(self.unique), "Rate": 1.5, "Label": label, "Attempted Category": -1,
        }
        row.update(override)
        self.rows[day].append(row)
        return row["id"]

    def group(self, day, label, times) -> list:
        return [self.add(day, label, t) for t in times]

    def write(self, root: Path) -> None:
        folder = root / "data" / "parquet"
        folder.mkdir(parents=True)
        con = duckdb.connect()
        for day, rows in self.rows.items():
            con.execute("""CREATE OR REPLACE TABLE t (
                id BIGINT, "Flow ID" VARCHAR, "Src IP" VARCHAR, "Src Port" BIGINT,
                "Dst IP" VARCHAR, "Dst Port" BIGINT, Timestamp TIMESTAMP,
                "FWD Init Win Bytes" BIGINT, "Bwd Init Win Bytes" BIGINT,
                X DOUBLE, Rate DOUBLE, Label VARCHAR, "Attempted Category" BIGINT)""")
            con.executemany(f"INSERT INTO t VALUES ({', '.join('?' * 13)})",
                            [list(r.values()) for r in rows])
            con.execute(f"COPY t TO '{folder / (day + '.parquet')}' (FORMAT parquet)")


def read_csv(path: Path) -> list:
    with open(path, newline="") as handle:
        return list(csv.DictReader(handle))


def kept_ids(root: Path, day: str, label: str) -> dict:
    con = duckdb.connect()
    return {
        split: sorted(r[0] for r in con.execute(
            f"SELECT id FROM '{root}/data/prepared/{split}.parquet' "
            "WHERE day = ? AND Label = ?", [day, label]).fetchall())
        for split in ("train", "val", "test")
    }


def purged(root: Path, day: str, label: str) -> dict:
    return {
        r["split"]: (int(r["before_purge"]), int(r["purged"]), int(r["kept"]))
        for r in read_csv(root / "data/prepared/purge_counts.csv")
        if r["day"] == day and r["Label"] == label
    }


def run_script(root: Path, *args: str) -> str:
    result = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=root,
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    return result.stdout


passed = 0


def check(name: str, actual, expected) -> None:
    global passed
    assert actual == expected, f"FAIL {name}\n  expected {expected}\n  actual   {actual}"
    passed += 1
    print(f"ok  {name}")


def test_rules(root: Path) -> None:
    data = Data()
    us = 1e-6

    # 20 flows: 14 train, 3 val, 3 test. Last train = 13 s, last val = 100 s.
    a = data.group(DAY1, "Boundary", [*range(14), 73, 73 + us, 100, 160, 160 + us, 300])
    # Every val flow is purged. Test is still measured from the unpurged val (40 s).
    b = data.group(DAY1, "ValAllPurged", [*range(14), 20, 30, 40, 90, 100, 100 + us])

    # Sparse windows
    s1 = data.group(DAY1, "Sparse1", [0])
    s2 = data.group(DAY1, "Sparse2", [0, 1])
    s3 = data.group(DAY1, "Sparse3", [0, 1, 2])
    s4 = data.group(DAY1, "Sparse4", [0, 1, 2, 3])           # 3 train, 1 val
    s7 = data.group(DAY1, "Sparse7", [0, 1, 2, 3, 4, 5, 6])  # 5 train, 1 val, 1 test
    # Two windows over 30 minutes apart, purged independently
    w = data.group(DAY1, "TwoWindows", [0, 1, 2, 3, 5000, 5100, 5200, 5300])

    # Benign: 200 flows 10 s apart. Val loses 6 of 30, test loses 6 of 30.
    for day in (DAY1, DAY2):
        data.group(day, "BENIGN", [i * 10 for i in range(200)])

    # Duplicate across days: only the earlier copy survives
    data.add(DAY1, "Dup", 0, X=-5.0)
    data.add(DAY2, "Dup", 0, X=-5.0, **{"Dst IP": "other", "Src Port": 9})
    data.add(DAY2, "Boundary - Attempted", 50)

    # Overlap: 10 flows 1000 s apart (7 train, 2 val, 1 test)
    train = [dict(X=-100.0 - i, Rate=2.0) for i in range(7)]
    train[0]["Rate"] = math.inf  # becomes null
    for i, features in enumerate(train):
        data.add(DAY2, "Overlap", i * 1000, **features)
    # null matches null; differs from train[0] only in Dst Port
    data.add(DAY2, "Overlap", 7000, X=-100.0, Rate=math.nan, **{"Dst Port": 443})
    # differs from train[1] only in an initial window size
    data.add(DAY2, "Overlap", 8000, X=-101.0, Rate=2.0, **{"FWD Init Win Bytes": 7})
    # differs from train[2] in both
    data.add(DAY2, "Overlap", 9000, X=-102.0, Rate=2.0,
             **{"Dst Port": 443, "Bwd Init Win Bytes": 7})
    # A null must not match zero
    data.add(DAY2, "NullVsZero", 0, X=-200.0, Rate=0.0)
    for i in range(1, 7):
        data.add(DAY2, "NullVsZero", i * 1000, X=-200.0 - i)
    data.add(DAY2, "NullVsZero", 7000, X=-200.0, Rate=None, **{"Dst Port": 443})

    # Date check: one earlier and two later dates in the first file
    data.add(DAY1, "EarlyDate", -86400)
    data.add(DAY1, "LateDate", 86400)
    data.add(DAY1, "LateDate - Attempted", 86400 + 5)

    data.write(root)
    output = run_script(root, "--benign-rate", "0.3")
    prepared = root / "data" / "prepared"

    check("gap is 60 s by default and recorded",
          json.loads((prepared / "config.json").read_text())["gap_seconds"], 60.0)

    check("val and test: at the gap is dropped, 1 microsecond later is kept",
          kept_ids(root, DAY1, "Boundary"),
          {"train": a[:14], "val": a[15:17], "test": a[18:]})
    check("purge counts for the boundary window", purged(root, DAY1, "Boundary"),
          {"train": (14, 0, 14), "val": (3, 1, 2), "test": (3, 1, 2)})
    check("test gap uses the last val time from before purging",
          kept_ids(root, DAY1, "ValAllPurged"),
          {"train": b[:14], "val": [], "test": b[19:]})

    check("1 flow: train only", kept_ids(root, DAY1, "Sparse1"),
          {"train": s1, "val": [], "test": []})
    check("2 flows: train only", kept_ids(root, DAY1, "Sparse2"),
          {"train": s2, "val": [], "test": []})
    check("3 flows: train only", kept_ids(root, DAY1, "Sparse3"),
          {"train": s3, "val": [], "test": []})
    check("4 close flows: val purged", purged(root, DAY1, "Sparse4"),
          {"train": (3, 0, 3), "val": (1, 1, 0)})
    check("4 close flows: train kept", kept_ids(root, DAY1, "Sparse4")["train"], s4[:3])
    check("7 close flows: val and test purged", purged(root, DAY1, "Sparse7"),
          {"train": (5, 0, 5), "val": (1, 1, 0), "test": (1, 1, 0)})
    check("7 close flows: train kept", kept_ids(root, DAY1, "Sparse7")["train"], s7[:5])
    check("windows are purged independently", kept_ids(root, DAY1, "TwoWindows"),
          {"train": w[:3] + w[4:7], "val": [w[7]], "test": []})
    check("sparse windows raise a warning",
          "Sparse7 / window 0 has flows only in: train" in output, True)

    benign = {r["split"]: (int(r["population"]), int(r["sampled"]), float(r["weight"]))
              for r in read_csv(prepared / "split_counts.csv")
              if r["day"] == DAY1 and r["Label"] == "BENIGN"}
    check("benign is sampled after the purge, weights use the purged population",
          benign, {"train": (140, 42, 140 / 42), "val": (24, 8, 3.0),
                   "test": (24, 8, 3.0)})

    check("cross-day duplicate keeps the earliest copy",
          (kept_ids(root, DAY1, "Dup")["train"], kept_ids(root, DAY2, "Dup")["train"]),
          ([r["id"] for r in data.rows[DAY1] if r["Label"] == "Dup"], []))

    con = duckdb.connect()
    check("Attempted flows are saved separately",
          con.execute(f"SELECT COUNT(*) FROM '{prepared}/attempted.parquet'").fetchone(),
          (2,))

    overlap = {(r["ablation"], r["Label"], r["split"]):
               (int(r["rows"]), int(r["matching_train_rows"]))
               for r in read_csv(prepared / "ablation_overlap.csv")}
    expected = {"no_dst_port": ((2, 1), (1, 0)),
                "no_init_window": ((2, 1), (1, 0)),
                "no_dst_port_or_init_window": ((2, 2), (1, 1))}
    for ablation, (val, test) in expected.items():
        check(f"overlap {ablation}, with null equal to null",
              (overlap[ablation, "Overlap", "val"], overlap[ablation, "Overlap", "test"]),
              (val, test))
        check(f"overlap {ablation}: null does not match zero",
              overlap[ablation, "NullVsZero", "val"], (1, 0))
    check("overlap reports without dropping",
          [len(v) for v in kept_ids(root, DAY2, "Overlap").values()], [7, 2, 1])

    dates = {r["file"]: (int(r["mismatched"]), int(r["earlier_date"]), int(r["later_date"]))
             for r in read_csv(prepared / "date_check.csv")}
    check("date mismatches are counted per file", dates,
          {f"{DAY1}.parquet": (3, 1, 2), f"{DAY2}.parquet": (0, 0, 0)})
    check("mismatched rows are not dropped",
          (len(kept_ids(root, DAY1, "EarlyDate")["train"]),
           len(kept_ids(root, DAY1, "LateDate")["train"])), (1, 1))

    before = (prepared / "val.parquet").read_bytes()
    refused = subprocess.run(
        [sys.executable, str(SCRIPT), "--benign-rate", "0.3", "--gap-seconds", "0"],
        cwd=root, capture_output=True, text=True)
    check("a different gap cannot overwrite an earlier run",
          (refused.returncode != 0, (prepared / "val.parquet").read_bytes() == before),
          (True, True))

    other = root / "data" / "prepared_gap0"
    run_script(root, "--benign-rate", "0.3", "--gap-seconds", "0",
               "--out-dir", "data/prepared_gap0")
    check("gap 0 purges nothing when timestamps differ",
          sum(int(r["purged"]) for r in read_csv(other / "purge_counts.csv")), 0)
    check("--out-dir leaves the first run untouched",
          (prepared / "val.parquet").read_bytes() == before, True)
    check("train.parquet is byte-identical between gaps",
          (other / "train.parquet").read_bytes()
          == (prepared / "train.parquet").read_bytes(), True)


def test_no_val_fallback(root: Path) -> None:
    """With the default fractions, a window with test flows always has val flows,
    so remove the val share to exercise the fallback to the last training time."""
    data = Data()
    ids = data.group(DAY1, "NoVal", [*range(7), 66, 66 + 1e-6, 200])
    data.group(DAY2, "BENIGN", [i * 100 for i in range(20)])
    data.write(root)
    spec = importlib.util.spec_from_file_location("prepare", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.VAL_END = module.TRAIN_END
    previous = os.getcwd()
    os.chdir(root)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            module.main(1.0, 520, 60)
    finally:
        os.chdir(previous)
    check("no val flow: test gap starts at the last training time",
          kept_ids(root, DAY1, "NoVal"), {"train": ids[:7], "val": [], "test": ids[8:]})


def test_random(root: Path) -> None:
    """Compare random windows with a separate plain-Python version of the rules."""
    rng = random.Random(1)
    data = Data()
    expected = {}
    for g in range(60):
        label, n = f"Random{g:02}", rng.randint(1, 60)
        times = [rng.choice([0, 1, 30, 60, 61, 300]) for _ in range(n)]
        times = [sum(times[:i]) for i in range(n)]  # includes ties, below 30 min gaps
        ids = data.group(DAY1, label, times)
        splits = ["train" if i / n < 0.70 else "val" if i / n < 0.85 else "test"
                  for i in range(n)]
        last = {s: max((t for t, x in zip(times, splits) if x == s), default=None)
                for s in ("train", "val")}
        result = {"train": [], "val": [], "test": []}
        for i, t, split in zip(ids, times, splits):
            if split == "val" and t <= last["train"] + 45:
                continue
            if split == "test":
                boundary = last["val"] if last["val"] is not None else last["train"]
                if t <= boundary + 45:
                    continue
            result[split].append(i)
        expected[label] = result
    data.group(DAY2, "BENIGN", [i * 100 for i in range(20)])
    data.write(root)
    run_script(root, "--gap-seconds", "45")
    actual = {label: kept_ids(root, DAY1, label) for label in expected}
    check("60 random windows match the reference rules (gap 45 s)", actual, expected)


if __name__ == "__main__":
    for test in (test_rules, test_no_val_fallback, test_random):
        with tempfile.TemporaryDirectory() as folder:
            test(Path(folder))
    print(f"\nAll {passed} checks passed.")
