# G/T02 第四轮｜分页孤页修复与 30 观点数据入口核验

日期：2026-11-01。增量对应 Draft PR #48，不修改冻结的 N01–N32 读本和研究审计。

## 原有证据与本轮研究

前轮的 5 卡/15 字段真实批注小样，在 300pt 栏宽时生成 3 页，而第 3 页只剩 2 行正文（虽已避免单行，但仍是明显尾页留白）。本轮在不调小字体、不压缩字距、不删除原文字元的前提下，仅把相邻批注字段之间的间距由 **15pt 缩至 12pt**。这是新的样张生成器 `tools/g_corpus_regression.py` 的样式变更，不是修改任何冻结原 PDF。

本地实际执行：Python 3、ReportLab + MuPDF，输入仍为已从仓库读取的 LB-05/08/12/22/29 的 15 个真实研究字段节选；分别在 208/300/460pt 实际生成 PDF。用 MuPDF 打开全部 7 页，全部渲染为 PNG 并制作 contact sheet 实施视觉浏览。独立手工单测 `python -m unittest -v test_g_linebreak.py` 为 **4/4 通过**（不调用 CI）。

| 栏宽 | 调整前 | 调整后 | 源字段 | 文本行 | 禁则/溢出 | 字符损失 |
|---|---:|---:|---:|---:|---:|---:|
| 208pt | 3 页 | 3 页 | 15 | 66 | 0 | 0 |
| 300pt | 3 页 | **2 页** | 15 | 46 | 0 | 0 |
| 460pt | 2 页 | 2 页 | 15 | 34 | 0 | 0 |

目视 7 页的缩略总览：没有明显截断、段落碰撞与中文乱码；字形是否完全满足出版规范仍需原尺寸逐页专业排印验收。总页数从 8 减到 7，300pt 不再剩一个只有 2 行的尾页。本地 PDF 字节 SHA256 前 16 位分别是 208pt `9cfbae96397835a1`、300pt `c0cd8727ad37e4ab`、460pt `fc8475bff378081f`；这些是**本地节选 PDF**而非仓库旧 PDF 的哈希。

## 全部 30 观点：实见范围与静态核验

新增机器可读源审计 [G-FULL30-SOURCE-PREFLIGHT.json](G-FULL30-SOURCE-PREFLIGHT.json)。通过 GitHub 内容接口直接读取实际 `02-annotations/annotations.json`（Git blob `56fa4845ef5a98e9e34c62c0ee3c90fa29fd7021`）并逐条解析：

- ID 完整连续 LB-01..LB-30，30/30；
- 五字段 `title`、`translation_zh`、`critical_annotation`、`conditions_and_alternative`、`verdict`，每项 **30/30 非空**，合计 150 字段；
- 五字段按 Unicode code point 的字数依次为 627、958、4691、3028、1030。未检测到 Unicode 非法独立代理码点。

**重要边界**：全 30 条的检查仅为 GitHub 源 JSON 的静态检查。完整 30 卡本地批量 PDF 渲染、全部页面像素/字符级审查**没有执行**，必须保持未完成。不可用这份 JSON 冒充全书 PDF 已通过。

## 下一 Agent 可直接用的复验入口

```bash
python -m unittest -v books/le-bon-1895/tools/test_g_linebreak.py
python books/le-bon-1895/tools/g_corpus_regression.py \
  --annotations books/le-bon-1895/02-annotations/annotations.json \
  --out-dir /tmp/lebon-g-full30-new-output --widths 208,300,460
```

输出必须是不存在或空目录；脚本不会覆盖旧 PDF。完整运行后逐页截图、报告页数、字形、断行、尾页均需另作正式验收。这只是作者自测、非出版级外审，**没有创建、运行、启用或触发 GitHub Actions/CI**。
