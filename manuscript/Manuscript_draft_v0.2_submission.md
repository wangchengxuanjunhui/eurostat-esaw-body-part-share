> **Submission version (v0.2).** Prepared for Industrial Health, 24 December 2026. Unstructured abstract (200 words), 6 keywords, Industrial Health section headings, numeric citations in order of first citation, 6 tables, 4 figure legends, 2 Industrial Health self-citations and supplementary Table S1. Descriptive ecological analysis of published aggregate statistics with country-level paired comparisons; no causal claims.

# Injury body-part composition of recorded non-fatal and fatal occupational accidents in 31 European countries, 2008–2024: a descriptive ecological analysis

**Running title:** BODY-PART COMPOSITION OF WORK ACCIDENTS

**Authors and affiliations:** Chengxuan WANG1)

1) School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Correspondence:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Telephone: +86 159 0521 3607; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

---

## Abstract

Information on how recorded occupational injuries are distributed by injured body part across European countries is limited. We analysed Eurostat European Statistics on Accidents at Work data (hsw_mi06; NACE A, C–N) for 31 countries, 2008–2024. Shares of eight body-part categories were calculated with the eight-category sum as denominator, and with the total count as a secondary denominator, in country-years with an unknown share of at most 20% and no break-in-series flag; fatal accidents also required at least 20 accidents. The main sample comprised 437 non-fatal country-years in 31 countries and 276 fatal country-years in 27 countries (2024: 27 and 14 countries). In 2024, median non-fatal shares were 43.96% for upper extremities, 30.83% for lower extremities and 8.19% for the head; fatal shares were 49.84% for multiple sites, 23.47% for the head and 13.39% for the trunk (47.93%, 23.29% and 12.81% with the total denominator). In 254 within-country-year pairs, fatal exceeded non-fatal shares by 41.07 percentage points for multiple sites and 17.39 for the head, and was lower by 43.33 for upper extremities. Between 2015 and 2024, the non-fatal lower-extremity share rose by 1.53 points in 24 of 27 paired countries (Wilcoxon p = 0.0003). Body-part composition differed markedly by severity.

**Key words:** Occupational injuries, Accidents at work, Body part, Severity, Cross-country comparison, Eurostat

---

## 1. INTRODUCTION

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. Information on which body regions are injured is recorded routinely in national surveillance systems and is directly relevant to prevention, rehabilitation and compensation, yet comparable cross-country descriptions of the injured body part are scarce.

National occupational injury statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents causing at least four completed calendar days of absence and fatal accidents, and includes the part of body injured according to a standard ten-category classification [2,3]. Eurostat publishes aggregate ESAW tables by body part and severity for 31 countries from 2008 onward [2]. The official Statistics Explained product on accidents at work by economic activity presents the body-part composition of non-fatal and fatal accidents at European Union level for 2023 [4]; it reports the upper extremities as the leading category among non-fatal accidents, but does not describe the distribution across countries, the dispersion between countries, changes over time, or the contrast between fatal and non-fatal composition within the same country-year.

Existing studies of injured body part come from single-country, sector or clinical settings. In Brunei Darussalam, a national study of non-fatal occupational accidents found the extremities to be the most common body part involved [5]. Among automobile repair workers, cuts were the chief injury reported [6]. In Iran, occupational upper-extremity injuries were associated with high disability scores and long lost workdays [7]. Analyses of ESAW data have profiled accident characteristics in construction sites [8], and Italian surveillance analyses have described occupational fatal injuries and the national systems built to analyse them [9,10]. Among teachers in Spain, neck, back and extremity injuries dominated the body-part distribution and differed by sex and age [11]. These studies describe single countries, sectors or clinical samples, while a cross-country description of the body-part composition of recorded fatal and non-fatal accidents in Europe has not been reported.

Measurement features of ESAW limit direct comparison of counts across countries. The reliability and validity of ESAW variable coding have been questioned [12], under-reporting of non-fatal injuries varies with employment conditions [13], and cross-country differences in accident rates have been related to economic and working conditions [14,15]. The unknown body-part share and small fatal accident counts in some countries also constrain what composition shares can be calculated.

The present study describes the body-part composition of recorded occupational injuries in 31 European countries during 2008–2024. It asked: (i) what share of recorded non-fatal and fatal accidents involved each body-part category in 2024; (ii) how the composition changed between 2015 and 2024 within countries; (iii) whether the fatal and non-fatal body-part profiles differed within the same country-year; and (iv) how the composition was sensitive to completeness thresholds, minimum fatal counts, break-in-series flags and the choice of denominator. The analysis is descriptive and ecological.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union: the dataset `hsw_mi06` (Accidents at work by part of body injured and severity; NACE Rev. 2 activity A, C–N; DOI 10.2908/HSW_MI06), last updated on September 25, 2026 [2]. Definitions and recording rules follow the ESAW summary methodology [3]. Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 24, 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes were excluded.

The queries used counts in `unit = NR`, the only available activity aggregate (`nace_r2 = A_C-N`), which covers agriculture, industry and construction (excluding mining) and market services, and three severity categories: total accidents (`TOTAL`), non-fatal accidents with at least four completed calendar days of absence (`D_GE4`) and fatal accidents (`FAT`). The body-part dimension has ten categories: head (BP1), neck (BP2), back (BP3), trunk and internal organs (BP4), upper extremities (BP5), lower extremities (BP6), whole body and multiple sites (BP7), other (OTH), total (`TOTAL`) and unknown body part (`UNK`). The dataset contains no age dimension and no sex dimension, so age and sex stratification was not possible.

For each body-part category $c$ among the eight categories (BP1–BP7 and OTH), the primary share was calculated with the eight-category sum as the denominator:

$$\text{Share}_{c} = \frac{N_{c}}{N_{\text{BP1}} + N_{\text{BP2}} + N_{\text{BP3}} + N_{\text{BP4}} + N_{\text{BP5}} + N_{\text{BP6}} + N_{\text{BP7}} + N_{\text{OTH}}}$$

A secondary share was calculated with the severity-specific total count (`TOTAL`, including unknown body part) as the denominator:

$$\text{Share}^{T}_{c} = \frac{N_{c}}{N_{\text{TOTAL}}}$$

Both denominators are reported side by side in the main tables; the total-denominator share retains the unknown counts in the denominator and therefore lowers every category share by the unknown fraction. Other indicators were the unknown body-part share (`UNK` divided by `TOTAL`), the coverage ratio (eight-category sum divided by `TOTAL`), the share of each body-part category within the same country-year, and the within-country-year difference between the FAT share and the D_GE4 share for each body-part category.

### 2.2 Sample construction and definitions

A country-year was considered valid for calculating composition shares when its eight-category sum was greater than zero. Country-years with a reported total but an eight-category sum of zero (all counts coded as unknown body part) were excluded from share calculations.

