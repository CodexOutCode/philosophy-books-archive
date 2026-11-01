# H / X06｜N32 图谱第三方应用实际往返（Inkscape 1.4）

**范围**：对一个实际存在、可调用、具备版本号的第三方应用完成可视、编辑、再导出与再查看。仅声明 **SVG 层级** 的结果；绝不把它等同于 Obsidian 的 JSON Canvas 原生编辑验收。报告日 2026-11-01。

## 源与已读层级

- [N32 图谱源 DOT](../04-visuals/N32-argument-controls.dot)：直接读取原文件，9 个标注节点、8 个关系箭头，关联 PREF/B1C1/B3C5 原典锚点。这是已有成果，不重新定义 N32 观点。
- [N32 SVG](../04-visuals/N32-argument-controls.svg)：原 Git blob SHA = `861dc3830e31b4932f2b28591cf1fffe428bee3b`。本地 Graphviz 2.42.4 使用上述原 DOT 再生成 SVG，计算出的 Git blob SHA **完全相同**，因此本轮 Inkscape 输入与仓库实际历史 SVG **字节相同**，并非另造一张貌似相同的图。
- [N32 Canvas](../04-visuals/N32-argument-controls.canvas)：直接读取 9 节点、8 边的原始 JSON Canvas。只用于校对图节点标识与边数，**没有**把 Canvas 作为 Inkscape 的原生导入格式，也不声明成功导入 Obsidian。
- [机器可读实测结果](H-X06-INKSCAPE-RESULT.json)、[复验脚本](../tools/h_svg_application_roundtrip.py)：记录具体步骤与自动字段检查。

## 第三方应用：操作与结果

目标：**Inkscape 1.4 (e7c3feb100, 2024-10-09)**，Linux 本地命令行（调用的是正式 Inkscape 可执行程序，不是 XML parser 冒充应用）。

1. Inkscape 打开源 SVG 并导出 `before.png`：命令退出 0，生成真实图像；人工目视中文卡片、箭头与关系标签可读。
2. 再次用 Inkscape 打开原 SVG 副本，指定对象 `node1`（对应 `N32-METHOD`）并执行 `object-flip-horizontal`，导出 `edited.svg`；命令退出 0。
3. Inkscape 打开 `edited.svg`、重新导出 `after.png`：命令退出 0，真实图片已目视。选中卡片内中文也**被镜像翻转**，可见编辑确实发生，但可读性明显损坏，不能声称编辑无损。
4. 对输入和编辑后 SVG 逐个解析原有 `class=node` 与 `class=edge` 元素：**9→9 节点、8→8 边**，节点 `title` 的 9 个唯一原标识保留、中文仍在 SVG 文本节点内；`node1` 新增 `transform="matrix(-1,0,0,1,287,0)"`。
5. XML `<a>` 超链接数：原图 **0**、导出图 **0**。本例**无法评估超链接保真**，不能填“保留成功”。SVG 边仅作为路径保留，节点翻转时**边不是带约束的连线**，不会随卡片自动重新连接。应用可以编辑图形，不等于可以编辑语义关系图。

工具运行时 Linux 图形库输出了 Pango/GTK 初始化 warning，但三次 Inkscape 命令均返回 0，目标 SVG/PNG 均实际存在并通过回读。日志为可复现的 `view.log`、`edit.log`、`reexport.log`，输出均在用户指定新目录下；脚本拒绝写入非空输出目录。

复验（**不覆盖冻结图谱**）：

```bash
python books/le-bon-1895/tools/h_svg_application_roundtrip.py --out-dir /tmp/lebon-h-x06
# 生成：input-copy.svg、before.png、edited.svg、after.png、
# view.log、edit.log、reexport.log、H-report.json
```

## 逐项适用性判定

| 维度 | 实际结论 | 依据 |
|---|---|---|
| 读取并显示 SVG | **通过** | Inkscape 1.4 生成可见 before.png |
| 修改并再次导出 SVG | **通过，带限制** | node1 变换写入 edited.svg；再次读取成功 |
| 9 个节点/8 条边数量 | **保留** | SVG 结构回读前后 9/8 |
| 节点原标识、中文文本层 | **保留于 XML，视觉编辑会损坏可读性** | 9 个 title 与中文文本在，镜像卡片不可正常阅读 |
| 自动粘连的语义边 | **不具备** | Inkscape 只把边作为路径，节点变换后边未自动重锚 |
| 超链接 | **未测试** | 源 SVG 本来无 `<a>` |
| 布局 | **初始可查看，编辑后局部畸变** | before/after 视觉对照，node1 变换矩阵 |
| Canvas 原生导入→编辑→导出 | **未测试** | 目标应用选的是 SVG 编辑器，不是 Canvas 应用 |

## 有界结论与后续依赖

- **本 H 任务有实际第三方应用内往返证据**，不再只是 JSON 语法校验。结论为：N32 **SVG 可在 Inkscape 1.4 中查看与修改并导出**；但它不足以取代 Canvas/JSON 的语义关系编辑。对用户长期维护 30 观点图而言，SVG 适合作视觉修改，主数据仍以 `argument-network-complete.json`、`claim-workbench.canvas` 为准。
- 核验范围只有 N32 这个小图，非全部 69 节点主图，不能推定所有项目图的质量。该应用无 Obsidian Canvas 原生往返测量；若下一 Agent 要求验证原生节点/边的可拖拽与链接，需要安装/访问**明确版本的 Obsidian 或另一 JSON Canvas 应用**并独立跑入/改/出测试。
- 本轮未合并任何 PR、未改任何 N01–N32 既有图/数据/历史审计、未触发 GitHub Actions/CI；这是操作者的技术自检与图像目视，并非外部同行审查。
