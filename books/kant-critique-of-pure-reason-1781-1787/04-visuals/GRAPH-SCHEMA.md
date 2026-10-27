# 可编辑论证图谱规范 v0.1

## 节点字段
id（永久唯一）；kind；label；version（A/B/A+B/secondary）；anchors（A/B 页码、项目段落 ID、必要 AA 定位）；status（verified-text/reconstruction/contested/open）；evidence_type（T/TR/A/I/C/H/E）；rationale；source_refs；revision_trigger。

节点类型：CLAIM、PREMISE、IMPLICIT_PREMISE、BRIDGE、CONCLUSION、DEFINITION、COUNTEREXAMPLE、OBJECTION、REPLY、OPEN_QUESTION、TEXT_ANCHOR、INTERPRETATION、SOURCE。

## 边字段
id、from、to、relation、status、version_scope、anchor、warrant、alternatives、revision_trigger。

关系类型：SUPPORTS、REQUIRES、INFERRED_BY、QUALIFIES、CONTRADICTS、REPLIES_TO、INTERPRETS、ANCHORED_IN、VARIANT_OF、DEPENDS_ON。

## 图例纪律
- 原文明确关系与研究者重构用不同样式。
- “支持”不默认等于演绎蕴含；溯因、类比、解释、条件必须明示。
- A/B 差异用 VARIANT_OF 连接不同文本节点，不合并成同一原文节点。
- 未核页节点不得标为 verified-text。
- 反对意见与回应分别建节点。
- 每条关键边都回链原文或具体二手来源。
- 样例图谱必须注明是 schema demo 还是已核验论证，避免把占位节点当成研究结果。

## D8 局部论证图（尚未视觉验收）

新增文件：pilot-b-d8-argument-map.json。

- 当前包含 72 个节点、89 条边，覆盖 A116–A130、B §§21–27，以及 §26 形式直观脚注的解释争议。
- 顶层状态标记为 PARTIAL_ARGUMENT_MAP_TEXT_CHECKED_NOT_INDEPENDENTLY_AUDITED_OR_RENDERED；它是有界研究图，不是已通过独立审计的完整论证图。
- 原文文本状态、研究者重构与竞争解释必须分开；B 节点当前根据学院版转录核读，不代表 BBAW 原版页图已核验。
- JSON 结构复检已通过：节点与边 ID 无重复，所有边的端点存在。详细的 39 行推论审计另见 01-sources/pilot-b-section26-premise-bridge-audit.csv。D11 新增 Kim 2023 的三任务解释节点，并明确统一争论与证明结构争论分属不同分析轴。真实渲染与视觉审查仍未完成。
- D12 新增节点：任务功能交织、章节顺序解释的推测性、形式直观桥接与例子到普遍结论的推广风险；图谱仍未独立审查或真实渲染。
- D13 新增 Pendlebury 竞争解释节点：区分 M 段形式直观推理与 L 段想象力综合推理；图谱仍未独立审查或真实渲染。
- D14 新增节点：AA III 126“同一种自发性”、McLear 两种统一、Onof 内容／生成条件区分与 Kim 的普遍范围压力测试；D16 审计依赖语义、统一规则依赖与非循环性，D17 细分 J/A/M/E/L 并重构前提链。当前图谱仍未真实渲染或独立验收。


## D19 scope extension (not yet visually accepted)

- The graph includes J/A/M/E/L text-anchor nodes and Laiho's distinction between immediate particularization and successive apprehensive synthesis.
- Current structure: 64 nodes / 79 edges; duplicate IDs and edge endpoints were checked by script, but source-by-source review, rendering, and independent audit remain pending.
- Scope discipline: do not equate nonconceptual content with noncategorial synthesis; preserve both the universal wording of B164 and its 'insofar as connected' qualifier.


## D20 scope extension (not yet visually accepted)

- The graph includes §27 nodes distinguishing thinking an object from cognizing a thought object, and an open question about Laiho's direct particularization.
- Current structure: 68 nodes / 84 edges; structural checks passed, but rendering and independent review remain pending.
- Treat §27 as a boundary text, not a decisive verdict for conceptualism or nonconceptualism.


## D22：分解性综合竞争解释（未视觉验收）

新增 I-D22/O-D22/Q-D22 节点与 I-D22-E01–E05 关系，将 A505/B533、B160–161、B164 三组原文定位区分开，并标明 Rosefeldt 2022 **只有书目/摘要及 SEP 详细综述核读，原论文全文未直接核实**。图谱目前 72 节点/89 边。结构检查通过不等于真实渲染或独立哲学内容审查；图谱仍为研究中版本。
