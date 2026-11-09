# 康德《纯粹理性批判》A/B 版原典研究工作台

研究对象：Immanuel Kant, Kritik der reinen Vernunft；A 版（1781）与 B 版（1787）。

## 当前执行入口（2026-11-04）

- **[RESEARCH-FLOW｜研究执行流程 v1.5](00-control/RESEARCH-FLOW.md)**：每轮断点续连、原典阅读、自译、论证压力测试、A/B对照、独立盲审、来源与交付验收的统一SOP；v1.5延续深广双轴和五岛，新增历史实验读数→换算假定→物质机制解释的分层，避免将测得气体体积直接等同既存物质组成，避免过短线与重复审计。
- [研究章程](00-control/CHARTER.md)：研究原则与边界。
- [唯一 TODO](00-control/TODO.md) · [最新 HANDOFF](00-control/HANDOFF.md) · [验收日志](00-control/ACCEPTANCE-LOG.md)。
- 当前作者侧延续分支为 research/kant-phase-ii-review-integration；PR #66保持Draft。K94–K97已完成三类比作者侧连续精读（第二类比句级核译仍待继续）；下一主线为第一类比B224–B232的句级校译、全局量词与实体经验标准压力测试，随后整合三类比。

## 项目目标

本项目不把“选定一个底本”当成终点，而是尽可能完整、准确、可追溯地呈现康德的理论、论证和文本修订。A、B 两版都是康德正式出版的文本状态，不能把 B 版简单视为无条件更好的 A 版，也不能因 A 版较早就默认它更接近作者全部意图。

## 当前决策

- 暂不把任一版指定为唯一主文本。
- A 版与 B 版分别保留，重点修订区域建立并行文本与差异表。
- 两版共同且未见实质变化的部分可以共用定位层，但翻译和注释仍须能追溯到具体版本。
- 禁止静默把 A 版保留段落拼进 B 版，或把 B 版改写覆盖 A 版。
- 作者手稿、康德自用本批注、现代校勘编辑和研究者解释分别设层，不将它们冒充为正式出版正文。
- 先完成内容概述、理论问题地图、版本差异审计和有界试验，再决定最终中文呈现形式。

## 研究入口

