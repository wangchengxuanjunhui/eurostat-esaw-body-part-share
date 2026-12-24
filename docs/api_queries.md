# Eurostat API queries and retrieval log

Retrieved 24 December 2026 from the Eurostat dissemination API (JSON-stat 2.0):
`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>?<parameters>`

Common parameters in all requests: `format=JSON`, `lang=EN`.

## Dataset

- `hsw_mi06` — Accidents at work by part of body injured and severity (NACE Rev. 2 activity A, C-N); DOI 10.2908/HSW_MI06; data page reports last update 25 September 2026.
  - `nace_r2 = A_C-N` (the only activity aggregate in the table: agriculture, industry and construction excluding mining, and market services)
  - `unit = NR` (counts). `severity`: `TOTAL`, `D_GE4` (non-fatal accidents with at least four completed calendar days of absence), `FAT` (fatal accidents within one year).
  - `bodypart` categories: the eight injured body-part categories `BP1` (head), `BP2` (neck), `BP3` (back), `BP4` (torso and organs), `BP5` (upper extremities), `BP6` (lower extremities), `BP7` (whole body and multiple sites), `OTH` (other parts), plus `TOTAL` and `UNK`.
  - `time = 2008` through `2024` (17 years, as returned by the API); `freq = A` (annual).
  - Geography: the 31 two-letter country codes AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK, UK; aggregate codes (e.g. EU27_2020) excluded in the analysis.
  - No age or sex dimension exists in the table.

## Request 1 — main accident counts (cache: `hsw_mi06_NR_all.json`)

- Dataset: `hsw_mi06`
- Parameters: `unit=NR`, `severity=TOTAL&severity=D_GE4&severity=FAT`, `bodypart=BP1&...&bodypart=BP7&bodypart=OTH&bodypart=TOTAL&bodypart=UNK`, `nace_r2=A_C-N` (no explicit `geo` or `time` filter; all years and all geographies are returned and the 31 country codes are selected in the analysis).
- Used by: `code/stage1_bodypart_check.py` (metadata, coverage ratio, body-part shares, flags), and reused offline by `code/build_bodypart_panel.py` and `code/revise_v02_analysis.py`.
- Resulting dimensions: `freq=1`, `unit=1`, `bodypart=10`, `severity=3`, `nace_r2=1`, `geo=35`, `time=17` (17 years returned: 2008–2024).

## Flag handling

- Break-in-series (`b`) flags in the main NR query: 42 distinct country-years carry a `b` flag. The flagged country-level cell counts by year are 2011: 50, 2013: 30, 2014: 138, 2017: 60, 2019: 28, 2020: 840 (28 countries), 2022: 30 and 2023: 40. The 2020 flag affects 28 countries and is the largest single-year break.
- In the main sample, all country-years carrying a `b` flag are excluded (flag_b), together with country-years whose UNK share exceeds 20% of the total count and, for fatal accidents, country-years with fewer than 20 fatal accidents. Table S1 records the exclusion reason for every country-year.
- Sensitivity analyses report the main estimates with the `b`-flagged years retained or removed and list 2020 separately, because the 2020 break coincides with the COVID-19 pandemic year.

## Data-quality notes

- For fatal accidents the sum of the eight body-part categories covers a median 94.37% of the total count (IQR 79.49–100.00%), and the UNK share has a median 5.56% (Q3 20.41%). This is why the main fatal sample requires UNK ≤ 20% and a minimum of 20 fatal accidents.
- For non-fatal accidents the eight-category sum covers a median 99.46% of the total count and the UNK share has a median 0.54%.
- In 2024, three non-fatal country-years (CH, NL, NO) were excluded from the main non-fatal sample because their UNK share exceeded 20%. Fifteen fatal country-years were excluded from the main fatal sample: nine because UNK exceeded 20%, six because fewer than 20 fatal accidents were recorded, and one country-year (EE) met both criteria.