The main sample was restricted to valid country-years with an unknown body-part share of at most 0.20 and without break-in-series flags (`b`). The main sample for fatal accidents additionally required a minimum of 20 fatal accidents (eight-category sum) in the country-year. 2015 was selected as a reference year one decade before the latest available year, and 2015 and 2024 were used as the paired comparison years. Country-years with `b` flags and the year 2020 were reported separately, and alternative thresholds were examined as sensitivity analyses.

Table S1 lists all 527 country-years with counts, shares under both denominators, coverage ratio, unknown body-part share, break-in-series flag, main-sample indicators and the exclusion reason for each severity category.

### 2.3 Statistical analysis

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), with the number of country-years contributing (n). Annual medians were tabulated for 2008–2024. Countries with qualifying data in both 2015 and 2024 were compared as a paired set, and the median within-country difference, its quartiles and the number of countries with an increase or decrease were reported.

Within-country-year differences between the FAT share and the D_GE4 share were calculated for country-years in which both severity categories met the main-sample criteria, and the median difference, quartiles and the number of country-years with a higher FAT share were reported, pooled and for 2024. Percentile 95% confidence intervals (CIs) for medians and median differences were obtained by a country-cluster nonparametric bootstrap: countries were resampled with replacement (2,000 replicates, seed 20261223) and all country-years of a resampled country entered together. For the paired 2015–2024 comparison, both years of a resampled country entered as a pair; for the within-country-year FAT−D_GE4 comparison, every pair belonging to a resampled country was retained.

Paired differences were tested with the country as the unit of analysis using the Wilcoxon signed-rank test (normal approximation with tie correction), a sign-flip permutation test (20,000 permutations, applied separately to the mean and the median difference) and the exact two-sided binomial sign test. For the pooled FAT−D_GE4 comparison, the 254 pairs were averaged within each of the 25 countries and the tests were applied to the 25 country means.

Sensitivity analyses covered the minimum fatal count threshold (0, 10, 20, 30, 50 and 100 fatal accidents), the unknown body-part threshold (10%, 20%, 30%, 50% and 100%), inclusion of all country-years with `b` flags, reporting of 2020 separately, and calculation with total accidents (`TOTAL`) as the denominator. The European Union aggregate for EU-27 member states was computed from the published counts without an unknown-share threshold and contrasted with the country medians. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Study size, bias and missing data

All country-years with a valid body-part distribution were included; no a priori sample size or power calculation was performed. In 2024, the main sample included 27 countries for D_GE4 and 14 countries for FAT. Potential sources of bias include differences between national reporting systems in the recording and classification of the injured body part, the proportion of accidents coded as unknown body part, break-in-series flags, small fatal accident counts, changes in reporting practice over time, and ecological confounding by industry and employment structure. Missing values were not imputed. The study is reported in line with the STROBE statement [16].

---

## 3. RESULTS

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 17 years = 527 potential cells. A D_GE4 total was reported in 516 country-years and a FAT total in 513; the eight body-part categories summed to more than zero in 508 country-years for D_GE4 and 501 for FAT, yielding a valid body-part composition. For D_GE4, eight country-years with a reported total had all counts coded as unknown body part (the Netherlands 2008–2013, Portugal 2008, United Kingdom 2008); for FAT there were twelve such country-years (Ireland 2024, the Netherlands 2011–2013, Norway 2018–2022, Portugal 2008, Sweden 2020, United Kingdom 2008).

Table 1 summarises coverage and data quality. For D_GE4, the coverage ratio had a median of 0.9946 (Q1 0.9821; Q3 0.9984) and was at least 0.95 in 87.60% of valid country-years. For FAT, the median coverage ratio was 0.9437 (Q1 0.7949; Q3 1.0000) and coverage was at least 0.95 in 48.93% of valid country-years. The unknown body-part share had a median of 0.54% (Q3 1.77%) for D_GE4, with 92.44% of valid country-years at or below 20%, and a median of 5.56% (Q3 20.41%) for FAT, with 74.46% at or below 20%.

A break-in-series flag was present in 42 country-years: 28 countries in 2020, and 14 country-years in other years (two in 2011, one in 2013, five in 2014, two in 2017, one in 2019, one in 2022 and two in 2023). Across the 30 countries reporting a FAT total in 2024, the country-level FAT count had a median of 34.5 fatal accidents and a minimum of 3; fewer than 10 fatal accidents were recorded in four countries, fewer than 20 in seven, fewer than 30 in 12 and fewer than 50 in 18.

Across all valid country-years, 71 D_GE4 country-years in 29 countries were excluded from the main sample (42 with a break-in-series flag, 32 with an unknown share above 20%; the reasons overlap), as were 225 FAT country-years in 31 countries (41 with a break-in-series flag, 120 with an unknown share above 20%, 90 with fewer than 20 fatal accidents; the reasons overlap). Within the main samples, the unknown body-part share was small: in 2024 the median was 0.45% (maximum 6.24%) for D_GE4 and 0.00% (maximum 11.76%) for FAT; pooled, the medians were 0.47% and 2.30%, with maxima of 19.60% and 20.00%.

In 2024, the D_GE4 main sample excluded three valid countries because the unknown body-part share exceeded 20% (Switzerland 95.1%, Norway 86.1% and the Netherlands 22.3%), leaving 27 countries. For FAT in 2024, Ireland reported 28 fatal accidents all coded as unknown body part, nine countries had an unknown share above 20% (Czechia, Denmark, Estonia, France, Croatia, Italy, Latvia, Norway and Sweden) and six countries had fewer than 20 fatal accidents (Cyprus 4, Iceland 5, Luxembourg 3, Malta 4, Slovenia 13 and Slovakia 19), leaving a main sample of 14 countries; Estonia met both exclusion criteria. Country-years excluded from the main sample and their reasons are listed in Table S1.

### 3.2 Body-part composition in 2024

Table 2 shows the 2024 cross-section. In the main sample, the median D_GE4 share was 43.96% (Q1 39.83; Q3 45.59; bootstrap 95% CI 40.54–45.40) for the upper extremities (BP5), 30.83% (27.93–32.27; CI 29.23–32.25) for the lower extremities (BP6), 8.19% (6.67–9.67; CI 7.19–9.29) for the head (BP1), 5.48% (3.55–10.16) for the back (BP3), 4.32% (3.58–5.11; CI 3.85–4.64) for the trunk and internal organs (BP4), 2.86% (1.69–4.47; CI 2.00–4.23) for whole body and multiple sites (BP7), 1.21% (0.67–1.68) for the neck (BP2) and 0.20% (0.01–0.45) for the other category (OTH). Among all 30 valid countries, the corresponding medians were 43.72% for BP5, 30.73% for BP6 and 8.41% for BP1, consistent with the main sample.

