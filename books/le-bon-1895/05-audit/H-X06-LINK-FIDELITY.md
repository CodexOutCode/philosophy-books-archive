# H/X06 第二轮：Inkscape SVG 超链接往返控制试验

日期：2026-11-01；关联 Draft PR #49。不是 Obsidian 原生 JSON Canvas 验收。

## 问题和受控改动

原有仓库 N32-argument-controls.svg **没有** SVG 超链接（a 元素数量为 0）。因此原 H 测试虽然验证可视、中文、节点与边数量，却不能验证现存超链接的保真。

新增 [h_svg_link_probe.py](../tools/h_svg_link_probe.py)，只在**原 SVG 的复制品**中，为 N32-METHOD 节点文字增加一个指向本仓库 READING-ROUTE.md 的受控 xlink:href；并非宣称原图有此链接，也不写回源 SVG。之后调用真实应用 Inkscape 1.4 (e7c3feb100, 2024-10-09) 打开修改过的 SVG，导出 PNG，然后用应用再次导出 SVG。检查导出文档的链接、中文和图元。

## 真实执行读出

| 检查项 | 加链的输入副本 | 应用二次导出的 SVG |
|---|---:|---:|
| 节点 | 9 | 9 |
| 边 | 8 | 8 |
| 中文标注存在 | 是 | 是 |
| 测试用超链接 | 1 | 1 |
| URL 字符串 | 指向私有库 READING-ROUTE.md | 完整保留 |

应用命令退出 0；生成真实可视 PNG 与经 Inkscape 写出的 SVG，随行存储应用 stdout/stderr 日志。**这是图形 SVG 链接字段的保真**，并未实测点击私有 URL 后权限或跳转情况，亦未验证 Obsidian 中 .canvas 原生卡片链接。

复验命令（仓库根目录）：

    python books/le-bon-1895/tools/h_svg_link_probe.py --source-svg books/le-bon-1895/04-visuals/N32-argument-controls.svg --out-dir /tmp/lebon-h-link-probe

## 结论及仍开放的问题

- Inkscape 1.4 可打开真实 N32 SVG，并对添加的 SVG 受控超链接作往返导出而不丢失链接目标；本结论是 H 原先没有证据的新增维度。
- Inkscape 本身将箭头当作图形路径；不能保持所期望的语义节点与边动态连接。SVG 不是完整语义图谱编辑解决方案。
- 本次环境没有可实际操作的 Obsidian 或另一原生 JSON Canvas GUI，故**不宣称 Canvas 的导入、拖动与再保存通过**。要完成这个维度须另有可运行软件与版本、实测截图和导出差分。
- 未改旧 JSON/Canvas/SVG 源文件，未运行 GitHub Actions/CI；作者技术自测，非外部审读。