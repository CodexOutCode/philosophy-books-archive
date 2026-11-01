# G / T02｜完整 30 观点、150 字段 PDF 渲染与验证（第五轮）

日期：2026-11-01；对应 Draft PR #48；**首次完成全部 30 条当前研究批注的真实 PDF 排版压力运行**，不是仅仅声明脚本可运行，也不等于整个原典读本的出版验收。

## 真实输入的可核验来源

GitHub 直接读取 `books/le-bon-1895/02-annotations/annotations.json`，源 Git blob `56fa4845ef5a98e9e34c62c0ee3c90fa29fd7021`，共 LB-01 至 LB-30。仅取 `title`、`translation_zh`、`critical_annotation`、`conditions_and_alternative`、`verdict` 五字段，150/150 非空。为在无法通过本机网络直接登录私有 GitHub 的运行环境执行程序，本次把五字段语料转存为本地 JSON，并用逐卡 FNV-1a32（UTF-16 code units、字段间 U+001F）与 GitHub 当前源计算值**30/30 一致**；各字段长度也 150/150 一致。签名基线记录于 [G-FULL30-FINGERPRINTS.json](G-FULL30-FINGERPRINTS.json)，独立只读复验脚本为 [g_full30_fidelity.py](../tools/g_full30_fidelity.py)。转存没有伪造或补写观点。

## 实际完成的测试

Python + ReportLab 4.4.9，A4，中文 STSong-Light CID、拉丁 DejaVu Sans，分别按 208pt、300pt、460pt 栏宽实际生成 **三份 PDF，共计 62 页**，运行时检测文本完全守恒、禁则及右界；之后通过 MuPDF 将**所有 62 页**转换为图像，制作三张缩略页总览并目视扫描；另对 460pt 第 12 页作原尺寸检查，逐页遍历 PDF 文本坐标安全边界。

| 栏宽 | 全 30 观点已测字段 | 正文行 | PDF 页 | 禁则/右界错误 | 完整字符丢失 | 文字坐标越页 |
|---|---:|---:|---:|---:|---:|---:|
| 208pt | 150 | 685 | **26** | 0 | 0 | 0 |
| 300pt | 150 | 478 | **20** | 0 | 0 | 0 |
| 460pt | 150 | 331 | **16** | 0 | 0 | 0 |

合计 **1,494 行**，四个本地手动单测 4/4 通过。原 12pt 字段间距会留下欠佳的尾页；对 12/9/8/7/6pt 进行多档试排后，保留 **8pt** 的有界选择，减少最后的单薄尾页，同时不改变字号、内容、原始版 PDF。改动已提交至 [g_corpus_regression.py](../tools/g_corpus_regression.py)。

机器可读页数、SHA-256、字体及边界记录在 [G-FULL30-RENDER-RESULT-20261101.json](G-FULL30-RENDER-RESULT-20261101.json)。本轮对话附件包含 PDF 与联系表；GitHub 当前的 connector 仅上传文本，因此未冒称把 PDF 二进制放入仓库。GitHub 脚本使用相同渲染/断行策略，但独立执行环境与 PDF metadata 可能使 byte-level PDF SHA 不完全相同。

## 发现的真正未结事项

**关键字体风险**：`pdffonts` 实测中文 STSong-Light 是 `emb=no` 的 CID 字体，西文 DejaVu Sans 是已子集嵌入的 TTF。当前机器 PDF 可显示中文，不能推定所有平台都能原样显示。下一阶段应选定许可清楚、字形覆盖完整的 CJK 字体并测试全量嵌入、跨平台打开与重新分页，不能直接把当前样张发行为最终读本。

缩略图全页概览与单页原尺寸抽检，不代替 62 页逐页的人工出版审校。正式读本生成脚本尚未接入此新断行器，历史 N01–N32 文件不变。既有 N20 语义审计仍需要其历史缓存和 baseline，不能因为 30 卡 PDF 绘制成功就称内容验收完成。

## 任何下一 Agent 复验

```bash
python books/le-bon-1895/tools/g_full30_fidelity.py \
  --source books/le-bon-1895/02-annotations/annotations.json \
  --baseline books/le-bon-1895/05-audit/G-FULL30-FINGERPRINTS.json
python -m unittest -v books/le-bon-1895/tools/test_g_linebreak.py
python books/le-bon-1895/tools/g_corpus_regression.py \
  --annotations books/le-bon-1895/02-annotations/annotations.json \
  --out-dir /tmp/lebon-g-full30-fresh --widths 208,300,460
```

本轮**未创建、启用、触发、运行 GitHub Actions/CI**；作者自检，非外部专业审校，PR 继续 Draft，不自动合并。
