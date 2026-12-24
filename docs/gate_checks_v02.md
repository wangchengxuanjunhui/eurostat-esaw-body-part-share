# 门禁核验 v0.2 — Eurostat ESAW 伤害部位构成与严重度梯度（hsw_mi06）

- 日期：2026-12-24
- 对象：`Manuscript_draft_v0.2.md`（Industrial Health 格式修订稿，回应 Gate B）

| 检查 | 命令 | 结果 |
|---|---|---|
| 数字与引文断言 | `python check_numbers_v02.py` | FAILS 0，摘要 200 词（≤200），引文首现顺序 1–16 连续，16 条文献齐全，Industrial Health 自引 2 条（#5 Win 2021、#6 Vyas 2011，满足 2–3），版本头自引数改为 2，阶段 2 的 20 项断言与 v0.2 修订的 29 项断言全过，Table S1 527 行 × 72 列存在，Table 3 全部 16 个年度行逐格与 `results_stage2.json` 和 `additional_total_denominator.json` 一致，TOTAL 分母、排除清单、配对检验 p 值、TOTAL 分母配对差、EU-27 2023/2024 均通过断言 |
| 中文写作规范 | `python _ops/scripts/writing_check.py Manuscript_draft_v0.2.md` | 通过，引号 0、破折号 0、分号 0、省略号 0、AI 腔词无（Revision_notes_v0.2.md 同过） |
| 投稿机械门禁 | `python ~/.dsh/skills/submission-gate/scripts/gate_text.py Manuscript_draft_v0.2.md` | FAIL 0 / WARN 0，可交付，口径清单逐条人工核对通过（2024 主样本 n=27/14 与 TOTAL 分母列 n=27/14、全有效 n=30/29、配对 n=27/14、合并配对 254 对、b 旗标含剔 n=476/437/300/276、UNK 门槛 n、FAT 门槛 n、EU-27 基准） |
| 写作门禁 | `python ~/.dsh/tools/writing-gate/writing-gate.py Manuscript_draft_v0.2.md` | PASS，AI 率 58.1 low（v0.1 为 61.9 low），0 AI 腔命中，1 处防御性提示为合法局限边界表述，人工复核保留 |
| 参考文献 | 沿用 v0.1 的 `References_verified.md` | 15 条带 DOI 条目此前已全 VERIFIED，另有 1 条 Eurostat Statistics Explained 官方页面，正文引用顺序与文献未改 |
| 阶段 2 对账 | `results_stage2.json` + `results_v02_revision.json` + `additional_total_denominator.json` | 阶段 2 断言 20/20 与 v0.2 修订断言 29/29 全过，`additional_total_denominator.json` 由 `_src/round008_eurostat_bodypart/add_total_denominator_checks.py` 从 Table S1 离线复算，TOTAL 分母 2024 中位与修订 JSON 逐项一致 |
| 图件 | `figures/` | Figure1–4 沿用已目检的 600 dpi PNG 与 RGB LZW TIFF，图注未改，v0.2 在 Figure legends 以相对路径嵌入 4 张 PNG |

## 本轮未做 / 下一步

- STROBE 清单 v0.2（对照 v0.2 行号）、公开仓库同步 v0.2 与 Table S1
- v0.2_submission、Industrial Health 排版 review copy、Cover Letter、门 A 逐页目检与投稿
