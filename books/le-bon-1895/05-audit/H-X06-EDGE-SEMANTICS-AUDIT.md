# H/X06 第六轮｜Canvas 显示标签与底层关系类型的保真审计

日期：2026-11-01；Draft PR #49。采用 GitHub 只读获取的真实主文件，而不是合成关系图：

- `04-visuals/argument-network-complete.json` Git blob `6d2135ea747dc0941cd0b4dfaf8e9d0f22882a6d`
- `04-visuals/claim-workbench.canvas` Git blob `b6ba9355cfef0b316480a8d2c49ce79bcbbb6bf7`

两个文件都是 **69 节点 / 119 边**。原始图的边对象有 `source`、`target`、`type` 和条件/复核附注；Canvas 使用 `fromNode`、`toNode`、`label`，这是**面向阅读的显示文本**，不必逐字等于机器语义类型。

## 本轮检验到的真实差异

| 检查维度 | 结果 |
|---|---|
| 关系边数 | 119 = 119 |
| 按当前顺序逐边比对起点/终点 | **119 / 119 一致** |
| 原 JSON 有指定方向的边与 Canvas 箭头 | **88 / 88 一致** |
| Canvas 标签直接等于图关系 `type` | **88 条** |
| Canvas 标签为中文自然语言，而非原技术类型 | **31 条** |
| 当前检测出的端点错配 | 0 |

这 **31 条不是已判定的错误**：例如 graph 的 `deepens_sentence_precision_not_new_claim`，Canvas 呈现“深化句级精度”；两者便于不同读者理解。但若有人只导出 Canvas 的 `label` 而丢弃 `argument-network-complete.json`，就**无法自动恢复唯一的原关系类型与 revision_trigger**，因此属于语义保真风险。

新增有界证据和工具：

- [31 条映射](H-X06-EDGE-SEMANTICS-MAPPING.json)：保留每条差异的 Canvas edge ID、数组序位、端点、真实关系 type 和可见 label，不改变原图。
- [h_canvas_semantic_guard.py](../tools/h_canvas_semantic_guard.py)：校验 119 条起止点、方向和全部 31 条已登记的类型别名；支持附加校验 V1/V2 候选的边是否与原图保持字节级 JSON 等价。**只读、失败时非零退出**。

复验：

```bash
python books/le-bon-1895/tools/h_canvas_semantic_guard.py \
 --graph books/le-bon-1895/04-visuals/argument-network-complete.json \
 --canvas books/le-bon-1895/04-visuals/claim-workbench.canvas \
 --mapping books/le-bon-1895/05-audit/H-X06-EDGE-SEMANTICS-MAPPING.json \
 --candidate books/le-bon-1895/05-audit/H-X06-LAYOUT-CANDIDATE-V2.canvas
```

## 结论及下一步

H 的基础 JSON Canvas 格式合规、坐标几何、SVG/Inkscape 可视往返、链接控制试验，以及跨文件的**边语义映射**现在各有独立记录；但这些测试仍**不等于实际在 Obsidian 中原生导入→移动→保存**。此最后环节在当前环境缺应用仍保持未完成，不替换主图、不更改历史数据、PR Draft 不合并、禁用 GitHub Actions/CI。
