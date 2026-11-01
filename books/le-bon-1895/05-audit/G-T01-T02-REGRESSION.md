# G｜T01/T02 阅读器路径与 CJK 排版有界回归记录

日期：2026-11-01。领取：G。此记录基于仓库 main 的 [N20 发布问题](N20/PUBLICATION-RESOLUTION.md)、[旧独立审查器](N20/independent_check.py) 和 [工具约定](../tools/README.md)。不修改 N01–N32 的任何旧 PDF、源 JSON、审计结论、PR 或历史快照。

## T01：可复现的旧路径问题

- 实见旧脚本开头：`B=Path('/workspace/shared/lebon_project/repo/books/le-bon-1895')` 与 `S=Path('/workspace/shared/lebon_project')`；它虽有 `--book-root/--source-root` 参数，默认值仍与原工作机绑定。旧审计脚本内部还包含 **N20 当时状态的严格断言**，不能在 N32 当前主树上声称其整套内容检查自动通过。
- 为避免改写冻结的 N20 审计脚本，新增 [run_n20_readonly.py](../tools/run_n20_readonly.py)。它从自身所在仓库发现书籍根目录，**强制显式提供外部原典缓存与历史 baseline**，且通过 `--probe` 只预检路径；`--run` 才将真实绝对路径传给原脚本。
- 路径**正例实测**：在 cwd=`/tmp`，给测试用书目录含 `00-control/TODO.md` 和 `05-audit/N20/independent_check.py`、源缓存含 `primary-fr.html` 与 `paragraphs.json`、baseline JSON，执行 `--probe` 报 `required_checked=5, missing=[]`、退出 0。
- **反例实测**：故意指定不存在的 source cache，退出码 2，stderr 为 `Required inputs missing; no historical checker was run.`；不会悄然退回旧的绝对路径。
- **范围**：上述是显式参数和根目录发现功能的合成路径烟测，不是对 N20 全语义断言、369 文件历史 baseline 或 1895 图页的重审。缓存和完整 N20 baseline 没有在本轮配置，因此没有执行 `--run`。

复验命令示例（**需要自行提供合法缓存和对应历史 baseline**，示例路径不可照抄成真实证据）：

```bash
cd /tmp
python /path/to/repo/books/le-bon-1895/tools/run_n20_readonly.py \
  --book-root /path/to/repo/books/le-bon-1895 \
  --source-root /path/to/local-source-cache \
  --baseline /path/to/N20-baseline.json --probe
# 对齐 N20 历史冻结提交及其清单后，才把 --probe 换为 --run
```

## T02：真实中文/法文锚点式排版小样（自编语句）

输入：[g_layout_fixture.json](../tools/g_layout_fixture.json)。该输入是根据 LB-29、PREF-P004 与 B3C5-P048 研究主题构造的回归**测试句**，不是勒庞原法文、原译文或已完成阅读器的一节正文。

用 [g_layout_regression.py](../tools/g_layout_regression.py) 生成修复前与修复后两个**独立** PDF；Linux + Python 3 + ReportLab 4.4.9；Latin 使用 DejaVu Sans TTF，中文使用 STSong-Light CID（此 CID 字体不等于嵌入整个 CJK 字形库）。页幅 A4，测试栏宽 208pt，字号 12，行距 22。

```bash
python books/le-bon-1895/tools/g_layout_regression.py \
  --out-dir /tmp/lebon-g-layout
pdftoppm -f 1 -l 1 -scale-to 900 -png -singlefile \
  /tmp/lebon-g-layout/G-after.pdf /tmp/lebon-g-layout/after
```

| 读出项目 | 旧式逐字符断行 | 标点与后继字合并断行 |
|---|---:|---:|
| 文本行数 | 15 | 16 |
| 禁止行首/行尾标点与横向溢出合计 | **5** | **0** |
| 页面宽度/右界 | A4 / 栏宽 208pt | A4 / 栏宽 208pt |
| 混合中文/Latin 组合 | 字体选择器参与测宽与绘制 | 同左 |

旧式错误分别在行 3（`’` 行首）、5（`“` 行尾）、8（`）` 行首）、13（`“` 行尾）、14（`”` 行首）。修复后自动测宽、禁则和栏右界计数为 0。**已通过 pdftoppm 导出修复后第一页并人工目视**：字形可读、正文在测试栏矩形之内，左/右页边与行距无明显越界。报告由运行时写到 `G-report.json`，不会写入任何历史输出位置。

## 限制、风险、下一 Agent

1. 新的禁则断行是**独立新阅读器小样/回归器**，尚未改动全部既有 `render_*reader.py` 的旧文档与逻辑；全书排版不能由一个小样宣布通过。
2. 本例文本足够短且在一页，纵向跨页、章节脚注、图片浮动、所有引号变体/稀有字符、字体跨平台替换仍未系统测试。当前脚本对合法源文本固有的段首闭合标点或特别长的混合字符群会留下诊断，而非改写作者文本。
3. 对 STSong-Light 的显示依赖 PDF 阅读器 CJK 字体支持；本次测试**未验证嵌入 CJK TTF**，未检查每个阅读器平台。
4. 原版 N20 full-check 被历史快照强断言和本轮缺少完整缓存/baseline 所限。后续只有在复原历史输入后才执行其 `--run`，不可将此路径烟测升级成 N20 内容独审。
5. 这里是作者自检及一页视觉核验，不是外部审校。没有运行、创建、启用或触发任何 GitHub Actions/CI。

**G 验收结论**：T01 以有界跨 cwd 路径烟测及原脚本保留策略完成最小修复；T02 在小样上复现并修掉 5 处禁则违例。两个目标均非全站通用修复，也不意味着既有 PDF 全面修正。
