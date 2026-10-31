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
| K11 | P1 | 可编辑图谱规范与样例 | K09 | GRAPH-SCHEMA.md、argument-sample.json、pilot-b-d8-argument-map.json、pilot-b-section26-premise-bridge-audit.csv | JSON 可解析；节点/边类型、语义、锚和状态明确 | IN_PROGRESS | D20 后图谱 72 节点/89 边；§26 审计表 46 行；交叉表 31 行；图谱未独立审查或真实渲染 | 复检新增节点、边和来源引用；随后真实渲染并做视觉审查 |
| K12 | P1 | 独立审计与验收标准 | 无 | ACCEPTANCE-CRITERIA.md | 原文、译文、论证、图谱、视觉、独立审计、Git 分开验收 | READY_FOR_REVIEW | 当前是规范文件，尚无试验通过记录 | 由首轮审查校准标准 |
| K13 | P1 | 完成 Pilot B 原典研究 | K01-K05 | pilot dossier、差异卡、自译、图谱 | A/B 原文可复核；完整论证与竞争解释分层；范围内所有交付经独立审查 | OPEN | 已有转录层结构交叉表和竞争解释分叉；A100–A107、A110–A130 页图已目视检查（A111 已在 D8 补核）；B AA III 115–129 转录已核读；B 原版页图、完整 A/B 逐句校勘、译文样稿及独立审查仍未完成 | D8 已完成 A116–A130 页图核验并核读 B AA III 115–129；§26 文本上明确声称补足 §21 缺口，但形式直观脚注与客观有效性桥接仍需独立审计 |
| K14 | P2 | 执行独立内容审计 | K13 | 独立审查记录 | 审查者未参与起草，实际阅读原文、译文、论证和来源 | OPEN | 尚未执行 | Pilot B 样稿完成后安排 |
| K15 | P2 | 视觉审查 | K13 | 图谱渲染和视觉审查记录 | 真实渲染、实际查看；修订后重看受影响部分 | OPEN | 目前只有 JSON schema 示例，没有真实图谱渲染 | 仅在真实图谱完成后执行 |
| K16 | P0 | Draft PR 更新与远端核验 | K01-K12 | PR #40、验收日志 | PR 文件清单、状态与未完成项一致；不自动合并 | IN_PROGRESS | PR #40 保持 Open + Draft；最新状态必须在每轮文件提交结束后对当前 head SHA 重新读取。GitHub 的 mergeable_state=unknown / mergeable=null 是可能的暂态；status count=0 与 workflow runs=0 不构成 CI 通过证据 | 每轮内容提交完成后再检查当前 PR head、compare、status、workflow runs 和文件隔离；不要把旧 head 的 clean/unknown 状态套用到新 head。独立审查、B 原版页图和图谱渲染完成前不转 Ready |
| K17 | P2 | 比较最终中文呈现方案 | K13,K14 | 方案评估记录 | 以可读性、完整性、版本透明度、可核查性比较方案 | OPEN | 目前不选最终全书排版方式 | Pilot B 验收后再比较 |
| K18 | P1 | 建立先验演绎 A/B 论证结构交叉表 | K13 | pilot-b-argument-crosswalk.md、pilot-b-argument-crosswalk.csv、pilot-b-opening-close-reading.md | 每个映射注明 A/B/AA 锚、功能、证据等级、解释争议和待核点；不强配段落 | IN_PROGRESS | 宏观、开场、再生综合与认取综合交叉表已建立；A100–A107、A110–A130 页图已目视检查（A111 已补核）；B AA III 115–129 转录已核读；完整逐句对照、B 原版页图和独立审查仍待完成 | D8 已完成 A116–A130 页图核验并核读 B AA III 115–129；§26 文本上明确声称补足 §21 缺口，但形式直观脚注与客观有效性桥接仍需独立审计 |

| K19 | P1 | 比较 A 版再生综合与 B §§24、26 | K18 | pilot-b-reproduction-synthesis-vs-b24.md、pilot-b-reproduction-b24-crosswalk.csv | 分清经验联想、纯粹先验再现、生产性/形象综合与范畴制约的领会综合；记录竞争解释，不强配一对一 | IN_PROGRESS | D5 对照初稿已建立，A100–A107 页图已目视检查；B 版为 AA III 转录核读，B 原版页图与独立审查仍待完成 | 继续审查 A116–A130 与 B §§22–27 的逐段功能对应，重点审计 §26 的空间/时间—领会综合—范畴有效性桥接；保留竞争解释 |

