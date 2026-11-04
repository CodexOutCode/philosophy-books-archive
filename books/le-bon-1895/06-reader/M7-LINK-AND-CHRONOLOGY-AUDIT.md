# M7｜全卷相对链接及接受史时间线核验

> 2026-11-04｜作者侧静态审查与指定原典时序复核，不是独立全文哲学盲审。参见[当前版质量记录](M7-CURRENT-EDITION-QA.md)、[无作者答案的独立审读入口](M7-INDEPENDENT-READING-PACKET.md)与[当前READER-V1](READER-V1.md)。

## 一、为什么这一次要重新检查链接，而不是继续堆修订流程？

旧版2026-11-02静态报告曾在其**当时的提交状态**下声称349条相对链接全部通过；M3–M7扩充了正文、后记、研究连接与审稿文件，不能把旧数据当作现在的结果。此前M7作者侧质量记录曾明确表示历史链接尚未重扫。本轮实查当前PR #71的head`9dddb2bb9cee6e211deb22bea33180a6a83c7f02`的GitHub API递归树，并逐个获取`books/le-bon-1895/06-reader/`全部**30份Markdown**原文。

检查方法与边界：
1. 在`GET /repos/Urizums/edit-Philosophy-book-adaptation/git/trees/<commit>?recursive=1`获得完整Git对象树（`truncated=false`，该次返回**694个树条目**），以**当前M7分支**文件清单，而非main分支，作目标集合；
2. 针对读本目录的30份Markdown，提取`[label](relative-path)`型链接；从所在文档目录解释`../`、`./`，URL解码路径，忽略仅为链接片段的`#...`和HTTP(S)/mailto；
3. 检查目标路径在上述**同一提交**的Git tree中是否是已存在的blob；另外抽查`READER-V1.md`的`#v1-01`至`#v1-16`和`#v1-afterword`锚点定义；
4. 另外查找`filename.md#fragment`跨文件锚点，发现`OUTLINE.md`中的`READER-V1.md#v1-afterword`一条，可在对应合辑中定位。

| 项目 | 实查结果 | 可接受的含义与不应越界的推论 |
|---|---:|---|
| 当前读本目录Markdown文件 | **30** | 是该目录下本提交30份，不是整个仓库694个条目全文 |
| 当前仓库递归树返回条目 | **694** | 完整树、`truncated=false`；含目录/非Markdown等 |
| 30份Markdown相对文件链接引用次数 | **451** | **451/451**目标路径在该提交树中存在，缺失 **0** |
| 同文件合辑章节/后记锚点引用 | **17** | 16章+后记目标在`READER-V1`文本中存在 |
| 带片段的跨文件链接 | **1** | `OUTLINE.md → READER-V1.md#v1-afterword`，锚点在合辑可见 |
| 外部HTTP(S)及邮件等链接引用 | **186** | **仅提取计数，未逐一HTTP访问或核查内容是否仍准确** |

**判断**：本轮确实把旧“未重扫相对链接”缺口升级为**30份读本文件内Markdown路径目标全查**。但这个验收不等于“全仓库的全部Markdown链接均可访问”，也**不等于451处锚点语义/外部页面内容得到验证**。提取器覆盖常见Markdown括号链接，未承诺覆盖HTML`href`、引用定义式、嵌入图片和所有括号嵌套URI的罕见情况；没有调用GitHub Actions/CI。

### 如何复验而不依赖CI

由接力Agent在GitHub读取当前PR #71最新head，取递归Git tree作为文件集合，依次读取这30份原稿，对`[...](...)`相对目标做路径归一化及文件存在检查。需要审外链时，应先挑读本里真正支撑主要历史结论的若干高风险来源验证**版本、日期、页码、链接目的地**，不能把跑HTTP 200当成学术来源正确。

## 二、实际发现并修复的时间线缺口：Tarde的1893与1901不能混同

在[全书研究性后记](AFTERWORD-V2-SYNTHESIS.md)旧版第七节，出现过一处可以让认真读者误解的句子：先介绍Tarde **1901年**《L'Opinion et la foule》中的“公众时代”对Le Bon的具名反对，随后说“这一基本问题在**1895年**就存在其他观察方向”。后一句本身可指整个群体理论的同代争论；但就紧邻的Tarde具体**公众/群众**论证而言，写法容易造成**1895年已发表具名反驳**的时间错觉。

重新实读Tarde**1901年5月序言**的数字全文（[公开数字转录](https://classiques.uqam.ca/classiques/tarde_gabriel/opinion_et_la_foule/opinion_et_foule_avant_pr.html)）：
- Tarde说关于群众的一篇论文**1893年12月**见于`Revue des Deux Mondes`，1895年又见`Mélanges sociologiques`；
- 他将书内其余研究的首次刊期归为**1898和1899年**的`Revue de Paris`；
- 1901年序言已经形成印刷传播联系的**“分散公众”**及相互影响机制的书内结构；
- [1901年书对应电子文本](https://classiques.uqam.ca/classiques/tarde_gabriel/opinion_et_la_foule/opinion_et_foule.html)中有直接点名Le Bon的反驳；目前并未完成该句在1898/1899某期原刊中的逐句异文定位。

因此**新结论不是“1895年不存在思想竞争”**：Sighele1891/1892同题原作、Tarde1892/1893的其他群体论及1894来往已由X03分支另行核证。新结论只是**Tarde1901书中的公众/群众具名时代诊断，不能不经首刊页核查就倒署到1893，更不能当作1895书出版时Le Bon已接触的定论**。

本轮已将后记有关句子改成“**十九世纪末的讨论存在不止一种答案**”，并将1893、1898/1899、1901的版本分层及Tarde本人1901自序链接直接写进正文；其他第三卷观点/T0–T3等级不因一处年代修订而自动变化。

### Sighele旁证：公开指控确有原文，但不是事实裁判

直接查[1901年第二法文版的序言电子转录](https://classiques.uqam.ca/classiques/sighele_scipio/foule_criminelle/foule_criminelle_av_propos.html)可见署期**Nago, octobre 1900**，原作者确点名`M. Gustave Le Bon`，声称使用其观察而未引述。该文还明确区分第一版研究“群体犯罪”与第二版扩展了其他集体表现。这里能证明**指控确有其文**，不能在没有逐页版本与借用路径校勘时断言抄袭已被证实。这一点与前次X03工作及M6后记一致，不新增越界结论。

## 三、审核结论与仍待实际人执行的任务

- **已解决**：读本目录30份Markdown的451条相对文件路径目标核查与一处跨文件锚点确认；M6后记Tarde时间线误导的定点修复。
- **仍待**：外部186条链接未一一访问；本轮仅对Tarde/Sighele的高价值历史电子文字作定点核查，不称史料原印像素逐页校勘；跨文件链接目标存在不代表其章节里引文内容一定正确；本轮不是独立盲审。
- **下一真正关卡**：[Issue #72](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/72)，请不参与本书M3–M7作者侧写作的审读者先读当前版，独立提交首读意见；不能让读过本作者审查日志的作者代理冒称“盲审通过”。
- **Git与工作流**：主链#45→#67→#68→#69→#70→#71，当前仅在#71工作分支做修订，不改冻结N01–N32，不改变main，不提交Actions/CI。审稿通过后仍需用户决定是否Ready或merge。

