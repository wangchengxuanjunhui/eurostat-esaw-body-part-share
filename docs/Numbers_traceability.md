# 数字溯源 · 阶段3-Eurostat伤害部位 Manuscript_draft_v0.1

> 来源文件：`../阶段2-Eurostat伤害部位/results_stage2.json`（20 项断言全过）、`../阶段2-Eurostat伤害部位/bodypart_panel.csv`（527 国年）
> 断言脚本：`check_numbers_v01.py`（FAILS 0，摘要 185 词，引文首现 1–16，本刊自引 2 条）

## 1. 样本流（§3.1、Table 1）

| 稿件数字 | 来源键 |
|---|---|
| 527 国年（31 国 × 17 年） | `sample_flow.grid_country_years`、`countries` |
| D_GE4 有 TOTAL 516、可算 508、主样本 437（31 国）、2024 主样本 27 国 | `sample_flow.ge4_total_pos / ge4_valid / ge4_main / ge4_main_countries / ge4_main_2024` |
| FAT 有 TOTAL 513、可算 501、主样本 276（27 国）、2024 主样本 14 国 | `sample_flow.fat_total_pos / fat_valid / fat_main / fat_main_countries / fat_main_2024` |
| b 旗标 42 国年，2020 年 28 国 | `sample_flow.flag_b_country_years`、`flag_b_by_year` |
| D_GE4 8 个不可算国年（NL 2008–2013、PT 2008、UK 2008） | `数据字典.md` §2、`bodypart_panel.csv` valid_ge4=0 |
| FAT 12 个不可算国年（IE 2024、NL 2011–2013、NO 2018–2022、PT 2008、SE 2020、UK 2008） | `数据字典.md` §2、`bodypart_panel.csv` valid_fat=0 |

## 2. 完整度与质量（§3.1、Table 1）

| 稿件数字 | 来源键 |
|---|---|
| D_GE4 覆盖比 0.9946（0.9821–0.9984），≥0.95 占 87.60% | `completeness.D_GE4.cov_median / cov_q1 / cov_q3 / cov_ge_0.95` |
| FAT 覆盖比 0.9437（0.7949–1.0000），≥0.95 占 48.93% | `completeness.FAT.cov_median / cov_q1 / cov_q3 / cov_ge_0.95` |
| D_GE4 UNK 中位 0.54%（Q3 1.77%），≤20% 占 92.44% | `completeness.D_GE4.unk_median / unk_q3 / frac_unk_le_0.20` |
| FAT UNK 中位 5.56%（Q3 20.41%），≤20% 占 74.46% | `completeness.FAT.unk_median / unk_q3 / frac_unk_le_0.20` |
| 2024 FAT 30 国中位 34.5 起、最小 3 起，<10 4 国、<20 7 国、<30 12 国、<50 18 国 | `bodypart_panel.csv` year=2024、total_fat>0（30 国），`数据字典.md` §4 |
| 2024 排除国（D_GE4：CH 95.1%、NO 86.1%、NL 22.3%，FAT：IE 28 起全 UNK、9 国 UNK>20%、6 国 <20 起） | `excluded_2024`、`bodypart_panel.csv` 2024 行 |

## 3. 2024 横断面（§3.2、Table 2）

- 主样本八类中位与 Q1–Q3 → `y2024.D_GE4.main.*`、`y2024.FAT.main.*`（脚本逐项断言 8 类 × 2 组）。
- 全有效国中位 → `y2024.D_GE4.all_valid`（n=30）、`y2024.FAT.all_valid`（n=29），FAT 全有效且 ≥20 起 → `y2024.FAT.all_valid_min20`（n=22，BP7 47.60%、BP1 23.21%）。
- bootstrap 95% CI → `bootstrap.D_GE4.y2024`、`bootstrap.FAT.y2024`（Table 2 Panel B）。
- 国别极值（Panel C 与 §3.2 正文）→ `bodypart_panel.csv` 2024 主样本行（D_GE4 main_ge4=1，FAT main_fat=1）。

## 4. 合并主样本（§1、§3.4 口径）

- D_GE4 437 国年 31 国、FAT 276 国年 27 国 → `pooled_main.*.n / n_countries`。
- 合并中位（BP5 44.24%、BP6 29.36%、BP1 8.25%、BP3 5.23%、BP4 4.28%、BP7 2.58%、BP2 1.33%、OTH 0.21%，FAT BP7 43.33%、BP1 27.47%、BP4 15.71%、BP2 1.55%、BP6 1.13%、BP3 0%、BP5 0%、OTH 0%）→ `pooled_main.*`，CI → `bootstrap.*.pooled`。

## 5. 年度与配对（§3.3、Table 3–4）

- 2008–2024 年度中位与各年 n（BP5/BP6/BP1/BP7，FAT BP7/BP1/BP4）→ `annual_medians.D_GE4.*`、`annual_medians.FAT.*`，2020 年 n=1 单列值 → 同表。
- 2015→2024 配对：D_GE4 n=27、FAT n=14，差值中位、Q1–Q3、CI、升降国家数 → `paired_2015_2024.*`（脚本逐类断言 8 类 × 2 组）。

## 6. 同国同年 FAT − D_GE4（§3.4、Table 5）