| K20 | P1 | 审计 A103–A107 认取综合与 B §§16–20 | K18,K19 | pilot-b-recognition-vs-b16-b20.md、pilot-b-recognition-b16-b20-crosswalk.csv | 区分认取、统觉、对象性、判断和范畴；记录前提/结论与争议；允许与 A110–A115 重叠，不强配一对一 | IN_PROGRESS | A100–A107、A110–A130 页图已目视检查；B AA III 108–129 转录已核读，B 原版页图、完整 A/B 校勘和独立审查仍待完成 | D8 已确认 §21 明确标记证明缺口、§26 明确声称补足；下一步独立审计形式直观脚注和从时空直观到范畴客观有效性的推论 |

| K21 | P1 | 审计 B §26 对 §21 缺口的补足及形式直观脚注 | K13,K18-K20 | D8-D20 研究备忘录、RC-08–RC-31、46 行审计表、68 节点/84 边论证图、RESEARCH-MATRIX.md | 区分原文明确主张、解释重构与尚未证明的桥梁；分别审计 M 段形式直观、L 段想象力—知性依赖及知觉范围 | IN_PROGRESS | D16 审计依赖语义；D17 分离 J/A/M/E/L；D18 区分必要符合与综合身份；D19–D20 审计知觉范围与 §27 边界。M 排他性桥梁、符合关系的规则语义与量化范围仍开放 | 逐句核验 B159–165；完成原版页图核验与独立审查；不以“实例化”概括必要符合问题 |

| K22 | P1 | 获取并核读 McLear 2015 全文或合法作者稿 | K21 | 来源登记 KCPR-045、DOI 10.1353/hph.2015.0011 | 核对完整论证、反对意见和引用文献；摘要只支持有限描述，不能代替全文审读 | OPEN | 已读取第三方全文文本镜像中有关 §26 与两种统一的相关段落；PhilPapers/PhilArchive PDF 入口在当前接口返回 403，镜像授权与版本来源未核实，故尚不能视为已取得合法作者稿或完成正式来源验收 | 继续查作者主页、期刊或学校图书馆可访问版本；在合法版本确认前保持 OPEN，镜像只作临时研究线索，不作为最终权威来源 |

| K23 | P1 | 核读 Kim 2023 开放全文并重构 B 版证明结构 | K21 | KCPR-046、D11 备忘录、RC-14、RESEARCH-MATRIX.md | 区分不充分论、方面论、充分论及 Kim 的起源/分析/辩证三任务；明确其为解释方案而非共识 | DONE | 已核读 Cambridge Core 开放全文的核心论证与 §§21–27 相关段落；记录 DOI 10.1017/S1369415422000449 | 后续与原文逐段核对；不要将证明结构分类与统一性质分类一一配对 |
| K24 | P1 | 将 §26 审计扩展到 §§21–27 的边界上下文 | K21,K23 | pilot-b-section26-premise-bridge-audit.csv、RC-14/RC-15、图谱 D11 节点 | 覆盖 §§21–23、§24、§25、§26、§27；区分正面有效性论证与范围限制；保持 B 原版扫描证据边界 | DONE | 审计表新增 S26-12–S26-15，现 15 行；论证图新增 Kim 三任务解释节点，现 14 节点/12 边，未渲染 | 做结构复检与独立内容审查；如后续原文审计发现不匹配，修订 Kim 映射 |

| K25 | P1 | 对 Kim 三任务框架进行逐段原文压力测试，并纳入竞争解释 | K21,K23,K24 | d12–d20 研究备忘录、RC-16–RC-31、S26-16–S26-46、图谱 D12–D20 节点 | 区分文本直接支持、功能性解释与推测；说明 §§21–27 功能交织；比较 Kim 的宏观任务图、Pendlebury 的 §26 段落重构与 Laiho 的知觉范围解释 | IN_PROGRESS | D18 修正“符合=身份”的偷换；D19–D20 区分直接个别化、领会综合、对象思考与对象认识。各二手解释仍为竞争解释 | 检验 §26 的技术性知觉定义是否约束 B164 的全称量词；区分内容非概念性、对象指称、对象认识与综合是否受范畴规则支配 |

