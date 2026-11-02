# D65后的新增证据与PR合并阻塞核查（不重开D66）

日期：2026-11-02；状态：**作者侧非盲审补充 / 主代理验收资料**。接`MASTER-REVIEW-D65.md`。仍严禁创建、启用、触发或运行任何GitHub Actions/CI；本文件不批准Draft→Ready，不批准合并。

## A. 新发现：同样的“客观实在性”有不同指向

这不是笼统重讲D62，而是逐一核读主语/属格，发现主代理验收时**必须纠正可能跨段泛化的术语混写**。

1. **1787 B版前言长注 AA III023:22**：康德直接写新加入的反心理唯心论证明是“`objectiven Realität der äußeren Anschauung`”的严格证明，故这里的**证明目标是外在直观的客观实在性**；同一长注 III023:24–34又明确要求把 B275 某句从“不能是我内某物”改写为“不能是我内的直观”，并提出时间中的经验自身存在与外在物的关系。这里是**外在经验一般**的先验反怀疑论，而不是“只说明实体范畴能用于可能经验”这么弱的命题。
2. **1787 B291 / AA III200:6–15**：主句说，为说明`客观实在性（der letzteren）`，必须有包括外在直观在内的直观；`der letzteren`在语法上回指 **`Kategorien`**，随后`objective Realität dieses Begriffs`又回指**实体概念**。因此D62说“在B291语境里客观实在性直接谈的是**范畴/概念**、不是某件空间物体的当前实存”，**准确**。
3. **修订后的不可偷换判断**：**B前言的外在直观实在性**、**B291关系范畴的客观实在性**以及**B272第二公设下某个经验对象的现实存在**三种谓词共享部分词语，却在不同章节有不同主语、论证目标和存在量词。不得把D62对B291的语法判决推广为“康德全书`objectiv Realität`只指范畴”，亦不得从B前言的肯定句断言其非循环证明已经完成。
4. **一个尤其容易误报的版本点**：AA III023:24–25的改写建议发表于**同一个1787 B版前言内**，不是1781 A→1787 B两次印刷之间的对应异文；该建议也不能未经历史印页核证就标为“1787 B275正文已经完成替换”。

**本轮接受等级**：`PRIMARY_TRANSCRIPTION_TEXT_VERIFIED`、`GRAMMATICAL_REFERENT_DISAMBIGUATED`、`B275_NONCIRCULARITY_OPEN`。新登记KCPR-147。主代理应对照 D62、D63、D65的“客观实在性”总结引用，要求跨章节写明具体所指。

### 可直接打开的原始德文学术转录

