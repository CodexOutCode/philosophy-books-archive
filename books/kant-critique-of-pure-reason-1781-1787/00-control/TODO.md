# 唯一 TODO｜康德《纯粹理性批判》A/B 原典研究

当前阶段：架构与来源登记；PR #40 为 Draft。未冻结最终底本政策，未完成关键原页核验，未开始全书批量翻译。状态必须按证据更新，不以百分比代替研究结果。

| ID | 优先级 | 任务 | 依赖 | 交付物 | 验收条件 | 状态 | 证据/限制 | 下一步 |
|---|---|---|---|---|---|---|---|---|
| K01 | P0 | 核验 A/B 原版关键页 | 无 | SOURCE-REGISTER、页级日志 | 标题页、序言与试验范围可回到具体印页；记录实际目视范围 | IN_PROGRESS | A100–A107 与 A110、A112–A115 的 Wikisource 印刷页图已目视检查；A111 图像请求超时，仅核读转录；BBAW B 版原版页图尚未目视 | 通过正常浏览器/可访问同版扫描取得并核验页图 |
| K02 | P0 | 核验标准 A/B 页码与 AA 卷页映射 | K01 | EDITION-POLICY、STRUCTURE、Pilot B crosswalk | 明确历史 AA III/B、IV/A 与新编版卷次变化；试验段映射逐项可复核 | IN_PROGRESS | 已将先验演绎定位到 B §13–27 / AA III 99–129 的结构范围；AA 页码与 B 印页码不可用固定偏移换算，仍需段落级核对 | 逐段补齐 A/B/AA 三重锚点 |
| K03 | P0 | 冻结底本与引用政策 | K01,K02,K04 | EDITION-POLICY | 原页核验、转录风险、使用条件、备选方案和残余风险写入验收日志 | OPEN | 目前不指定唯一主底本，A/B 双文本并行；引用和呈现政策仍待 Pilot B 与独立审查，不称冻结 | 完成 K01/K02 和试验后再决策 |
| K04 | P0 | 冻结首轮有界试验范围 | K01,K02 | PILOT-PLAN、Pilot B crosswalk | 比较至少三个候选；确定精确 A/B 锚，不假定逐段一一对应 | IN_PROGRESS | A84–A130 / B116–B169 仍为导航范围；开场、再生综合与认取综合已有转录层映射，A100–A107 页图已目视检查，但 B 原版页图与完整 A/B 校勘仍未完成 | 连读 A103–A115 与 B §§16–21，检验功能重叠后再冻结精确试验边界 |
| K05 | P0 | 审计 A/B 差异账本 | K01,K02 | a-b-difference-ledger.csv、AB-VARIANT-MAP.md | 每项区分文本事实/二手定位/理论解释；状态可追溯 | IN_PROGRESS | 当前账本多条为 SECONDARY_LOCATED_PRIMARY_VERIFY | 先核前四项，不把二手摘要当异文证据 |
| K06 | P1 | 完成来源分级与阅读范围登记 | K01 | source-register.csv、SOURCE-REGISTER.md | 每条记录实际访问层级、版权/使用条件、限制和用途 | IN_PROGRESS | 官方元数据与多个学术入口已登记；原版正文尚未完成页级阅读 | 补原版文件哈希、访问日期和实际核读范围 |
| K07 | P1 | 建立 A/B 结构与稳定锚 | K01,K02 | STRUCTURE.md、章节交叉表 | 区分印刷页、扫描页、电子页；不强配不存在的对应段落 | IN_PROGRESS | 当前结构表是导航草案 | 原页核验后更新准确段界 |
| K08 | P1 | 术语体系候选表 | K01 | TERMS.md | 每项有语境、备选、风险、状态和回链 | READY_FOR_REVIEW | 当前为候选词表，不是冻结词典 | 在 Pilot B 逐项验证 |
| K09 | P1 | 全书论证架构草图 | K01 | ARGUMENT-ARCHITECTURE.md | 主线标为假说；关键桥梁、开放争议明确 | READY_FOR_REVIEW | 仅为导航，不是已证明的全书推导 | 由 Pilot B 逐边验证 |
| K10 | P1 | 竞争解释矩阵 | K04 | RESEARCH-MATRIX.md | 区分原文解释、额外前提、竞争解释、批评、后期重述、当代讨论和接受史 | READY_FOR_REVIEW | 候选文献未全部核对具体章节/页码 | 试验范围冻结后做最小文献包 |
| K11 | P1 | 可编辑图谱规范与样例 | K09 | GRAPH-SCHEMA.md、argument-sample.json、pilot-b-d8-argument-map.json、pilot-b-section26-premise-bridge-audit.csv | JSON 可解析；节点/边类型、语义、锚和状态明确 | IN_PROGRESS | D8 已建立 13 节点/10 条边的局部论证图；D9 增加 11 行 §26 前提—桥梁—结论审计表；图谱尚未独立审查或渲染 | 复检图谱结构与边的锚点；随后真实渲染并做视觉审查 |
| K12 | P1 | 独立审计与验收标准 | 无 | ACCEPTANCE-CRITERIA.md | 原文、译文、论证、图谱、视觉、独立审计、Git 分开验收 | READY_FOR_REVIEW | 当前是规范文件，尚无试验通过记录 | 由首轮审查校准标准 |
| K13 | P1 | 完成 Pilot B 原典研究 | K01-K05 | pilot dossier、差异卡、自译、图谱 | A/B 原文可复核；完整论证与竞争解释分层；范围内所有交付经独立审查 | OPEN | 已有转录层结构交叉表和竞争解释分叉；A100–A107、A110–A130 页图已目视检查（A111 已在 D8 补核）；B AA III 115–129 转录已核读；B 原版页图、完整 A/B 逐句校勘、译文样稿及独立审查仍未完成 | D8 已完成 A116–A130 页图核验并核读 B AA III 115–129；§26 文本上明确声称补足 §21 缺口，但形式直观脚注与客观有效性桥接仍需独立审计 |
| K14 | P2 | 执行独立内容审计 | K13 | 独立审查记录 | 审查者未参与起草，实际阅读原文、译文、论证和来源 | OPEN | 尚未执行 | Pilot B 样稿完成后安排 |
| K15 | P2 | 视觉审查 | K13 | 图谱渲染和视觉审查记录 | 真实渲染、实际查看；修订后重看受影响部分 | OPEN | 目前只有 JSON schema 示例，没有真实图谱渲染 | 仅在真实图谱完成后执行 |
| K16 | P0 | Draft PR 更新与远端核验 | K01-K12 | PR #40、验收日志 | PR 文件清单、状态与未完成项一致；不自动合并 | IN_PROGRESS | 最近一次完整检查时 PR 为 Open + Draft、30 个变更文件且全部位于独立项目目录；compare main...head 为 ahead / behind 0，merge base 与 PR base 相同；REST 返回 mergeable_state=unknown / mergeable=null，先前 connector 的 false 状态不一致；workflow runs 与 status checks 均为 0。提交会改变 ahead 计数和 head SHA | 保持 Draft；不把 unknown 解释为失败或通过；下一次提交后重读实时状态，待状态可确认且独立审查完成后再决定是否转 Ready |
| K17 | P2 | 比较最终中文呈现方案 | K13,K14 | 方案评估记录 | 以可读性、完整性、版本透明度、可核查性比较方案 | OPEN | 目前不选最终全书排版方式 | Pilot B 验收后再比较 |
| K18 | P1 | 建立先验演绎 A/B 论证结构交叉表 | K13 | pilot-b-argument-crosswalk.md、pilot-b-argument-crosswalk.csv、pilot-b-opening-close-reading.md | 每个映射注明 A/B/AA 锚、功能、证据等级、解释争议和待核点；不强配段落 | IN_PROGRESS | 宏观、开场、再生综合与认取综合交叉表已建立；A100–A107、A110–A130 页图已目视检查（A111 已补核）；B AA III 115–129 转录已核读；完整逐句对照、B 原版页图和独立审查仍待完成 | D8 已完成 A116–A130 页图核验并核读 B AA III 115–129；§26 文本上明确声称补足 §21 缺口，但形式直观脚注与客观有效性桥接仍需独立审计 |

