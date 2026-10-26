# HANDOFF — 康德《纯粹理性批判》A/B 版工作台

最后更新：2026-10-26。当前工作分支：\`research/kant-critique-a-b-plan\`。对应 Draft PR：[#40](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/40)。

## 项目目标（不要丢失）

不是无限纠结哪个底本最早，也不是机械选较晚版本。目标是最大程度、可追溯地呈现康德的理论、论证和修订史。A（1781）和 B（1787）都是作者正式出版的文本状态。必须保留版本差异，不得静默拼成混合本。

## 当前已做

- 建立项目 README、来源登记表、A/B 版本比较、全书理论问题地图和唯一 TODO。
- 将 A/B 差异进一步定位到序言、导论、先验感性论、先验演绎、反驳唯心论、谬误推理、现象/本体章节、二律背反脚注与目录等区域。
- 建立 A/B 差异登记表：\`01-sources/a-b-difference-ledger.csv\`。
- 建立先验演绎试验备忘录：\`02-research/pilot-b-transcendental-deduction.md\`。
- 已找到可读的两版文本入口：A 版 Wikisource（全文、逐页链接、标注经两次校对）、DTA A 版数字文本/元数据、B 版 Bonner Kant-Korpus AA III、以及 Project Gutenberg 的 1787 文本（只作搜索辅助）。
- 已进行先验演绎的第一轮转录核对：A 版 A84 起与 B 版 AA III p.99 的 §13 都有 quid iuris / quid facti 法律类比；B 版 AA III p.104 的 §14 是过渡；A 版随后明确分列领会、再生、认取三种综合，B 版 AA III pp.107–109 的 §15–16 转入结合/综合与统觉统一。结构差异必须从共同开场之后追踪。
- 主要依据还包括 BBAW Kant-Edition、SEP “Kant’s Transcendental Idealism”、SEP “Kant’s Transcendental Arguments” 和 Cambridge Edition 的编辑导论。二手研究帮助定位，不等于已核验原版图像。

## 必须记住的证据边界

当前多处差异状态为 \`SECONDARY_LOCATED_PRIMARY_VERIFY\`：即学术来源已经定位了差异，但项目尚未逐项目验 A/B 原版扫描。不能声称已完成逐页校勘，也不能把二手摘要写成康德原文。A/B 标准页码可用作研究锚点，但最终引文要回查原版或可靠校勘装置。

## 当前决定

- 不指定唯一主底本。
- 研究阶段先用 A/B 双文本模型。
- 大幅重写部分保留 A、B 两版各自完整结构。
- 小幅异文可测试以 B 为主文、A 异文入校记的方案，但必须明确标记，且不得让读者误以为 A 文本已被无损保留在正文。
- 作者自用本批注、现代编辑装置、研究者解释与正式出版正文分别设层。

## 下一步唯一主任务

执行 Pilot B 的原文核验：先取得可持续访问的 A/B 原版页面或可靠学术转录，逐段核对 A84–130 与 B116–169 的结构、术语和论证功能。先做段落级结构，不急着翻译大段正文。优先解决：
1. 先核对 A84–A88 与 B §13（AA III 99）是否逐字相同或有轻微异文，再核对 A/B 过渡段；之后再比较 A 版综合三环节与 B §15–§27 的功能对应；
2. B 版 §§15–20 与 §§21、24、26 的功能关系；
3. “从上而下／从下而上”是否是有用描述而非唯一结构；
4. 统觉统一是否被证明为对象经验的必要条件或充分条件；
5. A/B 差异是表达、论证策略还是理论承诺变化，分别列证据。

## 以后会话的接手顺序

1. 读本 HANDOFF。
2. 读 \`README.md\` 和 \`00-control/TODO.md\`。
3. 读 \`01-sources/a-b-difference-ledger.csv\`，只选一个差异区域继续。
4. 更新文件与来源登记；在 PR #40 中保持 Draft，直到有真实原文核验和独立审查。
5. 每次只认定一个有界批次完成；不得因为上下文变化而重做或忘掉之前的决定。

## 接续时优先阅读的既有控制文件

除本 HANDOFF 外，必须同时检查：
- [CHARTER.md](CHARTER.md)：范围与证据纪律；
- [PILOT-PLAN.md](PILOT-PLAN.md)：首批范围与交付；
- [ACCEPTANCE-LOG.md](ACCEPTANCE-LOG.md)：已做事项与未验收边界；
- [EDITION-POLICY.md](../01-sources/EDITION-POLICY.md)：尚未冻结的呈现建议；
- [AB-VARIANT-MAP.md](../01-sources/AB-VARIANT-MAP.md) 与 [a-b-difference-ledger.csv](../01-sources/a-b-difference-ledger.csv)：宏观区域与具体差异状态；
- [SOURCE-REGISTER.md](../01-sources/SOURCE-REGISTER.md) 与 [text-access-status.md](../01-sources/text-access-status.md)：可访问文本和证据限制。

不要把补充研究 memo 当作新的总控文件，也不要把转录层初核误报为原版扫描校勘。

## 重要校正（2026-10-26）

先验演绎的法律类比不是 A 版独有。A 版 A84 起与 B 版 AA III p.99（§13）都使用 quid iuris / quid facti 区分；B 版 AA III p.104 是 §14 过渡，AA III pp.107–109 才进入 §15–16 的结合/综合与统觉统一。后续会话必须先核对共同开场与过渡，再比较 A 版三种综合与 B 版 §15–§27 的结构，不能把 B §15 当作整个演绎部分的开头。

## 2026-10-26｜D2：已建立先验演绎 A/B 论证结构交叉表

新增两个核心文件：
- [Pilot B 论证结构交叉表](../02-research/pilot-b-argument-crosswalk.md)
- [结构交叉表 CSV](../01-sources/pilot-b-argument-crosswalk.csv)

本轮已查阅 A 版 A84 的逐页转录/扫描入口、A 版全文转录，以及 B 版 AA III pp.99–121 的多个页段；并用 Stanford Encyclopedia of Philosophy（2026-10-24 修订）的论证分析定位解释争议。当前可提出的宏观映射：
- A84–A91（A92 页起进入过渡）↔ B §13：法律类比、先验演绎的正当性任务；
- A92–A94 ↔ B §14：表象—对象关系与范畴的经验条件；
- A98–A110（三种综合）↔ B §§15–16，并须交叉核对 §§24、26；
- A110–A115 ↔ B §§17–20（对象、统觉、判断、范畴）；
- A115–A130 ↔ B §§21–27（论证后续步骤、适用边界与总结）。

此表是**功能映射假说**，不是原版校勘结果。尤其不可声称 B 版删除了三种综合：相关功能在 B 版不同位置出现；也不可把 B 版“两步结构”直接等同于 A 序言所说“主观/客观演绎”。§17 的对象性推理存在必要条件/充分条件的解释分歧，已记入交叉表。

下一步按 TODO K18：先逐段核对 A84–A98 与 B §§13–14，再比较 A 版“再生综合”与 B §24 的生产性想象力，最后研究“认取综合”与 B §§16–20 的关系。原版图像、完整逐段校勘、翻译样稿、独立审查仍未验收。


## D3｜A84–A98 / B §§13–14 近距离阅读

新增研究备忘录：../02-research/pilot-b-opening-close-reading.md。

已发现：A84 与 B §13 的法律类比开场在转录层高度平行；A 版过渡段与 B §14 的两种表象—对象关系推理也高度平行。Locke 的经验主义解释等材料存在跨节边界的组织差异，因此不能只按节标题强制一对一配对。A 版先显式列出三种综合；B 版先从结合与统觉统一推进，后续再于 §§24、26 处理相关功能。

完整逐句校勘、BBAW 原版图像核验与中文术语冻结均未完成。下一步完成 §13/§14 的跨节段落对照，再比较 A 再生综合与 B §24。


## D5｜A 版再生综合与 B §24/§26 的功能重组研究

新增：
- [A 版再生综合与 B §24 研究备忘录](../02-research/pilot-b-reproduction-synthesis-vs-b24.md)
- [结构化交叉表 CSV](../01-sources/pilot-b-reproduction-b24-crosswalk.csv)

当前最重要的文本观察：
- A100–A102 先讨论经验联想，再提出纯粹先验的再生/再现条件；画线、时间区间和数目的例子说明先前部分必须在连续表象中得到再现。
- B §24（B150–153；AA III 119–122）明确把仅受经验联想法则支配的再生性想象力归入心理学，并把先验作用描述为生产性/形象综合，即知性对感性的作用。
- B §26（B159–163；AA III 125–128）再说明经验性的领会综合如何依赖先验综合、并必须符合范畴。
- 当前最佳描述是“先验解释职责的结构性重分配”；不能说 B 简单删除了再生功能，也不能把 A 的纯粹先验再生综合直接等同于 B 的生产性想象力或 §26 的领会综合。

已登记竞争解释来源：Tracz（2021）、Scott（出版元数据仍需核实）、SEP《Kant’s View of the Mind》、Host（2025）与 Pendlebury（2025）。它们分别帮助检验“活动类型还是支配法则”“A 的再生综合一节是否包含两层综合”“B §26 的基本任务”等问题，不以单篇二手来源定案。

### PR 安全检查
- PR #40 仍保持 Open + Draft；本轮未合并、未关闭，也未修改分支保护或 Actions 设置。
- 先前发现的 CSV 完整性问题已修复：删除重复 D-012、修正 XW-07 列数并补入 XW-08、为重复来源编号重新编号。
- CSV/JSON 复检已完成：5 份 CSV 字段数一致、无重复 ID/未闭合引号，argument-sample.json 可解析。PR #40 有 28 个变更文件；compare main 显示 ahead 110 / behind 0，但 PR 元数据目前返回 mergeable=false，与 base/merge-base 相同的比较结果不一致。保持 Draft、不合并，后续须重新核对 GitHub 页面上的可合并状态。由于每次提交都会改变 head SHA，交接时应从 PR 页面重新读取实时 SHA，而不依赖文档内的旧值。当前无 workflow run / status check 返回，不能声称 CI 通过。

## D6｜A 版认取综合与 B §§16–20（2026-10-26）

新增：
- [认取综合与 B §§16–20 论证依赖审计](../02-research/pilot-b-recognition-vs-b16-b20.md)
- [认取综合功能交叉表 CSV](../01-sources/pilot-b-recognition-b16-b20-crosswalk.csv)

本轮实际核对：
- A100–A107 的 Wikisource 印刷页扫描图像已逐页打开并目视检查。A103 标题进入“概念中的认取综合”；A104–A106 讨论对象 = X、规则、必要再现与概念；A107 区分经验性内感状态与先验统觉。
- B 版《学院版》卷 III pp.108–115 的转录已核读，覆盖 §§16–20 与 §21 注。B 版原版扫描页图仍未目视核验。
- 论证映射的关键发现：A 的认取综合将连续再现、对象规则与统觉统一放在一段连续论证中；B 把相关任务拆分到 §§16–20 的统觉、对象性、判断与范畴。此映射与 A110–A115 存在功能重叠，不能强行设为排他的一对一对应。
- B §21 注把前述证明称为演绎的开端，并指向 §26 对我们感性直观中经验综合的后续说明；不可把 B §20 当成完整演绎终点。

### PR 安全状态（D6）
- PR #40 仍为 Open + Draft；本轮没有合并、关闭或改变分支保护/Actions 设置。
- 最新一次回读时，30 个变更文件均位于 `books/kant-critique-of-pure-reason-1781-1787/` 独立目录。D6 新增研究文档和 CSV，并更新来源登记、访问状态、README、TODO 与验收日志；每次提交后都应重新读取实时 PR 文件数和 head SHA。
- GitHub REST 此次返回 `mergeable_state=unknown`、`mergeable=null`；比较 `main...research/kant-critique-a-b-plan` 为 ahead 121 / behind 0，merge base 与 PR base 相同。早先的 connector 响应曾给出 `mergeable=false`，但与 REST 的 unknown 状态不一致，故不将其解释为已确认冲突，也不冒险合并。
- 当前没有 workflow runs 或 status checks，status API 返回 pending 且 count=0。这不代表 CI 通过，也不是已发现的失败工作流；应保持 Draft，直到远端状态可确认。
- 6 份 CSV（含 D6 新增交叉表）均已复检通过：字段数一致、无重复 ID、无未闭合引号；图谱样例 JSON 可解析。README、HANDOFF、TODO 的本地 Markdown 链接检查未发现失效目标。

### 下一步唯一主线
连读 A103–A107 与 A110–A115，再对照 B §§17–21，检查对象性、判断与范畴桥梁是否需要额外前提；之后再回到 B §26 的完成条件。独立审查与 B 版原版页图核验仍未完成，不能冻结底本政策或宣布 Pilot B 验收通过。
