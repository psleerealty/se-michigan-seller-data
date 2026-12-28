# Southeast Michigan Home Seller Reference Data (`se-michigan-seller-data`)

**Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · [askpeterlee.com](https://askpeterlee.com/)**

A public, versioned, machine-readable dataset for Southeast Michigan residential home sellers covering:

1. **Municipal Point-of-Sale (POS) Inspection & Final Water Reading Matrix** (`data/municipal-pos-water-matrix.csv` & `.json`) — 18 Southeast Michigan markets across **20 municipal jurisdictions** (City and Township split for Northville and Plymouth).
2. **Metro Detroit Unsold Index — Rolling 6-Month City-Level Aggregate** (`data/metro-detroit-unsold-index-6mo-rolling.csv` & `.json`) — city-level residential outcome totals derived from **Realcomp II Ltd.** data (zero addresses, individual listings, or personal names).

> **Current Dataset Version:** `2026.12.1` · **Last Municipal Verification:** `2026-12-27` · **Current Market Window:** `2026-06 to 2026-11`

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
| **Charter Twp. of Brownstown** | Wayne | N | $0 | No | N/A | Appt. 734-675-4000 ($20; $35 missed) | [Building](https://www.brownstown-mi.org/government/township_departments/community_services/forms___permits.php) · [Water](https://www.brownstown-mi.org/government/township_departments/public_works/water_sewer_rates___fees.php) |
| **Charter Twp. of Canton** | Wayne | N | $0 | No | N/A | >=48 hrs, 734-394-5240 ($20) | [Water](https://www.cantonmi.gov/301/Meter-Readings) |
| **City of Dearborn** | Wayne | **Y** | $225 ($75 failed reinspect) | Yes (HVAC + CO check) | Yes ($350 non-refundable Compliance Agreement) | Call 311 / 313-943-2150 | [Building](https://dearborn.gov/residents/home-property/selling-or-buying-home/selling-home) · [Water](https://dearborn.gov/residents/public-works-utilities/water) |
| **City of Farmington Hills** | Oakland | N | $0 | No | N/A | No final read; Oakland County WRC (`wrcstatus@oaklandcountymi.gov`) | [County WRC](https://www.oaklandcountymi.gov/government/water-resources-commissioner/services/billing-services/billing-faqs) |
| **Grosse Ile Township** | Wayne | N | $0 | No | N/A | >=1 day, 734-676-4422 ext. 227 ($0) | [Township](https://www.grosseile.com/) |
| **City of Livonia** | Wayne | N | $0 | No | N/A | >=2 weeks (inside access possible), 734-466-2278 ($0) | [Water](https://livonia.gov/1711/Water-Sewer-Billing) |
| **City of Northville** | Wayne / Oakland | N | $0 | No | N/A | >=1 business day, online transfer form ($0) | [Water Form](https://www.cityofnorthvillemi.gov/FormCenter/Finance-6/Utility-Account-Transfer-Form-47) |
| **Northville Charter Twp.** | Wayne | N | $0 | No | N/A | Few days ahead, radio read, 248-348-5820 ($25) | [Water](https://www.twp.northville.mi.us/services/financial-services/water-and-sewer-financial-services/moving-request-a-final) |
| **City of Novi** | Oakland | N | $0 | No | N/A | >=1 week, 248-347-0440 or online form | [Water Form](https://cityofnovi.org/water/final-water-bill-request-form/) |
| **City of Plymouth** | Wayne | N | $0 | No | N/A | 1–2 days, 734-453-7737 ext. 0 ($0) | [Water](https://www.plymouthmi.gov/how_do_i/request/final_water_read) |
| **Plymouth Charter Twp.** | Wayne | N | $0 | No | N/A | >=48 hrs; self-read meter + cart photo form | [Water](https://www.plymouthtwp.org/government/departments/public_works/water_billing.php) |
| **City of Riverview** | Wayne | **Y** | $200 (+$75 sale reinspect) | No (confirm if cited) | Yes (affidavit + city-set escrow; 6 mo) | 1 day ahead, DPW 734-281-4270 ($0) | [Building](https://www.cityofriverview.com/departments/building_and_engineering/index.php) · [Water](https://www.cityofriverview.com/departments/public_works/water_maintenance.php) |
| **City of Southgate** | Wayne | **Y** | $200 exterior (+$60 webpage*) | No (exterior only) | Yes ($1,000 escrow + affidavit before closing) | Call 734-258-3074 | [Home Sales](https://www.southgatemi.gov/departments/home_sales.php) · [Water](https://www.southgatemi.gov/departments/water/index.php) |
| **City of Taylor** | Wayne | **Y** | $200 (incl. 1st & 2nd) | No (city inspects) | Partial ($75 Closing Cert; no escrow; no move-in until C/O) | Few days ahead, 734-287-6550 ($20) | [Building](https://www.cityoftaylor.com/FormCenter/Building-Department-Forms-11/Building-Department-ReOccupancy-Inspecti-64) · [Water](https://www.cityoftaylor.com/faq.aspx?TID=21) |
| **City of Trenton** | Wayne | **Y** | $210 (incl. 1 reinspect) | Yes (heat-exchanger test) | Yes (notarized buyer affidavit) | Before move-in, Treasurer 734-675-6510 | [Building](https://www.trentonmi.org/1045/Sale-of-Home---Inspection-Upon-Transfer-) · [Water PDF](https://www.trentonmi.org/DocumentCenter/View/4573/Closing-Instructions-for-Final-Utility-Billl-040825) |
| **City of Troy** | Oakland | N* | $0 (open violation blocks sale) | No | Conditional (notarized buyer statement if open violation) | >=1 business day online self-read form (cash/check) | [Building](https://troymi.gov/departments/building_inspections/index.php) |
| **City of Westland** | Wayne | **Y** | $250 | Yes (Westland-reg. HVAC + chimney if fireplace) | Yes ($80 Approval Letter to Close*; 90 days) | Call 734-467-3175 | [Building](https://www.cityofwestland.com/550/Buying-or-Selling-a-Home) · [Water](https://www.cityofwestland.com/346/Water-Billing) |
| **City of Woodhaven** | Wayne | **Y** | $200* | Verify latest PDF | Yes (notarized Buyer's Affidavit; no move-in until pass) | Call 734-675-4908 | [Forms](https://www.woodhavenmi.org/departments/building_and_ordinance_enforcement/downloadable_forms.php) · [Water](https://www.woodhavenmi.org/departments/water_and_sewer/water_department.php) |
| **City of Wyandotte** | Wayne | **Y** | $200 | Heating checklist | Yes (escrow or notarized affidavit; 6 mo) | Online Stop/Disconnect form (water + electric) | [Building](https://www.wyandottemi.gov/747/Upon-Sale-Inspections) · [Utility Form](https://www.wyandottemi.gov/FormCenter/Encrypted-Forms-10/StopDisconnect-Service-57) |

*\*Active Municipal Fee Drift Notes (verified 2026-12-27):*
- **Southgate (Watch Priority #1):** Official Home Sales webpage (`home_sales.php`) states `$60` per additional inspection (eff. June 1, 2024), while the city's 2024–25 fee schedule lists `$85` reinspections. Confirm current rate with the Home Sales Inspector (`734-258-7783`); our monthly monitor tracks both the webpage and linked PDFs.
- **Woodhaven (Watch Priority #2):** Monthly monitor tracks the Building & Ordinance Enforcement Document Center for any changes to the `Fee Schedule` or `Home Resale Inspection Form` PDFs.
- **Westland (Drift Verified 2026-12-27):** Official webpage and Chapter 46 Master Fee Schedule (Supp. 66, June 18, 2026) list the Approval Letter to Close at **$80.00** (up from $40.00).

---

## Dataset 2: Metro Detroit Unsold Index (Rolling 6-Month City-Level Aggregate)

Files: [`data/metro-detroit-unsold-index-6mo-rolling.csv`](data/metro-detroit-unsold-index-6mo-rolling.csv) · [`data/metro-detroit-unsold-index-6mo-rolling.json`](data/metro-detroit-unsold-index-6mo-rolling.json)

Rolling 6-month window: **`2026-06 to 2026-11`** (city-level aggregated totals only; zero addresses, individual listings, or personal names).

| City | Region | Total Closed (6 mo) | Sold <=14d | Sold >14d | Came Off Unsold | Median DOM (Sold) | Median DOM (Unsold) | 6-Mo Median Sold Price |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Allen Park](https://askpeterlee.com/cities/allen-park) | Downriver | 175 | 57% | 30% | 13% | 8.0 | 62.0 | $235,000 |
| [Brownstown](https://askpeterlee.com/cities/brownstown) | Downriver | 149 | 57% | 33% | 10% | 10.0 | 40.0 | $350,000 |
| [Canton](https://askpeterlee.com/cities/canton) | I-275 Corridor | 371 | 49% | 34% | 17% | 10.0 | 54.0 | $465,000 |
| [Dearborn](https://askpeterlee.com/cities/dearborn) | Metro Detroit | 384 | 45% | 31% | 24% | 9.0 | 52.0 | $280,000 |
| [Farmington Hills](https://askpeterlee.com/cities/farmington-hills) | I-275 Corridor | 359 | 47% | 39% | 14% | 11.0 | 68.0 | $422,000 |
| [Grosse Ile](https://askpeterlee.com/cities/grosse-ile) | Downriver | 68 | 39% | 50% | 11% | 21.0 | 98.0 | $400,000 |
| [Livonia](https://askpeterlee.com/cities/livonia) | I-275 Corridor | 612 | 61% | 29% | 10% | 8.0 | 44.0 | $328,250 |
| [Northville](https://askpeterlee.com/cities/northville) | I-275 Corridor | 174 | 44% | 37% | 19% | 11.5 | 92.0 | $816,750 |
| [Novi](https://askpeterlee.com/cities/novi) | I-275 Corridor | 242 | 53% | 32% | 15% | 9.0 | 59.0 | $612,000 |
| [Plymouth](https://askpeterlee.com/cities/plymouth) | I-275 Corridor | 204 | 57% | 30% | 13% | 8.0 | 67.0 | $572,450 |
| [Riverview](https://askpeterlee.com/cities/riverview) | Downriver | 45 | 54% | 36% | 10% | 11.0 | 44.0 | $270,000 |
| [Southgate](https://askpeterlee.com/cities/southgate) | Downriver | 170 | 52% | 38% | 10% | 10.0 | 45.0 | $225,000 |
| [Taylor](https://askpeterlee.com/cities/taylor) | Downriver | 324 | 46% | 38% | 16% | 13.0 | 43.0 | $195,000 |
| [Trenton](https://askpeterlee.com/cities/trenton) | Downriver | 115 | 50% | 37% | 13% | 10.0 | 33.0 | $275,000 |
| [Troy](https://askpeterlee.com/cities/troy) | Woodward & Troy | 367 | 47% | 36% | 17% | 11.0 | 74.0 | $500,000 |
| [Westland](https://askpeterlee.com/cities/westland) | I-275 Corridor | 399 | 50% | 35% | 15% | 11.0 | 39.0 | $235,000 |
| [Woodhaven](https://askpeterlee.com/cities/woodhaven) | Downriver | 48 | 60% | 23% | 17% | 9.5 | 48.0 | $301,500 |
| [Wyandotte](https://askpeterlee.com/cities/wyandotte) | Downriver | 157 | 52% | 36% | 12% | 11.0 | 74.0 | $205,500 |

---

## Methodology & Compliance Notes

See [`docs/methodology.md`](docs/methodology.md) for full details.

- **Aggregation & Privacy:** All market metrics are strictly city-level aggregate totals. No property addresses, MLS listing numbers, parcel IDs, homeowner names, or agent names are included.
- **Terminal Outcome Accounting:** Each home exiting the market during the rolling 6-month window is counted once by its terminal status (sold in <=14 days, sold after 14 days, or came off the market unsold and had not returned). Listings still active are excluded.
- **Michigan Property Tax Proration:** Property tax proration in Michigan is **negotiable by contract** between buyer and seller (not a fixed statutory rule). Always review the purchase agreement and consult your title company or real estate attorney.
- **Monthly Updates:** Populate [`templates/monthly-realcomp-import-template.csv`](templates/monthly-realcomp-import-template.csv) with anonymized city-level totals and run `python3 scripts/update_unsold_index.py <import.csv> --version YYYY.MM.1` followed by `python3 scripts/validate_datasets.py`.
- **Automated Municipal Drift Monitoring:** [`scripts/check_fee_drift.py`](scripts/check_fee_drift.py) and [`.github/workflows/monthly-fee-drift.yml`](.github/workflows/monthly-fee-drift.yml) monitor all 20 jurisdictions' official URLs and fee PDFs on the 1st of every month.

---

## Realcomp II Ltd. Attribution

> Market data: Realcomp II Ltd. Figures are aggregate city-level statistics for June through November 2026 and describe the market, not any individual property or transaction. All information herein has not been verified and is not guaranteed. Copyright 2026 Realcomp. All rights reserved.

---

**Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · [askpeterlee.com](https://askpeterlee.com/)**  
The Saward Team · eXp Realty · 3277 West Rd, Trenton, MI 48183
