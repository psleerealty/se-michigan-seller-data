# Changelog

Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · askpeterlee.com

## [2027.01.1] - 2026-12-31

### Added — Expanded Southeast Michigan Municipal Coverage (20 → 42 Jurisdictions)
- **Downriver (+5):** City of Flat Rock (`$200` resale C of O), City of Gibraltar (`$225` sale inspection + 5-yr furnace check), City of Lincoln Park (`$150` exterior-only inspection), City of Rockwood (residential resale inspection + Buyer's Affidavit), City of Romulus (C of O inspection).
- **Woodward & Oakland (+11):** City of Berkley, City of Birmingham (`$150` same-day final water rush fee if `<24h` notice), City of Bloomfield Hills (Oakland WRC) & Bloomfield Charter Township (24h form), City of Clawson, City of Ferndale, City of Rochester, City of Rochester Hills, City of Royal Oak (self-read meter photo), **City of Southfield** (brand-new April 2026 **Ordinance #1835** `$190` residential Point-of-Sale inspection — added as Priority Watch #4), and Charter Township of West Bloomfield.
- **Western Wayne (+6):** City of Belleville (C of O + registered HVAC cert + min `$500` temp bond) & Charter Township of Van Buren (non-POS), City of Dearborn Heights (POS), City of Garden City (`$200` C of O + HVAC cert + roof affidavit), Charter Township of Redford (non-POS), and City of Wayne (`For Sale Inspection` triggered on listing + HVAC/roof certs).
- Updated `data/municipal-watch-targets.json` across all 42 jurisdictions.

## [2026.12.3] - 2026-12-28

### Verified Municipal Sync (`askpeterlee.com` Parity)
- **City of Riverview:** Synced furnace certification rule (`licensed heating contractor must inspect the furnace and submit the certificate to the city`), `$200` initial / `$75` re-inspection (`+$50` utilities off, `$50` cancel), and 6-month buyer affidavit + city-set escrow wording.
- **City of Southgate:** Synced verified exterior-only `$200` inspection + `$60` re-inspection fee, 2-week scheduling / 5-business-day report timing, `$1,000` escrow + signed affidavit before closing, and Home Sales Inspector `734-258-7783` (removed stale `$60 vs $85` conflict wording).
- **City of Woodhaven:** Synced `$200` initial + `$40` per inspector re-inspection, furnace heat-exchanger test/certification if >2 years old, and buyer affidavit (notarized or witnessed by Building Department; no move-in until pass; 60 days from closing).

## [2026.12.2] - 2026-12-28

### Compliance & Data Accuracy Fixes
- **Broker Clearance Hold:** Temporarily removed populated Realcomp II Ltd. market rows from `data/metro-detroit-unsold-index-6mo-rolling.{csv,json}` and `README.md` (keeping schema and monthly import template intact) pending brokerage redistribution review; published city-level summaries remain on `askpeterlee.com/cities`.
- **License Scope:** Narrowed `LICENSE` (MIT) strictly to code, schemas, and automation scripts (`scripts/`, `.github/`), explicitly excluding third-party market statistics and municipal documents.
- **City of Riverview:** Corrected `furnace_cert_required` to `Y` per the City of Riverview Home Sale Checklist and removed inaccurate single-family rental reinspection comparison.
- **Fee Drift Workflow:** Added `capture_baseline` option to `.github/workflows/monthly-fee-drift.yml` to generate `data/municipal-snapshots.json` for month-over-month SHA-256 diffing.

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
