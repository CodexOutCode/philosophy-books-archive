# 唯一 TODO｜康德《纯粹理性批判》A/B 原典研究

当前阶段：架构与来源登记；PR #40 为 Draft。未冻结最终底本政策，未完成关键原页核验，未开始全书批量翻译。状态必须按证据更新，不以百分比代替研究结果。

| ID | 优先级 | 任务 | 依赖 | 交付物 | 验收条件 | 状态 | 证据/限制 | 下一步 |
|---|---|---|---|---|---|---|---|---|
| K01 | P0 | 核验 A/B 原版关键页 | 无 | SOURCE-REGISTER、页级日志 | 标题页、序言与试验范围可回到具体印页；记录实际目视范围 | IN_PROGRESS | A100–A107 与 A110、A112–A115 的 Wikisource 印刷页图已目视检查；BBAW 已确认提供 1787 第二版扫描入口，但当前图像查看器需 JavaScript，B152、B160–164 原页图仍未目视核验 | 用正常浏览器打开 BBAW 扫描，逐页核验 B152、B160–164 与脚注；记录页码、截图/影像定位和转录差异 |
| K02 | P0 | 核验标准 A/B 页码与 AA 卷页映射 | K01 | EDITION-POLICY、STRUCTURE、Pilot B crosswalk | 明确历史 AA III/B、IV/A 与新编版卷次变化；试验段映射逐项可复核 | IN_PROGRESS | 已将先验演绎定位到 B §13–27 / AA III 99–129 的结构范围；AA 页码与 B 印页码不可用固定偏移换算，仍需段落级核对 | 逐段补齐 A/B/AA 三重锚点 |
| K03 | P0 | 冻结底本与引用政策 | K01,K02,K04 | EDITION-POLICY | 原页核验、转录风险、使用条件、备选方案和残余风险写入验收日志 | OPEN | 目前不指定唯一主底本，A/B 双文本并行；引用和呈现政策仍待 Pilot B 与独立审查，不称冻结 | 完成 K01/K02 和试验后再决策 |
| K04 | P0 | 冻结首轮有界试验范围 | K01,K02 | PILOT-PLAN、Pilot B crosswalk | 比较至少三个候选；确定精确 A/B 锚，不假定逐段一一对应 | IN_PROGRESS | A84–A130 / B116–B169 仍为导航范围；开场、再生综合与认取综合已有转录层映射，A100–A107 页图已目视检查，但 B 原版页图与完整 A/B 校勘仍未完成 | 连读 A103–A115 与 B §§16–21，检验功能重叠后再冻结精确试验边界 |
| K05 | P0 | 审计 A/B 差异账本 | K01,K02 | a-b-difference-ledger.csv、AB-VARIANT-MAP.md | 每项区分文本事实/二手定位/理论解释；状态可追溯 | IN_PROGRESS | 当前账本多条为 SECONDARY_LOCATED_PRIMARY_VERIFY | 先核前四项，不把二手摘要当异文证据 |
| K06 | P1 | 完成来源分级与阅读范围登记 | K01 | source-register.csv、SOURCE-REGISTER.md | 每条记录实际访问层级、版权/使用条件、限制和用途 | IN_PROGRESS | 来源登记现 52 条；KCPR-051 为 BBAW 1787 扫描入口（页图待核），KCPR-052 为 AA III 119–121、125–127 逐行转录（已读，不能代替原页图） | 补原版文件哈希、访问日期和实际核读范围；完成扫描核验后再更新状态 |
| K07 | P1 | 建立 A/B 结构与稳定锚 | K01,K02 | STRUCTURE.md、章节交叉表 | 区分印刷页、扫描页、电子页；不强配不存在的对应段落 | IN_PROGRESS | 当前结构表是导航草案 | 原页核验后更新准确段界 |
| K08 | P1 | 术语体系候选表 | K01 | TERMS.md | 每项有语境、备选、风险、状态和回链 | READY_FOR_REVIEW | 当前为候选词表，不是冻结词典 | 在 Pilot B 逐项验证 |
| K09 | P1 | 全书论证架构草图 | K01 | ARGUMENT-ARCHITECTURE.md | 主线标为假说；关键桥梁、开放争议明确 | READY_FOR_REVIEW | 仅为导航，不是已证明的全书推导 | 由 Pilot B 逐边验证 |
| K10 | P1 | 竞争解释矩阵 | K04 | RESEARCH-MATRIX.md | 区分原文解释、额外前提、竞争解释、批评、后期重述、当代讨论和接受史 | READY_FOR_REVIEW | 候选文献未全部核对具体章节/页码 | 试验范围冻结后做最小文献包 |
| K11 | P1 | 可编辑图谱规范与样例 | K09 | GRAPH-SCHEMA.md、argument-sample.json、pilot-b-d8-argument-map.json、pilot-b-section26-premise-bridge-audit.csv | JSON 可解析；节点/边类型、语义、锚和状态明确 | IN_PROGRESS | D17 后图谱 49 节点/61 边；§26 审计表 39 行；交叉表 29 行；图谱未独立审查或真实渲染 | 复检图谱结构与每条新边的锚点；随后真实渲染并做视觉审查 |
| K12 | P1 | 独立审计与验收标准 | 无 | ACCEPTANCE-CRITERIA.md | 原文、译文、论证、图谱、视觉、独立审计、Git 分开验收 | READY_FOR_REVIEW | 当前是规范文件，尚无试验通过记录 | 由首轮审查校准标准 |
| K13 | P1 | 完成 Pilot B 原典研究 | K01-K05 | pilot dossier、差异卡、自译、图谱 | A/B 原文可复核；完整论证与竞争解释分层；范围内所有交付经独立审查 | OPEN | 已有转录层结构交叉表和竞争解释分叉；A100–A107、A110–A130 页图已目视检查（A111 已在 D8 补核）；B AA III 115–129 转录已核读；B 原版页图、完整 A/B 逐句校勘、译文样稿及独立审查仍未完成 | D8 已完成 A116–A130 页图核验并核读 B AA III 115–129；§26 文本上明确声称补足 §21 缺口，但形式直观脚注与客观有效性桥接仍需独立审计 |
| K14 | P2 | 执行独立内容审计 | K13 | 独立审查记录 | 审查者未参与起草，实际阅读原文、译文、论证和来源 | OPEN | 尚未执行 | Pilot B 样稿完成后安排 |
| K15 | P2 | 视觉审查 | K13 | 图谱渲染和视觉审查记录 | 真实渲染、实际查看；修订后重看受影响部分 | OPEN | 目前只有 JSON schema 示例，没有真实图谱渲染 | 仅在真实图谱完成后执行 |
| K16 | P0 | Draft PR 更新与远端核验 | K01-K12 | PR #40、验收日志 | PR 文件清单、状态与未完成项一致；不自动合并 | IN_PROGRESS | PR #40 保持 Open + Draft；最新状态必须在每轮文件提交结束后对当前 head SHA 重新读取。GitHub 的 mergeable_state=unknown / mergeable=null 是可能的暂态；status count=0 与 workflow runs=0 不构成 CI 通过证据 | 每轮内容提交完成后再检查当前 PR head、compare、status、workflow runs 和文件隔离；不要把旧 head 的 clean/unknown 状态套用到新 head。独立审查、B 原版页图和图谱渲染完成前不转 Ready |
| K17 | P2 | 比较最终中文呈现方案 | K13,K14 | 方案评估记录 | 以可读性、完整性、版本透明度、可核查性比较方案 | OPEN | 目前不选最终全书排版方式 | Pilot B 验收后再比较 |
| K18 | P1 | 建立先验演绎 A/B 论证结构交叉表 | K13 | pilot-b-argument-crosswalk.md、pilot-b-argument-crosswalk.csv、pilot-b-opening-close-reading.md | 每个映射注明 A/B/AA 锚、功能、证据等级、解释争议和待核点；不强配段落 | IN_PROGRESS | 宏观、开场、再生综合与认取综合交叉表已建立；A100–A107、A110–A130 页图已目视检查（A111 已补核）；B AA III 115–129 转录已核读；完整逐句对照、B 原版页图和独立审查仍待完成 | D8 已完成 A116–A130 页图核验并核读 B AA III 115–129；§26 文本上明确声称补足 §21 缺口，但形式直观脚注与客观有效性桥接仍需独立审计 |