| K26 | P1 | 审计 Pendlebury 对 BD2 基本功能及 §26 M/L 两段的竞争解释 | K21,K25 | KCPR-048、d13、d16–d20 研究备忘录、RC-20–RC-31、S26-20–S26-46、图谱 D13/D16/D17/D19/D20 节点 | 比较形式直观注释与想象力综合两条路线；区分纯范畴与图型化范畴；审查必要符合关系与全称范围 | IN_PROGRESS | D18 已将问题精确为必要符合的规则语义；D19–D20 增加 Laiho 的“个别化/领会”与 B §27 对象思考/认识边界。M 的独立证明角色与 L 的必要性桥梁仍开放 | 比较 Pendlebury 与 Laiho：前者是否解释连接规则，后者是否只缩小“知觉”范围；不将二者当成互相替代的理论 |

| K27 | P1 | 对照 AA III 126“同一种自发性”与两种统一，审查范畴必然性及普遍范围 | K21,K25,K26 | d14–d20 研究备忘录、pilot-b-section26-three-route-comparison.csv、S26-24–S26-46、RC-24–RC-31、AA III 125–128 | 分开活动连续性、规则符合、综合身份、对象思考/认识与普遍范围；区分文本断言与解释推论；保留来源可核验性边界 | IN_PROGRESS | D18 明确必要符合不是综合身份；D19–D20 表明知觉意义与对象认识层次可能影响全称量词，但不构成决定性反例 | 完成 B 原版页图核验，并检验“就其连接而言”是否允许与非概念性个别化相容 |

| K28 | P1 | 审计 B152—B164 中想象力综合依赖知性的语义及非循环性 | K21,K25,K26,K27 | d16、d18–d20 研究备忘录、pilot-b-dependency-semantics-audit.csv、S26-28–S26-46、RC-29–RC-31 | 明确区分一般前提依赖、统一规则依赖、必要符合、综合身份与知觉范围；检查必要性桥梁是否有文本根据且非循环 | IN_PROGRESS | AA III 126 明示必要符合；D18 修正身份偷换；D19–D20 说明范围与对象认识边界。充分性与非循环性仍需独立审查 | 核对 B152、B162 脚注、B164–165，并让独立审查者同时检查规则依赖和知觉范围 |

| K29 | P1 | 目视核验 BBAW 1787 原版 B152、B159–164 页图 | K21,K26,K27,K28 | KCPR-051、KCPR-052、D16、D17、D18、D19 | 逐页记录原版页图与 B 页码对应；核对“mit (nicht in)”、B162 脚注和 B163–164 末段句法；将影像证据与转录证据分开 | OPEN | 官方扫描入口已确认，但查看器需要 JavaScript；尚未完成原版页图目视验收 | 使用可交互的 BBAW 数字阅览器或可验证图像端点，记录稳定图像链接/编号后再更新来源状态 |
| K30 | P1 | 审计 Laiho 对直接个别化/连续领会综合的知觉范围解释，并用 B §27 做边界测试 | K21,K25,K26,K27 | d19-laiho-perception-scope-and-category-conformity.md、d20-b27-object-thinking-and-perception-scope.md、KCPR-053、S26-40–S26-46、RC-30–RC-31、D19/D20 图谱节点/边 | 分清 §26 技术性知觉定义、必要符合、B164 全称量词/连接限定，以及 §27 的对象思考/认识条件 | IN_PROGRESS | Laiho 相关章节已读；D20 显示 §27 是边界文本而非决定性裁决。原版页图与独立审查未完成 | 独立审查 Laiho 的区分能否在 §26 内部成立，并比较 McLear/Pendlebury 的不同证明范围 |

| K31 | P1 | D21 知觉全称域与连接限定的三模型压力测试 | K21,K27,K28,K30 | d21-b160-b164-quantifier-domain-countermodels.md、AA III 124/126/127、KCPR-053 | 将直接个别化、领会综合、范畴符合与对象判断分开；对三个模型分别写出可否证条件，特别核验 B164 全称量词和 ihrer Verbindung nach 的语义 | IN_PROGRESS | 已建立模型 A（个别化位于技术性领会之外）、B（普遍知觉中按连接方面受范畴规定）、C（强泛概念论）；B 暂列优先检验假说，尚未证明 | 目视核验 B160/B162/B164 原版；用 §24/§27 做语义反驳测试，并交独立审查 |

