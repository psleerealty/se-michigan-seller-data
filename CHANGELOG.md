# Changelog

Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · askpeterlee.com

## [2026.12.1] - 2026-12-27

### Added
- `data/municipal-pos-water-matrix.csv` and `data/municipal-pos-water-matrix.json`: Initial verified release covering 18 Southeast Michigan seller markets across 20 distinct municipal jurisdictions (splitting City and Township for Northville and Plymouth).
- `data/metro-detroit-unsold-index-6mo-rolling.csv` and `data/metro-detroit-unsold-index-6mo-rolling.json`: Initial release with rolling 6-month (`2026-06 to 2026-11`) city-level aggregate Realcomp II Ltd. market outcomes across all 18 markets.
- `data/municipal-watch-targets.json` and `data/fee-drift-log.csv`: Monthly municipal fee drift watchlist with Priority #1 Southgate (`$60` webpage vs. `$85` PDF watch) and Priority #2 Woodhaven (`Fee Schedule` / `Home Resale Inspection Form` PDF watch).
- `templates/monthly-realcomp-import-template.csv` and `scripts/update_unsold_index.py`: Repeatable monthly anonymization-safe import workflow for future rolling 6-month windows.
- `scripts/validate_datasets.py`, `scripts/check_fee_drift.py`, and GitHub Actions CI workflows.

### Verified Municipal Drift Findings (2026-12-27)
- **City of Westland:** Official `Buying or Selling a Home` page and Chapter 46 Master Fee Schedule (Supp. 66, June 18, 2026) list Temporary Certificate of Approval / Approval Letter to Close at **$80.00** (up from $40.00).
- **City of Wyandotte:** Official `Upon-Sale Inspections` page lists Mon–Thu **9:00 a.m.–2:00 p.m.** appointments and a **5-year transferable** residential Certificate of Approval (1 year for rentals).
