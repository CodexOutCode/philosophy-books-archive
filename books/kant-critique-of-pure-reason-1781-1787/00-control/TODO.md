# 唯一 TODO｜康德《纯粹理性批判》A/B 原典研究

当前阶段：架构与来源登记；PR #40 为 Draft。未冻结最终底本政策，未完成关键原页核验，未开始全书批量翻译。状态必须按证据更新，不以百分比代替研究结果。

| ID | 优先级 | 任务 | 依赖 | 交付物 | 验收条件 | 状态 | 证据/限制 | 下一步 |
|---|---|---|---|---|---|---|---|---|
| K01 | P0 | 核验 A/B 原版关键页 | 无 | SOURCE-REGISTER、页级日志 | 标题页、序言与试验范围可回到具体印页；记录实际目视范围 | IN_PROGRESS | BBAW 官方入口与出版元数据已核；本次文本接口无法渲染 JS 阅读器，页图尚未目视 | 通过正常浏览器/可访问同版扫描取得并核验页图 |
| K02 | P0 | 核验标准 A/B 页码与 AA 卷页映射 | K01 | EDITION-POLICY、STRUCTURE、Pilot B crosswalk | 明确历史 AA III/B、IV/A 与新编版卷次变化；试验段映射逐项可复核 | IN_PROGRESS | 已将先验演绎定位到 B §13–27 / AA III 99–129 的结构范围；AA 页码与 B 印页码不可用固定偏移换算，仍需段落级核对 | 逐段补齐 A/B/AA 三重锚点 |
| K03 | P0 | 冻结底本与引用政策 | K01,K02,K04 | EDITION-POLICY | 原页核验、转录风险、使用条件、备选方案和残余风险写入验收日志 | OPEN | 目前只有建议：B 为默认阅读入口，A 为平行文本；不能称冻结 | 完成 K01/K02 和试验后再决策 |
| K04 | P0 | 冻结首轮有界试验范围 | K01,K02 | PILOT-PLAN、Pilot B crosswalk | 比较至少三个候选；确定精确 A/B 锚，不假定逐段一一对应 | IN_PROGRESS | 已建立宏观交叉表，工作范围暂为 A84–A130、B116–B169（B §13–27；AA III 99–129）；范围仍属研究导航，不代表逐页校勘完成 | 先做 A84–A94 / B §§13–14 段落级表（A95 起为第二节），再决定深读子范围 |
| K05 | P0 | 审计 A/B 差异账本 | K01,K02 | a-b-difference-ledger.csv、AB-VARIANT-MAP.md | 每项区分文本事实/二手定位/理论解释；状态可追溯 | IN_PROGRESS | 当前账本多条为 SECONDARY_LOCATED_PRIMARY_VERIFY | 先核前四项，不把二手摘要当异文证据 |
| K06 | P1 | 完成来源分级与阅读范围登记 | K01 | source-register.csv、SOURCE-REGISTER.md | 每条记录实际访问层级、版权/使用条件、限制和用途 | IN_PROGRESS | 官方元数据与多个学术入口已登记；原版正文尚未完成页级阅读 | 补原版文件哈希、访问日期和实际核读范围 |
| K07 | P1 | 建立 A/B 结构与稳定锚 | K01,K02 | STRUCTURE.md、章节交叉表 | 区分印刷页、扫描页、电子页；不强配不存在的对应段落 | IN_PROGRESS | 当前结构表是导航草案 | 原页核验后更新准确段界 |
| K08 | P1 | 术语体系候选表 | K01 | TERMS.md | 每项有语境、备选、风险、状态和回链 | READY_FOR_REVIEW | 当前为候选词表，不是冻结词典 | 在 Pilot B 逐项验证 |
| K09 | P1 | 全书论证架构草图 | K01 | ARGUMENT-ARCHITECTURE.md | 主线标为假说；关键桥梁、开放争议明确 | READY_FOR_REVIEW | 仅为导航，不是已证明的全书推导 | 由 Pilot B 逐边验证 |
| K10 | P1 | 竞争解释矩阵 | K04 | RESEARCH-MATRIX.md | 区分原文解释、额外前提、竞争解释、批评、后期重述、当代讨论和接受史 | READY_FOR_REVIEW | 候选文献未全部核对具体章节/页码 | 试验范围冻结后做最小文献包 |
| K11 | P1 | 可编辑图谱规范与样例 | K09 | GRAPH-SCHEMA.md、argument-sample.json | JSON 可解析；节点/边类型、语义、锚和状态明确 | READY_FOR_REVIEW | 样例明确标记为结构示例，不是已核验论证 | 内容研究完成后替换为真实小样 |
| K12 | P1 | 独立审计与验收标准 | 无 | ACCEPTANCE-CRITERIA.md | 原文、译文、论证、图谱、视觉、独立审计、Git 分开验收 | READY_FOR_REVIEW | 当前是规范文件，尚无试验通过记录 | 由首轮审查校准标准 |
| K13 | P1 | 完成 Pilot B 原典研究 | K01-K05 | pilot dossier、差异卡、自译、图谱 | A/B 原文可复核；完整论证与竞争解释分层；范围内所有交付经独立审查 | OPEN | 已有转录层结构交叉表和竞争解释分叉；原版页图逐页核验、段落级全文交叉表、译文样稿及独立审查仍未完成 | 优先核验三种综合与 B §§15–20、§§24–26 的功能映射 |
| K14 | P2 | 执行独立内容审计 | K13 | 独立审查记录 | 审查者未参与起草，实际阅读原文、译文、论证和来源 | OPEN | 尚未执行 | Pilot B 样稿完成后安排 |
| K15 | P2 | 视觉审查 | K13 | 图谱渲染和视觉审查记录 | 真实渲染、实际查看；修订后重看受影响部分 | OPEN | 目前只有 JSON schema 示例，没有真实图谱渲染 | 仅在真实图谱完成后执行 |
| K16 | P0 | Draft PR 更新与远端核验 | K01-K12 | PR #40、验收日志 | PR 文件清单、head SHA、状态与未完成项一致；不自动合并 | IN_PROGRESS | PR #40 仍为 Open + Draft，28 个变更文件，head SHA `1b4411fea729ff3409f0ba192cf8fca29d917ad0`；compare main 显示 ahead 110 / behind 0，但 PR 元数据当前返回 mergeable=false，需重新核对；当前无 workflow run/status check，不能声称 CI 通过 | 保持 Draft；确认 GitHub 页面上的可合并状态与最终 diff，再决定是否进入独立审查 |
| K17 | P2 | 比较最终中文呈现方案 | K13,K14 | 方案评估记录 | 以可读性、完整性、版本透明度、可核查性比较方案 | OPEN | 目前不选最终全书排版方式 | Pilot B 验收后再比较 |
| K18 | P1 | 建立先验演绎 A/B 论证结构交叉表 | K13 | pilot-b-argument-crosswalk.md、pilot-b-argument-crosswalk.csv、pilot-b-opening-close-reading.md | 每个映射注明 A/B/AA 锚、功能、证据等级、解释争议和待核点；不强配段落 | IN_PROGRESS | 宏观与开场段落交叉表已建立；新增 A100–A107 / B §§24、26 功能映射初稿；完整逐句对照与原版扫描核验仍待完成 | 完成 A100–A107 与 B §§24、26 的逐段前提—结论映射，再比较 A 认取综合与 B §§16–20 |

| K19 | P1 | 比较 A 版再生综合与 B §§24、26 | K18 | pilot-b-reproduction-synthesis-vs-b24.md、pilot-b-reproduction-b24-crosswalk.csv | 分清经验联想、纯粹先验再现、生产性/形象综合与范畴制约的领会综合；记录竞争解释，不强配一对一 | IN_PROGRESS | 已建立转录层对照初稿；原版扫描核验与独立审查仍待完成 | 完成 A100–A107 与 B §§24、26 的前提—结论表，随后核对 A 认取综合与 B §§16–20 |

## 固定阶段终点
本阶段目标是建立研究工作台和明确下一项原典核验任务；不宣称完成全书校勘、全书翻译或现代研究系统综述。遇到新问题时新增 TODO，不扩大已冻结批次。