| K32 | P1 | D22 分解性综合与无限空间：域转换、组成桥梁及全称范围压力测试 | K27,K29,K31 | d22-decomposing-synthesis-infinite-space.md、d22-decomposing-synthesis-hypothesis-ledger.csv、KCPR-054 | 分清 A505/B533 的给定现象分解与 B160 空间整体；区分分解/构成综合、先于概念与范畴统一；分别核验 R1–R4 | IN_PROGRESS | Rosefeldt 2022 摘要/机构书目与 SEP 详细综述已读；原论文正式全文受访问限制，Onof 2023 提出明确域转换异议。5 项假说已入账，尚未独立验收 | 取得可验证的合法全文；并与 D23 Wells 的必要性挑战分开检查，核 A505/B533 与 A523–526/B551–554，并对照 B160–164 和 D21 A/B/C 模型逐项尝试否证 |

| K33 | P1 | D23 Wells 分解综合不可替代性、几何构造与无限性四目标压力测试 | K31,K32 | d23-wells-decomposition-necessity-test.md、d23-infinity-decomposition-necessity-ledger.csv、KCPR-055、A25/B39、A163/B204、B160–164 | 分开无限被给予 G、空间视域 H、潜在可扩展 P 与范畴连接 C；分别测试 Wells 的必要性挑战与 Onof 的域转换异议；每项有反证条件与访问等级 | IN_PROGRESS | 已核读 Wells 作者研究说明和会议摘要，未直接完成草稿 PDF 全文审读；新增 R23-01–R23-06 与 N1/N2/N3 竞争模型；Rosefeldt 正式全文也尚未直读核实 | 获得可核验作者稿；逐句核 A25/B39–40、A163/B204、A505/B533、B160–164 的原版/学术转录；判断组合构造只解释 P 还是也解释 G/H，保持 PR Draft |

| K34 | P1 | D24 有界空间与无限空间的三论域转移审计 | K29,K32,K33 | d24-bounded-space-vs-infinite-space-domain-transfer.md、d24-bounded-space-domain-transfer-ledger.csv、KCPR-056 | 以 A505、A513、A523–526 分别标明经验物体 D1、有界空间区域 D2、无限纯空间整体 D3；检验有界给定和整体—部分条件方向两个不同的 Onof 异议 | IN_PROGRESS | A524/B552 直接支持有界空间无限可分；D25 补核 Onof 2023 的第二层异议（部分作为分解中的条件 vs 空间整体先于部分）；现有账本 R24-01–R24-06，T2 仍未证成 | 进一步核 Rosefeldt 正式全文和 B 原版页图，并检验操作优先、表象优先和先验条件优先是否被偷换 |

| K35 | P1 | D25 分解综合的整体—部分优先关系与三反模型测试 | K32,K33,K34 | d25-part-whole-priority-vs-decomposition.md、d25-priority-and-decomposition-countermodel-ledger.csv、R25-01–R25-06、Onof 2023 | 区分有界区域无限可分、无限外延与无限给定空间；分别检验 Onof 的界限前提、部分作为条件的方向，以及 Rosefeldt 构成综合对 local/world-unity 的解释 | IN_PROGRESS | D25 三反模型仍开放；D26 新核读 SEP 2026 版，明确 Rosefeldt 还有 local/world 两种构成性统一要求，不应被误读为只有分解综合 | Rosefeldt 原出版社全文、Sutherland 2021 相关论证及 B 原版页图待核；比较 P25-B/C 对 H 与 world-unity 的不同说明义务 |

| K36 | P1 | D26 Rosefeldt 双综合与 world-unity：分解、局部构成、整体构成及范畴普遍性的四桥审计 | K29,K32,K34,K35 | d26-rosefeldt-world-unity-two-syntheses.md、d26-world-unity-and-composing-synthesis-ledger.csv、KCPR-057、图谱 D26 节点 | 分别检验 D→H、U-local→U-world、S-world→范畴、范畴→B164 知觉连接全称；保持 Rosefeldt 未直读原论文的证据边界和可否证反模型 | IN_PROGRESS | SEP 2026-10-24 §1.5 正式 HTML 已核读：Rosefeldt 二手重构同时涉及有限区域及 world-unity 的构成综合。R26-01–07 入账，图谱增加 4 节点/6 边，尚无内容独立验收 | 合法取得 Rosefeldt 原论文并比对；核 Sutherland 2021 ch.5 未定对象问题；逐项从 B §§17–20、§24、§26 非循环论证范畴必要性并测试 B164 全称域 |

