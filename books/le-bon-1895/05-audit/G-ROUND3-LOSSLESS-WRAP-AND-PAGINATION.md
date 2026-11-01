# G / T02 第三轮：字符保真、连续标点和孤页回归

日期：2026-11-01；分支对应 Draft PR #48。本报告不更新或重做 N01–N32 冻结 PDF/原典/验收。

## 1. 已发现并复现的逻辑缺陷

原 g_layout_regression.py 使用 pending 开放标点与上一个 token 绑定闭合标点；特殊相邻结构如「字（）。」在旧算法上可能使字符先后颠倒，不能把输出「禁则数量 0」理解为忠实保留了原文。原 make_lines 的 rstrip()/lstrip() 则可能在换行边界静默删除空格；原 G corpus 比对把空格移除后才比较，无法发现这类损失。

本轮直接修复 safe_tokens 与 make_lines：先逐 token 按邻接规则绑定，断行时保留全部字符（包括空格），并设置 `''.join(tokens) == source` 与 `''.join(lines) == source` 的硬断言。不能断开的超长 Latin token 继续作为 overflow 报告，绝不悄悄裁剪或拆坏。

新增 [手工单测](../tools/test_g_linebreak.py)：4 项 unittest，覆盖连续标点、反常源文、空格、过长不可断词及正常中文禁则。本地 Python+ReportLab 实际执行 4/4 通过，非 CI。

## 2. 实见的 PDF 尾页问题与修订

此前五条真实批注的 300pt PDF 共有 3 页，其中原第 3 页只剩 1 行正文（从实际 PDF 抽取文本核验），虽然统计里的禁则/横向越界均为 0，却明显不利于阅读。

修改 [g_corpus_regression.py](../tools/g_corpus_regression.py) 的分页：标题须带至少两行正文空间、跨页时增加“（续）”标志，能放置时保证最后两行一起转入下一页。实际重渲染五条真实批注节选：

| 栏宽 | 文本字段 | 行数 | 页数 | 禁则/溢出 | 全字符损失 |
|---|---:|---:|---:|---:|---:|
| 208pt | 15 | 66 | 3 | 0 | 0 |
| 300pt | 15 | 46 | 3 | 0 | 0 |
| 460pt | 15 | 34 | 2 | 0 | 0 |

300pt 新第 3 页为带续页标识的两行正文；实际用 MuPDF 生成图像并目视，中文字未见乱码、越界或裁切。但**尾页仍大面积留白，不能称为出版级最佳分页**。本轮未逐页人工复核全部 8 页。

## 3. 全 30 项真实主数据的已完成静态核查

经 GitHub 连接直接读取主数据 `02-annotations/annotations.json`，Blob SHA `56fa4845ef5a98e9e34c62c0ee3c90fa29fd7021`：LB-01 至 LB-30 恰为 30 卡，以下每个字段皆有 30 个非空条目：title 627 字符、translation_zh 958、critical_annotation 4691、conditions_and_alternative 3028、verdict 1030。全 150 字段未发现异常控制字符、字段开头禁用闭合标点或字段末尾禁用开放标点。

**边界必须清楚**：全 30 是 JSON 内容/字段的静态核对，不是完整 30 卡的 ReportLab 渲染或逐页视觉验收。本地真实 PDF 运行范围仍为 LB-05/08/12/22/29 的 15 个字段节选；程序现在可以消费全 30 数据，但不能把“代码已就绪”说成“全 30 已运行”。

## 4. 复验与未决

```bash
python -m unittest -v books/le-bon-1895/tools/test_g_linebreak.py
python books/le-bon-1895/tools/g_corpus_regression.py \
  --annotations books/le-bon-1895/02-annotations/annotations.json \
  --out-dir /tmp/lebon-g-full-30 --widths 208,300,460
```

待办：将新安全断行算法用于正式新读本而非改写冻结 Nxx PDF；跨页标题、全页孤行、字形、CJK TTF 字体、脚注及整份 PDF 人工验收仍待专项研究。没有运行、创建、启用或触发 GitHub Actions/CI；以上是作者技术自检，不是学术独立审核。