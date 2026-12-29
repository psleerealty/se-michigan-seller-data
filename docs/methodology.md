# Methodology & Verification Standards

**Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · [askpeterlee.com](https://askpeterlee.com/)**

## 1. Municipal Point-of-Sale (POS) & Final Water Reading Matrix

### Scope
This dataset covers **18 Southeast Michigan residential markets** spanning **20 distinct municipal jurisdictions**:

- **Downriver (9):** Allen Park, Brownstown Charter Township, Grosse Ile Township, Riverview, Southgate, Taylor, Trenton, Woodhaven, Wyandotte.
- **I-275 Corridor (7 markets / 9 jurisdictions):** Canton Charter Township, Farmington Hills, Livonia, City of Northville, Northville Charter Township, Novi, City of Plymouth, Plymouth Charter Township, Westland.
- **Woodward & Troy (1):** Troy.
- **Inner Suburbs / Other (1):** Dearborn.

Northville and Plymouth are represented as two municipal rows each because the City and Charter Township administer utility billing and permitting separately, and mailing addresses alone do not identify the taxing or water-billing authority.

### Verification Protocol
- Every record is verified directly against official municipal websites (`.gov`, `.org`, `.us`, or official city domains) and published fee schedules or ordinances.
- Where a municipality does not publish a fee or step online (for example, Grosse Ile Township final water reading procedures), the dataset explicitly states that the value is not posted online or was verified directly with the municipal office. **No fee or requirement is ever estimated or fabricated.**
- Each row records `verified_date` in ISO `YYYY-MM-DD` format.
- Monthly drift monitoring (`scripts/check_fee_drift.py` and `.github/workflows/monthly-fee-drift.yml`) tracks official URLs and fee PDFs against `data/municipal-snapshots.json`, prioritizing Southgate (`$200` initial / `$60` re-inspection), Woodhaven (`$200` initial / `$40` per inspector re-inspection & PDF forms), and Westland (Chapter 46 Master Fee Schedule). Note: Wyandotte and Northville Charter Township return `HTTP 403` to automated clients and are checked manually / via live search.

## 2. Metro Detroit Unsold Index (Rolling 6-Month Window)

### Granularity & Zero-PII Rule
- **City-level aggregated totals only.** No street addresses, parcel numbers, MLS listing numbers, individual sale prices, seller names, or agent names are collected or published.
- **Source:** Aggregate city-level statistics derived from **Realcomp II Ltd.** data.

### Metric Definitions
- `rolling_6mo_window`: Six-month inclusive period (e.g., `2026-06 to 2026-11`).
- `total_closed`: Total single-family residential homes closed in the city during the rolling 6-month window.
- `pct_sold_le_14d`: Share of properties exiting the market in the window that went under contract/sold within 14 days or fewer.
- `pct_sold_gt_14d`: Share of properties exiting the market in the window that sold after more than 14 days.
- `pct_came_off_unsold`: Share of properties exiting the market in the window that expired, were withdrawn, or were cancelled without selling and had not returned to the market.
- `median_dom_sold`: Median days on market among homes that sold in the rolling 6-month window.
- `median_dom_unsold`: Median days on market accumulated by homes that came off the market unsold.

Each property exiting the market in the window is counted **once** by its terminal outcome. Homes still active on the market are excluded until they close or come off.

## 3. Michigan Legal & Closing Disclaimers

- **Michigan Property Tax Proration:** Property tax proration in Michigan is **negotiable by contract** between buyer and seller. It is not governed by a single fixed statutory rule; local county customs (such as paid-in-advance vs. paid-in-arrears proration methods) serve only as common negotiation baselines unless written into the purchase agreement.
- **No Guarantees:** Historical aggregate market statistics describe past city-level activity and do not guarantee future sale price, days on market, or closing outcomes for any individual property.

## 4. Realcomp II Ltd. Copyright & Attribution

> Market data: Realcomp II Ltd. Figures are aggregate city-level statistics for June through November 2026 and describe the market, not any individual property or transaction. All information herein has not been verified and is not guaranteed. Copyright 2026 Realcomp. All rights reserved.

---

**Compiled by Peter S. Lee, REALTOR® (MI License 6501416319) · [askpeterlee.com](https://askpeterlee.com/)**