| K19 | P1 | 比较 A 版再生综合与 B §§24、26 | K18 | pilot-b-reproduction-synthesis-vs-b24.md、pilot-b-reproduction-b24-crosswalk.csv | 分清经验联想、纯粹先验再现、生产性/形象综合与范畴制约的领会综合；记录竞争解释，不强配一对一 | IN_PROGRESS | D5 对照初稿已建立，A100–A107 页图已目视检查；B 版为 AA III 转录核读，B 原版页图与独立审查仍待完成 | 继续审查 A116–A130 与 B §§22–27 的逐段功能对应，重点审计 §26 的空间/时间—领会综合—范畴有效性桥接；保留竞争解释 |

| K20 | P1 | 审计 A103–A107 认取综合与 B §§16–20 | K18,K19 | pilot-b-recognition-vs-b16-b20.md、pilot-b-recognition-b16-b20-crosswalk.csv | 区分认取、统觉、对象性、判断和范畴；记录前提/结论与争议；允许与 A110–A115 重叠，不强配一对一 | IN_PROGRESS | A100–A107、A110–A130 页图已目视检查；B AA III 108–129 转录已核读，B 原版页图、完整 A/B 校勘和独立审查仍待完成 | D8 已确认 §21 明确标记证明缺口、§26 明确声称补足；下一步独立审计形式直观脚注和从时空直观到范畴客观有效性的推论 |

