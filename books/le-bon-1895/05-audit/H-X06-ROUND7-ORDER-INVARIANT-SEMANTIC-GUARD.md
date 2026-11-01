# H/X06｜针对 Canvas 重排导出的稳定关系映射（2026-11-01）

## 发现的操作风险

原 `h_canvas_semantic_guard.py` 直接把 Graph JSON 的边数组和 Canvas 的边数组按位置 zip；但原生应用重新保存 Canvas 时，可能只是重排 `nodes[]` 或 `edges[]`，并未改变边的事实含义。此种字面次序变化会让旧验证错误报告语义失配。原主图的 119 条 `source + target` 有向端点组合**无重复**，故适合改为稳定主键；Canvas 边另有唯一 `id`。

## 新交付

- 修改 [h_canvas_semantic_guard.py](../tools/h_canvas_semantic_guard.py)：按 `(source,target)` 唯一有向组合匹配 Graph→Canvas 的 119 条边，再按 Canvas edge ID 检查已有 **31 条** UI 别名；明确方向的 **88 条**继续核对 `toEnd`；候选 V1/V2 允许节点/边数组顺序变化，只禁止内容和语义变化。节点可移动 `x/y`，不允许正文或链接被静默改写。
- 新增 [test_h_semantic_guard.py](../tools/test_h_semantic_guard.py)，本地实际运行 **5/5**：原数据样例通过；模拟第三方导出打乱两类数组次序仍通过；修改箭头、改写关系标签、篡改节点内容均被正确拒绝。
- 远端直接读取主图 Graph JSON、原 Canvas、31 条别名文件与 V2 布局文件，另以独立 JavaScript 端点主键对照校核：**119/119 关系端点匹配、88/88 已定义方向匹配、31/31 别名匹配、候选节点非坐标内容 0 变更、候选边对象 0 变更**。即使将 Canvas 边的检验次序反转，指标仍一致。

## 仍未解决的问题

这**不是** Obsidian 的 GUI 实测。当前本机没有 Obsidian，官方安装源 DNS 不可用，未上传私有图谱到其他第三方网站。需要具名版本的真实原生 Canvas 应用打开、编辑、保存并比较后，才能结束完整的原生格式往返验收。此前 Inkscape 1.4 的 SVG 应用往返仍是 H 的有效有界验收之一，不应混为 JSON Canvas 原生往返。

不覆盖任何 N01–N32 历史图谱，不合并 Draft PR，不创建或运行 Actions/CI。