| K37 | P1 | D27 world-unity 不确定表象、局部到整体量词与范畴桥梁的压力测试 | K32,K34,K35,K36 | d27-world-unity-indeterminate-representation-quantifier-test.md、d27-world-unity-quantifier-countermodels.csv、KCPR-058、图谱 D27 节点 | 区分有限局部可构成 F、开放视域 H、不确定整体的单一表象 W、全局完成合成 S-world；为每个跨越设置反模型与可否证条件；区分章节摘要和全文证据 | IN_PROGRESS | 已核 Cambridge Sutherland 2021 ch.5 官方摘要，涉及 representing singularly 与不确定连续杂多；未读章节正文。R27-01–08 已建立；Rosefeldt 正式全文和 B 原版影像仍未核读 | 优先合法取得 Sutherland ch.5 / Rosefeldt 正式全文，测试 Q1–Q4 及 CM27-A–D；即使 W 成立也单独证明 S-world→范畴 K→B164 C |

| K38 | P1 | D28 原典回读：感性给予→客观统觉统一→判断功能/范畴→形象综合→经验知觉必然符合 | K21,K27,K36,K37 | d28-givenness-objective-unity-category-bridge.md、d28-givenness-objective-unity-category-bridge-ledger.csv、KCPR-059、图谱 D28 节点 | 必须区分 W1、客观对象认识与经验连接范畴有效性；回读 §17–20/24/26 并为各桥设置反对意见 | IN_PROGRESS | D29 进一步核到 §18 的主观/客观统一和 §21 开头的“对象在直观中被给予”脚注；此前 W2 不可仅等于显式客观判断，已另建 G/C/J/E 对象性分层审计 | 从 D29 G/C/J/E 各目标反向检查 D28 W1/W2/W3；B 1787 原版页图、独立审查及 §21 脚注的强弱解读仍待核 |

| K39 | P1 | D29 对象被给予、确定空间对象认识、客观判断与经验连接的分层推论审计 | K21,K27,K38 | d29-object-given-known-judged-and-world-unity.md、d29-object-givenness-cognition-judgment-ledger.csv、KCPR-060、图谱 D29 节点 | 以 §17/18/19/20 注释/24/26 德文核对 G/C/J/E，区分客观有效性与经验谓词偶然性，审查 W1→G、G→C/J、C/J→E 三条桥梁 | IN_PROGRESS | AA III 111–115、119–120、125–127 在线学术转录已核；§21 脚注指向直观对象的统觉关联，§19 偶然经验判断也有客观统一形式；新增 8 条可否证记录和 7 节点/9 边 | D30 已核 §21 脚注的对象给予 vs §21 尚仅演绎开端，以及 §18 经验统一与客观统觉的派生关系；原版页图/独立学术评审前不关闭 |

| K40 | P1 | D30 §20 条件结论、§21 注释与感性给予独立性及主客统一派生关系的原典审计 | K21,K28,K38,K39 | d30-section20-21-footnote-givenness-scope-audit.md、d30-section20-21-givenness-scope-ledger.csv、KCPR-061、图谱 D30 节点 | 纠正脚注归属 §21；区分 Gm 与 Gi；形式化 U→H→E 并检查 §18 派生主客统一不等于客观判断；设置反模型 | IN_PROGRESS | 已核 AA III 112–116、124–127 德文转录；新增 R30-01–09 和 7 节点/8 边；§21 明确先于知性综合而给出杂多，脚注要求统一直观与统觉相关；尚未独立审查或核验原印页图 | 从 §24 形象综合和 §26 同一种自发性回读 H 的非循环性与必然符合，K41 接续 |
| K41 | P1 | 检验 §24、§26 如何非循环地证明 H：领会综合必然符合范畴 | K21,K26,K30,K39,K40 | D31 主备忘录与预成论账本、d31-figurative-synthesis-same-spontaneity-necessity-audit.md、d31-figurative-synthesis-category-necessity-ledger.csv、KCPR-062、论证图 D31/D31X 节点 | 分开 Gm 感性来源、知性决定感性、先验形象综合、经验领会必然依从、范畴规则与 B164 连接全称；§27 预成论反模型不能代替正面证明 | IN_PROGRESS | 现有 D31 九条研究检验与并行 D31X 十二条逐页锚点审计均已写入；AA III 126 脚注明说“由此证明”，AA III 127 明说经验领会依赖先验综合；H2/H3 的非循环必要条件、先验唯心论前提与全称域仍开放 | K42 对照 §18–19/§27 预成论，同时逐条验证 D31X O31-A–E 和 R31-01–12 的否证标准；B 原版页图/独立学术审查待办 |

