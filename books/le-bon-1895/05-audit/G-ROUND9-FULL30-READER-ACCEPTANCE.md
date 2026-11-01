# G/T02 第九轮｜全30条正式结构读本严格生成通过（本地实跑）

日期：2026-11-01。任务 G，Draft PR #48 的**增量技术验收**；不重写冻结 N01–N32 的任何研究结论、脚本、PDF 或旧验收。

## 核验输入没有“手抄 30 条”风险

当前主数据为 `books/le-bon-1895/02-annotations/annotations.json`，Git blob `56fa4845ef5a98e9e34c62c0ee3c90fa29fd7021`。由于本机运行环境不能直接解析 GitHub 域名，先从此前真实的30条五字段 PDF 样张恢复 `title`、`translation_zh`、`critical_annotation`、`conditions_and_alternative`、`verdict` 的**150/150 个字段**，逐项计算 UTF-16 FNV1a32 与 GitHub 源值，**150/150 校验一致**；其余 `anchors`、`quote_fr`、`argument_reconstruction`、`confidence`、`empirical_scope`、`revision_trigger` 与 `id` 直接从同一 GitHub 真实数据读取，合并后每卡 12 字段联合散列（字段分隔 U+001F，锚点分隔 U+001E）与 GitHub 独立计算 **30/30 一致**。本轮输入共30卡、360项字段槽位；没有重新撰写、补充、简化或发明真实语料。

## 实际生成而非“应该能运行”

`tools/g_render_complete_reader_preview.py` 以严格模式运行：只指定 `--annotations`、`--cjk-font`、`--output`，**没有**使用 `--smoke-subset` 或 `--allow-layout-failures`。使用 ReportLab 和本机安装的 AR PL UMing CN Light TrueType TTC 字体、DejaVu Sans，实际输出独立目录中的**32页 PDF**（封面1页 + 30条观点各1页 + 来源1页，498865 bytes）。PDF SHA-256：

`4ca61d8a5562826ced4a009ab2b65d0f5b2f30fb37b29bcff6ca842f5723aa95`

不同环境的字形子集排序和 PDF 时间元数据可改变二进制 SHA，因此哈希标识本轮实物，不是跨平台应完全相同的保证。

## PDF 二次独立复验

新增 [g_reader_full30_audit.py](../tools/g_reader_full30_audit.py)，独立重新打开真实 PDF 对照真实研究 JSON，不使用生成器本身的内部通过信息。结果记录于 [机器可读验收](G-ROUND9-FULL30-READER-PASS.json)。

| 检查项 | 实际结果 |
|---|---:|
| 连续 LB-01 至 LB-30 | **30/30** |
| 每张研究卡的10类正文原始文本（标题/法文/中文/论证/批注/条件/判断/信度/证据/改判） | **300/300** |
| 段落原典锚点出现在所属 PDF 页 | **215/215** |
| PDF 页数 | **32** |
| DOI 与 Gutenberg 链接注释 | **11** |
| 禁止出现在中文行首的闭合标点 | **0** |
| 禁止出现在中文行尾的开标点 | **0** |
| 文本越过页边框 | **0** |
| 替换字符 U+FFFD | **0** |
| 实际使用但没有嵌入的字体 | **0** |
| 严格发布前检查 | **PASS** |

各字段按“移除排版空白”进行 PDF 文本恢复比对，既不修改源文，也不声称 PDF 能完全保留每个空白码点。中文实际使用的 `UMingCN` 子集与西文 `DejaVuSans` 子集均嵌入且含 ToUnicode；`pdffonts` 仍显示一个**未使用**的内建 Helvetica 资源，不应误报为“正文未嵌入中文字体”。

通过 MuPDF 对**全部32页**生成 PNG，三张联系表人工总览浏览：标题、正文、链接列表、页脚和分卡边界可见，没有明显断字或截断。尚未完成由独立排版人员对每页的全尺寸逐字审校、各平台 PDF 阅读器兼容矩阵和无障碍验证。

本轮输出 PDF 以当前对话下载附件的方式交付，**PDF 二进制未写入 GitHub**（GitHub 当前写入工具仅用于 UTF-8 文本）。GitHub 里保留生成器、校验脚本、源哈希、审计统计和复验命令，不把本地文件当成 GitHub 已上传。

复验示例（在有正式完整源数据与合法字体的 checkout 内）：

```bash
python books/le-bon-1895/tools/g_render_complete_reader_preview.py \
  --output /tmp/lebon-new-full30.pdf \
  --cjk-font /usr/share/fonts/truetype/arphic/uming.ttc \
  --annotations books/le-bon-1895/02-annotations/annotations.json
python books/le-bon-1895/tools/g_reader_full30_audit.py \
  --annotations books/le-bon-1895/02-annotations/annotations.json \
  --pdf /tmp/lebon-new-full30.pdf --report /tmp/new-full30-report.json
```

本报告支持将 **G 的原有 T01/T02 技术债视为“通过本轮有界实测，具备人工复核合并条件”**；并**不**证明 A 任务的新章节读本已完成、全 N32 材料已编入或整个著作可公开发行。项目 `06-reader/` 的出版流程、历史引用和版权等各自独立。仍保留 Draft PR，未合并、不碰旧 PDF、**不启用或运行 GitHub Actions/CI**。
