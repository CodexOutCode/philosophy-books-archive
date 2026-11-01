# G/T02 第六轮｜可嵌入中文字体的全 30 观点 PDF 实测

日期：2026-11-01；Draft PR #48。**本轮修复 G 任务此前已明确的中文字体未嵌入问题**，不修改任何 N01–N32 冻结 PDF、原始研究和历史校验基线。

## 1. 原始问题与实际修复

第五轮全 30 观点 PDF 采用 ReportLab 的 `STSong-Light` UnicodeCIDFont；通过 `pdffonts` 和 PyMuPDF `extract_font` 回查，它是实际使用的**未嵌入字体（字节数 0）**，故不能作为可携带中文字体的正式跨设备阅读样稿。

本轮对原本的两个新测试工具做了最小且向后兼容的修改：

- [g_layout_regression.py](../tools/g_layout_regression.py)：断行、宽度测算与正文绘制使用可配置的 `CJK_FONT`，默认仍为 `STSong-Light`，旧对照测试不变。
- [g_corpus_regression.py](../tools/g_corpus_regression.py)：新增 opt-in `--embedded-cjk-font` 和 `--embedded-cjk-subfont`。只接受用户**明确指定**的本地 TrueType TTF 或 TrueType-outline TTC；CFF-outline TTC 在 ReportLab 中可能失败，清楚报错；全 30 项、五字段与抬头文字中实际需用的中文字符逐个检查该字体 glyph 覆盖，缺字则**失败停止**，不静默用 .notdef 替代。
- [g_pdf_font_embed_guard.py](../tools/g_pdf_font_embed_guard.py)：独立打开 PDF，检查所有**实际绘制文本**使用的字体对应资源是否有非零嵌入字节，同时检查替换字符 `U+FFFD`、文本边界。PDF 可以有未用的内建 `Helvetica` 资源；它不是实际显示中文的字体，不应因此误报失败。

## 2. 全量实跑与独立正反对照

本地 Python 3、ReportLab 4.4.9、PyMuPDF 1.26.7。选择本机已有的 **AR PL UMing CN Light**（TrueType-outline TTC，第 0 个子字体），项目五字段总共涉及的 982 种不同字符都可由该字体或拉丁 DejaVu Sans 渲染；CJK 部分缺失字形为 **0**。这只是复验时的一个字体实例，工具未将此路径固化为默认值，也未上传/分发字体二进制文件。

| 栏宽 | PDF页 | 正文行 | 禁则+超宽 | 字符损失 | 文字越页 | PDF替换字 | 实际使用的未嵌入字体 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 208pt | **26** | 685 | 0 | 0 | 0 | 0 | **0** |
| 300pt | **20** | 478 | 0 | 0 | 0 | 0 | **0** |
| 460pt | **16** | 331 | 0 | 0 | 0 | 0 | **0** |

实际处理 **30 条、150 字段、62 页、1494 行**；所有 62 页已由 MuPDF 光栅化并目视浏览缩略接触表；300pt 第 11 页全尺寸目视，中文与中西文混排可辨。300pt 同一页另用 Poppler 渲染，尺寸相同，存在约 4.3% 超过 15/255 灰度阈值的抗锯齿像素差异，**不是**像素级跨引擎完全一致的声明。

独立字体负样例：上一轮 300pt 原 PDF 的 `STSong-Light` 有 0 字体嵌入字节，应被 guard 拒绝；本轮三份 PDF 的实际正文 `UMingCN-0` 与 `DejaVuSans` 字体资源都嵌入了子集，guard 均通过。PDF 的默认内建 Helvetica 未被实际文字采用，不构成正文字体缺失。

复验命令（Linux 示例，需要已合法安装字体和 ReportLab/ PyMuPDF）：

```bash
python books/le-bon-1895/tools/g_corpus_regression.py \
 --annotations books/le-bon-1895/02-annotations/annotations.json \
 --out-dir /tmp/lebon-g-embedded-new-output --widths 208,300,460 \
 --embedded-cjk-font /usr/share/fonts/truetype/arphic/uming.ttc \
 --embedded-cjk-subfont 0

python books/le-bon-1895/tools/g_pdf_font_embed_guard.py \
 /tmp/lebon-g-embedded-new-output/G-annotations-208pt.pdf \
 /tmp/lebon-g-embedded-new-output/G-annotations-300pt.pdf \
 /tmp/lebon-g-embedded-new-output/G-annotations-460pt.pdf
```

## 3. 许可及范围限制

字体来源安装包声明为 **Arphic Public License**（本机可参看 `/usr/share/doc/fonts-arphic-uming/copyright`）；在发行 PDF 前仍应独立确认许可义务和所需版权/许可证附注。本轮证据 ZIP 仅包含已子集嵌入字体的 PDF、图片、JSON 和说明文档，**没有字体原文件**。

这仍是 **G/T02 压力样张，而非原典完整读本**：正式读本生产路径未接入新的排版器；中文字体选择、跨平台应用阅读器、印刷与无障碍审核、全 62 页逐页专业校样仍需后续完成。暂不改动任何冻结 N01–N32 成果或合并 Draft PR。未创建、启用、触发或运行 GitHub Actions/CI。
