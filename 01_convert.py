"""Step 1: convert the corrected CSE-CIC-IDS2018 zip to Parquet and count labels.

Usage:
    python 01_convert.py CSECICIDS2018_improved.zip

Extracts one CSV at a time, converts it, then deletes the CSV, so the full
uncompressed dataset never has to sit on disk. No rows are dropped or sampled.
Safe to rerun: days that already have a Parquet file are skipped.
"""
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

import duckdb

OUT = Path("data/parquet")
COUNTS = Path("data/label_counts.csv")


def main(zip_path: Path) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect()

    with zipfile.ZipFile(zip_path) as archive:
        members = sorted(
            (m for m in archive.infolist()
             if m.filename.lower().endswith(".csv") and "__MACOSX" not in m.filename),
            key=lambda m: m.filename,
        )
        if not members:
            sys.exit(f"No CSV files found. Archive contains: {archive.namelist()}")

        print(f"{len(members)} CSV files")
        for m in members:
            print(f"  {m.filename}: {m.file_size / 1e9:.2f} GB uncompressed")

        for m in members:
            name = PurePosixPath(m.filename).name
            target = OUT / f"{Path(name).stem}.parquet"
            if target.exists():
                print(f"Skipping {name} (already converted)")
                continue

            free = shutil.disk_usage(OUT).free
            if free < 2 * m.file_size:
                sys.exit(f"Low disk space: {free / 1e9:.1f} GB free, "
                         f"want {2 * m.file_size / 1e9:.1f} GB for {name}")

            print(f"Converting {name} ...", flush=True)
            with tempfile.TemporaryDirectory(dir=OUT.parent) as tmp:
                csv_path = Path(tmp) / name
                partial = Path(tmp) / "partial.parquet"
                with archive.open(m) as src, open(csv_path, "wb") as dst:
                    shutil.copyfileobj(src, dst, 16 * 1024 * 1024)
                # sample_size=-1 infers column types from the whole file
                con.read_csv(str(csv_path), header=True, sample_size=-1).write_parquet(
                    str(partial), compression="zstd"
                )
                # rename only after a complete write
                partial.rename(target)

    files = f"read_parquet('{OUT}/*.parquet', union_by_name=true, filename=true)"

    print("\nColumns:")
    for row in con.execute(f"DESCRIBE SELECT * FROM {files}").fetchall():
        print(f"  {row[0]}: {row[1]}")

    con.execute(f"""
        COPY (
            SELECT parse_filename(filename, true) AS day, Label, COUNT(*) AS flows
            FROM {files}
            GROUP BY ALL
            ORDER BY day, flows DESC
        ) TO '{COUNTS}' (HEADER)
    """)
    row = con.execute(f"SELECT COUNT(*) FROM {files}").fetchone()
    assert row is not None  # COUNT(*) always returns one row
    total = row[0]
    print(f"\nTotal flows: {total:,}")
    print(f"Label counts written to {COUNTS}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]).expanduser())