| K21 | P1 | 审计 B §26 对 §21 缺口的补足及形式直观脚注 | K13,K18-K20 | D8-D17 研究备忘录、RC-08–RC-29、39 行审计表、49 节点/61 边论证图、RESEARCH-MATRIX.md | 区分原文完成声明与推论充分性；分别审计 M 段形式直观桥接和 L 段想象力—知性依赖；保持统一性质、证明结构与纯范畴／图型化范畴三条区分 | IN_PROGRESS | D16 审计依赖语义与非循环性；D17 细分 J/A/M/E/L 并重构完整前提链。M 的排他性桥接与 L 的依赖关系仍各有缺口 | 逐句核验 B159–164，尤其“mit (nicht in)”、脚注“同一种自发性”、末段“依赖”链；完成 B 原版页图核验和独立审查 |

| K22 | P1 | 获取并核读 McLear 2015 全文或合法作者稿 | K21 | 来源登记 KCPR-045、DOI 10.1353/hph.2015.0011 | 核对完整论证、反对意见和引用文献；摘要只支持有限描述，不能代替全文审读 | OPEN | 已读取第三方全文文本镜像中有关 §26 与两种统一的相关段落；PhilPapers/PhilArchive PDF 入口在当前接口返回 403，镜像授权与版本来源未核实，故尚不能视为已取得合法作者稿或完成正式来源验收 | 继续查作者主页、期刊或学校图书馆可访问版本；在合法版本确认前保持 OPEN，镜像只作临时研究线索，不作为最终权威来源 |

| K23 | P1 | 核读 Kim 2023 开放全文并重构 B 版证明结构 | K21 | KCPR-046、D11 备忘录、RC-14、RESEARCH-MATRIX.md | 区分不充分论、方面论、充分论及 Kim 的起源/分析/辩证三任务；明确其为解释方案而非共识 | DONE | 已核读 Cambridge Core 开放全文的核心论证与 §§21–27 相关段落；记录 DOI 10.1017/S1369415422000449 | 后续与原文逐段核对；不要将证明结构分类与统一性质分类一一配对 |
| K24 | P1 | 将 §26 审计扩展到 §§21–27 的边界上下文 | K21,K23 | pilot-b-section26-premise-bridge-audit.csv、RC-14/RC-15、图谱 D11 节点 | 覆盖 §§21–23、§24、§25、§26、§27；区分正面有效性论证与范围限制；保持 B 原版扫描证据边界 | DONE | 审计表新增 S26-12–S26-15，现 15 行；论证图新增 Kim 三任务解释节点，现 14 节点/12 边，未渲染 | 做结构复检与独立内容审查；如后续原文审计发现不匹配，修订 Kim 映射 |