For fatal accidents in 2024, the main-sample median share was 49.84% (Q1 40.87; Q3 57.89; bootstrap 95% CI 40.87–60.00) for whole body and multiple sites (BP7), 23.47% (20.44–26.09; CI 20.44–28.83) for the head (BP1), 13.39% (7.37–17.36; CI 7.86–18.14) for the trunk and internal organs (BP4), 1.92% (0–2.22) for the lower extremities (BP6), 1.39% (0–2.63; CI 0.27–2.90) for the upper extremities (BP5), 1.22% (0–1.75) for the back (BP3), 0.00% (0–2.90) for the neck (BP2) and 0.00% (0–1.45) for the other category (OTH). Among all 29 valid countries, the 2024 medians were 50.00% for BP7, 23.26% for BP1 and 11.11% for BP4; among the 22 valid countries with at least 20 fatal accidents, they were 47.60% for BP7 and 23.21% for BP1.

With the total count as denominator, the 2024 main-sample median shares were 43.30% (bootstrap 95% CI 40.11–45.34) for D_GE4 upper extremities, 30.69% (27.74–31.88) for lower extremities and 8.13% (7.18–9.02) for the head; and 47.93% (40.00–60.00) for FAT whole body and multiple sites, 23.29% (18.75–27.45) for the head and 12.81% (7.78–17.65) for the trunk and internal organs. Differences between the two denominators ranged from 0.06 to 1.91 percentage points and the ordering of categories was unchanged (Table 2, Panel A).

Country-specific D_GE4 shares of the upper extremities in 2024 ranged from 22.80% in Malta, 30.07% in Romania and 36.74% in Ireland to 49.08% in Czechia, 50.45% in Austria and 51.17% in Slovenia. For the lower extremities, the lowest shares were in Malta (3.73%), Sweden (25.19%) and Ireland (25.26%), and the highest in Hungary (35.19%), Greece (38.83%) and Romania (39.88%). Among the main-sample FAT countries, the lowest multiple-site shares were in the Netherlands (4.55%), Belgium (26.67%) and Romania (30.56%), and the highest in Austria (62.11%), Portugal (64.04%) and Spain (70.57%); the lowest head shares were in the Netherlands (9.09%), Portugal (17.54%) and Belgium (20.00%), and the highest in Germany (31.58%), Romania (31.94%) and Greece (33.33%).

### 3.3 Annual medians and paired 2015–2024 comparisons

Table 3 shows the annual body-part composition in the main sample. For D_GE4, the median upper-extremity share declined from 45.21% (n = 25) in 2008 to 43.96% (n = 27) in 2024, the lower-extremity share rose from 28.64% to 30.83%, the head share was 8.88% in 2008 and 8.19% in 2024, and the multiple-site share was 2.37% in 2008 and 2.86% in 2024. For FAT, the median multiple-site share was 47.06% (n = 17) in 2008 and 49.84% (n = 14) in 2024, the head share declined from 32.85% to 23.47% and the trunk share from 16.00% to 13.39%. In 2020, almost all country-years carried a `b` flag and only one country per severity category remained in the main sample, so the 2020 row is shown for completeness only.

Table 4 shows the paired within-country change between 2015 and 2024. Among the 27 paired countries for D_GE4, the median change was +1.53 percentage points (Q1 0.76; Q3 2.58; bootstrap 95% CI 1.02–2.35) for the lower extremities with 24 countries increasing and 3 decreasing; −1.15 points (Q1 −3.41; Q3 0.68; CI −2.99–0.42) for the upper extremities with 10 countries increasing and 17 decreasing; and +0.23 points (CI −0.20–1.03) for whole body and multiple sites with 16 countries increasing and 10 decreasing. The median change for the head was +0.14 points (CI −0.42–0.38) and for the trunk −0.02 points (CI −0.21–0.24). Among the 14 paired countries for FAT, the median change was +5.46 percentage points (Q1 −1.04; Q3 8.51; CI −1.04–11.27) for whole body and multiple sites with 10 countries increasing and 4 decreasing, −1.07 points (CI −4.76–1.40) for the head with 5 increasing and 9 decreasing, and −2.11 points (CI −4.77–1.92) for the trunk with 6 increasing and 8 decreasing.

At the country level, the 2015–2024 D_GE4 lower-extremity increase was supported by the Wilcoxon signed-rank test (p = 0.0003) and the median-difference permutation test (p = 0.0004; 24 countries up, 3 down), whereas the upper-extremity decrease gave Wilcoxon p = 0.0345 and median-difference permutation p = 0.0596 (10 up, 17 down). The mean-based permutation p for the lower extremities was 0.3132 because of one outlying country; the median-difference permutation test was used as the primary permutation criterion. The neck share decreased (median −0.27 points, Wilcoxon p = 0.0004, 5 up, 22 down). For FAT, the multiple-site increase gave Wilcoxon p = 0.0258 and mean permutation p = 0.0208, but the median-difference permutation p was 0.0564, the sign test p 0.1796 and the bootstrap CI included zero; the neck share decreased (median −1.95 points, Wilcoxon p = 0.0277). With the total count as denominator, the D_GE4 upper-extremity share fell from 44.89% in 2008 to 43.30% in 2024 and the FAT multiple-site share rose from 45.99% to 47.93% (Table 3).

### 3.4 Fatal versus non-fatal body-part profile within country-years

Table 5 shows the within-country-year difference between the FAT share and the D_GE4 share. Across the pooled main sample of 254 paired country-years in 25 countries, the median difference was +41.07 percentage points (Q1 34.75; Q3 52.50; bootstrap 95% CI 38.22–48.07) for whole body and multiple sites with a higher FAT share in 247 of 254 pairs, +17.39 points (Q1 13.14; Q3 23.90; CI 14.57–21.74) for the head with 249 of 254 pairs, and +11.12 points (Q1 4.90; Q3 16.28; CI 6.91–13.83) for the trunk and internal organs with 241 of 254 pairs. In the opposite direction, the median difference was −43.33 points (Q1 −47.11; Q3 −39.82; CI −45.34 to −40.66) for the upper extremities with 2 of 254 pairs higher, −28.68 points (Q1 −30.40; Q3 −26.86) for the lower extremities with 2 of 254 pairs higher, and −3.28 points for the back with 32 of 254 pairs higher. The neck (+0.10 points; 130 of 254 pairs) and the other category (0.00 points; 111 of 254 pairs) showed no clear direction.

In 2024, 12 paired country-years met the main-sample criteria for both severity categories. The direction was the same as in the pooled sample: the FAT share exceeded the D_GE4 share by 47.65 percentage points (CI 38.78–58.18; 12 of 12 pairs) for whole body and multiple sites, by 16.24 points (CI 13.29–18.43; 12 of 12) for the head and by 9.72 points (CI 4.22–15.56; 12 of 12) for the trunk and internal organs, while the FAT share was lower by 41.09 points (CI −43.74 to −39.69; 12 of 12 pairs) for the upper extremities and by 30.52 points (CI −34.10 to −29.27; 12 of 12) for the lower extremities.

In 2024, all 12 pairs had the same direction for these five categories; the Wilcoxon test gave p = 0.0022 for each, the mean permutation test p = 0.0009, and the median-difference permutation p ranged from 0.0158 to 0.0163 (Table 5). In the pooled sample, averaging the 254 pairs within the 25 countries, the Wilcoxon p was below 0.001 for BP7, BP1, BP4, BP5, BP6 and BP3, and the median-difference permutation p was at most 0.0015; the country-mean median was +40.84 points for multiple sites, −43.22 points for upper extremities and −28.24 points for lower extremities.