- 合并 254 对 / 25 国、2024 年 12 对，八类差值中位、Q1–Q3、CI、FAT 更高对数 → `fat_minus_ge4.pooled`、`fat_minus_ge4.y2024`（脚本逐类断言）。

## 7. 敏感性（§3.5、Table 6）

- FAT 最低计数 0/10/20/30/50/100 → `sensitivity.fat_min_count`（合并与 2024 的 n、BP7、BP1）。
- UNK 门槛 10/20/30/50/100% → `sensitivity.unk_threshold`（D_GE4 合并 n 与 BP5、2024 n 与 BP5，FAT 2024 n 与 BP7）。
- b 旗标含剔（D_GE4 BP5 44.16% n=476 vs 44.24% n=437，FAT BP7 43.33% n=300 vs 276）→ `sensitivity.flag_b`。
- 2020 单列（D_GE4 28 国 BP5 43.77%、BP6 30.77%、BP1 7.97%，FAT 16 国 BP7 48.00%、BP1 24.53%、BP4 15.01%）→ `sensitivity.year_2020`。
- TOTAL 分母 2024 → `sensitivity.total_denominator_2024`（D_GE4 BP5 43.30%、BP6 30.69%、BP1 8.13%，FAT BP7 47.93%、BP1 23.29%、BP4 12.81%）。
- EU-27 基准 2023 与 2024 → `eu27_benchmark`（2023 FAT UNK 767/2996=25.6%）。

## 8. 稿内推导量（非新数据）

- 2015→2024 配对差值以百分点表述（×100），如 BP6 +1.53 pp = `paired_2015_2024.D_GE4.BP6.diff_median` 0.0153。
- 同国同年 FAT−D_GE4 差值亦 ×100（如 BP7 +41.07 pp = 0.4107）。
- 2024 FAT 30 国分布来自面板 2024 年 total_fat>0 行（含 IE 28 起全 UNK），与 `数据字典.md` §4 一致。
- 正文与摘要不含阶段 2 之外的新数字，所有四舍五入为两位小数（百分比）或四位小数（份额）。

## 9. v0.2 增补溯源（Gate B 修订）

> 新增来源：`../阶段2-Eurostat伤害部位/results_v02_revision.json`（29 项断言全过）、`../阶段2-Eurostat伤害部位/Table_S1_country_year_full.csv`（527 行 × 72 列）、`../阶段2-Eurostat伤害部位/additional_total_denominator.json`（由 `_src/round008_eurostat_bodypart/add_total_denominator_checks.py` 从 Table S1 离线复算）
> 断言脚本：`check_numbers_v02.py`（FAILS 0，摘要 200 词，引文首现 1–16，本刊自引 2 条）

| 稿件数字 | 来源键 |
|---|---|
| 有效未入主样本 D_GE4 71（29 国，flag_b 42、unk_gt20 32）、FAT 225（31 国，flag_b 41、unk_gt20 120、total_lt20 90） | `results_v02_revision.json` 的 `exclusion_lists.*.n_excluded_valid / by_reason` |
| 2024 排除国 D_GE4 CH、NL、NO 与 FAT 15 国 | `exclusion_lists` 与阶段 2 `结果.md` §样本 |
| 主样本 UNK：D_GE4 2024 中位 0.45% 最大 6.24%，合并 0.47% 最大 19.60%，FAT 2024 中位 0.00% 最大 11.76%，合并 2.30% 最大 20.00% | `total_denominator_main.*.fat_unk` |
| 2024 主样本 TOTAL 分母中位与 Q1–Q3 | `additional_total_denominator.json` 的 `y2024_main_total.*`（与 `total_denominator_main.*.y2024` 中位一致） |
| Table 3 年度 TOTAL 分母 BP5 与 BP7 | `additional_total_denominator.json` 的 `annual_main_total` |
| 2015→2024 配对检验 p 值（Wilcoxon、均值置换、中位差置换、符号检验） | `results_v02_revision.json` 的 `paired_2015_2024.*.body.*` |
| FAT−D_GE4 配对检验 2024（p=0.0022、均值置换 0.0009、中位差置换 0.0158–0.0163）与合并按 25 国均值检验 | `results_v02_revision.json` 的 `fat_minus_ge4` |
| TOTAL 分母配对差合并与 2024 中位及国家整群 CI | `additional_total_denominator.json` 的 `paired_fat_minus_ge4_total` |
| 合并主样本 TOTAL 分母 BP5 43.61%、FAT BP7 40.71%、BP1 25.38%、BP4 14.64% | `total_denominator_main.*.pooled` |
| EU-27 2023/2024 八类与 TOTAL 分母份额、UNK 权重 767/2,996=25.60% 与 785/3,027=25.93% | `eu27_benchmark`（2023、2024） |
| Figure 1–4 嵌入 | `figures/Figure1–4.png`，图注与 v0.1 相同 |

- 正文新增数值均来自上述三份文件，未引入任何人工推算的未登记数字。FAT−D_GE4 的 TOTAL 分母 2024 配对差 CI 与合并 CI 由 `add_total_denominator_checks.py` 的国家整群 bootstrap（B=2000，seed 20261223）生成。