- [AA III023 B序言长注（含第22行和作者同版订正）](https://www.korpora.org/kant/aa03/023.html)
- [AA III200/B291](https://www.korpora.org/kant/aa03/200.html)
- [AA III074/B74 对象在场限定](https://www.korpora.org/kant/aa03/074.html)
- [AA III192/B277脚注](https://www.korpora.org/kant/aa03/192.html)
- [AA III193/B279梦境与当前token](https://www.korpora.org/kant/aa03/193.html)

## B. 1787年原印图像获取：本轮真实检索、访问与失败等级

| 候选 | 此次可确认的事实 | 未能取得的东西与判定 |
|---|---|---|
| [BBAW Kant-Edition 官方页面](https://kant.bbaw.de/de/abt-i/die-drei-kritiken) | 明确标1787年**第二版**、Riga Hartknoch、XLIV+884页，原书由柏林自由大学图书馆所藏、索书号 `G 18 <2>`，有该版本的`Digitalaufnahmen`链接 | 链到`https://digilib.bbaw.de/digilib/jquery/digicat.html?fn=silo10/KANT/CrvB_1787/`的阅读界面仅报Javascript不可用，**1787 B74/B156/B275/B279/B291原印正文实际目视0页** |
| [Google Books 1787候选馆藏](https://books.google.com/books?id=qZEPAAAAQAAJ&pg=PA275) | 书目和先前材料均指向该1787版Google Books书卷ID `qZEPAAAAQAAJ`，可作为授权访问时的馆藏入口 | 本轮B275直链无法由网页阅读器访问；container网络DNS也不可用。**不得把URL当成影印页已看到** |
| [Internet Archive关联入口](https://archive.org/details/bub_gb_qZEPAAAAQAAJ) | 与同Google Books版本有关的Archive镜像候选 | 本轮网页请求超时，未获取有效1787原版内页 |
| [1790年ETH e-rara第三次未改印版](https://www.e-rara.ch/zut/content/titleinfo/7834525) | 数字图像/IIIF可用的馆藏目录，印载**1790第三版**，虽与B版内容关系紧密但版本不同 | **不允许**将1790影像冒称1787二版原印 |
| [Wikimedia 1781、1794馆藏扫描](https://commons.wikimedia.org/wiki/File:Critik_der_reinen_Vernunft_(IA_00073694bsb).pdf) | 公开PDF目录可见，但文件标1781初版，另一PDF`IA 10044876bsb`明确为1794版 | 两者均**不能**用于1787 B版原印核验 |
| 1787年原书**标题页**私人藏品照片 | 图中可见1787版`Zweyte hin und wieder verbesserte Auflage`标题页；此前D54已有同类标题页核验 | 标题页并非 B74/B275等文字内页，**不新增为正文视觉验收** |

**本轮影印验收结论**：`FACSIMILE_B1787_INTERIOR_BLOCKED`，`VISUALLY_VERIFIED_INTERIOR_PAGES_THIS_TURN=0`。不能再从院校/馆藏“有数字化”直接写成“原印正文目视完成”。

## C. PR #40 真实分支比较：无跨目录重叠≠merge-ready

通过GitHub只读`compare_commits`比较：

- `main`当前头提交 `15a657af1b7d9c44d51ca9aaa6588b8156605cbf`；
- PR分支基线 `52f398b2c077d2f2b2c9ebac5d53c6d066fc89fc`；
- `main ... research/kant-critique-a-b-plan`：分支`ahead_by=710`、`behind_by=2`，`status=diverged`；
- **从共同祖先到目前main的这2个提交，其变更文件仅** `books/le-bon-1895/00-control/TODO.md`（该路径之外没有其它改动文件）；
- PR当时 151 个变更文件**全部**在 `books/kant-critique-of-pure-reason-1781-1787/` 目录；**与main新变更在文件路径上没有重合**。
- GitHub PR详情仍返回 `mergeable=false`，这说明**不能直接标为Ready/可合并**。基于上述文件路径事实，当前没有看见“main同步修改同一份康德文件”的证据；`mergeable=false`的**实际原因未独立解析**，也许涉及合并服务状态/分支规则/其他问题。不得擅称“必定永久合并冲突”或“保证可以合并”。

**禁用的操作**：不靠触发Actions、CI或工作流来“试验合并”；不重置主线、不覆盖任何le-bon文件、不直接合并Draft PR、也不以大量作者侧文本检查代替完整代码或哲学审稿。

## D. 主代理接收后的最少必要动作

1. 先基于[主代理接力书](./MASTER-REVIEW-D65.md)判断D65的文字/解释`ACCEPT_BOUNDED`与非循环证明`OPEN`，并核查本补充的**B前言与B291同词异指**。本会话已读D62–65历史判断，**不可假冒完全独立盲审**。
2. 历史影印若为合并硬门，需通过能实际显示原页的正式馆藏浏览器/人工授权途径查看**1787 B74/B156/B275/B279/B291**。缺图则记`BLOCKED`，不可用1790版、学术转录或标题页代替。
3. 有了原印页或真正独立的哲学评议之后，才有必要继续定向修改文本；**不应再通过“继续研究”自动产生D66、D67同内容循环**。
4. 在拟合并时另外对**当前HEAD**复查 `mergeable`和保护条件，且仍严格不得触发Actions/CI。若发现真实文件冲突，再以具体文件为单位解决；眼前的文件比较不支持“现有冲突来自两侧修改同一条康德路径”的说法。

## 本次不宣称完成

- 没有1787 B版正文印页目视 / 没有A/B完全印本逐字校勘；
- 没有新的外部独立哲学盲审；没有Dicker2008/2011原文全文；
- 没有主代理正式给出全链非循环证明通过判决；
- 没有运行本地Python全库脚本、GitHub Actions/CI，也没有合并/改Ready。

**状态**：`MASTER_ACCEPTANCE_SUPPLEMENT_ADDED`，`B_PRINT_BLOCKED`，`B275_NONCIRCULARITY_OPEN`，`MERGEABILITY_UNDIAGNOSED`，`D65_BOUNDED_RESEARCH_COMPLETE`。


## E. 2026-11-02再次复核：真实PR可合并状态恢复与版本误检排除

**本节晚于上文C节的`mergeable=false`快照，属于有新HEAD条件的事实更新，而非自相矛盾。**

1. GitHub`get_pr_info`在研究分支HEAD `7b66513e8f242378e16d1a527fcd47e71b14a800`上实际返回：PR #40 `state=open`、`draft=true`、`merged=false`、**`mergeable=true`**；PR文件**152条**，全部属于本康德子目录。另一次 `compare_commits(main, branch)` 为 `ahead_by=716`、`behind_by=2`。main的2条新增提交只修改`books/le-bon-1895/00-control/TODO.md`，与全部康德PR文件没有相同路径。这解决上文C节“mergeability无法判断”的**即时GitHub接口问题**，但不是“满足分支保护/独立哲学审稿/最终合并条件”。没有尝试合并。
2. 来源KCPR-148复核BBAW新数字版 https://kant-digital.bbaw.de/edigital.html 官方称三部批判作品**未来计划**纳入该新数字出版入口；不能把其新数字版网页当作现成的1787 B正文印影。独立BBAW老项目 https://kant.bbaw.de/de/abt-i/die-drei-kritiken 仍确认柏林自由大学馆藏 `G 18 <2>` 的真正1787第二版及数字化摄影，但直接原印正文读图被Digicat界面阻断。**这两个BBAW入口功能不同，不可混用来宣称已经目视原印。**
3. 来源KCPR-149核实：看似有关的BSB数字藏品 `bsb10044864`，目录实为**Grätz 1795年《Critik der reinen Vernunft. Zweyter Band》**（不是1787 Hartknoch二版），必须从B1787合格图源中明确排除；ETH Rar6368 e-rara仍是**1790第三次未改印版**，也不符合1787原印B版的版本控制。
4. 本轮从图像检索看到的1787版本封面、书脊及标题页照片只能验证**外观/馆藏出版信息**，不是所需B74、B156、B275、B279、B291内页图。**本轮真正新增可目视1787 B正文印页数仍为0。**
5. AA III023:B前言目标为“外在直观的客观实在性”、AA III200/B291指“范畴的客观实在性”已登记KCPR-147，仍只证明**同词异指的局部文本勘误**；此节不重复开启D66或宣布B275非循环证明通过。

**更新后的检验状态**：`MERGEABLE_TRUE_AT_HEAD_7b66513e`（操作层快照；仍为Draft）、`FACSIMILE_B1787_INTERIOR_BLOCKED`、`PHILOSOPHICAL_NONCIRCULARITY_OPEN`、`K75_BOUNDED_COMPLETE_MASTER_REVIEW_REQUIRED`。主代理应以后续HEAD为准重新读取mergeable；禁止GitHub Actions/CI及自动合并。


## F. 合并状态复读：不是稳定的merge-ready裁决

上文E节所记 `mergeable=true` 是对**准确HEAD `7b66513e...`** 的可复查历史快照，不是当前一切后继提交的永久合并许可。提交本次影印/来源纠偏后，PR资料对随后 HEAD `d63c06d1...` 返回 `mergeable=false`；另一次读取HEAD继续变化为 `237aa206...` 并返回 `mergeable=false`。但 `compare(main,branch)` 仍是behind2、ahead719，先前对main新增的2次提交的文件级比较仍只有Le Bon TODO。**故当前准确结论是：GitHub在不同HEAD上返回不同`mergeable`值，未能给出稳定、独立确认的冲突原因；没有进行模拟合并/更新基线。**

- [主代理接力书](./MASTER-REVIEW-D65.md)中的8个相对本地文档链接已与GitHub PR实际变更路径只读逐一比对：**目标都存在**（这不是Markdown渲染/完整全库链接检验）。
- 新注册KCPR-148/149分别记录BBAW新数字版**尚未把三部批判书纳入该入口**的官方分阶段状态，以及BSB `bsb10044864` 其实是**1795 Grätz第二卷**、ETH `Rar6368` 是**1790第三版**的排除证据。原印1787正文页仍未目视，**新增合格影印图数0**。
- **操作纪律**：在主代理准备修改Draft状态或合并前，以那个确切HEAD现场重新获取Mergeability和要求的保护条件；本研究绝不触发Actions/CI，不因一次`true`自动合并。


## E. 接力工单与形式审稿状态（后续只读实查，2026-11-02）

- **[Issue #53｜1787 B 目标原印正文页实际目视验收](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/53)**：已建立专项任务，目标Bxxxix–xli、B74、B156、B275–279、B291–294，要求每页附版次、印页号、实际可读图像、逐字转录与AA差异；不能以1781/1790/1791/1794异版、标题页或现代转录代替。**截至创建时正文实际目视仍0张**。
- **[Issue #54｜B275哲学证明独立盲审](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/54)**：已建立另一个独立任务，先仅据原典与独立学术文献**冻结第一轮结论**，之后方可阅读D55–65、PR讨论与本报告；现在这份作者侧补充不能假冒独立盲审。
- GitHub只读查询`list_pull_request_reviews`、`list_pull_request_review_threads`对**PR #40**返回**0条正式 Review 与0条行内Review Thread**；`fetch_pr_comments`返回12条**讨论评论**（其中包括本补充的作者评论），不可把评论数量等同正式独立审稿数量。`get_commit_combined_status`对当时的 `1d15e5a68a5ad39739baa9a7c17578940bc6339c` 返回0项commit status记录，**没有CI通过证据，也没有触发任何CI**。这些数字都是该HEAD及读回时刻的快照，PR后续提交后须重新核。
- B74文本定点复核：Bonner Kant-Korpus [AA III074第19–20行](https://www.korpora.org/kant/aa03/074.html)确有 `Empfindung (die die wirkliche Gegenwart des Gegenstandes voraussetzt)`，D65引文位置未发现错位。但这仍是学院版文字转录，不是1787 B印页目视，且`Gegenstand`本处不足以将任何梦中的当前外物x盖章为真。
- 阅读到独立书目/版本综述（Ina Goy等）时须按其来源等级另登记，**不能因 PDF 网页仅可取得抽取文字、截图被403拒绝，就假称看到了历史版影印图**。

**门槛判定**：`ISSUES_CREATED_NOT_EXECUTED`；`B_ORIGINAL_TEXT_VISUAL_BLOCKED`；`INDEPENDENT_FORMAL_REVIEW_ZERO`；`AUTHOR_SIDE_RESEARCH_READY_FOR_MASTER_REVIEW`。下一步应领取Issue #53与#54的不同分工，不要由已读作者判断的同一代理假扮盲审。


## 2026-11-02补查：e-rara 1787误标与PR动态状态

- **新的可核事实**：日语维基外链`Critik der reinen Vernunft（第２版原本）`所指`https://doi.org/10.3931/e-rara-24939`，ETH Zürich e-rara的官方书目`https://www.e-rara.ch/zut/content/titleinfo/7834525`却明确写**1790年、Dritte unveränderte Auflage、Rar 6368**，即原始第三版而不是1787第二版。不可因“未改印”三字或XLIV+884页数相同将其算作1787版正文实页。BBAW FU Berlin `G 18 <2>` 是可确认的**真正1787二版**，但Digicat目标正文页本次仍未显示。
- Commons/BSB多份真实古印PDF的书目亦分属于**1781 A版（00073694bsb）、1791（10043577bsb）、1794（10044876bsb）**；2016现代B版排印本不满足1787原印视觉条件。本次只核其书目HTML，**不称PDF原印页已分析**。来源KCPR-149/150，完整[10候选证据表](../01-sources/b1787-original-print-candidate-ledger.csv)和[版本误标及图像验收报告](./ORIGINAL-B-IMAGE-GATE-CHECK-2026-11-02.md)。
- **PR状态发生动态变化**：同日初次重新调用GitHub PR API，在研究分支head `7b66513e8f242378e16d1a527fcd47e71b14a800` 回报 `mergeable=true`，与之前 `mergeable=false` 不同。路径对比已有main新增改动仅《乌合之众》TODO、研究分支全部康德目录；所以旧false不可冒称已证明持久冲突。上述true是**当时head快照**，并非新提交后的保证、更不是哲学/原印/CI验收通过；最新head需再读。
- 坚持`B1787_INTERIOR_VISUAL_BLOCKED`，不得由第三版或现代排印来替代。D65仍`AUTHOR_RESEARCH_BOUNDED_COMPLETE`；提交主代理做具体审稿裁决，不自动生成新理论研究轮。