With the total count as denominator, the pooled median FAT−D_GE4 difference was +38.53 percentage points (country-cluster 95% CI 34.83–46.89) for multiple sites, +15.92 points (14.14–19.38) for the head and +10.09 points (6.69–13.00) for the trunk and internal organs, and −43.07 points (−45.31 to −40.10) for the upper extremities and −28.58 points (−29.51 to −27.42) for the lower extremities. In 2024, the corresponding values were +45.74 points (36.31–58.19), +15.20 points (12.15–17.37), +9.16 points (4.15–14.40), −41.02 points (−43.74 to −39.31) and −30.09 points (−34.10 to −29.18); the direction and ordering of categories were unchanged (Table 5).

### 3.5 Sensitivity analyses

Table 6 shows the sensitivity analyses. With a minimum fatal count from 0 to 100 accidents, the pooled main-sample median share of whole body and multiple sites ranged from 43.33% to 45.10% (n from 351 down to 103) and the 2024 median from 49.84% to 53.02% (n from 20 down to 5); the head share remained between 26.34% and 27.78% in the pooled sample and between 23.26% and 23.68% in 2024.

Across unknown body-part thresholds from 10% to 100%, the 2024 D_GE4 median upper-extremity share ranged from 43.72% to 43.96% and the 2024 FAT median multiple-site share from 47.60% to 51.85%; the pooled D_GE4 median was 44.13% to 44.26% and the pooled FAT median 43.13% to 46.59%. Including all `b`-flagged country-years changed the pooled D_GE4 median upper-extremity share from 44.24% (n = 437) to 44.16% (n = 476) and left the pooled FAT median multiple-site share at 43.33% (n = 276 vs 300) and the 2024 values unchanged.

In 2020, reported separately, the median D_GE4 shares were 43.77% for the upper extremities, 30.77% for the lower extremities and 7.97% for the head (28 countries), and the median FAT shares were 48.00% for whole body and multiple sites, 24.53% for the head and 15.01% for the trunk and internal organs (16 countries). Using total accidents as the denominator in 2024 reduced the median D_GE4 upper-extremity share from 43.96% to 43.30% and the FAT multiple-site share from 49.84% to 47.93%; the head shares were 8.13% and 23.29%, respectively.

For the EU-27 aggregate in 2023, the D_GE4 upper-extremity share was 43.38% with the eight-category denominator and 42.46% with the total denominator, and the lower-extremity share was 30.03% and 29.39%. The FAT multiple-site share was 44.55% and 33.14%, and the head share 29.56% and 22.00%, with 25.6% of fatal counts coded as unknown body part (767 of 2,996). In 2024, the EU-27 D_GE4 upper-extremity share was 43.41% with the eight-category denominator and 42.41% with the total denominator, and the FAT multiple-site share was 44.36% and 32.87%; the FAT head share was 27.69% and 20.52%, and the unknown body-part weight in fatal counts was 25.93% (785 of 3,027). The EU-27 aggregate was computed without an unknown-share threshold and therefore differs in construction from the country main-sample median.

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the body-part composition of recorded occupational injuries differed markedly by severity. In 2024, non-fatal accidents were concentrated in the upper extremities (median 43.96% of the eight-category total) and lower extremities (30.83%), with the head accounting for 8.19%. Fatal accidents were concentrated in whole body and multiple sites (49.84%), the head (23.47%) and the trunk and internal organs (13.39%). With the total count as denominator these fatal shares were 47.93%, 23.29% and 12.81%. Within the same country-year, the fatal profile exceeded the non-fatal profile by about 41 percentage points for multiple sites and 17 points for the head, and was lower by about 43 points for the upper extremities. Between 2015 and 2024 the non-fatal lower-extremity share rose by 1.53 percentage points in 24 of 27 paired countries (Wilcoxon p = 0.0003), the upper-extremity share fell by 1.15 points, and the fatal composition did not show a consistent change.

The official EU-27 description for 2023 likewise reported the upper extremities as the leading body-part category among non-fatal accidents [4]; our EU-27 aggregate for 2023 gave 43.38% with the eight-category denominator (42.46% with the total denominator). The present analysis extends that product by quantifying the country-level distribution and its dispersion, by describing changes between 2015 and 2024, and by pairing fatal and non-fatal composition within the same country-year. The fatal EU-27 aggregate was 44.55% for multiple sites and 29.56% for the head with the eight-category denominator, compared with a country median of 49.84% for multiple sites and 23.47% for the head in 2024; with the total denominator the EU-27 fatal multiple-site share was 33.14% in 2023 and 32.87% in 2024, reflecting an unknown body-part share in fatal counts of 25.60% and 25.93%. Differences between an aggregate and an unweighted country median reflect the weighting of large countries in the aggregate, the countries contributing in each year, and the share of fatal counts coded as unknown body part. The EU-27 aggregate was computed without an unknown-share threshold, whereas the country main sample required an unknown share of at most 20%.

The comparison with single-country and sector studies is consistent with the overall pattern. In Brunei Darussalam, extremities were the most common body part involved in non-fatal occupational accidents [5]. Among automobile repair workers, cuts were the chief injury [6]. In Iran, upper-extremity occupational injuries were associated with high disability and lost workdays [7]. In Spain, neck, back and extremity injuries were the main body regions among teachers and differed by sex and age [11]. Analyses of ESAW-based risk profiling in construction sites [8] and of national fatal-injury surveillance in Italy [9,10] also document that the body region involved varies with sector and event mechanism. The present analysis differs in using administrative ESAW data and in describing the internal composition of recorded accidents across 31 countries rather than the risk per worker or the mechanisms of injury.

The contrast between the fatal and non-fatal body-part profiles is large and consistent. Whole body and multiple sites, head and trunk shares were higher for fatal than for non-fatal accidents in more than 240 of 254 paired country-years, while the upper- and lower-extremity shares were lower in 252 of 254 pairs. This contrast is a difference in case composition only. Because these shares are proportions of recorded accidents without an employment denominator, they cannot be read as the risk of a given injury type per worker; the contrast describes how the mix of injured body regions differs between accidents of different severity. The consistency of the pattern across countries and years indicates that it is a robust feature of the recorded data rather than a result of particular thresholds.

The change in the non-fatal composition between 2015 and 2024 was modest in size and concentrated in the limbs: the lower-extremity share increased in 24 of 27 paired countries and the upper-extremity share decreased in 17 of 27. The corresponding fatal paired change in multiple sites had a confidence interval that included zero, so no trend is claimed for fatal accidents. Several explanations are possible and cannot be distinguished with these data. Changes in reporting and coding practice, changes in the industry and employment composition of the covered economy, and genuine changes in the distribution of non-fatal injuries could each produce a shift of this size. The reliability and validity of ESAW variable coding have been questioned [12], under-reporting of non-fatal injuries varies with employment conditions [13], and cross-country differences in accident rates have been linked to economic and working conditions [14,15]. The change should therefore be read as a change in the recorded composition rather than as evidence of a change in injury risk.

