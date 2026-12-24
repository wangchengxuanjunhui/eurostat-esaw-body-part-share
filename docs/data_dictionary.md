# 阶段 2 · 数据字典：Eurostat ESAW 伤害部位构成与严重度梯度面板（2008–2024）

> 2026-12-24 ｜ round-008 候选 1 ｜ 离线构建自阶段 1 缓存 `../阶段1-Eurostat伤害部位/_cache/hsw_mi06_NR_all.json`（只读 Eurostat dissemination API 原始响应）
> 脚本：`build_bodypart_panel.py` → `bodypart_panel.csv`、`results_stage2.json`

## 1. 数据来源与口径

- 主数据集：Eurostat ESAW `hsw_mi06`，标题 "Accidents at work by part of body injured and severity (NACE Rev. 2 activity A, C-N)"，DOI 10.2908/HSW_MI06，官方更新时间 2026-09-25，API 返回 2008–2024 共 17 年。
- 筛选：`unit=NR`（事故计数），`nace_r2=A_C-N`（仅此一个口径），`bodypart` 取 BP1–BP7、OTH、TOTAL、UNK 共 10 类，`severity` 取 TOTAL、D_GE4、FAT，`geo` 保留两字母国家代码（31 国：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK）。
- 维度限制：无 age、无 sex 维度，不能做年龄或性别分层，只按受伤部位与严重度展开。
- `D_GE4`：非致死事故（事故后至少 4 个完整日历日缺勤）官方计数。`FAT`：致死事故（事故后 1 年内死亡）官方计数。`TOTAL`：全部记录事故数。
- 八类部位（主分析类别）：BP1 头部、BP2 颈部、BP3 背部、BP4 躯干与内脏、BP5 上肢、BP6 下肢、BP7 全身与多处、OTH 其他。`UNK` 为未指明部位。
- 主分母为八类合计（BP1–BP7 + OTH），同时报告 `UNK` 份额与覆盖比 `八类合计 / TOTAL`。`unit=PC` 的官方百分比以 TOTAL 为分母，本轮未单独拉取，阶段 3 可作交叉核对。

## 2. 面板规模

- `bodypart_panel.csv`：31 国 × 17 年（2008–2024）共 527 个国年网格。
- `D_GE4`：有 TOTAL 大于 0 的 516 个国年，其中八类合计大于 0 可算份额的 508 个（8 个国年 TOTAL 大于 0 但八类合计为 0 或缺失：NL 2008–2013、PT 2008、UK 2008）。
- `FAT`：有 TOTAL 大于 0 的 513 个国年，其中可算份额的 501 个（12 个国年八类合计为 0 或缺失：IE 2024、NL 2011–2013、NO 2018–2022、PT 2008、SE 2020、UK 2008）。
- 主样本 `main_ge4`：437 个国年、31 国（8 个不可算 + 32 个 UNK 份额大于 20% + 42 个非 b 旗标年，含 3 个重叠）。
- 主样本 `main_fat`：276 个国年、27 国（501 个可算国年中，120 个 UNK 份额大于 20%、41 个 b 旗标年、75 个 TOTAL 小于 20 起，含重叠）。
- 2024 年：`D_GE4` 主样本 27 国（剔除 CH、NL、NO）。`FAT` 主样本 14 国（29 个可算国年中剔除 UNK 份额大于 20% 的 9 国与 TOTAL 小于 20 起的 6 国）。
- `results_stage2.json` 的 `assertions` 存 20 项与阶段 1 对账断言，全部通过。

## 3. 字段说明（bodypart_panel.csv）

| 字段 | 类型 | 说明 |
|---|---|---|
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2008–2024 |
| flag_b | 0/1 | 该国年任一部位或严重度单元格带 `b`（时间序列断点）旗标，共 42 个国年（2020 年 28 国，其余年份 14 国年） |
| total_ge4 | 数值 | D_GE4 的 TOTAL 计数 |
| eight_ge4 | 数值 | D_GE4 的八类部位计数合计 |
| unk_ge4 | 数值 | D_GE4 的 UNK 计数 |
| cov_ge4 | 数值 | 覆盖比 `eight_ge4 / total_ge4` |
| unk_share_ge4 | 数值 | `unk_ge4 / total_ge4` |
| n_bp1_ge4 … n_oth_ge4 | 数值 | 八类部位各自的 D_GE4 计数 |
| share_bp1_ge4 … share_oth_ge4 | 数值 | 八类部位各自占八类合计的份额 |
| valid_ge4 | 0/1 | `total_ge4>0` 且 `eight_ge4>0` |
| main_ge4 | 0/1 | 主样本 D_GE4：`valid_ge4=1`、`unk_share_ge4≤0.20`、`flag_b=0` |
| main_ge4_b_incl | 0/1 | 敏感性用：`valid_ge4=1`、`unk_share_ge4≤0.20`，不剔 b 旗标年 |
| total_fat / eight_fat / unk_fat / cov_fat / unk_share_fat | 数值 | FAT 的对应计数、覆盖比与 UNK 份额 |
| n_bp1_fat … n_oth_fat、share_bp1_fat … share_oth_fat | 数值 | FAT 八类部位计数与占八类合计份额 |
| valid_fat | 0/1 | `total_fat>0` 且 `eight_fat>0` |
| fat_min20 | 0/1 | `valid_fat=1` 且 `total_fat≥20` |
| main_fat | 0/1 | 主样本 FAT：`valid_fat=1`、`unk_share_fat≤0.20`、`flag_b=0`、`total_fat≥20` |
| main_fat_b_incl | 0/1 | 敏感性用：`valid_fat=1`、`unk_share_fat≤0.20`、`total_fat≥20`，不剔 b 旗标年 |

## 4. 缺失与旗标实测

- 覆盖比 `eight/total` 在全部有 TOTAL 的国年上：D_GE4 中位 0.9946（Q1 0.9821，Q3 0.9984），≥0.95 占 87.60%。FAT 中位 0.9437（Q1 0.7949，Q3 1.0000），≥0.95 仅占 48.93%。
- UNK 份额：D_GE4 中位 0.54%（Q3 1.77%），UNK 份额 ≤20% 的国年占 92.44%。FAT 中位 5.56%（Q3 20.41%），UNK 份额 ≤20% 的国年占 74.46%。
- 2024 年 UNK 份额大于 20% 的国年：D_GE4 为 CH 95.1%、NO 86.1%、NL 22.3%。FAT 为 NO 87.0%、SE 77.1%、FR 70.0%、HR 63.4%、DK 33.3%、IT 32.5%、EE 28.6%、CZ 26.9%、LV 24.0%，另有 IE 28 起全部 UNK 致八类合计为 0 不可算。
- b 旗标：国家层面共 42 个国年带 `b`，其中 2020 年 28 国，其余为 2011 年 2 国、2013 年 1 国、2014 年 5 国、2017 年 2 国、2019 年 1 国、2022 年 1 国、2023 年 2 国。主样本剔除全部 b 旗标年，2020 年单列报告。
- FAT 最低计数：2024 年各国 FAT 中位 34.5 起、最小 3 起，小于 10 起 4 国、小于 20 起 7 国、小于 30 起 12 国。
