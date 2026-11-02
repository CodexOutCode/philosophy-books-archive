# 《乌合之众》｜研究型中文精读本 V1

**阅读入口：[READER-V1.md｜一文件全卷合辑](READER-V1.md)**

> **2026-11-02 状态：V1第一次作者侧统稿与原文核读已交付。** 十五个原书位置对应十六篇研究性连续章稿；现已完成内容修订、合辑再生成和内部引用回归。**不同审稿人的独立事实/文风审查与出版排版仍未完成。** 这里的“完整”指读本按原书结构无空白章节，不是1895原著逐句全译或出版终稿。

## 推荐阅读方式

- **想直接读成品初稿**：打开[全卷合辑](READER-V1.md)，按序言、导论、三卷十三章往下读；不需要先看审计工作流。
- **想对某章修改或查证**：打开[目录与30观点反向索引](OUTLINE.md)，进入对应 `PILOT*.md` 原稿；请**优先改分章原稿**，统稿后再重新生成合辑，保持源稿与合辑一致。
- **要审稿/接手**：先读[V1编辑审查与交付边界](V1-EDITORIAL-AUDIT.md)，检查正文中历史原典、引文归属、身份等级类词语以及作者推论。
- **要查原法文**：[Project Gutenberg #24007（1895原作法文转录）](https://www.gutenberg.org/files/24007/24007-h/24007-h.htm)，对应段落编号见[CHAPTERS.md](../01-sources/CHAPTERS.md)。

## 为什么是十六篇？

原书是序言、导论、三卷十三章，共**15个阅读位置**；第一卷第二章在这里为保证可读性分成**“冲动与道德”“证言与观察”**两篇，因此共16篇。不增加原书章节、不以研究文件数冒充原版结构。

| 阅读区段 | 研究性连续读本 |
|---|---|
| 序言、导论 | [方法与限度](PILOT-PREF-SCIENCE-AND-LIMITS.md) · [群众时代](PILOT-INTRO-ERA-OF-CROWDS.md) |
| 第一卷四章（五篇） | [第一章](PILOT-00-CROWD-DEFINITION.md) · [第二章上](PILOT.md) · [第二章下](PILOT-02-OBSERVATION.md) · [第三章](PILOT-03-REASON-IMAGES.md) · [第四章](PILOT-04-RELIGIOUS-FORM.md) |
| 第二卷四章 | [第一章](PILOT-05-REMOTE-CAUSES.md) · [第二章](PILOT-06-IMMEDIATE-FACTORS.md) · [第三章](PILOT-07-LEADERS-PRESTIGE.md) · [第四章](PILOT-08-FIXED-MOBILE-BELIEFS.md) |
| 第三卷五章 | [第一章](PILOT-09-GROUP-TAXONOMY.md) · [第二章](PILOT-10-CRIMINAL-CROWDS.md) · [第三章](PILOT-11-CRIMINAL-JURIES.md) · [第四章](PILOT-12-ELECTORAL-CROWDS.md) · [第五章](PILOT-13-PARLIAMENT-END.md) |

## 当前一次性静态验收结果

2026-11-02，作者首次齐稿阶段核查过19份文件、309条相对链接；第一次统稿修订后又回读**21份文件、349条Markdown内部相对链接，0条目标路径缺失**；重新生成的全卷与**16篇修订源稿正文和GitHub blob指纹一致**。逐章改动见[修订日志](V1-REVISION-LOG.md)。该验证是**文件结构/源文一致性检查**，**没有触发或运行GitHub Actions/CI**，也不构成独立的史实同行审查。

## 下一项不是再开新研究，而是通读式审校

针对每章选至少一条高风险的历史或因果断言，核对法文原句及证据层级；通读连贯性、术语一致性、引句与评语区分，记录修改；再生成稳定的V1合辑。合并前由整合Agent复核 A [Draft PR#45](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/45) 与 B/C 两个史学Draft的交叉引用，不改N01–N32冻结结论，避免CI额度消耗。

**独立审读工单**：[Issue #50｜16篇统稿、原文复核和合辑回归验收](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/50)。这是下一位Agent可以直接执行的有限任务；未进行独立审读之前，A PR继续保留Draft。

**全卷目前可读；最终出版定稿仍未完成。**
