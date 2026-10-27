# 论证图谱规范 v0.1

## 目的

图谱是可检索、可审计的论证关系视图，不是装饰插图，不是心理影响图，也不是把解释争议画成已证明的因果网络。所有关键节点都必须回链至研究单位和原文锚。

## 节点类型

- text_claim：原文明确提出的主张。
- definition：对术语/概念的定义或界定。
- premise：论证中被使用的前提。
- implicit_premise：研究者重构的隐含前提。
- inference_step：推理步骤或桥梁。
- conclusion：局部或全局结论。
- example：文本中的例子或案例。
- objection：竞争性解释或反对意见。
- reply：原文或学者对反对意见的回应。
- interpretation：解释性假设，不等同于原文直接陈述。
- source：支持/限制某个学术判断的来源。
- open_question：尚未解决的问题。
- revision：历史判断被修订的记录。

## 边类型

- supports：为节点提供理由；不等同于形式蕴含。
- depends_on：目标论证依赖该节点，但尚未声明为严格推导。
- entails：仅在形式关系确实成立并有论证时使用。
- clarifies：解释/澄清概念或表述。
- qualifies：限制适用范围、量词或结论强度。
- objects_to：提出反对意见。
- replies_to：回应某个明确反对意见。
- exemplifies：举例说明，不自动证明普遍命题。
- interprets：解释者将文本理解为某个命题。
- cross_references：跨段或跨章节关联，不表示支持或推导。
- revises：新节点替代或修订旧判断。

## 每个节点最低字段

- id：稳定唯一 ID。
- type：上述类型之一。
- label：简短标题。
- statement：完整、可审查的命题。
- status：draft / under_review / accepted_bounded / disputed / withdrawn。
- source_anchors：原文/来源 ID、AA 页码、稳定 URL。
- unit_ids：关联研究卡。
- notes：限制、解释和未决问题。

## 每条边最低字段

- id、from、to、type。
- rationale：为什么建立这条关系。
- source_anchors：支持该关系的原文或研究来源。
- status：draft / under_review / accepted_bounded / disputed / withdrawn。
- scope_note：这条边不能证明什么。

## 2026-10-28：强制边对应及离线校验

- 所有SVG有向箭头的 `path` 必须标注 `data-edge-id` 与 `data-edge-type`，对应JSON的边ID和type。SVG不得含未登记箭头，也不得缺少JSON已采纳的关系。
- SVG所有节点显示稳定的 N1、N2 等编号，读者能将视觉图回链到JSON和研究卡。
- 本阶段SVG仍由作者手动维护，**不能宣称实现了JSON自动生成SVG**；每次双格式修改须用 `python3 05-audit/validate_argument_graphs.py` 检查结构一致性。
- 已修正P002曾发生的 `7 JSON edges / 9 SVG arrows` 偏差，详见 `05-audit/GRAPH-CORRESPONDENCE-AUDIT.md`。脚本验证元数据一致性，不验证曲线路径真实指向或论证有效性。

## 版本与视觉

- 先维护结构化 JSON，再生成 SVG；禁止正文、JSON、SVG 三套手工独立改写。
- 图中区分文本主张、解释性重构、反对意见与开放问题。
- 颜色只能辅助编码，必须有文字标签，不能单靠颜色区分语义。
- 每次更改边类型或节点状态须记录理由。
- 实际渲染后检查重叠、箭头方向、长标签、缩放和黑白可读性。
- 未在第三方工具中实测导入/导出时，不宣称应用兼容。
- 图谱可被反驳、撤回和重构；旧结论应通过修订记录保留，不静默删除。