| K25 | P1 | 对 Kim 三任务框架进行逐段原文压力测试，并纳入竞争解释 | K21,K23,K24 | d12-kim-structure-primary-text-audit.md、d13-formal-intuition-vs-imaginative-synthesis.md、d14-b160-161-bridge-universal-scope-audit.md、d15-mclear-onof-pendlebury-comparison.md、d16-b152-b164-dependency-semantics-audit.md、d17-b152-b159-164-premise-dependency-audit.md、RC-16–RC-29、S26-16–S26-39、图谱 D12–D17 节点 | 区分文本直接支持、功能性解释与推测；说明 §§21–27 功能交织；比较 Kim 的宏观任务图与 Pendlebury 对 §26 内部证明段落的重构 | IN_PROGRESS | D16 拆解依赖语义、规则同一与循环风险；D17 把 B152 与 B163–164 的依赖链拆成显式步骤；依赖类型与普遍量化前提未解决 | 独立检验“每个经验领会综合都实例化先验形象综合”与“形象综合依赖知性”两项前提；不以科学例子代替全称证明 |

| K26 | P1 | 审计 Pendlebury 对 BD2 基本功能及 §26 M/L 两段的竞争解释 | K21,K25 | KCPR-048、d13-formal-intuition-vs-imaginative-synthesis.md、d16-b152-b164-dependency-semantics-audit.md、d17-b152-b159-164-premise-dependency-audit.md、RC-20–RC-29、S26-20–S26-39、图谱 D13/D16/D17 节点 | 比较形式直观注释与想象力综合两条路线；区分纯范畴与图型化范畴；审查依赖关系是否足以推出范畴必然性 | IN_PROGRESS | D17 将 §26 分为 J/A/M/E/L，避免把 D13 的宽口径 M 与 Pendlebury 窄义 M 混淆；M 的独立证明角色与 L 的必要性桥梁均开放 | 核对 B159–164 原版页图；分别测试 M 的排他性推论、L 的依赖链与全称范围；不提前接受 M 仅为启发性材料的读法 |

| K27 | P1 | 对照 AA III 126“同一种自发性”与两种统一，审查范畴必然性及普遍范围 | K21,K25,K26 | d14-b160-161-bridge-universal-scope-audit.md、d15-mclear-onof-pendlebury-comparison.md、d16-b152-b164-dependency-semantics-audit.md、d17-b152-b159-164-premise-dependency-audit.md、pilot-b-section26-three-route-comparison.csv、S26-24–S26-39、RC-24–RC-29、AA III 125–127 | 分开活动连续性、规则同一性、范畴适用必然性与普遍范围；区分文本断言与解释推论；保留来源可核验性边界 | IN_PROGRESS | D16 表明康德明示必要符合主张，并以统一/杂多的非对称依赖提出候选解释；D17 表明其充分性、非循环性与全称范围仍需独立审查 | 完成 B 原版页图目视核验，并对“每个经验领会综合实例化先验形象综合”的全称前提做独立审查 |

| K28 | P1 | 审计 B152—B164 中想象力综合依赖知性的语义及非循环性 | K21,K25,K26,K27 | d16-b152-b164-dependency-semantics-audit.md、pilot-b-dependency-semantics-audit.csv、S26-28–S26-30、RC-29、D16 图谱节点/边 | 明确区分一般前提依赖、统一规则依赖与循环定义；检查 B162 脚注明示必要性主张与 B164 全称结论之间的桥接；不提前判定康德循环 | IN_PROGRESS | AA III 119–121、125–127 转录已读；康德明示“如此便证明”经验领会综合必然符合统觉综合；原版 B 扫描与独立审查未完成 | 核对 BBAW 原版 B152、B160–164 页图；让独立审查者检查统一规则依赖是否有文本根据且非循环；随后决定是否修订图谱或保留未决 |

| K29 | P1 | 目视核验 BBAW 1787 原版 B152、B159–164 页图 | K21,K26,K27,K28 | KCPR-051、KCPR-052、D16、D17 | 逐页记录原版页图与 B 页码对应；核对“mit (nicht in)”、B162 脚注和 B163–164 末段句法；将影像证据与转录证据分开 | OPEN | 官方扫描入口已确认，但当前文本读取界面需要 JavaScript；未完成原版页图目视验收 | 使用可交互的 BBAW 数字阅览器或可验证图像端点，记录稳定图像链接/编号后再更新来源状态 |\n\n## 固定阶段终点
本阶段目标是建立研究工作台和明确下一项原典核验任务；不宣称完成全书校勘、全书翻译或现代研究系统综述。遇到新问题时新增 TODO，不扩大已冻结批次。
