#!/usr/bin/env python3
"""Merge a monthly anonymized Realcomp city-level CSV export into the rolling 6-month index.

Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · askpeterlee.com

Usage:
    python3 scripts/update_unsold_index.py path/to/monthly-export.csv --version 2027.01.1
"""

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
CANONICAL_ATTRIBUTION = "Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · askpeterlee.com"

REQUIRED_COLUMNS = {
    "city",
    "county",
    "region",
    "rolling_6mo_window",
    "total_closed",
    "pct_sold_le_14d",
    "pct_sold_gt_14d",
    "pct_came_off_unsold",
    "median_dom_sold",
    "median_dom_unsold",
}

FORBIDDEN_COLUMNS = {"address", "street", "mls_number", "listing_id", "owner", "agent", "parcel"}


def slugify(city: str) -> str:
    return city.strip().lower().replace(" ", "-")


def main() -> None:
    parser = argparse.ArgumentParser(description="Update rolling 6-month city-level unsold index.")
    parser.add_argument("import_csv", type=Path, help="Path to anonymized city-level Realcomp CSV export")
    parser.add_argument("--version", required=True, help="Dataset version tag, e.g. 2027.01.1")
    parser.add_argument(
        "--append-history",
        action="store_true",
        help="Append new window to existing CSV instead of replacing the current rolling snapshot",
    )
    args = parser.parse_args()

    if not args.import_csv.exists():
        print(f"File not found: {args.import_csv}", file=sys.stderr)
        sys.exit(1)

    with args.import_csv.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        cols = {c.strip().lower() for c in (reader.fieldnames or [])}
        bad = cols & FORBIDDEN_COLUMNS
        if bad:
            print(f"REFUSED: Forbidden non-aggregate columns detected: {sorted(bad)}", file=sys.stderr)
            sys.exit(1)
        missing = REQUIRED_COLUMNS - cols
        if missing:
            print(f"Missing required columns: {sorted(missing)}", file=sys.stderr)
            sys.exit(1)
        incoming = list(reader)

    records = []
    windows = set()
    for row in incoming:
        city = row["city"].strip()
        if not city or not row["total_closed"].strip():
            continue
        window = row["rolling_6mo_window"].strip()
        windows.add(window)
        rec = {
            "city": city,
            "county": row["county"].strip(),
            "region": row["region"].strip(),
            "rolling_6mo_window": window,
            "total_closed": int(row["total_closed"]),
            "pct_sold_le_14d": float(row["pct_sold_le_14d"]),
            "pct_sold_gt_14d": float(row["pct_sold_gt_14d"]),
            "pct_came_off_unsold": float(row["pct_came_off_unsold"]),
            "median_dom_sold": float(row["median_dom_sold"]),
            "median_dom_unsold": float(row["median_dom_unsold"]),
            "median_sold_price_6mo_usd": int(row["median_sold_price_6mo_usd"])
            if row.get("median_sold_price_6mo_usd", "").strip()
            else None,
            "askpeterlee_city_url": f"https://askpeterlee.com/cities/{slugify(city)}",
            "data_source": "Realcomp II Ltd. (city-level aggregate)",
            "notes": row.get("notes", "").strip(),
            "attribution": CANONICAL_ATTRIBUTION,
        }
        records.append(rec)

    if not records:
        print("No populated rows found in import CSV.", file=sys.stderr)
        sys.exit(1)

    csv_path = DATA_DIR / "metro-detroit-unsold-index-6mo-rolling.csv"
    json_path = DATA_DIR / "metro-detroit-unsold-index-6mo-rolling.json"

    existing = json.loads(json_path.read_text(encoding="utf-8"))
    final_records = (existing["records"] + records) if args.append_history else records

    fieldnames = list(final_records[0].keys())
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in final_records:
            writer.writerow({k: ("" if v is None else v) for k, v in r.items()})

    today = dt.date.today().isoformat()
    latest_window = sorted(windows)[-1]
    existing["version"] = args.version
    existing["rolling_6mo_window"] = latest_window
    existing["updated_date"] = today
    existing["cities_count"] = len({r["city"] for r in final_records})
    existing["records"] = final_records
    json_path.write_text(json.dumps(existing, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"Updated unsold index ({len(final_records)} rows, window={latest_window}, version={args.version}).")


if __name__ == "__main__":
    main()