Coverage of the body-part variable was high for non-fatal accidents and lower for fatal accidents. The median D_GE4 coverage ratio was 0.9946, and the unknown share was 0.54%, yet 7.56% of valid country-years had an unknown share above 20% and three countries were excluded from the 2024 D_GE4 main sample. For fatal accidents the median coverage ratio was 0.9437 and the median unknown share 5.56%; after applying the unknown-share criterion and the minimum count of 20 fatal accidents, the 2024 fatal main sample contained 14 countries. The country-level fatal count in 2024 had a median of 34.5 and was below 20 in seven countries, so the fatal composition in those countries is based on small numbers. With a minimum fatal count from 0 to 100, the 2024 median multiple-site share ranged from 49.84% to 53.02%; the direction of the composition was unchanged. Using total accidents as denominator rather than the eight-category sum reduced the fatal multiple-site share from 49.84% to 47.93% and the non-fatal upper-extremity share from 43.96% to 43.30%, because the unknown share is concentrated in the numerator excluded from the eight-category denominator.

Several aspects of measurement limit what can be concluded. First, body-part codes reflect national recording practice, and the unknown body part was not imputed; the two denominators bracket the unknown component, with the total-denominator share lower by up to 1.91 percentage points in the main sample and by a larger margin in the EU-27 aggregate. Second, the activity coverage of `hsw_mi06` is restricted to NACE A, C–N and excludes mining and part of services, so the results cannot be generalised to the whole economy. Third, the dataset has no age and no sex dimension, so the composition cannot be described by demographic group. Fourth, the counts have no employment denominator, so shares describe the composition of recorded accidents and not injury risk or incidence per worker. Fifth, the data are published annual aggregates with a small number of qualifying countries in some years, including one country per severity category in 2020 after the break-flag exclusion. Sixth, the fatal and non-fatal definitions refer to deaths within one year and at least four completed calendar days of absence, respectively, so the two severity categories are not interchangeable measures of severity.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects of national policies. The activity scope is restricted to NACE A, C–N, the age and sex dimensions are absent from `hsw_mi06`, and the body-part classification is limited to eight categories. Coverage of the body-part variable was incomplete in a minority of country-years, the main analysis excluded country-years with an unknown share above 20% and those with break-in-series flags, and the fatal analysis required a minimum of 20 fatal accidents; the complete country-year listing, including excluded country-years and reasons, is provided in Table S1. No information on reporting-system quality, employment structure or injury mechanism was included. The analysis was not pre-registered, and STROBE reporting was followed where applicable [16].

### Conclusions

Across 31 European countries in 2008–2024, recorded non-fatal occupational injuries were concentrated in the upper and lower extremities, whereas fatal accidents were concentrated in whole body and multiple sites, the head and the trunk. Within the same country-year, the fatal body-part profile differed markedly from the non-fatal profile, and the non-fatal lower-extremity share rose while the upper-extremity share fell between 2015 and 2024. Comparisons of occupational injury by body part should report the unknown share, minimum counts, break-in-series flags and choice of denominator on which composition shares rest.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** Not applicable. This study analysed publicly available aggregate country-year statistics from the Eurostat European Statistics on Accidents at Work (ESAW) database (indicator hsw_mi06); no individual-level records were accessed or linked, and no human participants were involved.
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW table hsw_mi06 (DOI 10.2908/HSW_MI06; last updated September 25, 2026) is publicly available from https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026). Analysis scripts, derived country-year datasets (including the full country-year table, Table S1), results, figure-generation code and the exact Eurostat API query definitions (docs/api_queries.md) are publicly available at https://github.com/wangchengxuanjunhui/eurostat-esaw-body-part-share. No individual-level data were used.
- **Competing interests:** The author declares no competing interests.
- **Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **Authors' contributions:** C.W. designed the study, acquired and analysed the data, drafted the manuscript and approved the final version.
- **Acknowledgements:** None.
- **Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the author, who takes responsibility for the content.
- **Reporting guideline:** The study is reported in line with the STROBE statement [16]; the completed STROBE checklist is provided as supplementary information.

---

## Tables

### Table 1. Sample construction, completeness of the body-part variable and data quality, Eurostat ESAW hsw_mi06, 31 countries, 2008–2024

| Item | Value |
|---|---|
| Potential country-years (31 countries × 17 years) | 527 |
| D_GE4 country-years with total count reported | 516 |
| Valid D_GE4 country-years (eight body-part categories sum > 0) | 508 |
| Main D_GE4 country-years (unknown share ≤ 0.20, no break flag) | 437 (31 countries) |
| Valid D_GE4 country-years excluded from the main sample | 71 (29 countries; break flag 42, unknown share > 20% 32; overlap) |
| FAT country-years with total count reported | 513 |
| Valid FAT country-years (eight body-part categories sum > 0) | 501 |
| Main FAT country-years (unknown share ≤ 0.20, no break flag, ≥ 20 fatal accidents) | 276 (27 countries) |
| Valid FAT country-years excluded from the main sample | 225 (31 countries; break flag 41, unknown share > 20% 120, < 20 fatal accidents 90; overlap) |
| D_GE4 coverage ratio (eight-category sum / total), median (Q1–Q3) | 0.9946 (0.9821–0.9984) |
| D_GE4 coverage ratio ≥ 0.95 | 87.60% |
| FAT coverage ratio, median (Q1–Q3) | 0.9437 (0.7949–1.0000) |
| FAT coverage ratio ≥ 0.95 | 48.93% |
| Unknown body-part share, D_GE4 median (Q3); share of country-years ≤ 20% | 0.54% (1.77%); 92.44% |
| Unknown body-part share, FAT median (Q3); share of country-years ≤ 20% | 5.56% (20.41%); 74.46% |
| Country-years with break-in-series flag (b) | 42 (2020: 28 countries; other years: 14) |
| 2024 FAT count across 30 reporting countries, median (minimum) | 34.5 (3) fatal accidents |
| 2024 countries with FAT count <10 / <20 / <30 / <50 | 4 / 7 / 12 / 18 |
| 2024 main sample | D_GE4 27 countries; FAT 14 countries |

Coverage ratio = eight-category sum divided by the severity-specific total count. Valid country-years = total count reported and eight-category sum > 0. Main sample excludes country-years with an unknown body-part share above 20% and country-years with a break-in-series flag; the FAT main sample also requires at least 20 fatal accidents. The complete country-year listing, including excluded country-years and exclusion reasons, is provided in Table S1 (527 rows).

### Table 2. Body-part composition in 2024, all valid countries and main sample, with total-denominator shares

**Panel A. Median (Q1–Q3) share of the eight body-part categories, eight-category denominator and total denominator**