| K42 | P1 | §27 预成论与 §18–19 主客统一：测试客观必然性许可证 N | K30,K39,K40,K41 | d32-preformation-objective-necessity-and-epigenesis.md、d32-preformation-objective-necessity-ledger.csv、Ferrini 2023（KCPR-063）、CM32-A/C | 区分心理不可避免 S-psych、对象构成性先验主体条件 S-trans、对象因果必要 O-causal；§27 的反驳不能代替 §26 正面证明；审查各路线是否预设结论 | IN_PROGRESS | D32 已核 AA III 113–114/120/127–129；Ferrini 2023 正式开放论文的有关史学论证已读并检查 PDF 页图；R32-01–12 已建；客观必要性许可证 N 未被独立证成 | K43 在现象联结前提、统觉客观统一与知觉范畴连接间重建非循环 N，逐项反驳 CM32-A/C，并接受独立审查 |

| K43 | P1 | D33 客观必要性许可证 N：先验唯心论前提、客观统觉与范畴全称的最强条件性非循环论证 | K38,K39,K40,K41,K42 | d33-objective-necessity-conditional-license.md、d33-objective-necessity-license-ledger.csv#R33-01–R33-12、图谱 D33 节点 | 分开 O-form 客观判断形式、T-emp 经验谓词真值、K-conn 范畴连接及 N1–N4 许可证；H1 强范畴/H2 两种统一/H3 想象力/H4 world-unity 均需可否证审查 | IN_PROGRESS | D33 原典转录核读 AA III 111–115、119–120、126–129；新建 12 条 R33 审计记录、图谱 7 节点/10 边；§19 经验判断偶然、§26 特殊经验规律非先天与 §27 反心理预成论已经分开；N1–N4 仍未独立证明 | 逐条为 N1–N4 提供独立德文锚点、最强反例和非循环回应；独立哲学评审、B 1787 印本页图及真实图谱渲染仍待完成；保持 Draft |

| K44 | P1 | D34 A/B 自然立法、一般形式法则性与特殊经验规律分层审计 | K29,K38,K39,K41,K43 | d34-a-b-legislation-formal-material-nature.md、d34-a-b-lawfulness-necessity-ledger.csv、KCPR-064–066、D34 图谱节点 | 核 A126–130/B §§18–19、26–27；明确 L-F、L-E、T-E 不互推；为 N1–N4 和四反模型给出原文锚点与来源等级；防止虚构“B 首次引入特殊法则限制” | IN_PROGRESS | 已核读 A126–130 校对转录和 B AA III 113–114、126–129；两版均明确经验特殊规律不得单凭纯知性推导；12 条 R34 账本、4 节点/5 边完成；Allison/Vinci 仅书章摘要，尚未独立审查或核原印影像 | 深入 N2/N3 的非循环许可证，合法获取 Allison/Vinci 章节正文，核 A/B 原印影像并扩展有限逐句对照；保持 Draft |

| K45 | P1 | D35–D37 图型论—第二类比：N2/N3 规则与事件客观时间序列的 A/B 有界校勘 | K29,K41,K43,K44 | D35/D36/D37 研究备忘录、R35/R36/R37 账本、KCPR-067–069、图谱对应节点 | 区分演绎 D、图型应用 S、第二类比 P，核 A189–196/B232–240 的局部论证连续性，独立检验非因果客观时间顺序 N3-EX | IN_PROGRESS | 已核 A189–196 双重校对转录、B AA III 166–173、图型 AA III 135–138；D36/D37 细分主观知觉、对象事件、规则因果条件、具体经验原因；N3-EX 因果排他性尚未证成，原印页图未核 | 继续 A197–201/B240–245，测试 CM37-A2，核查具体因果原因不可知与事件必要先行条件区别，并安排独立审查 |

