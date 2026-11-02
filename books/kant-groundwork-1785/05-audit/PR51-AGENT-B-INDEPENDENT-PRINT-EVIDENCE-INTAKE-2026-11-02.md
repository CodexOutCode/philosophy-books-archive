# 主代理验收Agent B原印取证PR#51｜独立研究已交付，作者1785/1786原印影像仍 BLOCKED

**2026-11-02，主研究PR #38，主代理对Agent B第1–16轮独立取证的逐项接收。最终状态：`RESEARCH_DELIVERABLE_ACCEPTED / HISTORIC_EDITORIAL_D2_PARTIAL / TARGET_EARLY_AUTHOR_FACSIMILE_D3_BLOCKED`。** 并非两版原印已获图证，不擅自改变终译/哲学独立审稿状态。

## 一、真实验收对象与冻结边界

- [Agent B独立Draft PR #51](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/51)：本轮GitHub实读其元数据、全33件新增文件、最后的第15轮报告、EVIDENCE-REGISTER与公开讨论记录；head `e5facc58fd8286f46f9c9a06d61bf115e75a9ef4`，51次提交，**只新建** `books/kant-groundwork-1785/06-independent-audits/agent-b-1785-1786-print80-83-84/` 内文件，不覆盖现有PR#38正文与源登记。PR#51保留Draft，未合并。
- 原任务共有**六张作者原印物理页**：A1 1785的p80/p83/p84各一张，A2 1786同三张；其上对应**四处词形×两早版=8个核读槽位**（第80页两处）。`six physical pages`与`eight textual attestations`是两种分母，**全部仍BLOCKED**（本轮新增双版原印可目视页图0张；核心8处逐字图证0/8）。此前主V-001..009中的A2已成功另核**8/9**（不属本次目标p80、83、84），A1依然**0/9**；不能误把“Agent B六页失败”读作推翻原先其他8张A2的真实页图验收。
- [外部影像取证Issue #56](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/56)已经存在并开放，将六张真实作者原印页图继续外部依赖化。**审计资料可阶段收尾，并不意味着图像取得任务验收通过**；如果没有新可核像素或新独立材料，不再反复让Agent B提交DNS失败日志。

## 第十六轮增量：1867编辑本正文派生文本的`Maxime`延续——比此前范围更进一步

PR #51在本轮验收过程中继续新增了[第16轮正文对勘](https://github.com/Urizums/edit-Philosophy-book-adaptation/blob/audit/agent-b-groundwork-1785-1786-print80-83-84-20261102/books/kant-groundwork-1785/06-independent-audits/agent-b-1785-1786-print80-83-84/ROUND16-HARTENSTEIN-BODY-AND-EDITORIAL-CHRONOLOGY.md)及[机读对照](https://github.com/Urizums/edit-Philosophy-book-adaptation/blob/audit/agent-b-groundwork-1785-1786-print80-83-84-20261102/books/kant-groundwork-1785/06-independent-audits/agent-b-1785-1786-print80-83-84/ROUND16-1867-BODY-CROSSWALK.json)。它从[ETH馆藏1867 Hartenstein编辑本正文PDF](https://www.e-rara.ch/download/pdf/28916310.pdf)的**派生可检索文本**确认本编辑本印页284仍使用`2) eine Maxime, nämlich einen Zweck`，而1903学院版印p436为`eine Materie`。因此**不能说1867的Hartenstein已经把Maxime改为Materie**，也**不能证明1903是历史最先改字**；尚有中间编辑本未全部检验。

同一1867编辑本派生文本在印p284见`aus eigener Gesetzgebung`，印p286见`Demnach`和`allen ... vorschreibt`，印p252见`Belehrung`。与其前言VI已经目视的`demnach st. dennoch`／`allen st. aller`形成**同一编辑藏本内部**互证，**不是两套彼此独立的实物原件**。第16轮该正文PDF约18.6MB，web截图因体积拒绝；正文p252/284/286**未目视**，与1867前言VI真正目视严格分级。**这轮已在主V-008附加`later_editors_1867_comparison`D1派生文本来源，不提升`independent_editor`为全面通过、不改变A1/A2 D3状态。** 此次接受报告相应更新时间后，Agent B独立PR HEAD为`6e98710fe7a2eb638587a31c02e45aea8a9a283c`、51 commits、33 files。B迄今目标原作者双版六页依然BLOCKED。

## 二、确实有实质研究进展——可正式采纳到主PR38

|Agent B证明类别|最新可采信事实|主代理接收与已修改文件|
|---|---|---|
|D1两版转录逐字复核|p80.7 A1/A2 `Maxime`（后期AA `Materie`）；p80.14 A1 `als`/A2 `aus`；p83.23 A1 `Dennoch`/A2 `Demnach`；p84.13 A1/A2 `aller`、后期编辑`allen`|现有[AA436/438译注](../02-annotations/AA436-437-V008-THREE-FORMULAE-VERSIONED-CHINESE-CONTINUOUS-2026.md)原已正确分层，**保留、不再重写**；D1不能升级D3|
|1903学院版的真实印页图|Agent B在1903 AA卷四实印p436/p438目视`Materie`,`aus`,`Demnach`,`allen ... vorschreibt`，且p438另有一处括号`(aller vernünftigen Wesen)`；不能以另一个`aller`误判目标句|接收`AA1903_PRINT_IMAGE_VISUAL`独立编辑本实印等级，**不可回填A1/A2历史作者原印D3**|
|Kraft/Schönecker2000独立学术原书p20–22|原文真正记载A1 `scheint` / AA `scheinen`；其标`396,36`大概率论文AA定位误植，正确为395.36；另记录AA404.22 A1 `Belohnung`/AA `Belehrung`；Menzer删旧两版共有500多个逗号的编辑风险|**已改**[9条主V登记](../01-sources/variant-register.json)的V-007 `verification.independent_editor="checked"`，附**D2学者级**详细来源、实见论文图与正确AA位置；A1原印图仍未见、A2本先前已验状态不动。AA404.22单独[建邻项](../01-sources/AA404-22-BELOHNUNG-BELEHRUNG-1867-EDITORIAL-WITNESS-2026-11-02.json)，不扩主V分母|
|Hartenstein1867历史编辑者印刷前言VI（独立于Orr）|编辑本第四卷据1786第二版整理；印VI页在**“二版纠正初版”**段落列`286, 14 u. demnach st. dennoch`、`252, 20 o. Belehrung st. Belohnung`；在**“编辑另外改字”**的下一段列`286, 2 u. allen st. aller`。分别对应作者原p83、p22、p84的相关候选读法|主代理**实用网页PDF截图再次目视**[ETH e-rara1867前言VI](https://www.e-rara.ch/download/pdf/28916280.pdf#page=5)；已在[第二部分邻接异文登记](../01-sources/ADJACENT-SECOND-SECTION-EDITION-LOCI-2026.json)对X-438-DENN-DEM和X-438-ALLER-ALLEN加独立编辑见证，AA404.22另建单项。**历史编辑1867印页实见≠康德两早版实印页实见**|

**1867重要新纠正**：`aller→allen`编辑性修字**至少早在1867年就已出现**，绝非1903科学院版首次发明；也**不是1786康德二版修改**。Hartenstein `286, 2 u.` 的`286`为1867重排本页码，`u.`是从底数行，不能冒认康德原印p84.2；原1867正文具体位置若再查，需和前言分开记录。关于`Demnach`是否“康德本人亲自决定替换”，1867原编者称二版纠正初印之误，这**仍是编者的解释**，不是作者亲笔批注。

## 三、不能接收的超额结论／修订冻结状态

1. `D3_A1_1785_p80_83_84=0`，`D3_A2_1786_p80_83_84=0`；不能因2000/1867/1903任一论文、编辑前言或重新排印PDF，假称作者早印原图通过。
2. **1786v不是1786年作者修订版**：Agent B复查Orr FAQ，`1786v`在2013年首次刊出，是现代修订电子版；主研究此前已区分，但本轮再次确认不应依`1786v`命名推作者意图。
3. B的图像探针工具经过多轮本地静态/单测；其IIIF/IA脚本均刻意保持`human_visual_checked=false`，且当前网络在BSB/Paderborn/IA等存在DNS/图像接口阻塞。**工具测试通过≠历史页面被下载或目视**。不能凭大量提交或“15轮完成”虚报原印验收。
4. B对1870 Kirchmann、1792三版、现代Orr重排、1903 AA影印都做了版本排除，不能借后版貌似Fraktur替代1785/1786作者早版。
5. **没有执行BSB DaFo、BnF SINDBAD、官方付费重新扫描的申请**。B 已备好八页（两版题名页+80/83/84）的请求稿和来源，只有真正发送并收图、核Fraktur与馆藏身份，才能变更D3。这种外部渠道留Issue #56，非本轮主代理自行声称已执行。

## 四、主代理集成策略和验收矩阵

- 现在可正式认定 **B交付审计资料：`ACCEPTED_AS_RESEARCH`**；图证目标：`BLOCKED_EXTERNAL_ACCESS`；主学术译稿：继续`WORKING_BASELINE/UNVERIFIED_TRANSLATION`。
- **主PR#38直接实修**[V-007源登记](../01-sources/variant-register.json)、[AA438邻项](../01-sources/ADJACENT-SECOND-SECTION-EDITION-LOCI-2026.json)及[AA404.22独立邻项](../01-sources/AA404-22-BELOHNUNG-BELEHRUNG-1867-EDITORIAL-WITNESS-2026-11-02.json)，并将来源层级与对外阻塞写回TODO/HANDOFF。其余B的33件原始证据保留在[独立Draft PR #51](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/51)，**不复制/篡改B证据原件**。
- **PR#51的归档是否合并**：技术上该PR独立目录、对main无冲突，但合并不是D3验收条件。若为了留存历史研究资料而合并，须明确仓库标签`ARCHIVAL_ONLY / FACSIMILE_BLOCKED`；本轮未获用户合并授权，不执行合并（GitHub Actions额度限制亦禁止触发CI）。
- **下一外部行动优先级**：①BSB `bsb10926990`现成IIIF/DaFo免费范围下载（需要网页选页、邮箱与验证码）；②Paderborn `8074371` IIIF Canvas p80 `8079002`、p83 `8079005`、p84 `8079006` 真图；③BnF馆藏A1 `8-R-42361` 与A2 `R-11999` 的八页SINDBAD馆员少量摄影申请；必要时先询价后决定付费。**未代用户注册、发信、支付**。
- 主研究哲学Agent A两门REVISE及七项全项目终审PASS0/7仍独立于本次版本旁证；不能因D2升级误判哲学论证通过；Agent B在本轮**可收工，不必再产出同质取证失败日志**。

**静态检查**：主V主分母9条、A1图证0/9、A2图证8/9；邻项分母固定12，X-438 DENN/ALLER均保持双早版影像`false`；没有运行GitHub Actions/CI，不宣称本地全仓库脚本或全译PDF视觉验收通过。