| Body-part category | D_GE4 all valid (n = 30) | D_GE4 main (n = 27) | D_GE4 main, total denominator (n = 27) | FAT all valid (n = 29) | FAT main (n = 14) | FAT main, total denominator (n = 14) |
|---|---|---|---|---|---|---|
| BP1 Head | 8.41% (7.16–9.71) | 8.19% (6.67–9.67) | 8.13% (6.67–9.64) | 23.26% (20.00–28.89) | 23.47% (20.44–26.09) | 23.29% (18.75–24.00) |
| BP2 Neck | 1.26% (0.79–1.86) | 1.21% (0.67–1.68) | 1.20% (0.67–1.67) | 0.00% (0.00–3.26) | 0.00% (0.00–2.90) | 0.00% (0.00–2.67) |
| BP3 Back | 5.77% (3.94–10.76) | 5.48% (3.55–10.16) | 5.47% (3.54–10.13) | 0.00% (0.00–1.45) | 1.22% (0.00–1.75) | 1.19% (0.00–1.75) |
| BP4 Trunk and internal organs | 4.34% (3.58–4.64) | 4.32% (3.58–5.11) | 4.28% (3.56–5.02) | 11.11% (6.12–18.14) | 13.39% (7.37–17.36) | 12.81% (7.37–16.89) |
| BP5 Upper extremities | 43.72% (37.77–45.59) | 43.96% (39.83–45.59) | 43.30% (38.24–45.36) | 0.00% (0.00–1.39) | 1.39% (0.00–2.63) | 1.37% (0.00–2.63) |
| BP6 Lower extremities | 30.73% (27.80–32.27) | 30.83% (27.93–32.27) | 30.69% (27.71–32.10) | 0.00% (0.00–2.11) | 1.92% (0.00–2.22) | 1.89% (0.00–2.22) |
| BP7 Whole body and multiple sites | 2.71% (1.69–4.23) | 2.86% (1.69–4.47) | 2.86% (1.69–4.45) | 50.00% (40.00–62.11) | 49.84% (40.87–57.89) | 47.93% (40.00–57.89) |
| OTH Other | 0.19% (0.00–0.45) | 0.20% (0.01–0.45) | 0.20% (0.01–0.45) | 0.00% (0.00–5.56) | 0.00% (0.00–1.45) | 0.00% (0.00–1.33) |

**Panel B. Bootstrap 95% confidence intervals for selected main-sample medians, 2024**

| Body-part category | D_GE4 main (n = 27) | FAT main (n = 14) |
|---|---|---|
| BP1 Head | 7.19–9.29 | 20.44–28.83 |
| BP4 Trunk and internal organs | 3.85–4.64 | 7.86–18.14 |
| BP5 Upper extremities | 40.54–45.40 | 0.27–2.90 |
| BP6 Lower extremities | 29.23–32.25 | — |
| BP7 Whole body and multiple sites | 2.00–4.23 | 40.87–60.00 |

**Panel C. Country-specific extremes in the 2024 main sample**

| Category and sample | Lowest three countries | Highest three countries |
|---|---|---|
| D_GE4 BP5 upper extremities (27 countries) | MT 22.80%, RO 30.07%, IE 36.74% | AT 50.45%, CZ 49.08%, SI 51.17% |
| D_GE4 BP6 lower extremities | MT 3.73%, SE 25.19%, IE 25.26% | HU 35.19%, EL 38.83%, RO 39.88% |
| FAT BP7 multiple sites (14 countries) | NL 4.55%, BE 26.67%, RO 30.56% | AT 62.11%, PT 64.04%, ES 70.57% |
| FAT BP1 head | NL 9.09%, PT 17.54%, BE 20.00% | DE 31.58%, RO 31.94%, EL 33.33% |

Shares are proportions of the eight-category sum and are not per-worker risks. Dashes indicate body-part categories with zero median share in the main sample.

### Table 3. Annual median body-part shares in the main sample, 2008–2024

| Year | D_GE4 countries, n | D_GE4 BP5 | D_GE4 BP5 (total denominator) | BP6 | BP1 | BP7 | FAT countries, n | FAT BP7 | FAT BP7 (total denominator) | BP1 | BP4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2008 | 25 | 45.21% | 44.89% | 28.64% | 8.88% | 2.37% | 17 | 47.06% | 45.99% | 32.85% | 16.00% |
| 2009 | 27 | 44.46% | 43.62% | 28.88% | 8.62% | 2.55% | 20 | 39.64% | 38.01% | 32.29% | 18.54% |
| 2010 | 28 | 43.68% | 43.11% | 28.77% | 8.31% | 2.65% | 20 | 44.87% | 40.22% | 30.32% | 17.43% |
| 2011 | 27 | 44.37% | 44.07% | 29.15% | 8.01% | 2.50% | 18 | 43.84% | 38.54% | 31.58% | 15.42% |
| 2012 | 29 | 43.20% | 42.90% | 28.50% | 8.41% | 2.83% | 18 | 47.39% | 44.95% | 29.33% | 17.02% |
| 2013 | 28 | 44.26% | 43.56% | 28.98% | 8.09% | 2.58% | 17 | 41.18% | 38.30% | 31.11% | 18.31% |
| 2014 | 25 | 44.56% | 43.51% | 28.84% | 8.21% | 2.65% | 16 | 41.26% | 37.74% | 27.70% | 20.07% |
| 2015 | 29 | 43.53% | 43.36% | 29.30% | 8.22% | 2.32% | 18 | 41.84% | 37.16% | 26.00% | 15.26% |
| 2016 | 29 | 43.85% | 43.66% | 29.00% | 8.07% | 2.40% | 20 | 45.40% | 45.29% | 28.54% | 16.11% |
| 2017 | 26 | 44.84% | 44.27% | 29.25% | 8.15% | 2.71% | 17 | 48.44% | 47.23% | 23.44% | 14.29% |
| 2018 | 29 | 43.20% | 42.89% | 29.65% | 8.44% | 2.55% | 18 | 43.65% | 40.59% | 26.10% | 12.39% |
| 2019 | 27 | 44.51% | 43.85% | 30.13% | 8.53% | 2.43% | 14 | 45.05% | 41.79% | 23.33% | 16.69% |
| 2021 | 28 | 44.48% | 44.06% | 30.56% | 7.93% | 2.78% | 15 | 43.33% | 43.33% | 23.98% | 12.10% |
| 2022 | 26 | 44.76% | 43.15% | 30.99% | 8.21% | 2.77% | 16 | 41.90% | 41.88% | 26.67% | 11.56% |
| 2023 | 26 | 44.01% | 43.28% | 30.20% | 8.20% | 3.15% | 17 | 46.67% | 44.00% | 19.57% | 13.04% |
| 2024 | 27 | 43.96% | 43.30% | 30.83% | 8.19% | 2.86% | 14 | 49.84% | 47.93% | 23.47% | 13.39% |

