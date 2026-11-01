# H / X06 第三轮：完整 69 节点 Canvas 碰撞审计及非破坏性候选

日期：2026-11-01；关联 Draft PR #49。目标为真实主图的用户可读性与编辑数据完整性，不把本轮静态测试冒充 Obsidian GUI 往返。

## 输入与已读级别

从 GitHub 直接读取 `04-visuals/claim-workbench.canvas`（Git blob `b6ba9355cfef0b316480a8d2c49ce79bcbbb6bf7`）和 `04-visuals/argument-network-complete.json`（`6d2135ea747dc0941cd0b4dfaf8e9d0f22882a6d`），二者当前均为 **69 节点、119 条关系**。Canvas 节点含 59 个 text、10 个 link；10 个外部链接具有 HTTPS DOI URL 形式。这些是文本级读出；**没有实际点击 DOI 或执行 Obsidian 导入**。

按 JSON Canvas 1.0 `nodes` / `edges` / 整数几何框 / 边端点要求进行**静态**检查：节点 ID、边 ID 均无重复，边端点存在，宽高为正整数，节点类型合法，边 sides 值合法。源图已暴露 3 处严格正面积的矩形碰撞：

| 重叠节点对 | 交叠宽 × 高（Canvas px） | 读者风险 |
|---|---:|---|
| LB-14 / LB-15 | 560 × 120 | 覆盖标题/正文区域 |
| LB-29 / LB-30 | 560 × 120 | 议会两卡互相遮挡 |
| D-N06-HIERARCHY / D-N07-OBSERVATION | 70 × 230 | 两条句群节点相互压住 |

此结果证明原图存在几何冲突，**不证明 Obsidian 目前实际的渲染顺序或隐藏程度**。

## 非破坏修复及核验

新增 [独立可编辑候选](H-X06-LAYOUT-CANDIDATE.canvas)，不覆盖主文件。候选仅改变 8 个节点的 x/y 坐标：

- LB-15、16、17、18、19、20：保持 x=620，各自 y 增加 170；
- LB-30：保持 x=1240，y 从 2700 改为 2870；
- D-N07-OBSERVATION：从 (450,6000) 调至 (550,6300)。

对原对象和候选对象进行字段级逐项比对：**69/69 节点 ID 不变；除 8 个坐标修改外，每个节点所有字段与文字内容不变；119/119 条边数据完全不变；10 个外部 link 节点 URL 原样保留；所有关系端点仍有效**。对候选 69 个矩形两两比较后，正面积重叠由 **3 → 0**。实现可用 [h_canvas_geometry_guard.py](../tools/h_canvas_geometry_guard.py) 在本地复验：

```bash
python books/le-bon-1895/tools/h_canvas_geometry_guard.py \
  --original books/le-bon-1895/04-visuals/claim-workbench.canvas \
  --candidate books/le-bon-1895/05-audit/H-X06-LAYOUT-CANDIDATE.canvas
```

所有结论限于 JSON 字段与数学矩形碰撞；移动节点后连线会由符合格式的图编辑器据端点重新布局这一点是**规范预期，非本轮应用实测**。候选尚无 Obsidian 实际打开、缩放、拖拽与另存验证，不在本轮覆盖主图。脚本无写操作，PR 维持 Draft。GitHub Actions/CI 禁止执行。

## 后续

1. 在明确版本的 Obsidian 或另一个原生 JSON Canvas 应用打开候选，检查长文是否卡片内溢出、边标签相互压盖、中文字体、链接点击权限与视口初始缩放；
2. 在应用内移动 LB-15 或 D-N07，保存副本再回读坐标与关联的 119 条边；
3. 经过上述真实 GUI 检查后才决定是否用候选替换主 Canvas；当前不做这种替换。

**状态：静态碰撞修复候选可审查，原生应用往返仍 OPEN。**