| K46 | P1 | D36：A189–191/B232–235 原则异文、N3 非因果客观顺序、图型不等于图像 | K45 | d36-second-analogy-a-b-objective-order-and-schema-test.md、d36-a-b-second-analogy-objective-order-countermodels.csv、KCPR-068 | 核对标题/原则、B 实体恒存铺垫、主客相继延续；三反模型；AA III 135–136/138 图型与图像；保留因果排他性开放 | DONE_LOCAL_TEXT_AUDIT | 已提交 12 条 R36 记录并读 A189–191/B232–235 与图型；原印影像及学术独立审查未完成 | 不把局部文本核读状态误作最终验收；N3-EX 与全部范畴的普遍性继续归 K45/K47 |
| K47 | P1 | D37：A192–196/B235–240 房屋—船—规则—反经验归纳，并区分未知具体原因与一般因果条件 | K45,K46 | d37-second-analogy-a192-196-b235-240-necessity-and-unknown-cause.md、d37-a-b-causal-necessity-induction-countermodels.csv、KCPR-069 | 单独判断 SA/OS/EV/CL、RL/AC/EC/AP；CM37-A1 弱反例不成立但 CM37-A2 强非因果事件仍开放；有界 A/B 连续性不能冒充整书逐句校勘 | IN_PROGRESS | A192–196 双重校对转录、B AA III 169–173 已核；两版都有船/房屋及反归纳论述；B173 明示具体先行关联项尚未确定；R37-01–08 已入账 | A197–201/B240–245 继续缩窗对照，给 N3-EX 提供最强康德论证与可真正反驳的非因果事件模型，原印页图/独立审核仍待办 |
| K48 | P1 | D38 A197–204/B242–250：客观时间定位与因果同时性对 N3-EX 的压力测试 | K45,K47 | d38-objective-time-simultaneous-causation-n3-ex.md、d38-objective-time-causality-countermodels.csv、KCPR-070、图谱 D38 节点 | 核 A197–201/B242–246 主窗及 A202–204/B247–250 边界；严格分开 t(C)<t(E) 与动态依赖；重新考验 CM37-A2 的非因果客观时间模型 | IN_PROGRESS | 已核 A 两次校对转录及 B AA III 172–176、B op 页界；R38-01–10 已入账；A202–204/B247–249 的同时因果在两版均有；原印影像与独立审查未做 | D39 深化 A202–206/B247–252；独立检验 CM38-T/D，勿把同时性当作否定康德本人的因果论；保持 Draft |
| K49 | P1 | D39：行动—力量—实体的循环风险、经验判据与先天形式/实际力量边界 | K43,K45,K47,K48 | d39-action-force-substance-premise-dependency.md、d39-action-force-substance-dependency-ledger.csv、KCPR-071、图谱 D39 | 对照 A204–208/B249–254，单列 C39-DEP 与 CM39-C1/C2；分开行动经验判据、第一类比持存原则、具体力量的经验性及变化的一般形式；保证 B 页界准确 | IN_PROGRESS | 本轮核读 A 两次校对转录+B AA III 176–179 行号及 B op 249–254 页界；R39-01–10 已登记，康德确实提及“fehlerhaften Cirkel”，未独立证明循环已消解 | D40 回核第一类比 A182–189/B224–232 的独立证明，审查连续变化 A207–210/B253–257；原印扫描/独立审查仍需完成；保持 Draft |
| K50 | P1 | D40 第一类比持存许可证与第二类比因果论证依赖；时间连续性和状态连续性分离 | K43,K45,K47,K49 | d40-first-analogy-continuity-dependency-audit.md、d40-first-analogy-continuity-ledger.csv、KCPR-072–074、D40 图谱 | 核 A182–189/B224–232 与 A207–210/B253–256；识别 B224 Quantum 增强；C39-DEP 三模型与 T/R/C/S 连续性四前提；明确未验收门槛 | IN_PROGRESS | 原典 A 两次校对转录、B AA III 162–166/178–180 逐行转录及 AA III 157–158 已读；R40-01–14 入账；尚未目视原版印页和独立验收 | D41 将 P40-EX 拆为四道非循环证明闸门，并继续 C40 因果作用连续性许可证；不触发 Actions/CI，保持 Draft |

## 固定阶段终点

本阶段目标是建立研究工作台和明确下一项原典核验任务；不宣称完成全书校勘、全书翻译或现代研究系统综述。遇到新问题时新增 TODO，不扩大已冻结批次。
