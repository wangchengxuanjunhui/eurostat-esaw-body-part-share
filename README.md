# eurostat-esaw-body-part-share

Analysis code and derived results for a descriptive ecological analysis of the injured body-part composition of recorded fatal and non-fatal occupational injuries in 31 European countries, 2008–2024, using public Eurostat European Statistics on Accidents at Work (ESAW) data.

## Study summary

- Data: Eurostat table "Accidents at work by part of body injured and severity" (`hsw_mi06`; DOI `10.2908/HSW_MI06`; last updated 25 September 2026; retrieved from the Eurostat dissemination API, JSON-stat 2.0, on 24 December 2026), `unit = NR`, `nace_r2 = A_C-N` (the only activity aggregate in the table), `severity = TOTAL`, `D_GE4` (non-fatal accidents with at least four completed calendar days of absence) and `FAT` (fatal accidents within one year). The body-part dimension has 10 categories: the eight injured body-part categories BP1 (head), BP2 (neck), BP3 (back), BP4 (torso and organs), BP5 (upper extremities), BP6 (lower extremities), BP7 (whole body and multiple sites) and OTH (other parts), plus TOTAL and UNK (not specified). The table has no age or sex dimension.
- Period and sample: 31 two-letter country codes (AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK), 2008–2024, 527 potential country-year cells. Of 516 non-fatal (`D_GE4`) and 513 fatal (`FAT`) country-years reporting a total count, 508 and 501 had a positive sum of the eight body-part categories. The main sample required an unknown (UNK) share of at most 20% of the total count and no break-in-series (`b`) flag; fatal country-years additionally required at least 20 fatal accidents. This gave 437 non-fatal country-years from 31 countries (2024: 27 countries) and 276 fatal country-years from 27 countries (2024: 14 countries). Of the valid country-years, 71 non-fatal (29 countries) and 225 fatal (31 countries) were not in the main sample.
- Measures: each body-part share was computed as the count of the category divided by the sum of the eight body-part categories (primary denominator, excluding OTH and UNK), with the total count (including all categories) as a secondary denominator; the UNK share of the total, the coverage ratio (eight-category sum / total) and the `b` flag are stored for every country-year. Table S1 holds all 527 country-years × 72 columns (counts, shares under both denominators, UNK share, coverage, flags, inclusion status and exclusion reason).
- Main results: in 2024, median non-fatal (`D_GE4`) shares were 43.96% for upper extremities (IQR 39.83–45.59; country-cluster bootstrap 95% CI 40.54–45.40), 30.83% for lower extremities and 8.19% for the head; median fatal (`FAT`) shares were 49.84% for multiple sites (CI 40.87–60.00), 23.47% for the head and 13.39% for the trunk. With the total denominator the 2024 fatal shares were 47.93% for multiple sites, 23.29% for the head and 12.81% for the trunk; non-fatal upper extremity 43.30%. In 254 within-country-year pairs (25 countries), fatal shares exceeded non-fatal shares by a median 41.07 percentage points for multiple sites (CI 38.22–48.07; 247 of 254 pairs), 17.39 for the head and 11.12 for the trunk, and were lower by 43.33 for upper extremities and 28.68 for lower extremities. Between 2015 and 2024 the non-fatal lower-extremity share rose by a median 1.53 percentage points in 24 of 27 paired countries (CI 1.02–2.35; Wilcoxon p = 0.0003), while the upper-extremity share fell by 1.15 points (p = 0.0345). For fatal accidents the multiple-sites share rose by 5.46 points (n = 14; CI −1.04–11.27; median-difference permutation p = 0.0564). The EU-27 fatal UNK share in 2024 was 25.93% (785/3,027) and the EU-27 fatal multiple-sites share was 44.36% with the eight-category denominator against 32.87% with the total denominator. Threshold, break-flag, 2020 and denominator sensitivity checks did not change the direction of the main contrasts.
- Interpretation: the analysis is descriptive and ecological, based on country-year aggregates of recorded accidents. Break-in-series flags, the unknown body-part share and small fatal counts are reported as data-quality constraints. No causal claims and no individual-level inference are made.

## Repository contents

- `code/stage1_bodypart_check.py` — stage-1 Eurostat API retrieval and metadata/coverage checks for `hsw_mi06`; writes `data_cache/hsw_mi06_NR_all.json` and `results/stage1_bodypart_check.json`.
- `code/build_bodypart_panel.py` — builds the country-year panel from the stage-1 cache and runs the stage-2 main analyses; writes `results/bodypart_panel.csv` and `results/results_stage2.json`.
- `code/revise_v02_analysis.py` — v0.2 revision analyses addressing the adversarial review: full country-year table S1, country-cluster bootstrap, pair-preserving bootstrap, country-level paired tests and exclusion accounting; writes `results/Table_S1_country_year_full.csv` and `results/results_v02_revision.json`.
- `code/add_total_denominator_checks.py` — total-denominator sensitivity analyses for the v0.2 manuscript; writes `results/additional_total_denominator.json`.
- `code/make_figures.py` — Figures 1–4 (600 dpi PNG/TIF) and `figures/figure_sources.json`.
- `code/check_numbers_v02.py` — assertions confirming manuscript v0.2 numbers against the stage-2 results, revision results and Table S1.
- `results/` — stage-1 metadata/coverage JSON, country-year panel, stage-2 and v0.2 revision results JSON, total-denominator checks JSON and Table S1.
- `figures/` — Figures 1–4 (600 dpi PNG), figure captions and `figure_sources.json`.
- `docs/` — API query log (`api_queries.md`), stage-1 pre-check and feasibility/search briefs, data dictionary, analysis plan, results summary, v0.2 revision notes, adversarial self-review (v0.1), numbers traceability, verified references, gate checks (v0.2), STROBE checklist (v0.2).
- `data_cache/` — raw Eurostat JSON-stat response used by stages 1–2.
- `manuscript/Manuscript_draft_v0.2.md` — manuscript draft v0.2 (Industrial Health format).

## Reproducing

1. Run `python code/stage1_bodypart_check.py` to retrieve the Eurostat table from the dissemination API (or use the cached JSON-stat file in `data_cache/`).
2. Run `python code/build_bodypart_panel.py` to rebuild the country-year panel and `results_stage2.json`.
3. Run `python code/revise_v02_analysis.py`, `python code/add_total_denominator_checks.py`, `python code/make_figures.py` and `python code/check_numbers_v02.py`.

Stage 2 and later scripts read the stage-1 cache from the original project directory layout (`阶段1-Eurostat伤害部位/_cache`); adjust the path constant at the top of a script if you clone the repository elsewhere. The bootstrap uses 2,000 resamples (seed 20261223) and the permutation tests 20,000 resamples.

## Data availability

Eurostat table `hsw_mi06` is publicly available from the Eurostat Data Browser (https://ec.europa.eu/eurostat/databrowser/) and the Eurostat dissemination API; exact request parameters, dataset identifier and retrieved date are recorded in `docs/api_queries.md`. This repository contains aggregate derived data, analysis code, results, figures and documentation only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968.
