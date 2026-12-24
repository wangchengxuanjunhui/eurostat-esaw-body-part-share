# STROBE checklist · Eurostat ESAW body-part composition manuscript v0.2 (submission version)

> 2026-12-24｜对应稿件 `Manuscript_draft_v0.2_submission.md`（403 行，v0.2 投稿版，正文与 v0.2 逐字节一致，仅版本头、作者块与 DECLARATIONS 更新）｜状态说明：Reported = 已写，Partial = 部分写或待补充，Pending = 待补（作者声明），N/A = 不适用
> 依据：STROBE Statement（von Elm E, et al. Lancet 2007, 370:1453–1457，稿件参考文献 [16]），按观察性研究合并清单 22 个编号项展开 34 个子项（含 12 项统计方法 5 子项、13 项参加者 3 子项、14 项描述性数据 3 子项、16 项主结果 3 子项）。本稿为 Eurostat hsw_mi06 公开汇总统计的生态学国家-年描述（participants = 国家/国家-年，结局 = 记录事故的八类受伤部位构成份额，无暴露变量）。
> 本表为报告完整性核查，不代表统计结论正确或可投稿。

| # | STROBE 条目 | 稿件位置 | 状态 | 说明 |
|---|---|---|---|---|
| 1a | 标题或摘要中用通用术语指明研究设计 | Title L3, Abstract L15 | Reported | Title 写明 "a descriptive ecological analysis"，Abstract 首句 "We analysed Eurostat European Statistics on Accidents at Work data (hsw_mi06; NACE A, C–N) for 31 countries, 2008–2024" |
| 1b | 摘要给出信息均衡的概述 | Abstract L15 | Reported | 非结构摘要 200 词（≤200，`check_numbers_v02.py` 断言），含数据来源与口径（hsw_mi06，NACE A、C–N，31 国 2008–2024）、主样本口径（八类合计分母、次分母 TOTAL、unknown≤20% 且无 b 旗标、FAT 另需 ≥20 起）、主样本 437 个 D_GE4 国年（31 国）与 276 个 FAT 国年（27 国），2024 年 27 与 14 国，2024 中位份额与 TOTAL 分母值，254 对 FAT−D_GE4 差，2015→2024 下肢 +1.53pp（24/27 国，Wilcoxon p = 0.0003），无因果表述。CI 在正文与表 2 至表 5 报告，摘要未列 |
| 2 | 科学背景与立论依据 | 1. INTRODUCTION L23–29 | Reported | 全球职业伤害负担 [1]，ESAW 定义与 Eurostat 按受伤部位发布 31 国 2008 年起数据 [2,3]，Statistics Explained 官方产品只报 2023 EU 合计构成 [4]，单国与行业研究 [5–11]，ESAW 编码信效度、漏报、跨国事故率差异与 unknown 份额及小计数限制 [12–15]，空白为欧洲记录性致死与非致死的受伤部位构成此前无跨国描述 |
| 3 | 明确研究目标（含假设） | 1. INTRODUCTION L31 | Reported | 四个问题：(i) 2024 年非致死与致死各受伤部位份额，(ii) 2015 至 2024 同国构成变化，(iii) 同国年 FAT 与 D_GE4 构成差异，(iv) 对完整度门槛、最小致死计数、断点旗标与分母选择的敏感性。明示 descriptive and ecological，不设方向性假设 |
| 4 | 在正文早期给出研究设计要素 | Title L3, Abstract L15, §2.1 L39, §2.2 L55–57 | Reported | 基于 Eurostat ESAW hsw_mi06 已发布汇总统计的跨国生态学国家-年描述，31 国 × 17 年，2008–2024，国家年为国家层次观察单位 |
| 5 | 研究现场、地点、相关日期 | §2.1 L39, L41, §3.1 L81 | Reported | Eurostat dissemination API（JSON-stat 2.0）2026-12-24 检索，hsw_mi06 更新日 2026-09-25，DOI 10.2908/HSW_MI06，31 个两字母国家码逐一列出，研究期 2008–2024，排除聚合码，unit=NR，nace_r2=A_C-N，severity 三类 TOTAL、D_GE4、FAT |
| 6a | 纳入/排除标准、来源与选择方法 | §2.2 L55–57, §3.1 L81–89, Table 1 L173–197, Table S1 | Reported | 有效国年 = 八类合计 > 0（D_GE4 有总数 516 中 508 有效，FAT 513 中 501 有效），八类合计为 0 的全 unknown 国年排除并逐一列名（D_GE4 8 个，FAT 12 个）。主样本 = 有效且 unknown 份额 ≤0.20 且无 b 旗标，FAT 另需八类合计 ≥20 起。2015 与 2024 为配对比较年。2024 主样本 D_GE4 27 国（排除 CH、NO、NL）与 FAT 14 国（IE 全 unknown，9 国 unknown>20%，6 国 <20 起，EE 双命中），阈值 10–100% 与 0–100 起做敏感性，Table S1 给全 527 国年纳入旗标与排除原因 |
| 6b | 配对研究给出配对标准 | §2.2 L57, §2.3 L65–67 | N/A | 非配对研究设计。2015 与 2024 同国比较与同国年 FAT−D_GE4 差均为同一国家内部配对，不是匹配对照设计 |
| 7 | 明确定义结局、暴露、预测因子、混杂因素、效应修饰因子 | §2.1 L41–51, §2.2 L55–57, §2.3 L63–69 | Reported | 结局 = 八类（BP1 至 BP7 与 OTH）部位份额，主分母为八类合计（公式 L45），次分母为严重度 TOTAL（公式 L49），并报 unknown 份额（UNK/TOTAL）、覆盖比（八类合计/TOTAL）与同国年 FAT−D_GE4 差。无暴露变量、无混杂调整、无交互检验，hsw_mi06 无 age 与 sex 维度（L41）故无法分层 |
| 8 | 给出诊断标准（如有） | §2.1 L39–41, §2.2 L57, §2.3 L69, §4 L145 | Reported | hsw_mi06 severity 三类 TOTAL、D_GE4（≥4 个完整日历日缺勤的非致死事故）、FAT（事故后 1 年内死亡）逐一定义（L41），bodypart 十类逐一列明（BP1 头、BP2 颈、BP3 背、BP4 躯干与内脏、BP5 上肢、BP6 下肢、BP7 全身与多部位、OTH、TOTAL、UNK），unit=NR 为唯一可用单位，nace_r2=A_C-N，b 断点旗标与 unknown 份额规则见 L57，无外部诊断检验 |
| 9 | 说明为控制潜在偏倚所做的努力 | §2.4 L73, §4 L145, Limitations L149 | Reported | 列举国家报告制度在记录与部位分类上的差异、unknown 份额、断点旗标、致死小计数、报告实践随时间变化、行业与就业结构生态混杂等潜在偏倚，应对含 unknown 份额 ≤20% 门槛、剔 b 旗标年、FAT ≥20 起门槛、0–100 起与 10–100% 阈值敏感性、含全部 b 旗标敏感性、TOTAL 分母对照、EU-27 基准、国家整群 bootstrap 与国家为单元检验，并明示未预注册、未纳入报告系统质量、就业结构或伤害机制信息 |
| 10 | 说明样本量如何确定 | §2.4 L73, §3.1 L81–89, Table 1 L177–195, Figure 1 L371 | Reported | 无先验样本量或功效计算（描述性，纳入全部有效国年）。527 潜在国年 → D_GE4 516 / FAT 513 有总数 → 508 / 501 有效 → 主样本 437 国年 31 国 / 276 国年 27 国，2024 年 27 / 14 国 |
| 11 | 说明定量变量如何处理 | §2.1 L43–51, §2.3 L63–69 | Reported | 份额由计数按两个公式计算（L45, L49），中位与四分位用同一 index-based 四分位法（L63），bootstrap 95% 区间用国家整群重抽样 2,000 次百分位法（seed 20261223，L65，配对年成对进入、FAT−D_GE4 对随国家全部保留），配对检验用 Wilcoxon 符号秩（含并列校正正态近似）、符号翻转置换 20,000 次与精确二项符号检验（L67），缺失不插补（L73） |
| 12a | 统计方法（含混杂控制） | §2.3 L63–69 | Reported | 描述性汇总（中位、四分位、极差、国家数）、年度中位表、同国配对差、同国年 FAT−D_GE4 差、国家整群 bootstrap 区间、国家为单元的 Wilcoxon、符号翻转置换（均值与中位分别）与精确符号检验、EU-27 从发布计数汇总（不设 unknown 门槛）。明示描述性生态学，无回归模型、无混杂控制、无因果解释。软件版本 Python 3.14.7、NumPy 2.5.3、pandas 3.1.1、SciPy 1.18.1（L69） |
| 12b | 亚组与交互分析方法 | §2.3 L63–69, §3.2–3.5, Tables 2–6 | Reported | 按严重度（D_GE4/FAT）、年份（2008–2024 年度与 2015/2024 配对）、unknown 阈值（10–100%）、最小致死计数（0–100 起）、b 旗标（剔、含、2020 单列）、分母（八类合计 vs TOTAL）、EU-27 基准分层描述，未做交互检验（描述性设计） |
| 12c | 缺失数据处理 | §2.2 L55–57, §2.4 L73, §3.1 L81–89, Table 1, Table S1 | Reported | 不插补。八类合计为 0 的全 unknown 国年排除并逐一列名（D_GE4 8 个：NL 2008–2013、PT 2008、UK 2008，FAT 12 个：IE 2024、NL 2011–2013、NO 2018–2022、PT 2008、SE 2020、UK 2008），UK 2020–2024 等缺失同表反映。unknown 份额中位 D_GE4 0.54%（Q3 1.77%）、FAT 5.56%（Q3 20.41%），覆盖比中位 0.9946 与 0.9437。主样本 unknown 中位 2024 年 D_GE4 0.45%、FAT 0.00%，合并 0.47% 与 2.30%。Table S1 列全 527 国年计数、两种分母份额、覆盖比、unknown 份额、旗标与排除原因 |
| 12d | 抽样策略与权重 | §2.3 L65–69, §3.1 L81, §3.5 L127, Table 5, Table 6 | Reported | 使用已发布汇总计数、无个体抽样权重，每个国年贡献一个份额，跨国中位按国年等权。区间用国家整群 bootstrap，合并 FAT−D_GE4 的 254 对先按 25 国求均值再做国家为单元检验（L67）。EU-27 汇总由政府发布计数计算且不设 unknown 门槛，与各国中位构造不同（L127） |
| 12e | 敏感性分析 | §2.3 L69, §3.5 L121–127, Table 6 L318–366 | Reported | 最小致死计数 0/10/20/30/50/100（2024 中位 49.84–53.02%，Table 6 Panel A），unknown 阈值 10/20/30/50/100%（2024 D_GE4 上肢 43.72–43.96%、FAT 多部位 47.60–51.85%，Panel B），含全部 b 旗标（合并 D_GE4 上肢 44.16% 对 44.24%，FAT 多部位 43.33% 对 43.33%，Panel C），2020 单列（D_GE4 28 国 43.77%、FAT 16 国 48.00%），TOTAL 分母（2024 D_GE4 43.30%、FAT 47.93%），EU-27 基准 2023 与 2024 |
| 13a | 各阶段参加（国家-年/国家）数 | §2.3 L65–67, §3.1 L81–89, Table 1 L177–195, Table S1, Figure 1 L371 | Reported | 527 潜在 → 516/513 有总数 → 508/501 有效 → 主样本 437 国年 31 国（D_GE4）与 276 国年 27 国（FAT）→ 有效未入主样本 71（29 国）与 225（31 国）→ 2024 年 27/14 国。2015 与 2024 配对 27 国（D_GE4）与 14 国（FAT），合并同国年 FAT−D_GE4 254 对 25 国，2024 年 12 对。各 n 口径由 `check_numbers_v02.py` 断言 |
| 13b | 未参加原因 | §3.1 L81–89, Table 1 L179–197, Table S1 | Reported | 全 unknown 国年按国家与年份逐一列名（D_GE4 8 个、FAT 12 个），D_GE4 有效未入主样本 71 个（42 个 b 旗标，32 个 unknown>20%，有重叠），FAT 225 个（41 个 b，120 个 unknown>20%，90 个 <20 起，有重叠）。42 个 b 旗标国年分布（2020 年 28 国加其余 14 国年）。2024 具体排除国与数值（D_GE4：CH 95.1%、NO 86.1%、NL 22.3%。FAT：IE 28 起全 unknown、9 国 unknown>20%、6 国 <20 起含 CY 4、IS 5、LU 3、MT 4、SI 13、SK 19）。Table S1 逐行给出排除原因 |
| 13c | 流程图 | Figure legends L370–371, `figures/Figure1.png/.tif` | Reported | Figure 1 呈现 527 → 516/513 → 508/501 → unknown≤0.20 且无 b 旗标（FAT 另 ≥20 起）→ 2024 主样本 27/14 国。Figure 1 至 4 为 600 dpi PNG 与 RGB LZW TIFF，`make_figures.py` 断言通过，`figure_captions.md` 标题已同步 v0.2 且四条图注与稿 L371、L374、L377、L380 逐字一致 |
| 14a | 参与者特征（含暴露/结局分布） | §3.1 L81–89, §3.2 L93–99, §3.3 L103–107, §3.4 L111–117, Tables 1–6 | Reported | 覆盖比中位 D_GE4 0.9946（Q1 0.9821–Q3 0.9984，≥0.95 占 87.60%）、FAT 0.9437（Q1 0.7949–Q3 1.0000，≥0.95 占 48.93%），unknown 中位 0.54% 与 5.56%。2024 主样本 D_GE4 BP5 43.96%、BP6 30.83%、BP1 8.19%，FAT BP7 49.84%、BP1 23.47%、BP4 13.39%。国别范围 D_GE4 BP5 22.80%（MT）至 51.17%（SI），FAT BP7 4.55%（NL）至 70.57%（ES）。九类部位中位份额、2015–2024 配对与 254 对差见 Tables 2–5 |
| 14b | 各变量缺失数 | §2.4 L73, §3.1 L81–89, Table 1 L177–195, Table S1 | Reported | 有效国年八类计数无缺失，全 unknown 国年 D_GE4 8 个、FAT 12 个，unknown 份额中位与 Q3 分列，覆盖比 ≥0.95 比例 87.60% 与 48.93%，42 个 b 旗标国年，2024 年 FAT 少于 10、20、30、50 起的国家数 4、7、12、18，Table S1 全 527 国年逐行列出计数、份额、旗标与排除原因 |
| 14c | 随访时间概述 | §2.1 L39, §3.1 L81, Table 1, Table 3 L235–256 | Reported | 31 国 × 17 年（2008–2024）= 527 潜在国年，516/513 有总数，508/501 有效，非平衡面板，主样本 D_GE4 437 国年 31 国、FAT 276 国年 27 国，2024 年 27/14 国，按年度横断面汇总，不是随访研究 |
| 15 | 报告结局事件数或汇总测量 | §3.1–3.5, Tables 1–6, Table S1 | Reported | 报国年计数、覆盖率、unknown 份额、年度中位、合并与年度份额及范围、2015→2024 配对差、同国年 FAT−D_GE4 差、bootstrap 95% 区间与检验 p 值。结局为汇总构成份额，不是个体事件计数 |
| 16a | 主要结果（含 CI） | §3.2 L93–99, §3.3 L103–107, §3.4 L111–117, §3.5 L121–127, Tables 2–6 | Reported | 2024 主样本 D_GE4 BP5 43.96%（bootstrap 95% CI 40.54–45.40，n=27）、BP6 30.83%（29.23–32.25）、BP1 8.19%（7.19–9.29）。FAT BP7 49.84%（40.87–60.00，n=14）、BP1 23.47%（20.44–28.83）、BP4 13.39%（7.86–18.14）。TOTAL 分母 D_GE4 BP5 43.30%（40.11–45.34）、FAT BP7 47.93%（40.00–60.00）。2015→2024 D_GE4 BP6 +1.53pp（1.02–2.35，24 升 3 降，Wilcoxon p = 0.0003），BP5 −1.15pp（−2.99–0.42，Wilcoxon p = 0.0345）。合并 254 对 FAT−D_GE4：BP7 +41.07pp（38.22–48.07，247/254）、BP1 +17.39pp（14.57–21.74，249/254）、BP5 −43.33pp（−45.34 至 −40.66，2/254）。2024 年 12 对五部位同向（Wilcoxon p = 0.0022） |
| 16b | 类别边界 | §2.1 L41–51, §2.2 L55–57, §2.3 L63–69, Tables 2–6 notes | Reported | 八类 = BP1 头、BP2 颈、BP3 背、BP4 躯干内脏、BP5 上肢、BP6 下肢、BP7 全身多部位、OTH，主分母八类合计，次分母严重度 TOTAL，unknown 份额 UNK/TOTAL，覆盖比八类合计/TOTAL。unknown 门槛 0.20 与 FAT 最低 20 起，b 旗标剔除，NACE A、C–N，无 age 与 sex，31 个两字母国家码，bootstrap seed 20261223，2015 与 2024 为配对年，2020 单列 |
| 16c | 绝对风险或绝对水平 | §3.2 L93–99, Table 2, L233, L145, L153 | Reported | 报绝对份额与水平：2024 主样本 D_GE4 BP5 43.96%、BP6 30.83%、BP1 8.19%，FAT BP7 49.84%、BP1 23.47%、BP4 13.39%，TOTAL 分母 47.93%、23.29%、12.81%。明示份额为八类合计构成比例，不是每名工人风险或发生率（L233 "Shares are proportions of the eight-category sum and are not per-worker risks"，L145 第四点） |
| 17 | 其他分析 | §3.3 L103–107, §3.5 L121–127, Tables 3–6 | Reported | 年度中位（Table 3），2015→2024 配对变化与检验（Table 4），同国年 FAT−D_GE4 差与 TOTAL 分母（Table 5），敏感性（最小致死计数、unknown 阈值、b 旗标含与剔、2020 单列、TOTAL 分母、EU-27 基准，Table 6），未做趋势建模或回归 |
| 18 | 主要发现的总结 | §4. DISCUSSION L133 | Reported | 总结合并结论：记录性职业伤害部位构成随严重度明显不同，2024 非致死集中在上肢 43.96% 与下肢 30.83%，致死集中在全身多部位 49.84%、头 23.47%、躯干内脏 13.39%，同国年 FAT 较 D_GE4 多部位高约 41pp、头高约 17pp、上肢低约 43pp，2015 至 2024 非致死下肢升 1.53pp（24/27 国，Wilcoxon p = 0.0003）而上肢降 1.15pp，致死无一致变化 |
| 19 | 局限性 | §4 L145, Limitations L149 | Reported | 集中列出测量与研究设计局限：部位编码依赖国家记录实践且 unknown 未插补，活动范围仅 NACE A、C–N 不可外推全经济，无 age 与 sex 维度，计数无就业分母只描述记录事故构成而非风险，部分年份合格国家少，FAT 与 D_GE4 定义不可互换，生态学汇总不可估计个体风险或国家政策因果，未预注册，未纳入报告质量、就业结构或伤害机制信息 |
| 20 | 研究结果的可解释性 | §4 L135–145 | Reported | 与 EU-27 官方产品 [4] 并列（EU-27 2023 D_GE4 上肢 43.38%、FAT 多部位 44.55% 对国别中位 49.84%）并说明汇总与未加权中位差异来源。解释同国年 FAT−D_GE4 差只是病例构成差异，不能读作每名工人风险。2015 至 2024 变化给出报告与编码实践、行业与就业构成、真实分布三类可能，明写 "cannot be distinguished with these data" 与 "a change in the recorded composition rather than as evidence of a change in injury risk"，未评价预防措施优先级 |
| 21 | 研究结果的可推广性 | §4 L145, L149, Conclusions L153 | Reported | 明示活动范围限 NACE A、C–N 且 "cannot be generalised to the whole economy"，无 age 与 sex 维度，生态学汇总不能估计个体风险或暴露，结论限定 31 个欧洲国家 2008–2024 已发布汇总数据，并建议比较时报告 unknown 份额、最小计数、断点旗标与分母选择 |
| 22 | 资金 | DECLARATIONS L159–L169, 作者块 L7–L11 | Reported | 投稿版 v0.2_submission 已按事实填写全部声明：作者块与通讯（Chengxuan Wang，中国矿业大学安全工程学院，ORCID 0009-0002-9609-2968，16263597@cumt.edu.cn），Ethics/Consent 不适用（公开汇总统计、无个体数据），Availability 含公开仓库 https://github.com/wangchengxuanjunhui/eurostat-esaw-body-part-share，Competing interests 无，Funding 无专项资助，Authors' contributions、Acknowledgements、AI 使用披露与 STROBE 清单均已写入 |

