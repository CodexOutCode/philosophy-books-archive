# G/T02 第二轮：真实批注压力样例

日期：2026-11-01；关联 Draft PR #48。

## 真实来源及执行范围

- 核读当前 books/le-bon-1895/02-annotations/annotations.json，回读时 Git blob SHA：56fa4845ef5a98e9e34c62c0ee3c90fa29fd7021；全文件现为 30 条观点。
- 从 LB-05、LB-08、LB-12、LB-22、LB-29 选取真实的 title、translation_zh、critical_annotation 三个字段组成 5 卡/15 字段本地节选，**不是**新造的勒庞原文。未在本轮运行完整 30 卡。
- 新增实际可运行的工具 [g_corpus_regression.py](../tools/g_corpus_regression.py)，它从仓库真实 JSON 直接读取五类字段，并调用已提交的 g_layout_regression.py 断行/测宽器，分别生成三种栏宽的 PDF 和诊断 JSON。不会覆盖冻结旧 PDF。

## 本地实际结果

| 栏宽 | 测过字段 | 文本行 | PDF 页 | 标点禁则/右边溢出 | 非空白字符遗失 |
|---|---:|---:|---:|---:|---:|
| 208pt | 15 | 66 | 3 | 0 | 0 |
| 300pt | 15 | 46 | 3 | 0 | 0 |
| 460pt | 15 | 34 | 2 | 0 | 0 |

实际运行 Python + ReportLab 并生成 3 个 PDF；使用 pdftoppm 将 208pt PDF 第 1 页转成 PNG 后目视：中文与西文锚点文字可读、页边正常，没有肉眼所见的裁切。其余 PDF 页面**未**逐页目视，不冒充全页验收。

运行方式（从仓库根目录；输出目录必须不存在或为空）：

    python books/le-bon-1895/tools/g_corpus_regression.py --annotations books/le-bon-1895/02-annotations/annotations.json --out-dir /tmp/lebon-g-corpus-30 --widths 208,300,460

## 范围、限制和停止条件

- 对本地五卡节选的测试是完整执行；对全 30 观点的支持是新增工具可处理，不是全 30 已实跑的声称。
- 检测非空白字符守恒，跨行空白的绝对保留未验证；长英文不可拆词、稀有字体、脚注/表格、整本读本跨页排版仍待单独覆盖。
- 这是一种新阅读器的压力预检工具，并没有直接修订历史 render_complete_reader.py，也没有修改 N01–N32 冻结 PDF。
- 作者自测与单页目视，不是外部同行评审；未创建/运行/触发 GitHub Actions/CI。

## 可用的实质交付

新增的 g_corpus_regression.py 可由任何 Agent 在完整仓库里直接运行，再由独立审阅者按生成的 PDF 页逐项抽查，作为日后 06-reader 读本生产路径的入门回归守卫。