- [A/B 版差异与学术版本比较](01-sources/a-b-edition-comparison.md)
- [A/B 差异登记表](01-sources/a-b-difference-ledger.csv)
- [官方 A/B 版书目元数据、扫描入口与呈现策略说明](01-sources/a-b-edition-comparison.md#9-已从-bbaw-官方项目页确认的版本元数据)
- [全书内容概述与理论问题地图](02-research/content-and-theory-map.md)
- [先验演绎试验研究备忘录](02-research/pilot-b-transcendental-deduction.md)
- [原文访问路径与来源状态](01-sources/text-access-status.md)
- [来源登记表](01-sources/source-register.csv)
- [唯一 TODO 与验收门槛](00-control/TODO.md)
- [长上下文接续 HANDOFF](00-control/HANDOFF.md)

## 证据等级

1. **原版扫描与版面**：判定原始措辞、章节位置、删改和印刷结构的首要证据。
2. **可靠原文转录与校勘版**：用于搜索、对齐和识别异文；关键结论回查原版页面。
3. **同行评审研究与学术百科**：帮助定位争议、重建论证、比较解释；不替代原典。
4. **现代译本、导读和通俗概述**：辅助理解与发现问题，不用来裁定德文原文。

## 长上下文保护

每轮工作结束时只保留：本轮问题、已核事实、未决问题、文件位置、下一步一个有界批次。所有稳定结论写回本目录；后续会话先读本 README、TODO 与最近决策记录，不依赖长聊天记录复原研究。

## 当前阶段

- 已完成：项目级内容/理论地图初稿、A/B 版本差异初始清单、先验演绎研究备忘录、差异登记表与 HANDOFF。
- 尚未完成：A/B 原版扫描的逐页/逐段核验；差异登记表中的 `SECONDARY_LOCATED_PRIMARY_VERIFY` 不能被误报为已完成校勘。

## 下一步有界任务

1. 先验演绎 A/B 原文核验：逐段核对 A84–130 与 B116–169，建立结构交叉表。
2. 以原版扫描核实差异登记表中的前四个条目，记录实际页图定位与转录来源。
3. 完成后再选择序言/导论作为下一个试验批次，不同时铺开多个章节。

## 重要外部入口

- [柏林—勃兰登堡科学院 Kant-Edition：三大批判及 A/B 原版扫描](https://kant.bbaw.de/de/abt-i/die-drei-kritiken)
- [Stanford Encyclopedia of Philosophy：Kant’s Transcendental Idealism](https://plato.stanford.edu/entries/kant-transcendental-idealism/)
- [Stanford Encyclopedia of Philosophy：Kant’s Transcendental Arguments](https://plato.stanford.edu/entries/kant-transcendental/)
- [Cambridge Edition：Kant, Critique of Pure Reason，第二版（2025）](https://www.cambridge.org/core/books/kant-critique-of-pure-reason/A71F058D16B9EEFDA4DAF22897CD415A)
- [Wikisource：1781 年德文 A 版转录](https://de.wikisource.org/wiki/Critik_der_reinen_Vernunft_(1781))

## 工作台控制文件（PR #40 新增）

- [研究章程](00-control/CHARTER.md)
- [唯一状态表](00-control/TODO.md)
- [交接说明](00-control/HANDOFF.md)
- [首轮试验计划](00-control/PILOT-PLAN.md)
- [阶段验收日志](00-control/ACCEPTANCE-LOG.md)
- [来源登记与实际阅读范围](01-sources/SOURCE-REGISTER.md)
- [底本与引用政策（建议稿，未冻结）](01-sources/EDITION-POLICY.md)
- [A/B 差异地图](01-sources/AB-VARIANT-MAP.md)
- [全书结构与定位](01-sources/STRUCTURE.md)
- [术语候选表](02-annotations/TERMS.md)
- [论证架构草图](02-annotations/ARGUMENT-ARCHITECTURE.md)
- [竞争解释矩阵](03-comparisons/RESEARCH-MATRIX.md)
- [图谱规范与样例](04-visuals/GRAPH-SCHEMA.md)
- [独立审计与验收标准](05-audit/ACCEPTANCE-CRITERIA.md)

**当前边界状态：** 研究范围与工作流已有可执行草案；底本政策与 Pilot B 的精确 A/B 锚仍未冻结，因为关键原版页尚未逐页目视核验。现有 A/B 差异账本和先验演绎备忘录中的二手来源定位不能冒充原典校勘。


## 主工作台入口

- [研究章程](00-control/CHARTER.md)
- [唯一 TODO](00-control/TODO.md)
- [首轮有界试验计划](00-control/PILOT-PLAN.md)
- [阶段验收日志](00-control/ACCEPTANCE-LOG.md)
- [长上下文接续 HANDOFF](00-control/HANDOFF.md)
- [底本与引用政策](01-sources/EDITION-POLICY.md)
- [全书结构与稳定定位](01-sources/STRUCTURE.md)
- [A/B 差异地图](01-sources/AB-VARIANT-MAP.md)
- [来源登记（人类可读）](01-sources/SOURCE-REGISTER.md)
- [来源登记（CSV）](01-sources/source-register.csv)
- [原文访问路径与来源状态](01-sources/text-access-status.md)
- [全书论证架构](02-annotations/ARGUMENT-ARCHITECTURE.md)
- [核心术语表](02-annotations/TERMS.md)
- [竞争解释矩阵](03-comparisons/RESEARCH-MATRIX.md)
- [图谱规范与审计标准](04-visuals/GRAPH-SCHEMA.md) · [独立验收标准](05-audit/ACCEPTANCE-CRITERIA.md)

## 本轮补充研究

- [A/B 版比较与学术版本选择研究](01-sources/a-b-edition-comparison.md)
- [A/B 差异账本](01-sources/a-b-difference-ledger.csv)
- [内容概述与理论问题地图](02-research/content-and-theory-map.md)
- [先验演绎 Pilot B 研究备忘录](02-research/pilot-b-transcendental-deduction.md)
- [A/B 版先验演绎论证结构交叉表](02-research/pilot-b-argument-crosswalk.md)
- [A84–A98 与 B §§13–14 近距离阅读](02-research/pilot-b-opening-close-reading.md)
- [A/B 开场段落交叉表 CSV](01-sources/pilot-b-opening-paragraph-crosswalk.csv)
- [A 版再生综合与 B §24/§26 研究备忘录](02-research/pilot-b-reproduction-synthesis-vs-b24.md)
- [再生综合段落功能交叉表 CSV](01-sources/pilot-b-reproduction-b24-crosswalk.csv)
- [A/B 版先验演绎结构交叉表 CSV](01-sources/pilot-b-argument-crosswalk.csv)

补充研究文档用于深化既有工作台，不替代章程、唯一 TODO、底本政策或验收日志。
- [A103–A107 认取综合与 B §§16–20 论证依赖审计](02-research/pilot-b-recognition-vs-b16-b20.md)
- [认取综合功能交叉表 CSV](01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)

D6 来源状态补充：A100–A107 的 Wikisource 印刷页图像已目视检查；B 版 AA III pp.108–115 转录已核读。BBAW B 版原版扫描仍未目视核验。详见 [来源登记](01-sources/SOURCE-REGISTER.md) 与 [原文访问状态](01-sources/text-access-status.md)。

D8｜§26 缺口审计补充：
- [D8 局部论证图（13 节点/10 条边，未渲染）](04-visuals/pilot-b-d8-argument-map.json)
- [竞争解释矩阵](03-comparisons/RESEARCH-MATRIX.md) 新增 §26 形式直观与客观有效性争议。
- 来源登记新增 A116–A130 页图样本、B AA III 115–129 转录及两份 SEP 解释综述；BBAW B 版原版页图仍未目视核验。

D9｜§26 逐项论证审计：
- [§26 前提—桥梁—结论审计表（11 行）](01-sources/pilot-b-section26-premise-bridge-audit.csv)
- [D8 局部论证图（13 节点/10 条边，未渲染）](04-visuals/pilot-b-d8-argument-map.json)
- Dufour（2003）镜像全文已读；McLear（2015）仅核对摘要与元数据，全文待取得。详见来源登记与竞争解释矩阵。

D11｜证明结构审计：
- [§26 前提—桥梁—结论审计表（现含 15 行，覆盖 §§21–27 的边界上下文）](01-sources/pilot-b-section26-premise-bridge-audit.csv)
- [D8/D11 局部论证图（14 节点/12 条边，未渲染）](04-visuals/pilot-b-d8-argument-map.json)
- 新增 Kim（2023）开放获取全文，区分起源任务、分析任务、辩证任务；另记录 SEP Fall 2025 对形式直观与概念论争议的限制。证明结构争论与统一争论不得混为一谈。

D12｜Kim 证明结构审计：
- [逐段原文审计备忘录](02-research/d12-kim-structure-primary-text-audit.md)
- [§26 前提—桥梁—结论审计表（现 19 行）](01-sources/pilot-b-section26-premise-bridge-audit.csv)
- [跨版本／竞争解释交叉表（现新增 RC-16–RC-19）](01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)
- 结论限定：Kim 的三任务分类有文本依据但不是互斥分区；他对章节顺序的解释是推测；形式直观桥接与从例子到普遍结论的推广仍待验收。

D13｜形式直观注释与想象力综合的竞争解释：
- [D13 研究备忘录](02-research/d13-formal-intuition-vs-imaginative-synthesis.md)
- [来源登记 KCPR-048：Pendlebury（开放全文）；KCPR-049：Onof 2023（开放全文）](01-sources/source-register.csv)
- [§26 审计表（27 行）](01-sources/pilot-b-section26-premise-bridge-audit.csv)
- [交叉表 RC-20–RC-27](01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)
- 当前判断：形式直观注释的证明角色与想象力综合的必要依赖是两条不同的开放问题；尚未选定最终解释。


D14｜形式直观、同一自发性与普遍范围：
- [D14 研究备忘录](02-research/d14-b160-161-bridge-universal-scope-audit.md)
- [§26 前提—桥梁—结论审计表（27 行）](01-sources/pilot-b-section26-premise-bridge-audit.csv)
- [竞争解释交叉表（RC-24–RC-27）](01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)
- 当前判断：AA III 126 的“同一种自发性”提供重要桥接，但不自动证明范畴必然性；两种统一与科学范围路线均作为竞争解释保留。来源登记 50 条，论证图 34 节点/39 边（尚未视觉验收）。


D15｜McLear、Onof 与 Pendlebury 三路线比较：
- [D15 研究备忘录](02-research/d15-mclear-onof-pendlebury-comparison.md)
- [三路线比较 CSV](01-sources/pilot-b-section26-three-route-comparison.csv)
- [竞争解释交叉表（新增 RC-28）](01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)
- 当前判断：三条路线分别解释统一层次、形式直观生成与整体证明结构；可以尝试互补，但普遍范畴有效性的必要性仍开放。


D16｜B152—B164 依赖关系与非循环性审计：
- [D16 研究备忘录](02-research/d16-b152-b164-dependency-semantics-audit.md)
- [D16 依赖语义结构化审计表](01-sources/pilot-b-dependency-semantics-audit.csv)
- [§26 前提—桥梁—结论审计表（30 行）](01-sources/pilot-b-section26-premise-bridge-audit.csv)
- [竞争解释交叉表（新增 RC-29）](01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)
- [来源登记](01-sources/source-register.csv)：KCPR-051 为 BBAW 1787 扫描入口，KCPR-052 为 AA III 逐行转录。
- 当前判断：康德明示必要符合主张；统一规则依赖是有文本根据的候选解释，但其充分性与非循环性仍开放。


D17｜B152—B164 段落分层与前提链审计：
- [D17 研究备忘录](02-research/d17-b152-b159-164-premise-dependency-audit.md)
- [§26 前提—桥梁—结论审计表（新增 S26-28–S26-46，现 46 行）](01-sources/pilot-b-section26-premise-bridge-audit.csv)
- [竞争解释交叉表（新增 RC-29–RC-31，现 31 行）](01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)
- 当前判断：M 段排他性桥梁与 L 段依赖链均仍需独立审查；图谱现 68 节点/84 边，BBAW 原版页图核验尚未完成。


D18｜必要符合关系与综合身份：
- [D18 研究备忘录](02-research/d18-gemaess-conformity-not-identity-audit.md)
- 当前修正：*gemäß sein* 明示必要符合，但不等于经验综合与先验综合的严格身份。

D19｜Laiho 的知觉范围挑战：
- [D19 研究备忘录](02-research/d19-laiho-perception-scope-and-category-conformity.md)
- [来源登记](01-sources/source-register.csv)：KCPR-053 为 Hemmo Laiho 2012 年图尔库大学博士论文（相关章节已读，整篇未逐页审计）。
- [§26 前提—桥梁—结论审计表](01-sources/pilot-b-section26-premise-bridge-audit.csv)：新增 S26-40–S26-43。
- [竞争解释交叉表](01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)：新增 RC-30。
- 研究状态：Laiho 的区分是范围挑战；不把非概念性内容自动等同于非范畴综合，不把该解释视为决定性反例。


D20｜B §27 的边界：对象思考、对象认识与知觉：
- [D20 研究备忘录](02-research/d20-b27-object-thinking-and-perception-scope.md)
- [§26 审计表](01-sources/pilot-b-section26-premise-bridge-audit.csv)：新增 S26-44–S26-46。
- [竞争解释交叉表](01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)：新增 RC-31。
- 当前判断：§27 是边界文本，不是一键裁决。分层的连接论值得继续检验，但尚未证明。


D21｜[B160—B164 全称范围与连接限定的三模型压力测试](02-research/d21-b160-b164-quantifier-domain-countermodels.md)：新增可否证条件，检验直接个别化、经验领会综合与范畴统一规则的关系；尚未形成最终裁决。


D22｜分解性综合、无限空间与 B160–161：
- [D22 研究备忘录](02-research/d22-decomposing-synthesis-infinite-space.md)
- [R22-01–R22-05 假说账本 CSV](01-sources/d22-decomposing-synthesis-hypothesis-ledger.csv)
- 研究边界：Rosefeldt 2022 原论文正式全文尚未核读；竞争解释保留，不能把空间视域解释等同于全部范畴先验演绎证明。


结构预检（仅验证数据结构，不证明哲学结论或 CI 状态）：
- 脚本：[validate_workspace.py](00-control/validate_workspace.py)
- 在仓库根目录执行：\`python3 books/kant-critique-of-pure-reason-1781-1787/00-control/validate_workspace.py\`
- 检查指定 CSV 的列数、重复编号与引号解析；论证图节点/边 ID、端点、source_refs、关系类型，以及 TODO 编号重复。
- D22 提交后已使用独立的仓库数据复检逻辑验证同一批结构约束，结果为零错误；**尚未声称 GitHub Actions 或 Python 脚本在 CI 中实际运行**。影像校勘、翻译和论证内容仍须独立验收。


D23｜分解性综合是否不可替代（Wells 2024 挑战）：
- [D23 研究备忘录](02-research/d23-wells-decomposition-necessity-test.md)
- [D23 假说账本 R23-01–R23-06](01-sources/d23-infinity-decomposition-necessity-ledger.csv)
- 本轮区分 Onof 的论域转换异议与 Wells 的必要性异议，另区分无限被给予、开放视域、潜在无限与范畴连接四个目标；所有竞争模型暂不验收。

D24｜有界空间区域与无限空间整体：
- [原典三论域与推论审计](02-research/d24-bounded-space-vs-infinite-space-domain-transfer.md)
- [R24-01–R24-06 可否证假说账本](01-sources/d24-bounded-space-domain-transfer-ledger.csv)
- A524/B552 支持**有界空间区域**可无限分割，不自动证明无界无限空间作为整体被给予，更不直接完成 B164 范畴普遍性演绎。Rosefeldt 全文、B 原版图像和独立审查仍未完成。

D25｜整体—部分优先关系与无限空间的三反模型：
- [D25 原典与论证审计](02-research/d25-part-whole-priority-vs-decomposition.md)
- [R25-01–R25-06 反证账本](01-sources/d25-priority-and-decomposition-countermodel-ledger.csv)
- Onof 2023 的反对不只针对有界给定：还有 A513/B541 中“部分作为整体之条件”的方向问题。A524/B552 的有界空间可分性不自动解决无限空间的先天整体统一。
- P25-A/B/C 均为待反证模型，不能当成完成的空间无限性或范畴演绎。

D26｜Rosefeldt 双综合与 world-unity：
- [D26 研究备忘录](02-research/d26-rosefeldt-world-unity-two-syntheses.md)
- [R26-01–R26-07 可否证推论账本](01-sources/d26-world-unity-and-composing-synthesis-ledger.csv)
- [来源 KCPR-057：SEP《Kant's Transcendental Arguments》，2026-10-24 实质修订版](01-sources/source-register.csv)
- 新校正：Rosefeldt 2022 的二手重构有分解使 H 显现、构成综合负责 U-local/U-world，以及通向范畴的后续推论。出版社原论文全文访问受阻，不能报 FULL_TEXT_READ；K36 IN_PROGRESS。


D27｜world-unity 的不确定表象与量词测试：
- [D27 研究备忘录](02-research/d27-world-unity-indeterminate-representation-quantifier-test.md)
- [R27-01–R27-08 反模型与证据账本](01-sources/d27-world-unity-quantifier-countermodels.csv)
- [KCPR-058：Sutherland（2021）第五章官方摘要](01-sources/source-register.csv)
- 研究边界：局部有限构成不自动意味着无限整体已完成合成；单一的不确定整体表象与范畴普遍有效性仍是不同的待证目标。Sutherland 章节仅摘要已读，Rosefeldt 原文尚未直读。

D28｜客观统一与范畴必要性的原典回读：
- [D28 研究备忘录：W1 单一空间表象→W2 客观对象认识→W3 范畴性经验连接](02-research/d28-givenness-objective-unity-category-bridge.md)
- [R28-01–R28-07 反证与来源账本](01-sources/d28-givenness-objective-unity-category-bridge-ledger.csv)
- [KCPR-059：AA III §17–21、§24、§26 德文行号转录](01-sources/source-register.csv)
- **研究发现：** §17 对被给予与可联结的区分、§19 的客观统觉统一、§20 的判断功能/范畴、§24 形象综合及 §26 必然符合，能够构成更强的候选桥接，但不能直接将无限空间单一表象视为客观判断，也不能将范畴有效性扩张成一切感性内容已被概念性生成。K38 IN_PROGRESS。

D29｜对象被给予、被认识与被判断：
- [D29 研究备忘录：W1 → G（对象被给予）→ C（确定空间认识）／J（客观判断）→ E（范畴性经验连接）](02-research/d29-object-given-known-judged-and-world-unity.md)
- [R29-01–R29-08 推论审计表](01-sources/d29-object-givenness-cognition-judgment-ledger.csv)
- [KCPR-060：§17–21、§24、§26 学院版德文转录](01-sources/source-register.csv)
- **新增限制：** §21 脚注“对象在直观中被给予”本身涉及综合及统觉统一；不能把它直接等同于 §19 的客观经验判断。§19 的客观判断可以拥有偶然的经验谓词，客观有效性不等于所有经验内容先天必然。K39 IN_PROGRESS。

D30｜§20/§21 与 Gm/Gi：
- [D30 原典与推论审计](02-research/d30-section20-21-footnote-givenness-scope-audit.md)
- [R30-01–R30-09 审计表](01-sources/d30-section20-21-givenness-scope-ledger.csv)
- [KCPR-061：§21 脚注的准确归属及先于知性综合的感性给予](01-sources/source-register.csv)
- 研究判断：§20 的条件性统一 U 不等于已经完成 §26 的经验有效性 E；§21 要求针对人类感性给予方式补证 H。Gm（材料被给出）与 Gi（统一直观中对象被给予）应分开。K40 IN_PROGRESS，K41 OPEN。

D31｜必然性与预成论反模型：
- [D31：§24—§26—§27 的非循环必要性审计](02-research/d31-figurative-synthesis-necessity-and-preformation-objection.md)
- [R31-01–R31-09 证据和可否证表](01-sources/d31-figurative-synthesis-necessity-preformation-ledger.csv)
- [KCPR-062：AA III 119–120、125–129 原典学术转录](01-sources/source-register.csv)
- §24 的知性—想象力功能关系、§26 同一种自发性、§27 反主观预成论共同限定 N 的证明任务：排除“主体恒常被迫如此联结”却没有对象必然性。K41 IN_PROGRESS，K42 OPEN，仍未完成原印页图与独立验收。

D31X｜§24/§26 逐页必要依赖审计（与 D31 预成论专论并行互补）：
- [D31X：形象综合、同一自发性与范畴规则必然性](02-research/d31-figurative-synthesis-same-spontaneity-necessity-audit.md)
- [D31X：12 条原文—反对意见—否证标准](01-sources/d31-figurative-synthesis-category-necessity-ledger.csv)
- 注意另有原 [D31 九条记录](01-sources/d31-figurative-synthesis-necessity-preformation-ledger.csv)：同编号 R31 在两个文件内各自唯一，跨文件引用须注明文件。
- 目前是 **K41 IN_PROGRESS / K42 OPEN**；AA III 原文转录已核，1787 原印页图、独立论证审查和图谱真实渲染尚未验收。

多代理并行记录的唯一引用：
- [RECORD-ID-POLICY：复合记录主键与来源等级](00-control/RECORD-ID-POLICY.md)。当前 D31 两份 CSV 分别具有自己的 `R31-01` 等文件局部 ID，跨文件引用要加路径，不能当成同一记录。

D32｜预成论、主观必然与对象必然：
- [D32 独立研究备忘录](02-research/d32-preformation-objective-necessity-and-epigenesis.md)
- [R32-01–R32-12 可否证反模型和证据账本](01-sources/d32-preformation-objective-necessity-ledger.csv)
- [KCPR-063：Ferrini 2023 正式开放全文](01-sources/source-register.csv)
- 核心结论：§27 反驳任意预植心理习惯不足以说明对象必要性，但不是 §26 的替代正面证明；区分 S-psych / S-trans / O-causal。K42 IN_PROGRESS，K43 OPEN。

D33｜客观必然性许可证 N（K43）：
- [D33：§§17–20/24/26–27 的最强条件性推导](02-research/d33-objective-necessity-conditional-license.md)
- [R33-01–R33-12 反证和证据账本](01-sources/d33-objective-necessity-license-ledger.csv)
- 重点：客观判断形式 O-form、经验谓词真值 T-emp、范畴连接规则 K-conn 不可互换；N1 适用域/N2 范畴规则/N3 对象性/N4 全称域分别保持开放。K43 IN_PROGRESS，非已证成。

D34｜自然立法与特殊经验规律：
- [D34 A/B 原典对照与 N1–N4 审计](02-research/d34-a-b-legislation-formal-material-nature.md)
- [R34-01–R34-12 证据／反模型表](01-sources/d34-a-b-lawfulness-necessity-ledger.csv)
- 两版均将特殊经验规律留给经验；形式一般法则性不推出具体法则或经验真值。KCPR-064 为 A 校对转录/B AA III 转录；KCPR-065/066 的 Allison/Vinci 仅出版方书章摘要。K44=IN_PROGRESS。

D35｜图型论与第二类比：
- [原典对照：N2/N3 规则与客观性审计](02-research/d35-schematism-second-analogy-n2-n3-calibration.md)
- [R35-01–09 反模型账本](01-sources/d35-schematism-second-analogy-license-ledger.csv)
- [K45 断点](00-control/TODO.md)：第二类比 A189–191/B232–235 有界 A/B 近读、CM35-B 反模型与图型≠图像的进一步核验。范畴演绎、图型感性应用、事件客观时间序列分属不同论证任务；不得将任一层当作全部类别已获独立验收。

D36–D37｜第二类比的连续文本审计：
- [D36：A189–191/B232–235、因果时序反例与图型≠图像](02-research/d36-second-analogy-a-b-objective-order-and-schema-test.md)
- [R36-01–12 证据与反模型](01-sources/d36-a-b-second-analogy-objective-order-countermodels.csv)
- [D37：A192–196/B235–240、因果先天性与未知具体原因](02-research/d37-second-analogy-a192-196-b235-240-necessity-and-unknown-cause.md)
- [R37-01–08 因果必然性和反归纳审计](01-sources/d37-a-b-causal-necessity-induction-countermodels.csv)
- 结论边界：A/B 有局部原则异文，也共同保留房屋/船/规则/反归纳的连续论证；因果范畴的独一适用必要性 N3-EX 未独立证明。仅核转录，未核原版页图或视觉图谱。