## 汇总

| 状态 | 条数 | 条目 |
|---|---:|---|
| Reported | 33 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22 |
| Partial | 0 | 无 |
| Pending | 0 | 无 |
| N/A | 1 | 6b（非配对研究） |

说明：34 个展开子项中 Reported 33、Partial 0、Pending 0、N/A 1。核对依据：`Manuscript_draft_v0.2_submission.md` 403 行（正文、表、图注、文献与 v0.2 逐字节一致），Table 1 L173–197、Table 2 L199–233、Table 3 L235–256、Table 4 L258–286、Table 5 L288–316、Table 6 L318–366，Figure legends L368–380，References L384–401（16 条含 STROBE [16]），`figures/`（Figure1–4 各 600 dpi PNG 与 TIFF、`figure_captions.md`、`figure_sources.json`、`make_figures.py`），`阶段2-Eurostat伤害部位/Table_S1_country_year_full.csv`（527 数据行 × 72 列），`results_stage2.json`、`results_v02_revision.json`、`additional_total_denominator.json` 与 `check_numbers_v02_submission.py`（FAILS 0，摘要 200 词，引文首现 1–16，Industrial Health 本刊自引 2 条）。本表按 STROBE 官方编号 12–16 展开子项。

## 本轮同步与未改项

- 对照 `Manuscript_draft_v0.2.md` 新建本清单。同步 `figures/figure_captions.md` 标题由 `Manuscript_draft_v0.1.md` 改为 `Manuscript_draft_v0.2.md`，四条图注与稿 L371、L374、L377、L380 逐字核对一致且未改文字与图件。
- 未改 `Manuscript_draft_v0.2.md`、Table 1–6、`Table_S1_country_year_full.csv`、`results_stage2.json`、`results_v02_revision.json`、`additional_total_denominator.json`、投稿锁、投稿台账与看板。

## 参考文献核验附记

- 沿用 `References_verified.md`（v0.1 建立）：15 条带 DOI 文献经 reference_verify 全 VERIFIED，含 2 条 Industrial Health 本刊自引 [5] Win 2021 与 [6] Vyas 2011，另 1 条 Eurostat Statistics Explained 官方页面 [4] 经核对 HTTP 200。
- v0.2 未增删或改动参考文献列表，引文首现顺序 1–16 连续，由 `check_numbers_v02.py` 断言。