| K19 | P1 | 比较 A 版再生综合与 B §§24、26 | K18 | pilot-b-reproduction-synthesis-vs-b24.md、pilot-b-reproduction-b24-crosswalk.csv | 分清经验联想、纯粹先验再现、生产性/形象综合与范畴制约的领会综合；记录竞争解释，不强配一对一 | IN_PROGRESS | D5 对照初稿已建立，A100–A107 页图已目视检查；B 版为 AA III 转录核读，B 原版页图与独立审查仍待完成 | 继续审查 A116–A130 与 B §§22–27 的逐段功能对应，重点审计 §26 的空间/时间—领会综合—范畴有效性桥接；保留竞争解释 |

| K20 | P1 | 审计 A103–A107 认取综合与 B §§16–20 | K18,K19 | pilot-b-recognition-vs-b16-b20.md、pilot-b-recognition-b16-b20-crosswalk.csv | 区分认取、统觉、对象性、判断和范畴；记录前提/结论与争议；允许与 A110–A115 重叠，不强配一对一 | IN_PROGRESS | A100–A107、A110–A130 页图已目视检查；B AA III 108–129 转录已核读，B 原版页图、完整 A/B 校勘和独立审查仍待完成 | D8 已确认 §21 明确标记证明缺口、§26 明确声称补足；下一步独立审计形式直观脚注和从时空直观到范畴客观有效性的推论 |

| K21 | P1 | 审计 B §26 对 §21 缺口的补足及形式直观脚注 | K13,K18-K20 | D8/D9 研究备忘录、RC-08–RC-12、pilot-b-section26-premise-bridge-audit.csv、pilot-b-d8-argument-map.json、RESEARCH-MATRIX.md | 分开判断文本上的完成声明与论证有效性；逐项标注空间/时间形式、领会综合、范畴统一、客观有效性桥梁；保留竞争解释 | IN_PROGRESS | D9 已建立 11 行前提—桥梁—结论审计表；Dufour 2003 镜像全文已读，McLear 2015 目前仅核对摘要/元数据；独立审查与图谱渲染未完成 | 取得 McLear 全文或合法作者稿；将两种统一方案与 Dufour 的 Cohen/Heidegger 分析并列，测试不依赖范畴的直观统一是否构成反例 |

## 固定阶段终点
本阶段目标是建立研究工作台和明确下一项原典核验任务；不宣称完成全书校勘、全书翻译或现代研究系统综述。遇到新问题时新增 TODO，不扩大已冻结批次。