Main sample: valid country-year, unknown body-part share ≤ 0.20 and no break-in-series flag; FAT additionally requires at least 20 fatal accidents. BP1 head; BP4 trunk and internal organs; BP5 upper extremities; BP6 lower extremities; BP7 whole body and multiple sites. In 2020, 28 of 31 country-years carried a break-in-series flag; the main sample retained one country for D_GE4 (BP5 44.47%, BP6 31.84%, BP1 4.27%, BP7 3.52%) and one for FAT (BP7 57.14%, BP1 14.29%, BP4 19.05%), so the year is not tabulated as a main-sample year. The 2020 medians reported separately with the minimum-count and unknown-share criteria applied (without the break-flag exclusion) were 43.77% (BP5) and 30.77% (BP6) for D_GE4 (28 countries) and 48.00% (BP7), 24.53% (BP1) and 15.01% (BP4) for FAT (16 countries).

### Table 4. Paired within-country change in body-part share between 2015 and 2024, main sample

**Panel A. Non-fatal accidents (D_GE4), 27 paired countries**

| Body-part category | Median change (percentage points) | Q1–Q3 | Bootstrap 95% CI | Countries up / down |
|---|---|---|---|---|
| BP5 Upper extremities | −1.15 | −3.41–0.68 | −2.99–0.42 | 10 / 17 |
| BP6 Lower extremities | +1.53 | 0.76–2.58 | 1.02–2.35 | 24 / 3 |
| BP1 Head | +0.14 | −1.35–0.54 | −0.42–0.38 | 15 / 12 |
| BP4 Trunk and internal organs | −0.02 | −0.23–0.27 | −0.21–0.24 | 12 / 15 |
| BP7 Whole body and multiple sites | +0.23 | −0.35–1.21 | −0.20–1.03 | 16 / 10 |
| BP2 Neck | −0.27 | −0.72 to −0.11 | — | 5 / 22 |
| BP3 Back | −0.15 | −2.02–0.35 | — | 13 / 14 |
| OTH Other | 0.00 | −0.08–0.18 | — | 12 / 13 |

**Panel B. Fatal accidents (FAT), 14 paired countries**

| Body-part category | Median change (percentage points) | Q1–Q3 | Bootstrap 95% CI | Countries up / down |
|---|---|---|---|---|
| BP7 Whole body and multiple sites | +5.46 | −1.04–8.51 | −1.04–11.27 | 10 / 4 |
| BP1 Head | −1.07 | −5.06–0.02 | −4.76–1.40 | 5 / 9 |
| BP4 Trunk and internal organs | −2.11 | −4.77–1.32 | −4.77–1.92 | 6 / 8 |
| BP5 Upper extremities | +0.02 | −0.53–1.45 | −0.53–2.63 | 7 / 5 |
| BP6 Lower extremities | 0.00 | −0.69–0.38 | −0.65–0.54 | 6 / 5 |
| BP2 Neck | −1.95 | −3.23 to −0.68 | — | 2 / 11 |
| BP3 Back | 0.00 | −1.41–0.00 | — | 4 / 5 |
| OTH Other | 0.00 | 0.00–0.00 | — | 4 / 3 |

Change = share in 2024 minus share in 2015 within the same country; positive values indicate an increase. Paired countries in both years meeting the main-sample criteria.

### Table 5. Within-country-year difference between fatal and non-fatal body-part shares, main sample

**Panel A. Pooled main sample, 254 paired country-years in 25 countries**

| Body-part category | Median difference (FAT − D_GE4), percentage points | Median difference, total denominator | Q1–Q3 | Bootstrap 95% CI | Pairs with higher FAT share |
|---|---|---|---|---|---|
| BP7 Whole body and multiple sites | +41.07 | +38.53 | 34.75–52.50 | 38.22–48.07 | 247 / 254 |
| BP1 Head | +17.39 | +15.92 | 13.14–23.90 | 14.57–21.74 | 249 / 254 |
| BP4 Trunk and internal organs | +11.12 | +10.09 | 4.90–16.28 | 6.91–13.83 | 241 / 254 |
| BP2 Neck | +0.10 | +0.02 | −1.02–2.10 | — | 130 / 254 |
| OTH Other | 0.00 | 0.00 | −0.10–3.49 | — | 111 / 254 |
| BP3 Back | −3.28 | −3.29 | −9.73 to −2.13 | — | 32 / 254 |
| BP6 Lower extremities | −28.68 | −28.58 | −30.40 to −26.86 | — | 2 / 254 |
| BP5 Upper extremities | −43.33 | −43.07 | −47.11 to −39.82 | −45.34 to −40.66 | 2 / 254 |

**Panel B. 2024, 12 paired country-years**

| Body-part category | Median difference (FAT − D_GE4), percentage points | Median difference, total denominator | Bootstrap 95% CI | Pairs with higher FAT share |
|---|---|---|---|---|
| BP7 Whole body and multiple sites | +47.65 | +45.74 | 38.78–58.18 | 12 / 12 |
| BP1 Head | +16.24 | +15.20 | 13.29–18.43 | 12 / 12 |
| BP4 Trunk and internal organs | +9.72 | +9.16 | 4.22–15.56 | 12 / 12 |
| BP2 Neck | −0.50 | −0.50 | −1.06–2.92 | 5 / 12 |
| BP3 Back | −2.85 | −2.89 | −8.80 to −1.87 | 1 / 12 |
| BP5 Upper extremities | −41.09 | −41.02 | −43.74 to −39.69 | 0 / 12 |
| BP6 Lower extremities | −30.52 | −30.09 | −34.10 to −29.27 | 0 / 12 |
| OTH Other | 0.00 | 0.00 | −0.12–3.91 | 5 / 12 |

Pairs require both D_GE4 and FAT to meet the main-sample criteria in the same country-year (D_GE4: valid, unknown share ≤ 0.20, no break flag; FAT: the same plus ≥ 20 fatal accidents). A positive difference indicates a higher share among fatal accidents.

### Table 6. Sensitivity analyses

**Panel A. Minimum fatal accident count, 2024 and pooled main sample**

| Minimum fatal accidents | Pooled country-years, n | Pooled BP7 median | Pooled BP1 median | 2024 countries, n | 2024 BP7 median | 2024 BP1 median |
|---|---|---|---|---|---|---|
| 0 | 351 | 43.33% | 26.83% | 20 | 50.93% | 23.47% |
| 10 | 310 | 44.83% | 26.34% | 16 | 52.44% | 23.47% |
| 20 | 276 | 43.33% | 27.47% | 14 | 49.84% | 23.47% |
| 30 | 230 | 43.33% | 27.78% | 13 | 51.85% | 23.68% |
| 50 | 164 | 44.17% | 26.91% | 9 | 53.02% | 23.68% |
| 100 | 103 | 45.10% | 26.83% | 5 | 53.02% | 23.26% |

**Panel B. Unknown body-part threshold**

