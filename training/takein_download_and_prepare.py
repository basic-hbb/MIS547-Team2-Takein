#!/usr/bin/env python3
"""Download approved public sources and prepare a verified U.S. Atlas extract.

Run on your own computer, which must have internet access:
    python -m pip install pandas pyarrow
    python takein_download_and_prepare.py --inspect
    python takein_download_and_prepare.py --country-column COUNTRY_COLUMN --us-value US_VALUE

The first command downloads sources, prints Atlas columns and candidate country values,
and writes no training label file. Select the observed U.S. identifier yourself.
The second filters exactly that value and requires task_id/exposure_level columns.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

import pandas as pd

ONET_URL = "https://www.onetcenter.org/dl_files/database/db_29_1_text/Task%20Statements.txt"
ATLAS_URL = "https://github.com/prashgarg/global-automation-atlas/raw/refs/heads/main/data_intermediate/task_country_labels_analysis.parquet"


def download(url: str, dest: Path) -> None:
    if dest.exists():
        print(f"Using existing: {dest}")
        return
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "MIS547-Team2-research/1.0"}), timeout=120) as response, dest.open("wb") as out:
        while chunk := response.read(1024 * 1024):
            out.write(chunk)
    print(f"Downloaded: {dest}")


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, default=Path("data"))
    ap.add_argument("--inspect", action="store_true")
    ap.add_argument("--country-column", help="Actual Atlas country-identification column observed during inspection")
    ap.add_argument("--us-value", help="Actual U.S. value observed in that column")
    args = ap.parse_args()
    args.data_dir.mkdir(parents=True, exist_ok=True)
    onet_path = args.data_dir / "Task_Statements.txt"
    atlas_path = args.data_dir / "task_country_labels_analysis.parquet"
    download(ONET_URL, onet_path)
    download(ATLAS_URL, atlas_path)
    onet = pd.read_csv(onet_path, sep="\t", nrows=3)
    atlas = pd.read_parquet(atlas_path)
    print("O*NET columns:", list(onet.columns))
    print("Atlas columns:", list(atlas.columns))
    candidates = [c for c in atlas.columns if any(x in str(c).lower() for x in ("country", "iso", "economy"))]
    print("Candidate country columns and first ten values:")
    for col in candidates:
        print(col, atlas[col].dropna().astype(str).unique()[:10].tolist())
    print("Source SHA-256:", {str(p): digest(p) for p in (onet_path, atlas_path)})
    if args.inspect:
        return
    if not args.country_column or not args.us_value:
        ap.error("First inspect, then pass --country-column and --us-value explicitly.")
    col = args.country_column
    if col not in atlas.columns:
        raise ValueError(f"No Atlas column {col!r}")
    observed_values = atlas[col].dropna().astype(str).unique().tolist()
    if args.us_value not in observed_values:
        raise ValueError(f"U.S. value {args.us_value!r} is absent in {col!r}; inspect observed values instead of guessing.")
    names = {str(c).strip().lower().replace(" ", "_"): c for c in atlas.columns}
    for field in ("task_id", "exposure_level"):
        if field not in names:
            raise ValueError(f"Expected {field!r} absent. Atlas columns are {list(atlas.columns)}; stop for schema review.")
    us = atlas.loc[atlas[col].astype(str).eq(args.us_value), [names["task_id"], names["exposure_level"]]].copy()
    us.columns = ["task_id", "exposure_level"]
    if us.empty:
        raise ValueError("Filtered Atlas U.S. rows are empty.")
    output = args.data_dir / "atlas_us.csv"
    us.to_csv(output, index=False)
    metadata = {
        "source_urls": {"onet": ONET_URL, "atlas": ATLAS_URL},
        "sha256": {"onet": digest(onet_path), "atlas": digest(atlas_path), "atlas_us": digest(output)},
        "country_column": col,
        "us_value": args.us_value,
        "atlas_total_rows": len(atlas),
        "atlas_us_rows": len(us),
        "atlas_us_unique_task_ids": int(us["task_id"].nunique()),
        "atlas_us_conflicting_labels": int(us.groupby("task_id")["exposure_level"].nunique().gt(1).sum()),
        "label_counts_including_missing": {str(k): int(v) for k, v in us["exposure_level"].value_counts(dropna=False).items()},
    }
    (args.data_dir / "source_audit.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"Prepared {output} with {len(us)} U.S. rows; inspect source_audit.json before model training.")


if __name__ == "__main__":
    main()
