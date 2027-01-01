# Southeast Michigan Home Seller Reference Data (`se-michigan-seller-data`)

**Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · [askpeterlee.com](https://askpeterlee.com/)**

A public, versioned, machine-readable dataset for Southeast Michigan residential home sellers covering:

1. **Municipal Point-of-Sale (POS) Inspection & Final Water Reading Matrix** (`data/municipal-pos-water-matrix.csv` & `.json`) — **38 Southeast Michigan markets across 42 municipal jurisdictions** (**19 POS-required, 23 non-POS**; City and Township split for Northville, Plymouth, Bloomfield Hills/Township, and Belleville/Van Buren Township).
2. **Metro Detroit Unsold Index — Rolling 6-Month City-Level Aggregate** (`data/metro-detroit-unsold-index-6mo-rolling.csv` & `.json`) — city-level residential outcome totals derived from **Realcomp II Ltd.** data (zero addresses, individual listings, or personal names).

> **Current Dataset Version:** `2027.01.1` · **Last Municipal Verification:** `2026-12-31` · **Realcomp Dataset Status:** Schema & import pipeline ready (populated rows held pending brokerage redistribution clearance)

---

## Canonical Guides on askpeterlee.com

- **Seller Hub:** [askpeterlee.com](https://askpeterlee.com/)
- **City-by-City Seller Pages:** [askpeterlee.com/cities](https://askpeterlee.com/cities)
- **Which Metro Detroit Cities Inspect Before You Sell:** [askpeterlee.com/guides/which-cities-inspect-before-you-sell](https://askpeterlee.com/guides/which-cities-inspect-before-you-sell)
- **Final Water Reading by City:** [askpeterlee.com/guides/final-water-reading-by-city](https://askpeterlee.com/guides/final-water-reading-by-city)
- **Michigan Property Tax Reset Guide:** [askpeterlee.com/guides/property-tax-when-you-sell-and-buy-again](https://askpeterlee.com/guides/property-tax-when-you-sell-and-buy-again)

---

## Dataset 1: Municipal POS Inspection & Final Water Reading Matrix

Files: [`data/municipal-pos-water-matrix.csv`](data/municipal-pos-water-matrix.csv) · [`data/municipal-pos-water-matrix.json`](data/municipal-pos-water-matrix.json)

| Municipality | County | POS Required | POS Fee | Furnace Cert | Buyer Escrow / Affidavit | Final Water Notice & Fee | Official Source |
| --- | --- | :---: | --- | --- | --- | --- | --- |
| **City of Allen Park** | Wayne | **Y** | $175 (incl. 1 final) | Yes (licensed HVAC) | Yes (min $500 escrow, 10% non-refundable + affidavit) | Call 313-928-3393 ($20) | [Building](https://cityofallenpark.org/departments/building_and_engineering/residential_sales_inspection.php) · [Water](https://cityofallenpark.org/departments/department_of_public_service/how_to_faqs.php) |
| **City of Belleville** | Wayne | **Y** | Verify w/ Building Clerk | Yes (Belleville-reg. HVAC) | Yes (Temp C of O monthly fee + min $500 bond) | Call 734-697-9323 | [Building](https://bellevilleonthelake.com/departments/building-zoning/) · [Water](https://bellevilleonthelake.com/departments/public-services/water/) |
| **Charter Twp. of Van Buren** | Wayne | N | $0 | No | N/A | Call 734-699-8925 (Mon–Thu, closed Fri) | [Building](https://vbtmi.gov/how_do_i/schedule_an_inspection.php) · [Water](https://vbtmi.gov/departments/water___sewer/index.php) |
| **City of Berkley** | Oakland | N | $0 | No | N/A | Inside meter self-read (call or photo to `publicworks@berkleymi.gov`) | [Water](https://www.berkleymi.gov/public-works/final-water-bills) |
| **City of Birmingham** | Oakland | N | $0 | No | N/A | >=24 hrs, 248-530-1830 ($0; **$150 same-day rush fee**) | [Building](https://www.bhamgov.org/about_birmingham/city_departments/building_department/index.php) · [Water](https://www.bhamgov.org/about_birmingham/city_departments/treasurer_s_office/water___sewer_billing.php) |
| **Bloomfield Charter Twp.** | Oakland | N | $0 | No | N/A | >=24 hrs email form (`water_dept@bloomfieldtwp.org`) | [Building](https://www.bloomfieldtwp.org/resources/forms/building-division/) · [Water](https://www.bloomfieldtwp.org/publicworks/water-and-sewer/faqs/) |
| **City of Bloomfield Hills** | Oakland | N | $0 | No | N/A | Oakland County WRC (`wrcstatus@oaklandcountymi.gov`, $0); many private wells | [Code](https://bloomfieldhills.gov/170/Code-Enforcement) · [County WRC](https://www.oaklandcountymi.gov/government/water-resources-commissioner/drinking-water/community-info/bloomfield-hills) |
| **Charter Twp. of Brownstown** | Wayne | N | $0 | No | N/A | Appt. 734-675-4000 ($20; $35 missed) | [Building](https://www.brownstown-mi.org/government/township_departments/community_services/forms___permits.php) · [Water](https://www.brownstown-mi.org/government/township_departments/public_works/water_sewer_rates___fees.php) |
| **Charter Twp. of Canton** | Wayne | N | $0 | No | N/A | >=48 hrs, 734-394-5240 ($20) | [Water](https://www.cantonmi.gov/301/Meter-Readings) |
| **City of Clawson** | Oakland | N | $0 | No | N/A | >=1 week, 248-288-3222 (closed Fridays) | [Permits PDF](https://cms3.revize.com/revize/clawsonnew/your_government/building_and_planning/docs/Clawson_Guide_to_Permits_06-07-2022.pdf) · [Resident Guide](https://cms3.revize.com/revize/clawsonnew/communications/downloads/docs/Clawson-Resident-Guide-(08-2024-Revised).pdf) |
| **City of Dearborn** | Wayne | **Y** | $225 ($75 failed reinspect) | Yes (HVAC + CO check) | Yes ($350 non-refundable Compliance Agreement) | Call 311 / 313-943-2150 | [Building](https://dearborn.gov/residents/home-property/selling-or-buying-home/selling-home) · [Water](https://dearborn.gov/residents/public-works-utilities/water) |
| **City of Dearborn Heights** | Wayne | **Y** | Verify on App PDF | Verify on Sale Packet | Yes (buyer repair assumption available) | Call 313-791-3450 (Mon–Thu) | [Building](https://www.dearbornheightsmi.gov/303/Building-Department) · [Water](https://dearbornheightsmi.gov/416/Water-Billing) |
| **City of Farmington Hills** | Oakland | N | $0 | No | N/A | No final read; Oakland County WRC (`wrcstatus@oaklandcountymi.gov`) | [County WRC](https://www.oaklandcountymi.gov/government/water-resources-commissioner/services/billing-services/billing-faqs) |
| **City of Ferndale** | Oakland | N | $0 | No | N/A | Call Water Billing 248-546-2374 ext. 117 | [Finance](https://www.ferndalemi.gov/government/finance) · [Water](https://ferndalemi.gov/resources/water) |
| **City of Flat Rock** | Wayne | **Y** | $200 (incl. 1 seller follow-up) | Verify checklist (Life Safety req.) | Yes (Temp C of O + affidavit + bond; $85 reinspect + $25 bond proc.; 3 mo) | Call 734-782-2470 (`DPS@FlatRockMI.org`) | [Building](https://www.flatrockmi.org/departments/building_and_safety/certificate_of_occupancy_for_resale.php) · [Water](https://flatrockmi.org/departments/department_of_public_services/payment_options_water_rates__fee_schedule.php) |
| **City of Garden City** | Wayne | **Y** | $200 (+$60 reinspect; verify PDF) | Yes (licensed HVAC + roof affidavit) | Yes (Conditional Temp C of O bond; no occupancy w/o C of O) | Call 734-793-1630 | [Building](https://www.gardencitymi.org/154/Building) · [Water FAQ](https://www.gardencitymi.org/faq.aspx) |
| **City of Gibraltar** | Wayne | **Y** | $225 (+$50 reinspect; 1 final incl.) | Yes (licensed HVAC clean/heat-exchanger, 5-yr) | Confirm w/ Building & Safety | Contact DPW / Water Billing | [Building](https://cityofgibraltarmi.gov/building-and-safety/) · [DPW](https://cityofgibraltarmi.gov/department-of-public-works/) |
| **Grosse Ile Township** | Wayne | N | $0 | No | N/A | >=1 day, 734-676-4422 ext. 227 ($0) | [Township](https://www.grosseile.com/) |
| **City of Lincoln Park** | Wayne | **Y** | $150 exterior (incl. 1 follow-up; $50 3rd) | No (exterior only) | Yes (as-is affidavit for Temp C of A; must have before closing) | Online Final Read form (313-386-1800) | [Building](https://www.citylp.com/206/Residential-Inspections-Prior-to-Sale) · [Water Form](https://www.citylp.com/FormCenter/Water-Accounts-6/Final-Read-for-Water-Account-47) |
| **City of Livonia** | Wayne | N | $0 | No | N/A | >=2 weeks (inside access possible), 734-466-2278 ($0) | [Water](https://livonia.gov/1711/Water-Sewer-Billing) |
| **City of Northville** | Wayne / Oakland | N | $0 | No | N/A | >=1 business day, online transfer form ($0) | [Water Form](https://www.cityofnorthvillemi.gov/FormCenter/Finance-6/Utility-Account-Transfer-Form-47) |
| **Northville Charter Twp.** | Wayne | N | $0 | No | N/A | Few days ahead, radio read, 248-348-5820 ($25) | [Water](https://www.twp.northville.mi.us/services/financial-services/water-and-sewer-financial-services/moving-request-a-final) |
| **City of Novi** | Oakland | N | $0 | No | N/A | >=1 week, 248-347-0440 or online form | [Water Form](https://cityofnovi.org/water/final-water-bill-request-form/) |
| **City of Plymouth** | Wayne | N | $0 | No | N/A | 1–2 days, 734-453-7737 ext. 0 ($0) | [Water](https://www.plymouthmi.gov/how_do_i/request/final_water_read) |
| **Plymouth Charter Twp.** | Wayne | N | $0 | No | N/A | >=48 hrs; self-read meter + cart photo form | [Water](https://www.plymouthtwp.org/government/departments/public_works/water_billing.php) |
| **Charter Twp. of Redford** | Wayne | N | $0 | No | N/A | Call Water Billing 313-387-2670 | [Building](https://www.redfordtwp.gov/252/Building-Safety) · [Water](https://www.redfordtwp.gov/226/Water-Payments) |
| **City of Riverview** | Wayne | **Y** | $200 (+$75 reinspect) | Yes (licensed HVAC cert to city) | Yes (affidavit + city-set escrow; 6 mo) | 1 day ahead, DPW 734-281-4270 ($0) | [Building](https://www.cityofriverview.com/departments/building_and_engineering/index.php) · [Water](https://www.cityofriverview.com/departments/public_works/water_maintenance.php) |
| **City of Rochester** | Oakland | N | $0 | No | N/A | Call Water Clerk 248-733-3700 before move-out | [Building](https://www.rochestermi.org/141/Building-Department) · [Water](https://rochestermi.org/160/Requested-Final-Bills) |
| **City of Rochester Hills** | Oakland | N | $0 | No | N/A | Call Accounting / Water Billing 248-656-4600 | [Rates PDF](https://cms9files.revize.com/rochesterhillsmi/Fiscal/Water_and_Sewer_Rates.pdf) |
| **City of Rockwood** | Wayne | **Y** | Not posted online (734-379-9496) | Verify w/ Building & Safety | Yes (Buyer's Affidavit to Assume Violations form) | Call 734-379-9496 | [Building](https://www.rockwoodmi.org/building-and-safety) · [City](https://www.rockwoodmi.org/) |
| **City of Romulus** | Wayne | **Y** | Verify 2025–26 Fee Schedule PDF | Verify C of O packet | Yes (as-is buyer bond / assumption procedure) | Call Water Billing 734-942-7500 | [Building](https://www.romulusgov.com/197/Building-Safety) · [City](https://www.romulusgov.com/) |
| **City of Royal Oak** | Oakland | N | $0 | No | N/A | Online self-read w/ inside + outside meter photos ($0; $50 missed city appt) | [Building](https://www.romi.gov/176/Building-Inspection) · [Water](https://romi.gov/311/Water-Billing) |
| **City of Southfield** | Oakland | **Y*** | $190 ($40 app + $50 C/O + $100 insp.; incl. 1 follow-up) | Verify latest POS Packet PDF | Confirm on latest POS Packet (248-796-4100) | Call Water Dept 248-796-4850 (Mon–Fri) | [Building](https://www.cityofsouthfield.com/departments/building-department) · [Water](https://www.cityofsouthfield.com/departments/public-works/water-sewer/water-billing) |
| **City of Southgate** | Wayne | **Y** | $200 exterior (+$60 reinspect) | No (exterior only) | Yes ($1,000 escrow + signed affidavit before closing) | Call 734-258-3074 | [Home Sales](https://www.southgatemi.gov/departments/home_sales.php) · [Water](https://www.southgatemi.gov/departments/water/index.php) |
| **City of Taylor** | Wayne | **Y** | $200 (incl. 1st & 2nd) | No (city inspects) | Partial ($75 Closing Cert; no escrow; no move-in until C/O) | Few days ahead, 734-287-6550 ($20) | [Building](https://www.cityoftaylor.com/FormCenter/Building-Department-Forms-11/Building-Department-ReOccupancy-Inspecti-64) · [Water](https://www.cityoftaylor.com/faq.aspx?TID=21) |
| **City of Trenton** | Wayne | **Y** | $210 (incl. 1 reinspect) | Yes (heat-exchanger test) | Yes (notarized buyer affidavit) | Before move-in, Treasurer 734-675-6510 | [Building](https://www.trentonmi.org/1045/Sale-of-Home---Inspection-Upon-Transfer-) · [Water PDF](https://www.trentonmi.org/DocumentCenter/View/4573/Closing-Instructions-for-Final-Utility-Billl-040825) |
| **City of Troy** | Oakland | N* | $0 (open violation blocks sale) | No | Conditional (notarized buyer statement if open violation) | >=1 business day online self-read form (cash/check) | [Building](https://troymi.gov/departments/building_inspections/index.php) |
| **City of Wayne** | Wayne | **Y** | Verify PDF (+$60 2nd+ reinspect/no-show) | Yes (furnace safety cert + roof letter) | Yes (Buyer Assumption Letter + $70 Non-Occupancy C of C) | Online Final Water Read Form (734-722-2000) | [Building](https://www.cityofwayne.com/171/Building-Engineering) · [Water](https://www.cityofwayne.com/214/Water-Billing) |
| **Charter Twp. of West Bloomfield** | Oakland | N | $0 | No | N/A | Call Water & Sewer Utilities 248-451-4832 | [Water Rates PDF](https://cms4files1.revize.com/westbloomfieldtwp/Water%20and%20Sewer/2025-2026%20Customer%20Rates%20Water%20Sewer.pdf) |
| **City of Westland** | Wayne | **Y** | $250 | Yes (Westland-reg. HVAC + chimney if fireplace) | Yes ($80 Approval Letter to Close*; 90 days) | Call 734-467-3175 | [Building](https://www.cityofwestland.com/550/Buying-or-Selling-a-Home) · [Water](https://www.cityofwestland.com/346/Water-Billing) |
| **City of Woodhaven** | Wayne | **Y** | $200 (+$40/inspector reinspect) | Yes (if >2 yrs old, heat-exchanger test/cert) | Yes (affidavit notarized or witnessed by Building Dept; no move-in until pass; 60 days from closing) | Call 734-675-4908 | [Forms](https://www.woodhavenmi.org/departments/building_and_ordinance_enforcement/downloadable_forms.php) · [Water](https://www.woodhavenmi.org/departments/water_and_sewer/water_department.php) |
| **City of Wyandotte** | Wayne | **Y** | $200 | Heating checklist | Yes (escrow or notarized affidavit; 6 mo) | Online Stop/Disconnect form (water + electric) | [Building](https://www.wyandottemi.gov/747/Upon-Sale-Inspections) · [Utility Form](https://www.wyandottemi.gov/FormCenter/Encrypted-Forms-10/StopDisconnect-Service-57) |

*\*Municipal Verification Notes (verified 2026-12-31):*
- **Southfield (Priority Watch #4 — New 2026 Ordinance):** Southfield City Council approved residential Point-of-Sale **Ordinance #1835** in April 2026 (`$190` total = `$40` application + `$50` Certificate of Occupancy + `$100` building inspection; includes 1 seller follow-up; scheduled within 14 days of payment; C of O required before buyer occupancy; Building & Safety `248-796-4100`). Because City Council reviewed wording clarifications in late 2026, sellers should confirm the latest Point of Sale Packet PDF directly with Southfield Building & Safety.
- **Southgate (Priority Watch #1):** Exterior-only inspection is `$200`, with `$60` per re-inspection; allow 2 weeks to schedule and 5 business days for the report (`734-258-7783`). Monthly monitor watches `home_sales.php` and linked PDFs for any changes.
- **Woodhaven (Priority Watch #2):** `$200` initial inspection plus `$40` per inspector for re-inspection; furnace heat-exchanger test/certification required if >2 years old; buyer affidavit may be notarized or witnessed by the Building Department (no move-in until repairs pass; 60 days from closing per city form).
- **Westland (Priority Watch #3):** Official webpage and Chapter 46 Master Fee Schedule (Supp. 66, June 18, 2026) list the Approval Letter to Close at **$80.00** (up from $40.00).
- **Jurisdiction Splits:** Mailing addresses alone do not identify POS or water authority. **City of Belleville** requires POS C of O while **Charter Twp. of Van Buren** does not; **City of Bloomfield Hills** uses Oakland County WRC (no final read; many private wells) while **Bloomfield Charter Twp.** uses a 24-hour email request form; **Northville** and **Plymouth** also split City vs. Township water billing.

---

## Dataset 2: Metro Detroit Unsold Index (Schema & Monthly Import Pipeline)

Files: [`data/metro-detroit-unsold-index-6mo-rolling.csv`](data/metro-detroit-unsold-index-6mo-rolling.csv) · [`data/metro-detroit-unsold-index-6mo-rolling.json`](data/metro-detroit-unsold-index-6mo-rolling.json) · [`data/schema/metro-detroit-unsold-index.schema.json`](data/schema/metro-detroit-unsold-index.schema.json)

> **Status:** Schema, PII-guarded validation pipeline, and monthly import template ([`templates/monthly-realcomp-import-template.csv`](templates/monthly-realcomp-import-template.csv)) are live. Populated city-level Realcomp II Ltd. aggregate rows are temporarily held off this public repository pending brokerage redistribution clearance. Published city-level market summaries are available directly on [askpeterlee.com/cities](https://askpeterlee.com/cities).

---

## Methodology, Licensing & Compliance Notes

See [`docs/methodology.md`](docs/methodology.md) and [`ATTRIBUTION.md`](ATTRIBUTION.md) for full details.

- **License Scope:** The MIT License in [`LICENSE`](LICENSE) applies **solely to code, validation scripts, and GitHub Actions workflows** (`scripts/`, `.github/`). It does **not** grant commercial or redistribution rights over third-party market statistics, Realcomp II Ltd. data, or municipal government documents.
- **Aggregation & Privacy:** All market schemas are strictly city-level aggregate totals. No property addresses, MLS listing numbers, parcel IDs, homeowner names, or agent names are included.
- **Michigan Property Tax Proration:** Property tax proration in Michigan is **negotiable by contract** between buyer and seller (not a fixed statutory rule). Always review the purchase agreement and consult your title company or real estate attorney.
- **Automated Municipal Drift Monitoring:** [`scripts/check_fee_drift.py`](scripts/check_fee_drift.py) and [`.github/workflows/monthly-fee-drift.yml`](.github/workflows/monthly-fee-drift.yml) monitor official URLs and fee PDFs across all 42 jurisdictions on the 1st of every month. Municipalities blocking automated HTTP clients (`HTTP 403`: Wyandotte, Northville Charter Township, and Romulus) are verified manually / via live search.

---

## Realcomp II Ltd. Attribution

> Market data: Realcomp II Ltd. City-level aggregate figures describe the market, not any individual property or transaction. All information herein has not been verified and is not guaranteed. Copyright 2026 Realcomp. All rights reserved.

---

**Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · [askpeterlee.com](https://askpeterlee.com/)**  
The Saward Team · eXp Realty · 3277 West Rd, Trenton, MI 48183
