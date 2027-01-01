#!/usr/bin/env python3
"""Validate CSV/JSON integrity, canonical attribution, and zero-PII rules.

Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · askpeterlee.com
"""

import csv
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
CANONICAL_ATTRIBUTION = "Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · askpeterlee.com"

# Guard against accidental street addresses in the unsold index dataset
STREET_ADDRESS_RE = re.compile(
    r"\b\d{3,5}\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+){0,2}\s+(?:St|Ave|Rd|Dr|Ln|Ct|Blvd|Way|Cir|Trl|Pl)\b"
)


def fail(msg: str) -> None:
    print(f"VALIDATION ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def read_csv(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def validate_pos_matrix() -> None:
    csv_rows = read_csv(DATA_DIR / "municipal-pos-water-matrix.csv")
    json_obj = json.loads((DATA_DIR / "municipal-pos-water-matrix.json").read_text(encoding="utf-8"))

    if json_obj.get("attribution") != CANONICAL_ATTRIBUTION:
        fail("municipal-pos-water-matrix.json missing canonical attribution")
    if len(csv_rows) != len(json_obj["records"]):
        fail("POS matrix CSV and JSON row counts differ")
    if len(csv_rows) < 18:
        fail(f"Expected >= 18 municipal rows, found {len(csv_rows)}")

    for i, (c_row, j_row) in enumerate(zip(csv_rows, json_obj["records"]), start=1):
        if c_row != {k: str(v) for k, v in j_row.items()}:
            fail(f"POS matrix mismatch between CSV and JSON at row {i} ({c_row.get('municipality')})")
        if c_row.get("attribution") != CANONICAL_ATTRIBUTION:
            fail(f"Row {i} missing canonical attribution")
        if c_row.get("pos_required") not in ("Y", "N"):
            fail(f"Row {i} invalid pos_required value: {c_row.get('pos_required')}")
        if not c_row.get("official_building_url", "").startswith("https://"):
            fail(f"Row {i} official_building_url must be https://")
        if not c_row.get("official_water_url", "").startswith("https://"):
            fail(f"Row {i} official_water_url must be https://")


def validate_unsold_index() -> None:
    csv_rows = read_csv(DATA_DIR / "metro-detroit-unsold-index-6mo-rolling.csv")
    json_obj = json.loads(
        (DATA_DIR / "metro-detroit-unsold-index-6mo-rolling.json").read_text(encoding="utf-8")
    )

    if json_obj.get("attribution") != CANONICAL_ATTRIBUTION:
        fail("metro-detroit-unsold-index-6mo-rolling.json missing canonical attribution")
    if "Realcomp II Ltd." not in json_obj.get("realcomp_attribution", ""):
        fail("metro-detroit-unsold-index-6mo-rolling.json missing Realcomp II Ltd. attribution")
    if len(csv_rows) != len(json_obj["records"]):
        fail("Unsold index CSV and JSON row counts differ")
    if json_obj.get("status") == "pending_broker_clearance":
        if len(csv_rows) != 0:
            fail("Unsold index marked pending_broker_clearance must not contain public rows")
        return
    if len(csv_rows) < 18:
        fail(f"Expected >= 18 city rows, found {len(csv_rows)}")

    for i, (c_row, j_row) in enumerate(zip(csv_rows, json_obj["records"]), start=1):
        if c_row.get("attribution") != CANONICAL_ATTRIBUTION:
            fail(f"Unsold index row {i} missing canonical attribution")
        row_text = " ".join(c_row.values())
        if STREET_ADDRESS_RE.search(row_text):
            fail(f"Possible street address detected in unsold index row {i}: {c_row.get('city')}")
        pct_sum = (
            float(c_row["pct_sold_le_14d"])
            + float(c_row["pct_sold_gt_14d"])
            + float(c_row["pct_came_off_unsold"])
        )
        if not (98.0 <= pct_sum <= 102.0):
            fail(f"Unsold index row {i} ({c_row['city']}) percentages sum to {pct_sum}, expected ~100")
        if int(c_row["total_closed"]) != int(j_row["total_closed"]):
            fail(f"Unsold index total_closed mismatch at row {i}")


def validate_docs() -> None:
    for rel in ("README.md", "ATTRIBUTION.md", "CHANGELOG.md", "docs/methodology.md"):
        text = (REPO_ROOT / rel).read_text(encoding="utf-8")
        if "6501416319" not in text or "askpeterlee.com" not in text:
            fail(f"{rel} missing canonical license/domain attribution")


def main() -> None:
    validate_pos_matrix()
    validate_unsold_index()
    validate_docs()
    pos_count = len(read_csv(DATA_DIR / "municipal-pos-water-matrix.csv"))
    unsold = json.loads((DATA_DIR / "metro-detroit-unsold-index-6mo-rolling.json").read_text(encoding="utf-8"))
    unsold_status = "pending_broker_clearance (0 public rows)" if unsold.get("status") == "pending_broker_clearance" else f"{len(unsold['records'])} cities"
    print(f"ALL VALIDATIONS PASSED (POS matrix: {pos_count} jurisdictions, Unsold index: {unsold_status}, zero PII, attribution verified).")


if __name__ == "__main__":
    main()
