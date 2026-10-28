# 可编辑论证网与哲学史影响图谱

先证据，再画图。源数据建议 `nodes.json`/`edges.json`，后导出 Graphviz DOT、SVG、Canvas；SVG/PDF 是衍生阅读文件，不是唯一源格式。首版 R00 不生成虚假的“全书思想演化网络”。

允许的节点：`RUSSELL_CLAIM`、`PHILOSOPHER_PRIMARY`、`HISTORICAL_EVENT`、`CONTEXT`、`SCHOLARLY_INTERPRETATION`、`VALUE_JUDGMENT`、`OPEN_QUESTION`。边必须限定类型：`cites`、`attributes_to`、`criticizes`、`supports_under_conditions`、`contradicts_textually`、`contextualizes`、`interprets`；严禁未经史料单凭词义相似绘制 `caused` 或 `influenced`。

每边字段 `source_id`、`locator`、`support_level`、`review_status`、`rationale`；没有证据就只能连 `hypothesis` 或保留孤节点。颜色/形状仅分类，不等价于真实性评级。

## 原创可视化交付的版权白名单

后续原创研究读本 PDF 可以提交至 `04-visuals/`，但必须登记在 `GENERATED-ARTIFACTS.json`，包含 `path`、`sha256`、`generated_by`（脚本相对路径）、`description` 和 `rights`（原创或有许可的具体声明）。验证器检查 SHA 和生成脚本存在。原书扫描/译本/论文 PDF 不得利用这个白名单伪装原创研究产物；仍须人工版权审查。