| Unknown share threshold | D_GE4 pooled country-years, n | D_GE4 pooled BP5 median | D_GE4 2024 countries, n | D_GE4 2024 BP5 median | FAT 2024 countries, n | FAT 2024 BP7 median |
|---|---|---|---|---|---|---|
| ≤ 10% | 432 | 44.26% | 27 | 43.96% | 13 | 51.85% |
| ≤ 20% (main) | 437 | 44.24% | 27 | 43.96% | 14 | 49.84% |
| ≤ 30% | 449 | 44.14% | 28 | 43.72% | 16 | 49.84% |
| ≤ 50% | 450 | 44.13% | 28 | 43.72% | 18 | 47.60% |
| ≤ 100% | 466 | 44.24% | 30 | 43.72% | 22 | 47.60% |

**Panel C. Break flags, 2020, denominator and EU-27 benchmark**

| Analysis | Value |
|---|---|
| D_GE4 BP5, pooled, including all b-flagged country-years (n = 476) | 44.16% |
| D_GE4 BP5, pooled, main sample (n = 437) | 44.24% |
| FAT BP7, pooled, including all b-flagged country-years (n = 300) | 43.33% |
| FAT BP7, pooled, main sample (n = 276) | 43.33% |
| 2020 separately: D_GE4 BP5 / BP6 / BP1 (28 countries) | 43.77% / 30.77% / 7.97% |
| 2020 separately: FAT BP7 / BP1 / BP4 (16 countries) | 48.00% / 24.53% / 15.01% |
| 2024 D_GE4 BP5, total-accident denominator vs eight-category denominator | 43.30% vs 43.96% |
| 2024 FAT BP7, total-accident denominator vs eight-category denominator | 47.93% vs 49.84% |
| 2024 D_GE4 BP1, total-accident denominator vs eight-category denominator | 8.13% vs 8.19% |
| 2024 FAT BP1, total-accident denominator vs eight-category denominator | 23.29% vs 23.47% |
| 2024 D_GE4 BP6, total-accident denominator vs eight-category denominator | 30.69% vs 30.83% |
| 2024 FAT BP4, total-accident denominator vs eight-category denominator | 12.81% vs 13.39% |
| Pooled D_GE4 BP5, total-accident denominator vs eight-category denominator | 43.61% vs 44.24% |
| Pooled FAT BP7, total-accident denominator vs eight-category denominator | 40.71% vs 43.33% |
| EU-27 aggregate 2023 D_GE4 BP5, eight-category vs total denominator | 43.38% vs 42.46% |
| EU-27 aggregate 2023 FAT BP7, eight-category vs total denominator | 44.55% vs 33.14% |
| EU-27 aggregate 2023 FAT BP1, eight-category vs total denominator | 29.56% vs 22.00% |
| EU-27 aggregate weight of unknown body part in FAT counts, 2023 | 25.6% (767 / 2,996) |
| EU-27 aggregate 2024 D_GE4 BP5, eight-category vs total denominator | 43.41% vs 42.41% |
| EU-27 aggregate 2024 FAT BP7, eight-category vs total denominator | 44.36% vs 32.87% |
| EU-27 aggregate 2024 FAT BP1, eight-category vs total denominator | 27.69% vs 20.52% |
| EU-27 aggregate weight of unknown body part in FAT counts, 2024 | 25.93% (785 / 3,027) |

### Figure legends

![Figure 1](figures/Figure1.png)
- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_mi06 country-years for 31 countries, 2008–2024 (527 potential country-years), 516 country-years with a D_GE4 total and 513 with a FAT total, 508 valid D_GE4 and 501 valid FAT country-years, main-sample selection (unknown body-part share ≤ 0.20 and no break-in-series flag; FAT additionally ≥ 20 fatal accidents), and the 2024 main samples (27 countries for D_GE4; 14 countries for FAT).

![Figure 2](figures/Figure2.png)
- **Figure 2.** Annual median body-part share with interquartile range and number of countries, 2008–2024, main sample: D_GE4 upper extremities (BP5) and lower extremities (BP6), and FAT whole body and multiple sites (BP7) and head (BP1); 2020 is shown separately.

![Figure 3](figures/Figure3.png)
- **Figure 3.** Country-specific body-part share in 2024: D_GE4 upper extremities (BP5) for the 27 main-sample countries and FAT whole body and multiple sites (BP7) for the 14 main-sample countries, ordered by the country-specific share.

![Figure 4](figures/Figure4.png)
- **Figure 4.** Within-country-year difference between FAT and D_GE4 body-part shares (FAT minus D_GE4), pooled main sample and 2024, by body-part category.

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82. DOI: 10.5271/sjweh.4132.
2. Eurostat. Accidents at work by part of body injured and severity (NACE Rev. 2 activity A, C-N) (hsw_mi06) [online database]. DOI 10.2908/HSW_MI06. https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026).
3. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
4. Eurostat. Accidents at work - statistics by economic activity. Statistics Explained. https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/70752.pdf (accessed December 24, 2026).
5. Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health **59**, 193–200. DOI: 10.2486/indhealth.2020-0174.
6. Vyas H, Das S, Mehta S (2011) Occupational injuries in automobile repair workers. Ind Health **49**, 642–651. DOI: 10.2486/indhealth.ms1294.
7. Saeed-Banadaky H, Pahlavanhosseini H, Dehghanizadeh M, Mehrparvar AH (2019) Occupational injuries of upper extremities among workers in industries of Yazd, Iran (2015–2016). J Occup Health Epidemiol **8**, 76–80. DOI: 10.29252/johe.8.2.76.
8. Lombardi M, Fargnoli M, Parise G (2019) Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. Int J Environ Res Public Health **16**, 4748. DOI: 10.3390/ijerph16234748.
9. Campo G, Cegolon L, De Merich D, Fedeli U, Pellicci M, Heymann WC, Pavanello S, Guglielmi A, Mastrangelo G (2020) The Italian National Surveillance System for Occupational Injuries: conceptual framework and fatal outcomes, 2002–2016. Int J Environ Res Public Health **17**, 7631. DOI: 10.3390/ijerph17207631.
10. De Merich D, Gnoni MG, Guglielmi A, Micheli GJ, Sala G, Tornese F, Vitrano G (2022) Designing national systems to support the analysis and prevention of occupational fatal injuries: evidence from Italy. Safety Science **147**, 105615. DOI: 10.1016/j.ssci.2021.105615.
11. Rey-Merchán MC, López-Arquillos A (2022) Injury analysis of teachers' occupational accidents. Work **71**, 215–222. DOI: 10.3233/wor-205125.
12. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science **79**, 72–79. DOI: 10.1016/j.ssci.2015.05.005.
13. Kreshpaj B, Bodin T, Wegman DH, Matilla-Santander N, Burström B, Kjellberg K, Davis LK, Hemmingsson T, Jönsson J, Håkansta C, Orellana C (2021) Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. Occup Environ Med **79**, 3–9. DOI: 10.1136/oemed-2021-107856.
14. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946. DOI: 10.1080/00036846.2023.2203458.
15. Coelho DA (2020) Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost **62**(3). DOI: 10.31306/s.62.3.5.
16. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457. DOI: 10.1016/S0140-6736(07)61602-X.
