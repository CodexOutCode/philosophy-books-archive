# G/T02 第八轮｜完整读本结构的中文禁则真实修复

日期：2026-11-01；仅影响 Draft PR #48 新工具，不修改旧版 `render_complete_reader.py`、历史 N01–N32 成果或任何旧 PDF。

## 目标、真实材料和失败复现

上一轮的两卡技术诊断 PDF 使用仓库 `02-annotations/annotations.json` 实际 LB-01/02 的完整研究字段（法文引文、中文自译、论证重构、批注、条件、结论、信度、证据边界、改判触发等），并沿用原完整读本的首页、脚注、末尾 DOI 资料节。采用 ReportLab `wordWrap='CJK'` 时，PDF 实测在第 1 页出现以“，”开头的文本行、第 2 页出现以“；”开头的文本行；旧版检测器已能拒绝发布，但尚未修复原因。

## 修复与代码

新增 [g_kinsoku_paragraph.py](../tools/g_kinsoku_paragraph.py)，以实际注册字体尺寸测量字符串的排版宽度、寻找符合中文禁则的可断点，只插入 Paragraph 的 `<br/>` 换行标记，不重排或删改源字符；对中西文混排尝试保留连续 Latin 字母数字单词。对原源出现不可能合法的单行首闭合标点等情况，不篡改内容，而交由 PDF 末端检查阻断。

更新 [g_render_complete_reader_preview.py](../tools/g_render_complete_reader_preview.py)：普通中文标题和正文改用新 `safe_paragraph`，法文 quote 仍沿用 Latin Paragraph。嵌入字体、显式新输出目录、原子不覆盖、全 30 卡限定及 PDF 完成后的 fail-closed 禁则检查**全部保留**。本次没有把修改并入冻结旧脚本，以免历史字节变化。

## 实际执行：两张完整原始卡片、四页 PDF

本地 ReportLab 4.4.9、PyMuPDF 1.26.7、安装的 AR PL UMing CN Light TrueType 字体、DejaVu Sans；旧版失败与新版使用**相同两卡真实字段**，不是五字段简化表，也不假称完整 30 卡读本。

| 项目 | 原诊断 PDF | 修复后 PDF |
|---|---:|---:|
| 总页 | 4 | 4 |
| 第 1/2 页中文行首禁则 | 2 处（“，”“；”） | **0 处** |
| 中文行尾禁则 | 0 | 0 |
| 未嵌入的实际使用字体 | 0 | 0 |
| 越页文字 | 0 | 0 |
| 任何 U+FFFD 替换字符 | 0 | 0 |
| DOI 等链接注释 | 11 | **11** |
| 前后逐页可见文本在移除排版空白后对比 | — | **4/4 完全一致** |
| 两卡各 10 个关键研究字段的 PDF 可提取原文 | — | **20/20 一致** |

新版 SHA-256：`5ca814f103170ecb903e0b46aff53226638e21ec396a9705d57664356e7b66c2`，仅标识**本地两卡技术样稿**，不是已合并的读本产物。4 页通过 pdftoppm 渲染并浏览；另使用 PDF render diff 对照旧诊断 4 页，页内字距/换行调整已确认，页面内容不丢。

新增手工回归测试：

- [test_g_kinsoku_paragraph.py](../tools/test_g_kinsoku_paragraph.py)：5 项，文本保真、连续标点、异常原文不静默修改、Latin 字段与 Paragraph 强制换行；实际 **5/5 通过**。
- [test_g_reader_integration.py](../tools/test_g_reader_integration.py)：从现有 30 观点真实 JSON 中提取前 2 卡至临时夹运行，与 PDF 内 20 个字段、链接数、禁则结果比对，并测少量卡片不许冒充全 30 和拒绝覆盖既有文件；实际 **3/3 通过**。

从工具目录执行：

```bash
cd books/le-bon-1895/tools
python -m unittest -v test_g_kinsoku_paragraph test_g_reader_integration
```

工具需要已合法安装的字体，集成测试默认在示例 Linux 路径查找 `/usr/share/fonts/truetype/arphic/uming.ttc`；不存在则跳过集成测试而非伪称通过。终端中需确认不是 `skipped`。所有运行均是**本地手工测试**，没有创建、启用、触发或运行 GitHub Actions/CI。

## 边界与下一验收

此次修复针对**两张真实研究卡的完整阅读册结构**，不是全 30 张完整书稿的最终 PDF 排印验收。虽此前已有全部 30 张五字段、62 页 PDF 的排版测试，但那份技术样张不含法文引文等全部字段，不可挪用为正式读本证明。

剩余要件：取得完整 30 卡输入并在新 `g_render_complete_reader_preview.py` 默认严格模式下运行；核所有 30 观点、实际段落是否跨页、PDF 语义文本是否完整、中文禁则、字体、全页视觉和对外版权/许可证。若新输入暴露无合法断点的特殊行则继续修正，不得关闭 fail-closed。G 当前性质为**已修复并验证原 2 例违规，全面验收尚待完成**。旧正式 PDF 不动。  
