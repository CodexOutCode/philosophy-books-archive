# Agent B｜康德《道德形而上学奠基》1785／1786原印p80、83、84证据核验

> **2026-11-02 第十七轮：正式纠正e-rara来源身份风险，继续阻止D3虚报。** 已根据[e-rara官方IIIF接口文档](https://www.e-rara.ch/wiki/apiinfo)建立并真实运行[单页取证器](./erara_page_probe.py)：本地10/10离线单测通过，GitHub文件字节级同一Git Blob SHA `4a3b31200de72115c146b63670fa3c573de1196e`；网络请求1867 Hartenstein第四卷Manifest因DNS失败。特别发现搜索索引的`28916300.pdf`显示《奠基》p284文字，**真正web打开却重定向为另一作品**《实践理性批判》`28916320.pdf`，不能跨文档错配；此前1867正文p252/284/286仍仅搜索／派生文字证据，非印页截图。详细见[第十七轮来源审计](./ROUND17-ERARA-IIIF-API-AND-PDF-IDENTITY-MISMATCH-AUDIT.md)。作者1785/1786六张目标页仍D3=0，Issue #56保持OPEN。

> **2026-11-02 第十六轮：1867年编辑本正文与原书校勘前言对读**。在[Hartenstein 1867《奠基》原书PDF](https://www.e-rara.ch/download/pdf/28916310.pdf)的**派生可检索正文**中定位印p284原读 `2) eine Maxime`（不同于1903 AA的`eine Materie`），同页 `aus eigener Gesetzgebung`；印p286 `Demnach`、`allen ... vorschreibt`，印p252 `Belehrung`。1867前言VI此前确已用**原书照片截图**独立核定 `demnach st. dennoch`、`allen st. aller`、`Belehrung st. Belohnung`，但本轮正文PDF约18.6MB，截图工具返回超限，**不能冒称正文p252/284/286已目视**。版本结论：1867年仍保留`Maxime`，而1903年已是`Materie`；1867年已主动修`aller→allen`，不能把两处改字都归于1903。见[第十六轮正文来源审计](./ROUND16-HARTENSTEIN-BODY-AND-EDITORIAL-CHRONOLOGY.md)和[机读对照](./ROUND16-1867-BODY-CROSSWALK.json)。作者1785/1786两版原印p80/83/84目标D3仍全部BLOCKED。

> **2026-11-02 第十五轮：1867年真正独立的历史编辑者实印前言（新校勘旁证）**：已用[ETH e-rara所藏Gustav Hartenstein《康德全集》第四卷1867前言第VI页](https://www.e-rara.ch/download/pdf/28916280.pdf#page=5)的PDF原书截图核验到：①`252, 20 o. Belehrung st. Belohnung`，明确述1786二版对初版文字的更正（原作者印p22 / AA4:404.22）；②`286, 14 u. demnach st. dennoch`，独立支持**A1`Dennoch`→A2`Demnach`**（原印p83）；③另列`286, 2 u. allen st. aller`为**1867编辑者自己对早版文字的后期修字**，说明`aller→allen`在**1867已出现，不是1903学院版才首创**，而非作者1785→1786年改动。三项均属于**历史编辑校勘D2旁证，非作者初版/二版的影像D3**。详见[1867印前言目视报告](./ROUND15-HARTENSTEIN-1867-INDEPENDENT-EDITORIAL-PRINT-ATTESTATION.md)及[对照机读表](./ROUND15-HARTENSTEIN-1867-VARIANT-CROSSWALK.json)；原作者p80、83、84六张目标照片仍全BLOCKED，Issue #56继续开放。**不得把1867版重排页码252/286当成作者1785/1786页码**。

> **2026-11-02 第十四轮：独立编辑学旁证首次取得全文。** 已从锡根大学公开原文[逐页截图核对Kraft/Schönecker 2000三页论文](./ROUND14-KRAFT-SCHOENECKER-2000-FULLTEXT-AND-LOCATOR-AUDIT.md)及其[机读来源表](./ROUND14-INDEPENDENT-SCHOLARLY-COLLATION-REGISTER.json)：对已有V-007的A1`scheint`/AA`scheinen`增加一条**与Orr独立的学者二级旁证**，并识别该论文将实际AA4:395.36误写为`396,36`（主PR#38 V-007原定位正确）；论文还提供AA404.22 A1`Belohnung`/AA`Belehrung`待核邻项，揭示Menzer对A1/A2均有的逗号另删去500多处。**这篇论文未核述本Agent p80/83/84的全部异文，不计作者原印D3**；Issue #56继续OPEN。

> **第十三轮新增真实印页核验｜AA1903，不计作者早印D3**：通过Wikimedia Commons所存**1903年科学院版实体印刷页PDF**，目视PDF零起页**54→印AA IV:436**及**56→印AA IV:438**。新核`Materie`、`aus eigener Gesetzgebung`、`Demnach`和`allen vernünftigen Wesen vorschreibt`，并发现**AA438本页还有另一处独立的`(aller vernünftigen Wesen)`**，必须按上下文区分。此为`AA1903_PRINT_IMAGE_VISUAL`，不可记为作者1785或1786印页目视。见[ROUND13直接PDF截图审读](./ROUND13-AA1903-ORIGINAL-PRINT-P436-P438-VISUAL.md)、[证据登记](./ROUND13-AA1903-IMAGE-EVIDENCE-REGISTER.json)。**A1/A2原印p80/83/84仍六张BLOCKED，Issue #56不得关闭。**

> **取证优先序修订：BSB免费DaFo 300 ppi JPEG**。本轮依据[MDZ官方PDF/DaFo下载指南](https://www.digitale-sammlungen.de/en/p/7455edd7-40d8-44ec-8314-6307884e71b2)确认，DaFo允许针对部分旧书选择**扫描幅序范围**申请免费的高分辨率JPEG。应首先在BSB的`bsb10926990`馆藏页核验此对象是否提供DaFo选项，确定原印p80、83、84与**扫描image number**的映射，再由操作者自行完成邮箱与验证码；**不能直接把实印页号当扫描序号**。故BSB A1目前的合理优先序是：现成IIIF／单页JPEG→**DaFo免费限定范围**→馆方损坏链接反馈→必要时付费古籍单页重扫。具体操作边界见[ACCESS-BLOCKERS.md](./ACCESS-BLOCKERS.md)。没有提交DaFo申请，也未获得新原印目标像素，D3仍BLOCKED。

> **2026-11-02 接力更新｜独立外部图证工单 #56**：已将长期无法取得A1/A2原印第80、83、84页的阻塞收敛到 [GitHub Issue #56](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/56)。它精确列出BSB1785（Res/Ph.pr.705）、Paderborn1786（8074371）及BnF两版馆藏、六页目标与D3通过条件；**没有对外联系馆方、下单或付款**。本轮检查时[主PR #38](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/38)头部提交为`7195769ff0915ad4521c86da706fcf4f79ac833d`，其`01-sources/variant-register.json`及`ADJACENT-SECOND-SECTION-EDITION-LOCI-2026.json`依然保留上述主异文原图未验，**A1主九项D3 0/9、A2 8/9，目标p80/83/84双版D3仍未完成**。请不要再反复提交相同网络DNS失败日志；只有拿到原书目标页像素、新独立馆藏真实照片或发现会影响校勘的确实错误，才新增D3或升级验收。PR #51维持Draft；禁止Actions/CI。

> **持续接力索引（截至2026-11-02第十二次推进）**：本文A–E为第一轮图证基线，不能据其篇名把本系列11轮后续调研或工具测试计为新增目标页D3。独立取证的**原印p80/p83/p84六张跨版目标页仍全部未目视**。后续详细证据在同目录`ACCESS-BLOCKERS.md`及`ROUND2–ROUND11`文件中；优先实际执行[BSB单页影像/文献传递](https://www.digitale-sammlungen.de/de/faq)对1785原书`Res/Ph.pr. 705`的p80/83/84取证，与[已备好的BnF八页双版咨询包](./ROUND7-BNF-SINDBAD-EIGHT-PAGE-REQUEST-PACKET.md)并行。官方[帕德博恩1786二版馆藏](https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371)及其IIIF Range仍只能定位Canvas，p80/83/84没有可阅览像素。**未对任何馆方发信、付款；不运行CI；本分支只供独立证据交付。**

- 核验日期：2026-11-02
- 独立审计分支：`audit/agent-b-groundwork-1785-1786-print80-83-84-20261102`（从 `main` 建立，**未**修改PR #38的研究分支）
- 最终判定：**BLOCKED — 未获得可目视核读的1785／1786目标原印页图像**。本次没有新增任何作者早版D3。
- 证据等级：**馆藏书目已核（D0）；Orr分版逐行数字转录已独立对照（D1）；Paderborn全册PDF被网页服务预处理出的文本是机器/派生文本，非原印目视；AA 1903通过学院版数字文本单独核对（D1-AA）。**
- 本文的“转录”均为**候选逐字转录／转录见证**，不是Agent B按实物影像逐字新抄。**D3实物目视逐字转录：0／8（4处×2早版）**。

## A. 版本身份与馆藏链

| 身份 | 书目信息 | 馆藏及固定入口 | 目标页图状态 |
|---|---|---|---|
| A1，1785作者初版 | Immanuel Kant, *Grundlegung zur Metaphysik der Sitten*, Riga: Johann Friedrich Hartknoch, 1785；[8] Bl., 128 S. | Bayerische Staatsbibliothek München，馆藏号 **Res/Ph.pr. 705**，对象 **bsb10926990**，URN **urn:nbn:de:bvb:12-bsb10926990-7**；152扫描幅，馆方[书目](https://www.digitale-sammlungen.de/en/details/bsb10926990) | **BLOCKED**；正式[IIIF v2 manifest入口](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest)未取得可用JSON；不猜页图序号 |
| A2，1786作者第二版 | Kant, *Grundlegung zur Metaphysik der Sitten*, **Zweyte Auflage**, Riga: Hartknoch, 1786；8 Bl., 128 S. | Erzbischöfliche Akademische Bibliothek Paderborn，Paderborn大学图书馆数字平台；URN **urn:nbn:de:hbz:466:1-94348**，[馆藏](https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371)、[有序IIIF manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)、[整册PDF](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf) | **BLOCKED**；虽获取到全册派生文字及Canvas定位，未获得目标页可读像素 |
| AA，1903学院版第IV卷 | 普鲁士科学院编《康德全集》IV，1903；此处定位AA4:436／438 | [学院版卷次权威说明](https://kant.bbaw.de/de/akademieausgabe/werke)、[AA436](https://korpora.org/kant/aa04/436.html)、[AA438](https://korpora.org/kant/aa04/438.html) | 单独的**编辑文本见证**，不得标注为作者1785或1786原版目视 |

Paderborn原册图像许可标注CC BY 4.0，BSB对象页面标注No Copyright - Non-Commercial Use Only；本PR不重新分发任何扫描页像素。

## B. 四项优先逐字读法（严格区分D1与D3）

| ID / 原印页行 | 1785初版：Orr D1 | 1786第二版：Orr D1 | 1903学院版数字文本D1 | 对PR #38既有登记的独立比对 |
|---|---|---|---|---|
| B-80-MAX，印p80.7，AA4:436.19 | `2) Eine Maxime, nämlich einen Zweck, und da sagt` | `2) eine Maxime, nemlich einen Zweck, und da sagt` | `2) eine Materie, nämlich einen Zweck` | **一致**：两种作者早印在关键词上都是`Maxime`，后期1786v及AA1903为`Materie`；不得称1786本人已改为Materie。初版/二版字母大小写和`nämlich/nemlich`形式须原印再核 |
| B-80-ALS，印p80.14，AA4:436.24 | `als eigener Gesetzgebung zu einem möglichen Reiche der` | `aus eigener Gesetzgebung zu einem möglichen Reiche der` | `aus eigener Gesetzgebung` | **一致**：这是分版D1的`als/aus`差异，与上行编辑改字是**不同事件**；A1语法疑难，未经图像不能纠定印误/作者意图 |
| B-83-DENN，印p83.23，AA4:438.18 | `Personen als Glieder. Dennoch muß ein jedes vernünf-` | `Personen als Glieder. Demnach muß ein jedes vernünf-` | `Demnach muß ein jedes vernünftige Wesen so handeln` | **一致**：X-438-DENN-DEM的D1区分；让步与推论的不同只构成待解释问题，不等于两版D3完成 |
| B-84-ALLER，印p84.13，AA4:438.30–31 | `tegorische Imperativ aller vernünftigen Wesen vorschreibt,` | `tegorische Imperativ aller vernünftigen Wesen vorschreibt,` | `der kategorische Imperativ allen vernünftigen Wesen vorschreibt` | **一致**：两种早印D1均为`aller`；1786v及AA的`allen`是后期编辑修字，不能登记为康德1785→1786版间修订 |

**辅助观察**：Orr #113 指出p80.2–3首项是否另起段；Orr #118又报告p84.6初版`auch äusserlich`、二版`äußerlich`，属于另一处真正作者印本间D1差异。两项**不因本轮而新增D3**，也不往PR #38的V主表强塞新编号。

转录见证：[Orr #113–119（页80／83／84）](https://groundlaying.appspot.com/html/diffNotes.html)，[Orr 1785分版](https://groundlaying.appspot.com/html/gms1785_table.html)，[Orr 1786分版](https://groundlaying.appspot.com/html/gms1786_table.html)。该网站整理者的不同页面不能作为完全独立的两份古书原始图证。Paderborn整册PDF的文本索引另出现`eine Maxime`、`aus eigener Gesetzgebung`、`Demnach`、`aller`，但属于**从PDF生成的文本抽取/识别层**，即便与Orr符合也不得升级影像等级。

## C. 单页定位，不等于单页目视

Paderborn IIIF总manifest中第二部分range `8078946`列出有序Canvas：印p25候选`8078947`，据连续顺序可定位下列**尚未打开图像**的候选：

| 目标印页 | Paderborn 1786 IIIF Canvas（仅manifest序列定位） | PDF阅读器的试验性页定位（整册前置页计数推算，待现场核号） |
|---|---|---|
| p80 | [canvas/8079002](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079002) | [整册PDF#page=100](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf#page=100) |
| p83 | [canvas/8079005](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079005) | [整册PDF#page=103](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf#page=103) |
| p84 | [canvas/8079006](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079006) | [整册PDF#page=104](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf#page=104) |

**以上只是可供浏览器下一轮核读的路径候选，未确认像素、印页页码、Fraktur字形或PDF索引。** 此项任务所要求的“已可直接核读的目标页图像来源”在本执行环境中**尚无任何一处满足**；禁止在汇报中把这些链接升级为“已亲眼核验”。BSB 1785目前只能给官方书目/manifest入口，不知道对应目标页的真实Canvas。

## D. 对现有PR #38的核对结论

核过PR #38头部版本及以下基线文件：
- `01-sources/variant-register.json`：V008 p80保持A1/A2双侧影像未核；九条主V的A1 D3仍0/9、A2 D3既有8/9，不从本轮多算。
- `01-sources/ADJACENT-SECOND-SECTION-EDITION-LOCI-2026.json`：X-438-DENN-DEM、X-438-ALLER-ALLEN维持D1。
- `05-audit/V008-AA436-PRINT80-TWO-DIFFERENT-EDITION-EVENTS-2026.md`、`05-audit/AA438-439-DENN-DEM-KINGDOM-PERMISSIBILITY-VALIDITY-AUDIT-2026.md`：分类与本次D1交叉检查相符。
- **本轮没有发现需要直接改写主稿的新原印证据**，因此不触碰上述文件，更不改主中文翻译、论证模型、PR #38。

## E. 未解决问题、交接条件

1. **BLOCKED-A1-80/83/84**：BSB IIIF manifest及目标图无法取得；即使找到其他1785馆藏也须核其题名页、持有机构和连续印页，不能用1785书目年份代替身份确认。
2. **BLOCKED-A2-80/83/84**：Paderborn全册及第二节PDF超出当前网页截图抓取限制；Canvas URI访问失败；本地容器DNS失败。只有派生文本，不是目视D3。
3. **BLOCKED-GLYPH**：需要在同页图中确认字形、原印页号、前后句、换行、标点、页边，尤其`als/aus`首字、`aller/allen`末字；并保存原图URL/Canvas annotation Image Service、读取日期、人工审读说明。
4. **PR合并门**：本独立Draft仅是**受限访问的证据核验报告**，不意味着本任务“取得作者双版实印页图”验收完成，也不构成PR #38合并同意。**不使用GitHub Actions/CI**；所有检查仅为对外部网页文字、来源身份和仓库登记的静态人工核对。

若新环境可读取图像，先在本分支增加按各印页×版本的图像验收记录（明确实际见到的文字），再请求独立复核后向主研究者递交可移植证据，不自动改写现行注册。