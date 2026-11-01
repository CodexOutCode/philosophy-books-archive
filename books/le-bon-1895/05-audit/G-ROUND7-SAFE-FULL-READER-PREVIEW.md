# G/T01–T02｜正式 30 观点读本安全预览与 PDF 禁则阻断（增量 2026-11-01）

**来源**：现存 `tools/render_complete_reader.py`（Git blob `c998763c403bc5b003e1685c93e1efd8a040ed19`，目标输出固定为 `04-visuals/annotated-reader-30.pdf`，原脚本采用未嵌入 CID 中文字体）。本轮没有运行原脚本、没有重写旧 PDF。采用原版阅读册内容与页面结构复制出**新增**脚本 [g_render_complete_reader_preview.py](../tools/g_render_complete_reader_preview.py)，它与上一轮只渲染五个字段的技术测试**不是同一份完整读本**，包含原法文节引、论证重构、信度、证据适配、改判条件和十条研究链接。

## 安全约束和实际代码

- `--output`、`--cjk-font` **必须显式指定**；目标不能在 `books/le-bon-1895/` 内，已存在的输出拒绝覆盖，目标父目录须存在；先在目标目录写临时 PDF，再通过 `os.link` 原子创建新目标，避免竞态覆盖。
- 中文字体通过指定的 TrueType TT(F/C) 注入；脚本读取全套段落、标题和页脚所需的非 ASCII 字符并在绘制前检查字体 glyph；主字体和 Latin DejaVu 字体均能以子集方式写入 PDF。
- 默认要求实际数据为 **连续 LB-01 至 LB-30**；`--smoke-subset` 才允许少量数据测试并在首页明确标记“技术烟测”，禁止假作完整读本。
- 新增 [g_reader_pdf_preflight.py](../tools/g_reader_pdf_preflight.py)：用**真实 PDF 文本行**检查中文行首禁用闭标点、行尾禁用开标点、未嵌入的实际使用字体、U+FFFD 替换字、跨页边界及 30 个 LB 章节编号。**默认若不通过则不生成目标文件**；仅在显式 `--allow-layout-failures` 时允许输出带风险的诊断 PDF。

## 已实际执行的本地测试（**两条真实批注，不是全 30 正式读本**）

在隔离目录中逐字复制 GitHub 当前 LB-01/02 的标题、法文节引、锚点及完整研究卡相关字段，使用 ReportLab 4.4.9、`AR PL UMing CN Light` TrueType TTC、DejaVu Sans 和 PyMuPDF。

| 测试 | 结果 |
|---|---|
| Python 源码语法编译 | 通过 |
| 2 卡完整页面结构 smoke PDF | **4 页**；PDF 是真实生成，页面已渲染 PNG 样页 |
| 用过的 CJK/Latin 字体 | TrueType 子集嵌入，具有 ToUnicode；未使用的 Helvetica 内建资源不等于中文未嵌入 |
| PDF 章节/链接 | LB-01、LB-02 可搜索；**11 个外链注释** |
| PDF 禁则 | **失败：2 处禁用行首标点**（首页以“，”开头的文本行、LB-01 页以“；”开头的文本行）；未发现跨页文字边界问题 |
| 默认严格模式 | 阻断输出，退出码非零，目标 PDF 不存在 |
| 显式诊断模式 | 输出 PDF，终端明确 `WARNING` 并显示完整 lint 结果 |
| 阻止旧输出目录路径 | 退出码 **2**，旧路径不写入 |
| 阻止覆盖既存目标文件 | 退出码 **2**，旧文件原样不动 |
| 默认模式使用 2 卡源 | 退出码 **2**；明确要求全 30，避免误称完整输出 |

**重要纠错**：之前单独的 `g_corpus_regression.py` 断行器已经在五字段 30 卡 PDF 技术样张通过禁则，但**原正式 30 卡阅读册脚本仍用 ReportLab 自带 `wordWrap='CJK'`**。后者在真实两卡烟测中出现 2 处禁则，故**不能把技术样张的通过升级为正式阅读册排版通过**。本次选择先将违例变成默认阻断，以避免发布未经核验的 PDF；没有声称所有换行问题已经被修正。

## 可复现的命令和边界

完整主数据可用时：

```bash
python books/le-bon-1895/tools/g_render_complete_reader_preview.py \
 --output /tmp/lebon-full30-preview-new.pdf \
 --cjk-font /usr/share/fonts/truetype/arphic/uming.ttc --cjk-face 0
# 若文本禁则存在，上述命令会拒绝发布，无历史文件改动
```

诊断时可给出 `--smoke-subset --annotations /tmp/two-real-claim-fixture.json --allow-layout-failures`，只为复现失败而输出，不用于正式发布。强制检查现有 PDF：

```bash
python books/le-bon-1895/tools/g_reader_pdf_preflight.py /tmp/a-candidate.pdf --expected-claims 30 --report /tmp/new-audit.json
```

**待解决**：正式版本的 CJK 禁则须在 ReportLab 完整段落结构（含 Latin 内联片段）中修复，并重新跑完整 30 卡、逐页视觉和独立审校。当前 GitHub PR 新脚本为**有审计的安全预览+拒绝发布措施**，不是最终生产发布版。拒绝触发任何 GitHub Actions/CI；仍保持 Draft。
