# AA III 第193页：印次、数字转录与实页证据门再核（2026-11-02）

对象： [Issue #53](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/53) 的次级证据门，即**1904年学院版《康德全集》第III卷原纸印第193页**与网络转录 `mu` / `muß` 的差异；1787年原印 B279 为更高层的终极证据门。

本报告不是1787原版逐字校勘通过，不是D66新的哲学论证，也不是Issue #54所要求的独立盲审。已读现有研究后作的**非盲、来源学审查**。禁止创建、启用、触发、运行 GitHub Actions/CI。

## I. 新增的、具名编辑学警告：Bonner Kant-Korpus 的网上文字不能默认已校定

Manchester University（Steve Naragon, `Kant in the Classroom` 的[翻译资源页](https://users.manchester.edu/facstaff/ssnaragon/kant/Helps/KantsWritingsTranslationsLinks.htm)）在“Digital Texts of Books and Periodicals”直言对 Bonner Kant-Korpus 的**转录未经proofreading，引用应核对纸印学院版**。此处是网站对资源可靠性的编辑指导，**不**是针对`AA III193:22`的直接印本判决。

另一档案[柏林—勃兰登堡科学院BBAW项目说明](https://www.bbaw.de/forschung/kants-gesammelte-schriften)则明确，三部《批判》重订工程旨在修正现有学院版III–V卷的错误/不足；这说明不能把学院版自身当作无误的1787历史印本文字。BBAW并未在该项目网页直接判定具体`mu`字形。

**因此：** 已观测[Bonner AA III193 第22行](https://www.korpora.org/kant/aa03/193.html)的`sei, mu`，与Project Gutenberg链`sei, muß`不同，属于`DIGITAL_DISCREPANCY_CONFIRMED`；任何 `1904_PRINT_CORRECTED` / `1787_ORIGINAL_VARIANT` 的升级仍然需要真正印页。若在翻译文献中要引用这句，可将正文暂按语法完整的`muß`作候选工作读法并在研究者注注明尚未纸面验校，**不能静默标为康德1787原印已证读法**。

## II. 新发现的可核对扫描链（馆藏独立，但未逐页读图）

1. [Wikimedia Commons 1904 AA III首版整卷](https://commons.wikimedia.org/wiki/File:Immanuel_Kant%27s_gesammelte_Schriften._Band_3..pdf)：馆藏元数据标`1904`、Benno Erdmann、**601页、约11.02 MB**。本轮通过Commons页面链接实际打开了**PDF首页缩略预览**，看见`Band III`、Berlin、Reimer、1904；**未**查看第193纸印页。整卷PDF网络抓取仍因11,554,406字节超出文本PDF接口上限而失败。本轮尝试直接打开目标页缩略JPEG URL亦返回不可访问，因此无法声称分页图像成功。
2. [Google Play 对应AA III1904版的书目](https://play.google.com/store/books/details?id=6TRPAQAAMAAJ) 独立列1904、Georg Reimer、**616个电子页**；与Commons的**601份PDF扫描页**不同，不可假设PDF页序=Google电子页序，且二者不必是同一藏本或统一计数规范。Google Books指定`pg=PA193`访问本轮仍失败，**未**见字形。
3. [德语Wikisource旧版本目录的AAIII多份Internet Archive入口](https://de.wikisource.org/wiki/Critik_der_reinen_Vernunft_(1781))：该页面标分段版为1904／1911且给出四个Archive候选。逐一点击后确认**至少一份第三卷数字馆藏**[Internet Archive `kantsgesammeltes03imma`](https://archive.org/details/kantsgesammeltes03imma)，由Gumberg Library/Duquesne University提供，馆目录写`1910`、出版社Reimer、Volume III、620份扫描。**BBAW官方出版表**给第III卷初版1904、二版1911，所以 `1910`目录数据与官方二版年份**不完全相符**；在实际题名页被看到前不能定为`AA_III_1911_SECOND_PRINT`，更不能拿1910条目冒充1904初版。它只作为一个具独立实体馆的**待辨明印次**候选。
4. [另一 Archive `kantsgesammelte03kantgoog`](https://archive.org/details/kantsgesammelte03kantgoog) 名称类似AAIII，却在实际详情页写**1969年Bonn、索引辅助成果、111 Blätter**，绝非1904 AA III 正文影印，**已定点排除**。这是重要误检：`03`或`gesammelte`并不证明它是要核读的卷三初版。
5. [BBAW官方学院版卷次表](https://kant.bbaw.de/de/akademieausgabe/werke) 明确第III卷为`Kritik der reinen Vernunft`1787文本，**1904初版、1911二版**，编者Benno Erdmann。因而要把`AA_PRINT_1904`与`AA_PRINT_1911`分别定档；后续纸面差异可能来自编者/重排/资料转录，不能混成1781／1787作者版次之别。

### 版次与任务门槛

| 代号 | 文本/书目角色 | 直接读取了什么 | 尚未证明 | 裁决 |
|---|---|---|---|---|
| AA-1904-A | 1904首版AA III，Commons数字化 | 书目与首页标题缩图 | 印页193第22行 | `TITLE_VISUAL_ONLY / TARGET_BLOCKED` |
| AA-1904-G | Google Play 1904年另一电子藏本 | 书目、616页计数 | 标题页、实际印页193、与Commons页码映射 | `CATALOGUE_ONLY` |
| AA-1910-IA | Internet Archive `kantsgesammeltes03imma`，数字馆藏说1910 | Archive目录、馆方与620扫描记录 | 是否物理实页原题1910/1911、印页193 | `EDITION_YEAR_METADATA_NEEDS_TITLE_CHECK` |
| AA-FALSE-IA | `kantsgesammelte03kantgoog` | Archive明确写1969年Bonn辅助资料、111张叶 | — | `EXCLUDED_NOT_AA_III_1904` |
| AA-ONLINE | Bonner AA III193网文 | 第22行`mu`、同页第32行`muß` | 网上文字是否等同1904/1911纸印 | `UNPROOFREAD_DIGITAL_WITNESS` |
| B-1787 | 1787年Hartknoch第二版 | BBAW FU Berlin `G18<2>`馆录 | 真正B279原印内容 | `FACSIMILE_BLOCKED` |

## III. 不得偷换的层级

`1787作者第二版（B279）` ≠ `1904 Academy III初排印本（AA III193）` ≠ `1911 Academy III第二版重排印本` ≠ `Bonner Kant-Korpus数据库转录` ≠ `Project Gutenberg电子文本`。

Manchester的资源警告仅提高电子缺字疑点的必要核验等级，**不能证实具体词一定是`muß`**。BBAW有校订计划也不能倒推出 AA III193已经被查明有错。1904原印影像第193页或1787原印B279未看到之前，必须坚守**单字不确证，论证/译注只作暂行标示**。

## IV. 新证据后最短决策树

1. 如果可真正打开1904 AA III纸面**印页193**：先看印页编号和行22 `mu`/`muß`，再记录图URL/文件定位、可能不同的PDF/电子页序、印刷体照片或截图。纸面`muß`将支持 Bonner数字转录缺字；纸面`mu`则另查该学院版真实排印问题；字形不清就`UNCLEAR`。
2. 如果1904图继续受阻但能打开1910/1911候选：**先核纸面题名页明确版次年份**，再作1904/1911印次分级。1911纸面即使显示`muß`也**不**代替1904首版。
3. 如果真正1787第二版B279图到手：独立完成高阶历史原印对读，再回校AA、Gutenberg；记录版次、馆藏、原印印页、可复查图像、逐字读文与差异。
4. 在没有任何纸面新图时，停止新增电子转载“多数投票”。保持 Issue #53 OPEN、#54独立盲审OPEN、PR #40不改、PR #55 Draft。

## 本轮明确未完成事项

- 没有经可用PDF截图工具/实图阅览器打开**1904纸印第193页**；本报告对整卷PDF仅核首页缩略图与书目，不能假称已逐页查看。
- 没有真实取得1787 B275–279原印页，BBAW Digicat和MaNDA仍受原访问限制。
- 没有证实 `muß` 在任何一份历史纸印中出现；没有进行1787 A/B完整页句校勘。
- 没有新独立哲学盲审或PR合并批准，禁止Actions/CI。

## V. 2026-11-02 新增：两家对同一杜肯馆藏的出版年冲突及印次风险

### V.1 精确对应同一数字对象，而不只是书名近似

- **Princeton Theological Seminary / Theological Commons** 的[馆藏集合条目](https://commons.ptsem.edu/id/kantsgesammeltes03imma) 针对标识符 **`kantsgesammeltes03imma`** 的书，明确标 `Volume 3`、`Date 1911`、`616 pages`、`Contributor Duquesne University`，并链接回 Archive 原书阅读页。
- **Internet Archive** 对**同一对象 ID** 的[原始记录](https://archive.org/details/kantsgesammeltes03imma) 却标 `Publication date 1910`、`Pages 620`（扫描页数）、`Volume III`、贡献方 `Gumberg Library, Duquesne University`。
- **BBAW官方学院版目录**明确第III卷 `1904, 2. Aufl. 1911`，编者 Benno Erdmann：[官方卷次](https://kant.bbaw.de/de/akademieausgabe/werke)。

**结果：** 先前的 `AA-1910-IA` 不再只是一份模糊1910馆藏，而是有**另一个机构对同一数字对象明确判作1911版**的证据。应把线索状态调整为 `LIKELY_AAIII_1911 / CONFLICTING_1910_ARCHIVE_METADATA / TITLEPAGE_UNVIEWED`。这是**优先级与身份假说的强化**，不是已经目视纸面印年。1911年的616书页与Archive 620幅扫描的差异也**不能**自动解释成特定4页封面/护页：没有扫描序列和物理页映射。

### V.2 版本学上的新界线：预期正文未作修改，不等于重排时绝无错字

BBAW[学院版综览](https://kant.bbaw.de/de/akademieausgabe) 记载各卷第二次印行中**只有第VI卷正文经过变动**，而[曼彻斯特大学学者Steve Naragon的《学院版概览》](https://users.manchester.edu/Facstaff/SSNaragon/Kant/Helps/AcadEd.htm)指出二版排字重新设置，部分重排产生原先没有的错误（重排出版引入差错，而非文本有意修订）。

这两份判断的合理区别是：
1. `AUTHORIAL_OR_EDITORIAL_INTENDED_TEXT_CHANGE`：AA III 1911 不是一次有意全面改写正文的康德1787新作者版。
2. `COMPOSITOR_OR_PROOFREADING_DIFFERENCE`：1904与1911即使标同一学院版页/行，也仍可能存在由于重新排印造成的字符差异。

**正因为如此**，若先取得1911本AA III193某字 `muß`，依然不能宣称已目视1904纸面同字，或反推1787原印。对这次`mu`/`muß`事项，最有价值的是将1904与1911**两个具体印本分别立案**，而不是用“应当相同”消除一项尚未看到的差异。

### V.3 本轮具体的图像与访问实测

- [Commons 1904卷](https://commons.wikimedia.org/wiki/File:Immanuel_Kant%27s_gesammelte_Schriften._Band_3..pdf)的**第1份PDF页缩略预览图**已通过馆方页面的实际图像链接打开；可辨标题「Band III」、柏林Georg Reimer及「1904」。该源的PDF整卷含601页，约11.02MB。
- **直接PDF**仍因网页读取器的**大小上限**拒绝；本地运行环境对外部网站的DNS连接失败。试图直接调用较后段的缩略页URL或Commons `?page=210` / `?page=230` 接口无法取得可视页面。**故1904纸面印页193并未得到图像级核对，不能以第1页缩略图替代正文验收。**
- 通过[Google Books新增馆藏记录](https://books.google.com/books/about/Kant_s_gesammelte_Schriften.html?id=j4tLbMZu_TYC)又定位一份**1904印次的独立实物来源**，数据库给出`Original from Austrian National Library`、`Digitized Sep 10, 2026`、`594 pages`。其`594`接近学院版正文页数而不同于Commons`601`份扫描，**尚未建立两者具体页序映射**；不能因为2026年新扫描就声称这次实际看到了对应纸页。
- 点击[Commons原始完整PDF链接](https://commons.wikimedia.org/wiki/File:Immanuel_Kant%27s_gesammelte_Schriften._Band_3..pdf)时，读取接口返回11,554,406字节超出上限；这只是**当前渠道的技术限制**，而不是文件不存在或原书遗失。
- 浏览器扩展访问通道本次不可用（需要用户从已连接扩展的浏览器上下文发起）；不能冒称已借助浏览器完成网页按键操作。

### V.4 本轮能升级的证据分级

| 对象 | 新等级 | 仍需真实补齐 |
|---|---|---|
| Princeton / Theological Commons 1911 | `SECOND_INSTITUTION_ID_MATCHED_CATALOGUE_1911` | 本体题名页的可辨年份 |
| IA kantsgesammeltes03imma | `SAME_ITEM_CONFLICT_1910_1911` | 纸面1904/1911与印刷193页 |
| 1904 Commons | `1904_TITLE_IMAGE_VISUALLY_SEEN`；`PRINT_193_UNREAD` | 纸面印页193清晰图 |
| Austrian National Library/Google 1904 | `1904_INDEPENDENT_PHYSICAL_CATALOGUE` | 相同印页的可核见图、扫描页序 |
| AA III193 Bonner `mu` | `DIGITAL_LINE_ANOMALY_NOT_PRINT_VERIFIED` | 1904纸面可视字形 `mu`/`muß` |
| 1787二版B279 | `ORIGINAL_PRINT_BODY_UNSEEN` | 1787 Hartknoch 真实页图 |

**审查裁决**：本轮确实新增一条可复查的跨机构同ID馆藏年款冲突，以及一份2026年新公开的1904实物扫描书目。这些事实提高印次追索的准确性，**不**关闭 Issue #53、不改变D65观点，也不允许把任何电子文本当作1787原印阅读完成。下一步严格以 **AA III1904 印页193** / **AA III1911 印页193（先验题名页）** / **1787 B279印页** 的真图像为升级条件。PR#55仍Draft，不触发Actions/CI。
