# Eurostat ESAW 伤害部位构成与严重度梯度：阶段 1 正式查新与可行性简报（round-008 候选 1）

> 日期：2026-12-24 ｜ 性质：阶段 1 正式查新，承接同日《可行性前置核查简报》
> 数据依据：同目录 `stage1_bodypart_check.json`、`_cache/hsw_mi06_NR_all.json`（只读 Eurostat API，未改稿件、台账或锁）
> 检索工具与时间：paper_search（OpenAlex、Crossref、Europe PMC 等多源）、web_search，2026-12-24 中午

## 1. 检索式与覆盖

- 检索式 A：`occupational accidents injured body part Eurostat ESAW severity distribution cross-country Europe`，OpenAlex、Crossref、Europe PMC 共返回 8 条，无同题。
- 检索式 B：`fatal non-fatal occupational injury body part pattern head upper lower extremities multiple sites Europe`，OpenAlex、Crossref、Europe PMC 共返回 8 条，无同题。
- 检索式 C：`"part of body injured" occupational accidents Europe comparison countries`，OpenAlex、Crossref 共返回 8 条，Semantic Scholar 限流未返回，记为检索缺口。
- 网页核对：检索 Eurostat Statistics Explained 的 Accidents at work 系列，核对官方是否已按受伤部位给出跨国比较。

## 2. 检出的邻近文献与官方统计产品

| 来源 | 做了什么 | 与本篇的差别 |
|---|---|---|
| [Accidents at work - statistics by economic activity](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/70752.pdf)（Eurostat Statistics Explained） | 在 Analysis by injured body part 一节以 EU-27 合计口径给出 2023 年非致死与致死事故的受伤部位构成（Figure 3 与 Figure 4），非致死以 39.8% 的上肢居首、下肢约三成 | 仅为 EU 合计层面与按 NACE 行业分组，未给 31 国跨国分布、国家间离散、2008–2024 时间序列，也未给同国致死与非致死的配对差 |
| [Accidents at work statistics](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11539.pdf)（Eurostat Statistics Explained 总览） | 介绍 ESAW 口径与总体事故指标，说明 ESAW 也收集受伤部位数据但正文未展开部位分析 | 总览页，无部位跨国比较 |
| [Accidents at work - statistics on causes and circumstances](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/70753.pdf)（Eurostat Statistics Explained） | 按事故地点、工作过程与接触方式分析 ESAW | 非受伤部位维度，且为 EU 与行业层面 |
| [Risk Profiling from the European Statistics on Accidents at Work (ESAW) Accidents Databases: A Case Study in Construction Sites](https://doi.org/10.3390/ijerph16234748)（Lombardi、Fargnoli、Parise 2019，IJERPH） | 用 ESAW 数据库做建筑工地风险画像 | 单行业案例，不做全部 NACE A,C-N 的跨国部位构成与严重度配对 |
| [Predicting the severity of occupational accidents in the construction industry using standard and regularized logistic regression models](https://doi.org/10.28948/ngumuh.1212385)（Toptancı、Erginel、Acar 2023） | 土耳其建筑事故严重度建模 | 单国单行业，非 ESAW 跨国构成 |
| [Working conditions and occupational accidents: focus on indicators of non-standard work arrangements in Belgium and Europe](https://biblio.ugent.be/publication/8538983)（Alali 2017，根特大学学位论文） | 比利时与欧洲非标准用工的事故指标 | 非标准用工主题，不涉受伤部位构成 |
| [ANALYSIS OF THE ACCIDENTS AT WORK IN THE EUROPEAN UNION](https://doi.org/10.22190/fuwlep2303157r)（Rađenović 2023） | 欧盟工伤总体统计描述 | 总体指标描述，无部位维度 |
| [Impact of risk mitigation strategies on non-fatal injuries in the construction sector in qatar: a retrospective analysis](https://doi.org/10.1007/s00420-025-02126-x)（Soubra 等 2025） | 卡塔尔建筑行业非致死伤害回顾分析 | 单国单行业 |
| [Magnitude, characteristics, and factors associated with severe occupational injuries among patients presenting to emergency departments in Addis Ababa, Ethiopia](https://doi.org/10.1186/s12873-026-01643-3)（Mulugeta 等 2026） | 埃塞俄比亚急诊严重工伤特征 | 单国医院样本，非 ESAW 行政数据 |
| [Occupational Injuries in Automobile Repair Workers](https://doi.org/10.2486/indhealth.ms1294)（Vyas、Das、Mehta 2011，Industrial Health） | 汽车维修工人受伤模式 | 单职业人群，可作讨论文献 |

## 3. 查新判定

- 直接同题未检出：三组检索式在 OpenAlex、Crossref 与 Europe PMC 均未检出 ESAW 行政数据按受伤部位、31 国、致死与非致死双口径的跨国构成比较论文。
- 官方产品存在邻近内容，但口径不同：Statistics Explained 的 Accidents at work - statistics by economic activity 在 2023 年 EU-27 合计口径下给出非致死与致死事故的受伤部位构成（Figure 3 与 Figure 4），这属于官方 EU 层面的描述，未按国家给出分布比较，也未报告长期变化与同国严重度配对差。本篇在引言与讨论中须正面引用该官方页面并说明增量，避免被审稿人视为重复官方描述。
- 与在投论文的区分：IH-2026-0592-OA 用 Phase III 的 deviation 做事故情形，IH-2026-0593-OA 用缺勤时长，IH-2026-0594-OA 用 ISCO 职业大类，IH-2026-0589-OA 用总体发生率趋同，IH-2026-0590-OA 用企业规模，IH-2026-0591-OA 用年龄梯度。本篇用 bodypart 与 severity 两个维度，主指标是部位构成份额与同国致死减非致死的部位谱差，与上述六篇 ESAW 稿的数据集、维度与问题均不重合。
- 新颖性缺口定位：现有研究要么是单国单行业的部位或严重度模型，要么是 Eurostat 的 EU 合计描述，缺少 31 国跨国部位构成分布、国家间离散、分类完整度约束下的稳健比较，以及同国致死与非致死的配对差。
- 检索缺口如实记录：Semantic Scholar 本轮限流，Google Scholar 与 arXiv 本轮未跑。写作阶段补检，不在方法中宣称全库穷尽。

## 4. 阶段性结论

GO（有条件）：直接同题未检出，官方统计产品为 EU 合计口径，可在引言中引用并区分。进入阶段 2 建立 `阶段2-Eurostat伤害部位/`，产出数据字典与分析计划，并把前置核查的约束写入分析计划：八类部位合计为主分母并报告 UNK 份额，主样本 UNK≤20% 分类完整度门槛，FAT 最低计数≥20 起并做门槛敏感性，2020 年等 b 旗标年份单列或剔除，主配对用 2015 与 2024。

## 5. 下一步

阶段 2：落数据字典（hsw_mi06 维度、31 国代码、BP 各类定义、UNK 与 b 旗标定义、覆盖比口径）与分析计划（主表约 5 张、图约 4 幅、敏感性清单），复用本轮缓存不再重复拉全量原始数据。
