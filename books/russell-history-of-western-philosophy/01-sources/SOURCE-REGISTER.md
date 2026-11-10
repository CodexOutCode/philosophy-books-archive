# 可核来源登记 v0.1

标记：`METADATA` 只查到书目/目录；`ABSTRACT` 只查到摘要；`FULL-READ` 逐段核过并记录范围；`CANDIDATE` 尚未核读。

| ID | 类型 | 来源 | 当前读取范围 | 可信用途与限制 |
|---|---|---|---|---|
| S01 | 出版社 | Simon & Schuster, *History of Western Philosophy*，https://www.simonandschuster.com/books/History-of-Western-Philosophy/Bertrand-Russell/9780671201586 | METADATA | 1945 首刊与章数等宣传信息；**非原文对读** |
| S02 | 图书馆 | Open Library 1945 Simon & Schuster 记录，https://openlibrary.org/books/OL58871315M/A_History_of_Western_Philosophy | METADATA | 版次、馆藏、可读模式随时间变化；记录访问条件 |
| S03 | 图书馆 | National Library of Ireland 1946 Allen & Unwin 记录，https://catalogue.nli.ie/Record/vtls000459004/StaffViewMARC | METADATA | 英版出版与物理页数，不推断具体异文 |
| S04 | 出版社 | Routledge 当前版目录，https://www.routledge.com/A-History-of-Western-Philosophy/Bertrand-Russell/p/book/9780415325059 | METADATA | 三书七部结构与现代版，市场描述不等学术评价 |
| S05 | 书目 | Google Books 1945 书目，https://books.google.com/books/about/A_History_of_Western_Philosophy_and_Its.html?id=QcayAAAAIAAJ | METADATA | 核长副标题及美版目录线索，OCR/页标仍须图核 |
| S06 | 研究文章 | Russell Wahl, “The Reception of Russell's *A History of Western Philosophy*”, *Russell: the Journal of Bertrand Russell Studies*，https://mulpress.mcmaster.ca/russelljournal/article/download/4069/4493/11384 | ABSTRACT/CANDIDATE | 有意辨别好评与批评；未逐页核证文中综述 |
| S07 | 研究文章 | 论文：'From the History of Western Philosophy to entangled histories of philosophy: the Contribution of Ben Kies'，https://www.tandfonline.com/doi/full/10.1080/09608788.2023.2188898 | ABSTRACT/CANDIDATE | “西方”框架的编史学问题；其评价本身仍须检验 |
| S08 | 书评 | George H. Sabine, *American Historical Review* 51(3) (1946), pp.485–486, https://doi.org/10.1086/ahr/51.3.485 | METADATA | 作为当代接受史起点；未核读付费正文，不传作者主张 |
| S09 | 评述 | Anthony Gottlieb, “Bertrand Russell as a Historian of Philosophy”候选导言，https://www.anthonygottlieb.com/uploads/2/2/8/8/22884142/bertrand_russell_as_a_historian_of_philosophy_-_gottlieb.pdf | CANDIDATE | Russell 哲学史家定位；需核文本版本/出处与全篇 |
| S10 | 法务 | U.S. Copyright Office, duration FAQ, https://www.copyright.gov/help/faq/faq-duration.html | METADATA | 一般版权说明；不自动推断此书最终法律归属 |
| M01 | 方法继承 | `Urizums/edit-Philosophy-book-adaptation/books/le-bon-1895/00-control/CHARTER.md` | FULL-READ | 论证分层、审计、边界；不是关于罗素的事实来源 |
| M02 | 方法继承 | 同库 `03-comparisons/METHODS-AND-CONTRIBUTIONS.md` | FULL-READ | 有保留地批判作者且保存贡献；不能照搬经验验证方法 |
| M03 | 方法继承 | 同库 `05-audit/REVIEW-INTEGRATION.md` | FULL-READ | 独立审核、原文/图/MD 一致性、本地与远端进度分离 |

> 关于 S06–S09：接下来需要逐项核查出版时间、原文具体位置、作者/编辑身份、可实际访问正文。当前不以候选论文论点给 Russell 定罪。每次升级读取级别需同时记录可读页码/网页具体段及反证范围。

## R01 已有实读增量（2026-10-28）

- **S11**：在线第四印次自标转录，前言/导论已进行段落级初读；不是第一印次实页对校。
- **S12**：2009 网络转载的另一套序言；版次未知，差异仅记为网页转录观察。
- **S13**：Stanford Encyclopedia Russell 条目的 1961 revised edition 书目节点，非异文证据。
- **S14/S09**：Gottlieb 作者网站公开的 2008 文章已阅读；独立解释仍须双向核证。
- **S15**：Russell 版本书目索引的搜索片段，可作为取得原文的候选清单。

详见 [原典序言待核对照](R01-PREFACE-COLLATION-OPEN.md) 和 [R01 访问日志](../05-audit/R01-ACCESS-LOG.md)。

## R03 新增研究用来源 S24–S35（2026-10-28）

- **S24** 是 Russell《康德》章在线**再排版**文本；其PDF存在明显 PDFCROWD 标识，已目视部分页。自带印页标签不足以验证原印版，只有定位用途。
- **S25–S27、S32–S33**：BBAW 1781/1787 原版目录与部分第一手原文文本，分别用于版次、概念和书目核对；未实际完成每个A/B页图比对。
- **S28–S31**：SEP 康德、数学、伦理与直观学术解释；解释争议需继续对读，不是原作者证据。
- **S34–S35**：Cambridge 论文可见节和 Oxford 章节摘要，只准按开放可见范围使用，不能冒充整篇已精读。

完整字段、实际读到的范围与“不支持内容”记录见 [source_cards.json](source_cards.json) 和 [R03访问日志](../05-audit/R03-ACCESS-LOG.md)。

## R03 断点优化增量：S36–S41（2026-10-28）

- **S36**：Project Gutenberg 英译《永久和平论》，第一正式条款、政体/民主/共和与代表制段落已读；非1795德文原印本。
- **S37**：Stanford Encyclopedia of Philosophy 2026夏季存档，Kant政治哲学的主权形式/统治形式分类已读；属学术诠释，不替代康德原典。
- **S38**：Project Gutenberg 英译《实践理性批判》纯实践理性设准第VI节已读；非AA原印影印。
- **S39**：SEP Kant 主条目最高善及道德设准部分已读，确认“理论不能证明”与“实践理由”的区分。
- **S40**：SEP Kant判断理论条目判断形式表（A70/B95）已读，辅助检验罗素 syllogism 用词。
- **S41**：BBAW/Kant Digital 原著目录的 1785、1788、1797 出版年逐项核过；未核罗素第一印次。

来源登记只记录实际阅读范围，不把索引、网页转录、学者释义自动提升为原版影印。

## R05-A：末章逻辑分析、自证与回头校读（2026-10-28）

S49：Russell 第三卷末章 HTML 转录，实际读过该章但**非 1945 实页**。S50：《On Denoting》1905 网络转录。S51：SEP Descriptions §§2–3。S52：SEP Logical Atomism §§1–3。S53：SEP Russell Paradox，2026夏季版。S54：SEP Infinity §3.3.2。S55：SEP Analytic/Synthetic §3.2。S56：SEP Russell §§2/4。S57：2026 Oxford Handbook 仅**摘要**。具体网址/阅读范围/不支持的断言见 [source_cards.json](source_cards.json) 与 [R05 ACCESS LOG](../05-audit/R05-ACCESS-LOG.md)。

仅记原典转录/学术诠释不同证据级别，全文出版物、整书页图和所谓已独立审核均未获得。

## R05-B：亚里士多德与罗素逻辑（2026-10-28）

S58/S59 为 Russell《Aristotle's Logic》网络转录；S60 是亚里士多德《前分析篇》I.1–7 Jenkinson 英译；S61 为 SEP《Aristotle's Logic》选节；S62 是 Russell 1914 方法讲座的公开转录。访问级别及尚未取得希腊/原印/真正逻辑接受史材料，见 [R05B日志](../05-audit/R05B-ACCESS-LOG.md)。研究初稿不能代替双原典独立学术核验。

## R05-C 新增S63–S75（2026-10-29）

S63《后分析篇》II.19希腊编辑本/英译已读；S64 Diogenes晚出证词；S65–S67专业史学；S68 Peano1889只见原版节录；S69 Frege1879只核原书馆藏**目录**；S70专业解释；S71作者1959回忆；S72/S73 SEP技术史/年表；S74 Oxford仅摘要；S75数学版本参考。详见[证据日志](../05-audit/R05C-ACCESS-LOG.md)和[source_cards.json](source_cards.json)。

## R06-A：中世纪伊斯兰/犹太思想（2026-10-29）

S76：Russell B2/P2/Ch X 的**网页转录**，明确对应本卷第10章及419–427候选页，非1945初印影印。S77：SEP《亚里士多德神学》与al-Kindi圈子/译者；S78–S79：SEP伊本·西那/Ilahiyyat I.5–7（**不是实际读过原阿拉伯文**）；S80：SEP安萨里证明标准与因果；S81：Averroes《决定性论说》**1921旧英语译文本**选段；S82：Maimonides《迷途指津》I.58 Sefaria英语/希伯来文译文；S83–S84：迈蒙尼德研究与伊斯兰思想影响；S85–S87：中世纪之后持续阿拉伯—波斯哲学的专业解释（没有原作逐页核）。

[S76–S87机器卡](source_cards.json)｜[访问边界](../05-audit/R06-ACCESS-LOG.md)｜[证据分层](../03-comparisons/R06-WITNESS-LAYERS.md)。该批纠正‘完全没写伊斯兰哲学’的指控，但也记录‘纯传译、没有原创理论’的过强断言及反例。

## R06-B 安萨里第17论的旧英译直读（2026-10-29）

S88：Kamali1963英译 Problem XVII 指定段（伴随/必然、两种回答）实际阅读；S89：BYU对新英阿版及旧译的评论；S90：芝加哥大学出版社相关目录。**未校阿拉伯原文或Marmura现代英阿正文**。详见[访问日志](../05-audit/R06B-ACCESS-LOG.md)。

## R06-C：Ibn Sina《治愈之书》阿语原典选页（2026-10-29）

S91–S96后世编辑阿文I.5 p39/p41、I.6 p49–51、I.7 p56；S97 SEP 2026新版；S98《指示与提醒》不同著作原文；S99《治愈之书》另一编辑本页37；S100其**逻辑卷**而非同篇。版本/阅读/证据不能互冒，详情[访问日志](../05-audit/R06C-ACCESS-LOG.md)。

## R07-A：原始接受史书评与元数据分层（2026-10-29）

S101是1947 Isaiah Berlin《Mind》评论的**第三方长篇文字转录**实际选段阅读；S102牛津官方目录核期/作者/页码；S103不同短节本仅目录；S104 Sabine1946 AHR、S105 Janzen1946 APSR、S106 Roberts1948 Isis仅元数据；S107/S108 Willis2024只摘要；S109 Wahl2026仅索引摘要，直接下载拒访；S110 Routledge只摘柏林赞语。**尚不能宣“所有评论者观点都已审查”**。参见[R07访问日志](../05-audit/R07-ACCESS-LOG.md)。

## R07-B：第二位早期评论家Broad全文文本层与Popper广播节录（2026-10-29）

**S111**：C. D. Broad《Philosophy》22(83),1947,256–264九页扫描可读全文文本；**截图受重定向阻碍，页图未目视完全校对**。S112 Cambridge 官方期刊元数据；S113 Karl Popper1947广播于1992英译的**索引节录**；S114 1992期刊记录，非实读全稿；S115 Waseda评论清单（目录）。S09 Gottlieb2008作者网站全文HTML已读且继续作为现代研究对照。

[R07-B具体访问边界](../05-audit/R07B-ACCESS-LOG.md)｜[R07-B源层级矩阵](../03-comparisons/R07B-BROAD-RECEPTION-CROSSWALK.md)。这批已突破“只有Berlin一个当代评论”的瓶颈，但无法把Popper开头或其他只读书目的人物意见当完整全文。

## R01-B：编史方法的跨章“因果桥梁”实证（2026-10-29）

S119 前言选段、S120 Sparta/Plato相邻两章、S121教会改革/安瑟伦、S122阿拉伯—拉丁传播章，均来自 [S11网络文本](https://studylib.net/doc/26033720/history-of-western-philosophy) 的**同一第三方转录见证分段**（S122与S76还同样覆盖罗素伊斯兰文化章），不是4份独立印本校勘或四次相互证实。具体页段和不支持的强断言见[访问日志](../05-audit/R01B-ACCESS-LOG.md)。本轮R01-B八卡用研究原句的章节内跨章接力，不把历史材料同列当作已证明因果。

## R01-C：笛卡尔/洛克/马克思跨三近代章对读（2026-10-29）

**S123–S125**：Russell第三卷近代哲学第三方HTML分章阅读（笛卡尔BookIII-I-IX；洛克BookIII-I-XIV；马克思BookIII-II-XXVII）。这三卡是**同一网上现代卷转载**，页面书目混写1961/reprint1984与1945 Fourth Printing，**不是相互独立的印本**。S126/S127笛卡尔《方法谈》VI/IV为1853年英译（Galileo为译者脚注）；S128洛克《政府论》二论1824重印英文；S129 SEP洛克传记支持约1681成书、1689出版；S130政治哲学研究；S131马克思1845原稿系2002英译，S132恩格斯1888整理本后世英译；S133 Russell1920其他著作的唯物史观评论。

[版本和年份说明](../03-comparisons/R01C-CHRONOLOGY-PROVENANCE.md)｜[访问日志](../05-audit/R01C-ACCESS-LOG.md)｜[九题正文](../02-annotations/R01-modern.md)。所有来源需保持**原版/当代英译/二手年谱**分层。

## R01-D：两份原语编辑文本直接对读（2026-10-29）

S134 笛卡尔1637《方法谈》第六部分的**Victor Cousin 1824法文编辑本**（不是1637一印）；S135 马克思1845《费尔巴哈提纲》的**德文原稿形式、依据1932/MEW1978的网页转录**（不是1845手稿影像）。[访问级别](../05-audit/R01D-ACCESS-LOG.md)。前者直接证明被审查的物理学观点在作者相关法文句里未指名Galileo、另有公共实验合作理想；后者第三/六/十一条讨论环境被改变、社会关系与实践。

## R01-E：洛克《政府论两篇》写作／出版／革命影响的分层纠错（2026-10-30）

**S136** Russell两章可检PDF文字（Ch XII 'licensed' 1689；Ch XIV 'wrote' 1689–90），PDF截图尝试**超时**，未核1945初印。**S137** Locke序言经1763/64编辑本，支持1689出版时的威廉政治辩护但不是首印。**S138** Mark Goldie2026新研究**仅论文摘要**，明确不能以早期写作掩盖出版意图；**S139** Tyrrell2025仅搜索摘录；**S140** SEP；**S141** Cambridge Springborg摘要（1681–83成书/1689发行/1690题名）；**S142** Tarlton1985摘要/摘录；**S143** Wootton1992摘要（反对全盘社会激进化）；**S144** IEP对Laslett/Ashcraft成书时间差异的二级介绍。详见[七卡正文](../02-annotations/R01-locke-chronology.md)、[时间轴](../03-comparisons/R01E-LOCKE-WITNESS-TIMELINE.md)、[审计](../05-audit/R01E-ACCESS-LOG.md)。

## R01-F：洛克《第一篇》§124与Tyrrell1681原书书目回证（2026-10-30）

S145《政府论·第一篇》I §124（1824英文编本网络原典）**实际读到**《Patriarcha non Monarcha》的明确署题与苏格兰王位继承例；S146英国图书馆原件的Google Books 1681原书书目/索引（没有查看原书页图）；S147 Waldmann2025剑桥大学机构仓库**摘要及开放稿记录**，文件下载超时（非全文已读）；S148《第二篇》II §124（财产保障）作为防误引对照。详见[R01-F正文](../02-annotations/R01-tyrrell.md)和[来源审计](../05-audit/R01F-ACCESS-LOG.md)。

## R01-G：2025 Waldmann 论文接受稿文本层的真正增量（2026-10-30）

**S149** Cambridge 2025 Waldmann作者接受稿73页PDF**可提取文本选读**，原先S147只看摘要，现在追加实读但PDF第0/37/42页截图超时，**未能目视验页**；S152期刊正式版同一论文的搜索索引，不能当独立第二篇；S150 Tyrrell1681年原印扫描PDF**只有搜索索引摘录**，直接打开502/环境DNS失败（未读连续原书）；S151 Locke第二篇II§§25–28经1824编辑文本**实际读到**。涉及购书账、共同手稿背面、劳动财产相似、L帖排印及116/260页书目冲突。详见 [R01-G正文](../02-annotations/R01-waldmann.md)、[文献学矩阵](../03-comparisons/R01G-PRINT-SIGNATURE-CROSSWALK.md)、[访问日志](../05-audit/R01G-ACCESS-LOG.md)。

## R01-H：1681 Tyrrell书目与1690 Locke初版转录的可核证据升级（2026-10-30）

S153 Folger官方1681原书书目（ESTC R12162）和 S154 Grub Street重复原同一著录可核非连续印页：`[8],136,97–160,209–260,[4]p`，并非两本独立物理书校勘。S155 David M Hart 2023整理的1681原著HTML**搜索引擎可见段落**与页码说明，直接打开502；S159 1681扫描PDF**只索引可检**、直开超时，未图像核K4v/L1r。S156 EEBO-TCP A48901 1690首印据本TEI**已直接读取**Book II §§25–31；S157 Res Publica同源展示且有编辑版本说明，**不是第二独立文本证据**；S158 UIUC 1690首版原书扫描集馆藏入口但未读目标页图。Google Books S146“116页”仍与Folger目录口径不符，无法断言其原因。参见[R01-H八题](../02-annotations/R01-first-print.md)、[书目推算账](../03-comparisons/R01H-PAGINATION-LEDGER.json)和[访问日志](../05-audit/R01H-ACCESS-LOG.md)。

## R01-I：货币/产权条件与1690—1764《第二篇》§50异文（2026-10-31）

**S160**：OLL Thomas Hollis 编本（1764）在线文本《第二篇》V§50和版本/编者资料已经实读；不同于**S157**（以EEBO-TCP S156初印转录为底本）的§50，1764版明确用 *tacit and voluntary consent* 并另起一层说明自然状态货币约定和政府内实定法。该异文目前是**不同出版层级的网上转录对照**，不是原印图文校勘；不能推断首次何时出现或由Locke亲自修改。S157另扩读§§27–50；S130 SEP财产权解释存在Macpherson/Tully/Waldron竞争，不能把一种诠释冒称学界共识。原创中文分析见[六卡](../02-annotations/R01-money-property.md)、[版本对照](../03-comparisons/R01I-1690-1764-PROPERTY-CROSSWALK.md)、[新访问日志](../05-audit/R01I-ACCESS-LOG.md)。Tyrrell1681 K4v/L1r、Locke1690§50和Hollis1764§50的**纸页影像均未完成独立目视**。

## R01-J：在世印次、后世校勘与作者终稿争论（2026-10-31）

- **S161** David M Hart 1690印本依据的**再排版PDF**第50节与原印页标[269]文本直接读到；PDF截图请求超时，**未见1690纸页影像**；与S157同版源系，不独立。
- **S162** Peter Laslett《政府论两篇》Cambridge校本公开PDF**导论选页**（实际核印页8、11截图），确认1690首印的两个状态（其中一个缺§21）、1694/1698在世版订正、1713和1764文本史；未读到该校本II§50全文异文表。
- **S163** Christ's College官方2018文献展览网页记录洛克/Coste批注本、Hollis赠书及“作者最后意见”问题；没有本批§50实物图。
- **S164** Delphine Soulard 2015《Historical Journal》**仅论文摘要与部分书目注释**：指出Christ's copy三层更正并质疑Laslett以其代表最终作者定稿的解释；**没有付费全文**。
- **S165** CiNii/Tokyo University法学部1694第二订正版**馆藏元数据**（ESTC R867/Wing L2767），未读§50。
- **S166** NYPL 1698第三印本**数字馆藏条目/元数据**，未亲读§50影像。

**纠偏**：1690据本§50**已经**提到社会之外与政府内法律规则的区别，1764不是概念初创；而1690首印具有两个state，不可把S157文本的§21缺号泛化为所有首印。详见[增量纠偏](../05-audit/R01J-CORRECTIONS.md)、[完整六卡](../02-annotations/R01-revision-lineage.md)、[版次矩阵](../03-comparisons/R01J-EDITION-LINEAGE-MATRIX.md)；所有原印§50影页仍无成功目视记录。

## R01-K: verified access scope, not original scan collation (2026-10-31)

**S164** now additionally includes publisher-public notes 19,79,80 (1690 II§50 pp268–269); main article remains access-limited.
**S167** marks later-edition §50 within an edited 1690 transcription; **S168/S172** locate different 1698 access routes, with Cervantes property chapter pp184–202.
**S169** identifies a 1764 public-domain JCB scanned PDF but web size and container download prevented the target page check.
**S170** records one UIUC 1690 copy with last actual pp465–467 wrongly printed 269–271, colliding with the original §50 pp268–269 printed label.
**S171** is only a Fourth Printing text reflow of Russell, visually sampled cover and chapter TOC, NOT the original 1945 first printing.
All exact access limits and next steps: [R01-K cards](../02-annotations/R01-k-witness.md), [access log](../05-audit/R01K-ACCESS-LOG.md).
## R01-L：罗素原章实读 + 英法启蒙传播/政治接受之竞争证据（2026-10-31）

- **S171（升级，非新增独立印次）**：PDFCROWD数字转排的Russell Fourth Printing已直接阅读III.XII印页596–603/XIV617–640/XV641–646的相关正文，并**目视**该PDF的p407（章XIV开头617）、p417（632）、p422（639–640）、p423（641–642）等；可核具体内容，**绝非1945初印实体页**。
- **S173**：Russell第三卷第XII章2005 Jeffrey Ketland手工转录/2018网页转载，补核双向因果纲领；非第二个纸本。
- **S174/S175**：Goldie2026 Oxford章节**摘要**/Tarlton1985 Cambridge期刊**extract**，具体提出早期写作动机与1689出版解释不能相互替代，均未取得正文全文。
- **S176/S177**：Knights2011 Warwick学院库**摘要**论1690年代政治活动及学界重新评价；Thompson1976论文仅出版书目及开放开头，不能宣称两篇全文读完。
- **S178/S182**：Voltaire Foundation的学术校本版次说明与Ross Hutchinson的1991书目，定位1733英/1734法文本、Locke题材和多语言传播通道；未读整套校本或专著。
- **S179**：Edelstein/Kassabova2018 Cambridge共享论文的摘要与开头，提出‘Voltaire仰慕英国’的书信数据反问，未完整重做其证据。
- **S180**：Locke《第二篇》§119/§§142–149**实际阅读**基于1824后出编辑文本，明确lev/exec/federative分职与人民保留撤立法权，**不是1690原印**。
- **S181**：美国CRS分权思想史综述，补充Locke与Montesquieu在美国三权中各自位置；非原制宪会议一手档案。

[研究十卡](../02-annotations/R01-l-historiography.md) · [本批审计](../05-audit/R01L-ACCESS-LOG.md)。此轮所有卡仍provisional，未读1945原印图。
## R01-M：Voltaire英法文本、早期公开反驳及Madison/Jefferson传播一手证词（2026-10-31）

- **S183/S184/S185**：1733英语《英国书简》Wikisource第IX政府、X贸易、XIII《论洛克》**逐封直接读到**；全部为同一1733出版物网络转录，不是三份独立早期印本。XIII侧重灵魂、经验与认识论，IX/X讨论政制与贸易，不能跨主旨直接引用当政治《政府论》证明。
- **S186**：**1879 Garnier**编辑版法文Lettre XIII已直读，**不得当1734原本**；**S187** Oxford Voltaire Foundation2020校本描述“受审查删去的激进洛克信/1736扩写”，**没有手稿全文**。
- **S188**：CiNii/Nagoya**1733英文印本馆藏书目**，翻译者John Lockman、ESTC T137614；**S189** BnF原1734法文目录，标阿姆斯特丹但由Rouen Jore印行，**无原始页影验收**。
- **S177（升级）**：1976 Thompson论文经vLex网页可见**初段与局部脚注OCR**，点名1703 Leslie/1705匿名《论政府》公开驳文、指出初始Whig权威形成缓慢；**整篇pp184–191未读**。
- **S190**：Folger 1703 Leslie *The New Association* Part II馆藏/ESTC T73020；Folger直开403。**S191**：Mark Goldie《洛克政治思想的接受史》Routledge文集目录检索列1705 Leslie与匿名批判，**未读原书、全文出版社403**。
- **S152（补充）**：Waldmann2025出版社**搜索引擎可见Tyrrell 1689–1690信件引证**，private first reader有事实线索但期刊原页403；不是全文实读。
- **S192/S193**：1788年Madison《联邦党人》第47、48、51篇**网页转录的原作者文字实读**，第47篇点名Montesquieu、48/51谈制衡；不是1788报纸纸页图。
- **S194**：NPS转载Jefferson致Henry Lee 1825书信摘录实际读到，多作者并列及否认单一抄袭；**不是1776同年写作材料**。

更多详见[R01-M记录](../05-audit/R01M-ACCESS-LOG.md)。
## R01-N（2026-10-31）匿名1705反洛克全文实读、Montesquieu XI.6与1787制宪会议

- **S195（重大升级）**：匿名1705 *An Essay Upon Government*有Jonah Bennett现代整理**全文HTML实读**，指名Locke三命题与圣经谱系、继承、同意及英国宪政。编辑承认EEBO原始OCR修正与希腊语占位、原Michigan链接403；不是原印影页。
- **S196/S197**：Grub Street目录核ESTC T94344；Locke《政府论·第一篇》**1824后编转录实读**§§16–17/31/47，与1705实质逐条对答。
- **S198/S199**：Cambridge专业书目核Charles Leslie1703《New Association》Part II之3月25日补编；NLI搜索结果为Leslie1705第二版馆藏，本轮无二者原书页，因此不得把1705匿名本当Leslie。
- **S200**：1772 Nourse法语《论法的精神》XI.6**直接通读**，审判权应由按需组成民众短期机构实行，不等于美国常设联邦司法机关。S201是1748 Geneva Barrillot第一印大PDF**目录**，未读该页图。
- **S202**：ENS Lyon2012版刻史**3页PDF文本可得**，区分1748 Geneva原印和1749 Paris易混再版；PDF第2数字页截图超时，不能称视觉验页。
- **S203/S204**：1787-07-21 Madison会议笔记ConSource**直接全文读过当日议案段与表决**，司法+行政共同复议3赞成/4反对/2分歧没有通过；6月4日第二编辑转录仅选读。没有亲核Madison LOC手迹原件。

完成九张研究卡：[正文](../02-annotations/R01-n-argument.md)、[证据矩阵](../03-comparisons/R01N-PRIMARY-ARGUMENT-CROSSWALK.md)、[访问账](../05-audit/R01N-ACCESS-LOG.md)。均`provisional`。
## R01-O｜1900 Russell作者自述与1947 Berlin/Broad书评跨时段对读（2026-10-31）

- **S205** Oxford/Wolfson Isaac Berlin **1947 Mind长评官方21页现代重新排字完整文本**（2012发布），本次读完其具体争点，PDF图页1、10、19、20**实际screen目视成功**；不是1947期刊摄影，不等于S101博客另一位评论人。内容包括背景—理论衔接、Kant先验演绎、法国社会主义思想家篇幅、Nietzsche称赞和结尾诚实赞语。
- **S206** 同一人Berlin **British Book News digest**官方3页重新排字PDF完整文字读了（原稿1947，1949选编重印信息），截图`DisabledError`失败。它选强项、省略长评多处细批；不可与长评各算一票。
- **S207** Cambridge出版社《莱布尼茨哲学评述》2013再版公开frontmatter中1900原样排字**序言印页v、vi、vii实际PDF截图对应页4、5、6**。**S209** DiText完整HTML首版序言，含原文摘录附录、引用年份/校译细节；同一Russell序言见证链，不是两篇独立著作。
- **S208** Oxford University Press Russell Wahl (19 Nov2025)章节关于Russell1900与1945方法差异的**公开摘要**，不能宣正文读完。
- 旧**S101、S103**仍作历史读取记录，但新S205官方优先，S103对应digest现已经由S206文本层读到；**S111 Broad**此前九页原刊OCR已读，本批重看pp262–264并再次尝试截图失败，不伪称图像验收。

[R01-O十卡](../02-annotations/R01-o-method-reviews.md) · [比较表](../03-comparisons/R01O-METHOD-REVIEW-CROSSWALK.md) · [访问日志](../05-audit/R01O-ACCESS-LOG.md)。
## R01-P / R07-C：跨柏拉图、康德、阿奎那的定位式原典核验（2026-10-31）

- **S210** Russell网络再排《西方哲学史》PDF：实际查Plato p126–128、Phaedo p141–142、Kant p710–711、Aquinas p459–462转排文字，页图只成功截图p0/88/92/104/318/412等非目标，核心争点原印未视觉认证，PDF含乱码/目录错误。不是S171之外的独立作者印次证据。
- **S211** Plato《巴门尼德篇》希腊语+英译网上校本文字130–135（含对苏格拉底Form参与问题的质询）直接实读；**S212** SEP2026-03-13版本综述不同解释，不判作者最终放弃理念论。
- **S213** 康德《道德形而上学奠基》**德文AA4:422**第15–36行直接读，虚假承诺还钱与一般借钱是不同的maxim，能具体检Russell p710转述；未看1785首印影像。
- **S214** 阿奎那《论世界永恒》Leonine1976据本后出英译完整短文读过，**S215**《神学大全》I q46 a1–2后出英译读过；均能区分信世界有时间开端、理性上可能无始的造物，**不是中世纪拉丁手稿已校**。
- **S216** 新发现G. Watts Cunningham1946《Philosophical Review》55(6):694–698书评正式目录，JSTOR正文/所谓XML仍无可读文本；不得给评论者凭空安立正反观点。Sabine/Janzen/Roberts仍只metadata。

[九卡](../02-annotations/R01-p-triangle.md) · [对照矩阵](../03-comparisons/R01P-PLATO-KANT-AQUINAS-CLAIM-CROSSWALK.md) · [访问日志](../05-audit/R01P-ACCESS-LOG.md)。
## R01-Q 2026-10-31｜Russell跨章逻辑史、阿拉伯哲学原创和传递的双向回审

- **S217**：狄奥根尼·拉尔修VII§§79–81（R.D.Hicks1925 Loeb英译Wikisource）**五种斯多葛不可证式实读**，虽有古代叙述但不是克律西波原稿/Wikisource未连底本扫描。
- **S218**：SEP Strobino2018《伊本·西那逻辑》§§5.1.2/6.7实读，明列五类纯/混合假言三段论、模态推理和科学证明，作者阿语Qiyās IV–VI原页**本批没直接读**。
- **S219**：2025新版SEP《Ibn Rushd》§9.1阿语接受史，实际读具名后继者/争论者与希伯来/拉丁三路区分；条目引Ben Sharīfa39门生统计但本批未亲阅39篇原书。
- **S220**：Cambridge2005阿拉伯哲学原文选集导论**publisher摘要**，支持希腊承袭与原创性并存，但未读xi–xl全文。
- **S221**：Ibn Sina逻辑卷《三段论》**现代阿语编辑者导言p14**对条件/析取推理旧源的争议，**不是伊本西那作者原文**。保留相反解释，不自动判任何人独创全部五式。
- **S222**：Griffel2009 OUP《安萨里哲学神学》第6章论第17论因果理论双解释**仅公开摘要**，不宣读完第147–174页。
- **S223**：UConn2016中世纪后承逻辑简短研究演讲简介，具1285–1341研究高活动时间轴，**非完整讲座或拉丁原著**。
- **旧S65/S66**：SEP古代逻辑、拉丁中世纪后承理论进一步核读；**旧S80/S88**：SEP安萨里§7和安萨里1963 Kamali翻译**作者第4序/Problem XVII指定段实际扩读**。前述中文原创研究在[Q十卡](../02-annotations/R01-q-logic-medieval.md)；全部provisional。
## R01-R（2026-10-31）：第一次把R05/R06关键缺口推进到阿语/拉丁语作者正文

- **S224**：伊本西那《治愈·逻辑·三段论》**真实作者阿语p66**第七章条件推理/定义疑难，网站现代校本转录且有现代校勘标记。**不是**此前只读编者前言S221、**不是**Qiyās IV–VI整章已读。
- **S225**：伊本西那**另一部著作**《拯救之书》阿语pp38–43作者文本连续读过，肯定/否定条件、选言、混合/例外推理，包含奇偶穷尽条件与前件/后件。Wikisource文本可能有机械转录误字且无古稿影像。
- **S226**：Logic Museum根据Hubien1976拉丁校本转录**布里丹《论后承》第一卷§1.3–1.4作者拉丁文**直接读；形式/实质后承、增补隐含前提、`ut nunc`和时间承诺。不是中世纪原稿图。
- **S227**：Biblissima书目具体列Vatican Pal.lat.994十四世纪合抄本folios**140ra–152va**为Buridan《论后承》；海德堡图片Anubis禁止进入，未目视任何原写本。
- **S228**：Aouad/Fouad BenAhmed现代学术文章校订并刊出伊本图姆卢斯《逻辑学入门·诗学》**folio158r-v短段阿文**，解释虚假倒换与诗性比喻、和Ibn Rushd修辞/诗学注释的研究者对读；没有亲自打开伊本鲁世德对应阿语原书或原写本影像。
- **S229**：以色列国家图书馆1916 Palacios《入门》原刊目录，原书没有直接阅读全文，且2006新版单独标记；**S230**圣安德鲁斯大学Stephen Read2014英文《论后承》正式书目，**未读英文译本全文**。

[十卡原语精审](../02-annotations/R01-r-original-language-logic.md)｜[新矩阵](../03-comparisons/R01R-ORIGINAL-LANGUAGE-LOGIC-CROSSWALK.md)｜[负项访问账](../05-audit/R01R-ACCESS-LOG.md)。
## R01-S（2026-10-31）首次独立核 Ibn Rushd《诗学》阿语 vs Ibn Tumlus《诗学》158叶

- **S231**：Graeco-Arabic Studies数字语料库 Ibn Rushd *Talḫīṣ kitāb al-shiʿr* Badawī1953阿语编辑文本**完整网页可检，实读开头、模仿/修辞分界、比喻与文化适配段**。对本数字版本关键词蜂蜜/黄色/狮子/قياس不见；不宣其他原作/1986新校本同样缺。
- **S232**：原S228 Aouad2004论文经Ben Ahmed2020翻译与修订，译者称亲对Escorial阿拉伯手稿649；研究团队本轮**仅读学术公开阿文校订短段**folio158r–v，有黄色蜂蜜/المرار错误二格、非法倒换为第一格、狮子和海洋例。不能冒充项目自身目视手稿。
- **S233**：直接读更早法拉比《诗人术法》Badawī1953阿文原作者简论，诗性模仿/误导与潜在论证；**S234**SEP2023§10提另一法拉比作品《比例》的第二格错误例，不能混到S233。
- **S235**：Aouad/Schoeler2002 *Arabic Sciences and Philosophy* 论文**Cambridge摘要**，全篇未读。
- **S236**：Ibn Rushd《诗学》1986 Butterworth/Haridi阿语编本**仅书目与扫描PDF入口**，未阅实页；**S237** Ibn Tumlus Brill2020阿文完整校本**WorldCat目录**，未读整部；**S238** Ibn Rushd《修辞学》1967阿语校本Indiana IU**馆藏目录**，对应sign-syllogism原书尚未读。

研究正文：[R01-S](../02-annotations/R01-s-poetics-compare.md)；[对照矩阵](../03-comparisons/R01S-AVERROES-TUMLUS-POETICS-CROSSWALK.md)；[访问限制](../05-audit/R01S-ACCESS-LOG.md)。
## R01-T（2026-10-31）｜从S批的《诗学》推进Ibn Rushd《修辞学》本人阿语

- **S239**：Ibn Rushd《修辞学》中篇注释阿文网络转录定向实读：第二/三格`علامة`、严密逻辑中不成推论而修辞能说服，听众因省略大前提而不察潜在假全称，`موضع اللاحق`术语。原站**没披露印版**，不能冒充Aouad2002、Salim1967纸本正文或手稿影页。
- **S240**：Ibn Sina《治愈·诗学》阿文Badawi1953 pp161–198原文指定段（想象、格律、赞贬、诗作错误）；不同于S224 Qiyas p66及S225 Najat其他书。
- **S241**：Greek Language Centre Aristotle《修辞学》Greek I.2 1357a–b原文已读，sign和necessary evidence；**S242**MIT Roberts英文I.2见证同一原著；**S243**SEP现代逻辑解释，仅二手。三者不可计为不同古代思想家。
- R01-S旧S238仍仅1967《修辞》馆藏，旧S232/原S228依然是**学者发表、自己校Escorial649的Ibn Tumlus**文本而非我们亲见手稿。本批R01-T新增研究不倒改R01-S当时的访问事实。

[八卡全文](../02-annotations/R01-t-rhetoric-sign.md) · [矩阵](../03-comparisons/R01T-RHETORIC-SIGN-TRANSMISSION.md) · [访问审计](../05-audit/R01T-ACCESS-LOG.md)。
## R01-U｜尼采1886作者原著与1888手稿来源证据升级（2026-10-31）

- **S244、S245**：Heidelberger Akademie Sommer2016《JGB》评论印页708、709，§251的KGW IX4手稿异文及'政治感染'前框、旧'煽动性'→出刊'可耻'可据**现代专家报告**核；两页属于同一注释作者/同一研究成果，未亲读草稿照片。
- **S246**：Weimar GSA71/30 D23 bl6《Nietzsche contra Wagner》1888作者亲笔付印稿的馆方直接转录、对象著录、1888/1895出版说明；**馆方确有手稿不等于本项目逐字目视**。
- **S247**：Princeton University Press Robert Holub2016《Nietzsche's Jewish Problem》正式JSTOR书目/出版简介及分章简短excerpt；**全书未读**。区分对粗俗反犹政治行动反感与是否有反犹成见。
- **S248**：Basel2025.12《道德谱系学》1887 D20/K11/E40原稿/校样/首印数字工程**仅入口目录与项目说明**，GM I§10手稿a11r–a12r有标；不要宣页图已经看过。
- **S249**：NietzscheSource DFGA正式档案项目说明及遗稿《权力意志》非作者完成著作的文献学提醒；并未看某一遗稿。
- **S250**：Nietzsche1888写作身后发表Ecce homo《为何我是命运》§1 PG德文直接读；不作为1888公开出版的作者定稿影印。
- **S251**：Robert Bernasconi2017 OUP《Nietzsche as a Philosopher of Racialized Breeding》**仅公开章摘要**，提出奴役/殖民/反黑人偏见需独立于对犹太人的评价；不假称章正文全读。
- **旧S43**本批完整德文JGB250–251与§256、257–260追加读取；**旧S111** Broad PDF文字p262再读、`screen`失败，1945 Russell初印仍未核。

[十卡分析](../02-annotations/R01-u-nietzsche-witness.md) | [对照矩阵](../03-comparisons/R01U-NIETZSCHE-POLITICS-EDITIONS-CROSSWALK.md) | [访问负账](../05-audit/R01U-ACCESS-LOG.md)。
## R01-V（2026-10-31）：《道德谱系》一论文§10史学、版本与S191规范书目修复

- **S252** 2019 Andreas Urs Sommer海德堡科学院《道德谱系》批判注释p3、p18直接读：1887年7/17第一篇、7/29两篇、8/28第三篇，不以1888作者‘20天’回忆当完整三篇史实。2019出版社PDF只有标题页截图成功，非1887初印。
- **S253** 同一Sommer2019批判注释pp147/149/150实际读：GM I§10原典来路Dühring和1886 Dostoevsky法文本争议，笔记KGW IX位置，Poellner/Solomon/Bittner专业不同解释**仅由Sommer转述**，不算各自全文已读。
- **S254** Nietzsche《道德谱系》I§7–10现代德文转录直接读：犹太群体归纳、奴隶价值作为ressentiment/外部否定、贵族也可能误认下层；**不是1887初印原页**。
- **S255** Basel大学2025 D20/K11/E40目录、D20 a11r–a12r为I§10的档案定位；**目录可读但具体手稿/校样/首印页图没读**；同此前S248的项目家族。
- **S256** Commons德文C.G.Naumann**1892印本**扫描馆藏元数据，PDF过大未截图。**S257**2022古书商描述1887原版及标题照片，网页PDF可读但screen超限，不能等同本研究已核1887初印页图。
- **S258**出版商Goldie《The Reception of Locke's Politics》Vol2规范ISBN9781003552109（目录包括1705 The Rehearsal/An Essay upon Government）用于**纠正S191曾错误搭配Torre美国启蒙卷二路径**。已原位更新S191.url，旧错误链接留[修复审计](../05-audit/R01V-PROVENANCE-CORRECTIONS.md)。Routledge直接页403，未读原小册子及合集全文。

所有研究卡provisional；不重复把S252/S253当不同学者，把S191/S258当两份反Locke文献。
## R01-W（2026-10-31）｜第三同期评论真实开头与1941–47档案两条新来源链

- **S259** Nature出版方 **Lindsay Birker1947 159:723–724正式书评开头实际可读**，若认可Russell把哲学界在神学与科学间，可条件地称本书重要成就；后续订阅封闭，**partial_review_real_stance**，不是第三份完整评论。
- **S260** 早稻田Russell Research Centre §38核1945–47 Hook/Somerville/Cross/Boas/Ratner/Franciscan分专题及Berlin、Joad等，只可用来定位，不替作者编立场。
- **S261** Stanford Hoover官方Sidney Hook馆藏 Finding Aid：90003 **Box47 Folder18**，1945Nation书评打字稿及后续1945–51通信，**目录已见/原稿未见**，PDF文本read、截图502；**S262** McMaster RA3 1832 Box16.81 1941–42 Barnes学生讲课笔记，书前身，**馆方允许复制但此次未索取或收到**。
- **S263** 1946 John Somerville `Philosophy of Science 13(1):67–71` JSTOR书目（Waseda误记67–70），**正文JS限制**；**S264** Felix Kaufmann1947 PPR7(3)461–466 JSTOR目录；**S265** Giulio Muratore1946 Science&Society10(2)219–223 SAGE；**S266** George Boas1947 JHI8(1)117–123 DOI10.2307/2707445，均metadata-only。

必须在计数时保持：Berlin/S205、Broad/S111是2位已读全篇评论家，Birker/S259为第三位仅亲读开头，余为期刊档案；R05/R06等全部继续provisional。
## R01-X（2026-10-31）｜Barnes Foundation 1940–41研究过程的本人往来与馆方短引

- **S267–S268**：McMaster BRACERS RA3 1683：1940年12月Russell哲学与欧洲文化发展学期课程提纲`#121553`、Barnes课堂会议`#121552`记推荐Murray《五阶段希腊宗教》与Plutarch《吕库古/亚历山大传》；只读公开馆员摘录，未读原件。
- **S269–S273**：`#121559` Barnes古典书单包括Jowett柏拉图、Bury古希腊史、Murray/诗剧、Oxford Aristotle翻译；`#121561` Russell 1941/01/12确实感谢借到私藏Plato；`#121562`书籍采购程序；`#121564`1941/01/27 Oxford Aristotle四卷缺货；`#121569`Russell 1941/02/25确认额外三卷到手（最重要《形而上学》《伦理学》）。**书单/订购/实得/实际阅读**不是同一主张。
- **S274–S275**：`#121574`短讲摘要不拟出版、预期每周5000词打字；`#121576`附Phaedo摘要及档案说明Barnes Foundation保存大量HWP讲课打字稿。实际稿页本研究**一页也没有看见**，不得伪称讲课文本已对读。
- **S276–S277**：`#121580`Russell五月课程安排亚里士多德及希腊天文学，`#121594`9/24索借《剑桥中世纪史》。讲课计划、实际讲课和对出版文本之影响层级依旧不同。
- **S278**：`#121560`1941/01/10除名Sam Soffer反向指`#121559`，但`#121559`机构显示**1941/10/01**且`#121561`1/12借书又指同一信，内部时间矛盾需馆员/原件确定，不在研究卡擅改。

12张源卡为**12个归属同一BRACERS馆藏群的具体原始文件定位**，绝不等于12个独立历史研究作者。接力见[九卡](../02-annotations/R01-x-barnes-archival-chain.md)、[采购时间轴](../03-comparisons/R01X-BARNES-PRIMARY-ARCHIVAL-CHAIN.md)、[访问/矛盾账](../05-audit/R01X-ACCESS-AND-DATE-AUDIT.md)。
## R01-Y（2026-10-31）｜McMaster九册课堂速记和1945前Russell美学双向原文研究

- **S279** McMaster档案人员Whittle/Blackwell《Russell》n.s.41(2021):179–180正式馆藏增补PDF文本实读：RA3-1832 9册约1061pp 1941/01/02–1942/12/10 Barnes课含书单、讨论，Bob/Sandy London捐；PDF web截图Not Authorized，没看原九册。
- **S262与S279身份矛盾**：在线RA3 1832 Box16.81馆目称`student notes`，2021专业馆员报告称`Barnes’ stenographer`，两者**同一RA3号不得算两个独立课堂见证**，尚不知是否学生兼速记员。
- **S280** Bertrand Russell / Andrew Bone《Social and Moral Aspects of the War》*Russell* 42(1)(2022):52–62 DOI10.15173/russell.v42i1.5212；只读刊物在PhilPapers开放的**编者导言**：1941/03/02特别政治讲演14页两份、并非逐字/作者批准未证；文章/讲演正文仍未全文取得。
- **S281** C Oliver O'Donnell2024开放获取Routledge专章DOI10.4324/9781003380955-5 PDF全文缓存文本可检、读主要pp77–83和相关论证段（截图403）：1941首讲短引属于学者引述不是本人原稿直读；“少美学艺术词”数量为作者报告未独立复算。
- **S282** Russell1917《Mysticism and Logic》Gutenberg作者自己1903《A Free Man's Worship》、1907《The Study of Mathematics》与1917本人前言选段实读：悲剧/抽象/数学美、自承1903伦理主张后来调整；不等于当年1903/1907初印目视。
- **S283** Simon&Schuster官方Russell HWP ChapterI原作者英文摘录实读：希腊文明评价、埃及美索先有文化、命运与自然法则的可能联系；现代网页不是1945第一印实体页。

结论：有数学美/悲剧审美**不等于**完整艺术哲学；美学词低频**不等于**作者无审美观。其余原教材卡和研究总量不变。[新八卡](../02-annotations/R01-y-lecture-aesthetics.md) · [访问审计](../05-audit/R01Y-ACCESS-LOG.md)。
## R02-B（2026-10-31）｜直接柏拉图《政治家篇》与《法律篇》希腊文对照（新增S284–S290）

- **S284** Plato《Statesman/Politicus》Greek+English AdFontes **293a–e、294a–b、299–300e、302e–303b、306–311c实际原作者希腊语数字校本直接读**：知识统治与暴力可能性、300c次优遵法、六类模仿政体排序及织工，仍非古代实物稿照片。
- **S285** Plato《Laws/Nomoi》AdFontes希腊文 BookIV 714–715与BookV739–740文本实际读：官吏法律仆役、全城公益、现实次优分田方案；**S286** Tufts Perseus R.G.Bury1926历史旧译715b–d核英文，不当第二古典见证。
- **S287** 2026-05-15新刊SEP《Plato's Laws》官网多节原文直接读，包含后期相对年代、739a二等政制含义争议与法的伦理目的；**S288 Catherine McKeen2025 Archai**只读正式摘要，打开全文timeout；**S289 Cambridge Companion 2022 Kamtekar/Singpurwalla**只读官方摘要，未读37页全文。
- **S290** UC Press/CDL公开1994专著《Form and Good in Plato's Eleatic Dialogues》中Statesman302b–303b六政体比较选段及邻段**实读**，并非本项目读完整本书。

这一批保留**R02原7 + B8 = 15张provisional**；本轮R01仍**202张**。Russell1945首印和古希腊手抄本均没有视觉核验，见[R02-B八卡](../02-annotations/R02-b-statesman-laws.md)、[审计](../05-audit/R02B-ACCESS-LOG.md)。

## R02-C（2026-10-31）｜罗素柏拉图XIII–XV直接重读＋《法律篇》劝说、有限修法

- **S291** Russell同一第四印次网络转录中**直接读**XIII思想来源/智慧认证与民主、XIV理想国正义与阶层/有限赞同、XV理念论开头文学赏鉴；**与S11相同来源家族**，不是新印本也不是1945首印图像。
- **S292** Tufts Perseus **Bury1926《法律篇》IV719e–723a英文**，免费人医师论理与奴医师命令、立法前言的劝说/强制。与S286同一译本的新区间；同时核 AdFontes S285同一篇希腊语对应行。
- **S293** AdFontes《法律篇》VI769c–772d**希腊文与并列英译**原作者电子文本直接读：补漏、十年经验试行、定稿后近乎一致的高门槛例外修法。与S285同一平台的另一卷，不是第二个古代版本。
- 现代SEP2026 **S287** §6.4夜间议事会权力与修法竞争解释、§6.7立法前言已重读；**Book XII原典完整希腊语没有在本批直接核读**。
- 网上自称1945的PDF经过web打开及页图截图，是带Pdfcrowd重排标志的转排文本，版权1945并不证明1945首印影印，**不得提升版本级别**。

新增R02-C六卡：[正文](../02-annotations/R02-c-law-persuasion-revision.md)｜[原典/罗素矩阵](../03-comparisons/R02C-RUSSELL-PLATO-LAW-MATRIX.md)｜[访问日志](../05-audit/R02C-ACCESS-LOG.md)。R02累积21张全部provisional，R01仍202；新源卡总数293。尚缺首印、Book XII完整原语、独审。本轮仅同一Draft PR#41，不跑CI。

## R02-D（2026-10-31）｜《法律篇》法治现实主义与夜间议事会原语实读

- **S294** `Laws` VII797a–799a AdFontes Greek+English：儿童游戏革新→习俗与法律改变的论证已实读；因果效果未据史实独立证成。
- **S295** IX874e–876a 875a–d Greek+English：假设例外真知者可越法，但**现实人可能在不受监督权力下丢失共同利益**，因此实际法治为次优。这是与Russell XIII智慧鉴定问题直接相关的原作者证据。
- **S296** X908–909 Greek+English：特殊不敬神罪处罚、夜间议事会在羁押中劝诫、特定再犯可死刑；不将处罚裁判职能误归Council。
- **S297** XII960c–969c若干段 Greek+English：Council构成/教育目的、963–967德性与宇宙神学门槛、**968c未定权限**与**969b条件性托付城邦**，保留与IX875和IV715法治限制的张力。
- SEP2026 S287 §6.4直接读其权能和修法的竞争解读，原文字面与学术争论分层登记。**S294–S297同一古代著作、同一数字平台的不同位置，不计为4个独立古典手稿**。

新增[R02-D六卡](../02-annotations/R02-d-nocturnal-council.md)、[对比矩阵](../03-comparisons/R02D-LAWS-COUNCIL-CONFLICT-MATRIX.md)、[实读日志](../05-audit/R02D-ACCESS-LOG.md)。R02累计**27张provisional**，R01仍202，来源卡297；不冒称首印或独立审稿，Draft PR#41继续、不触发Actions/CI。

## R02-E（2026-10-31）｜Morrow—Klosko—Marquez一线争论与2017系统解释：重审、不堆论点卡

- **S298** Glenn Morrow 1960 `Plato's Cretan City`第九章500–518：只看JSTOR可公开的**章首预览**，没有读完全章；Morrow具体学说经SEP2026第6.4节间接引用。
- **S299** George Klosko 1988 `Political Studies`36(1):74–88：官方**摘要**持制度性解释，反对纯非正式；未读15页全文。
- **S300** Klosko 2008 `Political Studies`56(2):456–474：官方**摘要**认为难把近乎固定的法律与议事会归并，可能存在写作构想变更；未读正文。
- **S301** Xavier Marquez 2011 `Political Studies`59(1):188–203：官方摘要反驳Klosko，认为法治容许依经验渐进改良。SSRN 29页作者稿仅元数据可见，直开403，全文**未读**。
- **S302** Klosko 2011 `Political Studies`59(1):204–208正式回应：**纯书目**，没有作者正文或有效摘要，不臆造内容。
- **S303** Harold Graham Parker III **2017年**宾大哲学博士论文《Why Does Plato’s Laws Exist?》正式开放库文字层：实读引论25–31、第六章181–191选段，细论审查官、观察者、制度反馈；PDF screenshot403，**未逐页目视**，2017不是2026年著。
- **S304** IEP `Plato: The Laws`夜间议事会一节公开全文读；独立百科概述，非古代见证。

复核`Laws`希腊/英译旧S293 VI772d、S295 IX875、S297 XII968c/969b及XII951–952；这些精确定位是S285同平台继续使用，不再重复生成独立源卡。**R02保留27张provisional、不增加论点卡**；对全部27条做ID/来源检查，其中九项深一点的定向自审，并非独立审稿。见[讨论文](../02-annotations/R02-e-council-debate-audit.md)、[矩阵](../03-comparisons/R02E-COUNCIL-SCHOLARLY-DEBATE-MATRIX.md)、[逐卡判定](../05-audit/R02E-27-CARD-TRIAGE.json)及[访问日志](../05-audit/R02E-ACCESS-LOG.md)。Draft PR#41继续，不运行Actions/CI。

## R02-F（2026-10-31）｜2008论文开头实文、2011正式勘误、2014/2018完整学术论点节选

- **S300升级**：不新增S300编号、保留旧R02-E访问史；本轮确读Klosko2008的**期刊印页456–457实际正文**，网络转排来自vLex，有`Laws`713c–714a、875a–d、797a–d的论证；其核心校准为**人性的弱点只能说明法治的需要，不自动说明法律应永远不变**。第458–474页没有获取，不可说论文全文已读。
- **S305** `Political Studies`2011 59(2):489正式勘误DOI10.1111/j.1467-9248.2011.00902.x **全页可读**，纠正Klosko2011对Marquez2011的原作者稿页码：204→200、205→194、206→192、207→193与192、208修正Marquez最终书目；这不是对2011双方论文正文的替代。
- **S306** Richard D Parry2014在`International Journal of the Platonic Tradition`对Marquez另一本`A Stranger's Knowledge`的**学术书评印页231–234文字层**可读，重点疑问是若知识退为理想，优秀法律与哲学意见足以治理，真实专家的必要性何在？Brill PDF screenshot403，**没视觉页核**，且不是2011回应Klosko的直接评价。
- **S307** Luke W Hunt `Polis`35(1)(2018)已刊论文之公开PhilArchive作者稿，**只读摘要与结尾pp32–33议事会选段**，把Council研究嵌入美德道德目标；PDF screenshot403，非学术全文目视。
- 新增[R02-F研究正文](../02-annotations/R02-f-law-and-knowledge-evidence-audit.md)、[正式勘误表](../05-audit/R02F-2011-ERRATUM-MAP.json)、[论证矩阵](../03-comparisons/R02F-RULE-OF-LAW-ARGUMENT-TEST.md)及本批访问日志。R02 27卡保持provisional，来源卡304→307；不调用Actions/CI。

## R02-G（2026-10-31）｜全文论文的希腊文勘误：不覆盖另一会话R02-F

- **S308** Verlinsky2016 《The Nocturnal Council in Plato's Laws》，《Philologia Classica》11(2):180–222，官方**43页正式PDF可以阅读**；实读pp180–184、190–197、200–218若干重要段并在web截图抽验**印页180、193、204、217**；不是43页全脚注审完。
- **S309** 柏拉图《法律篇》XII968b–969c公开希腊语电子文本直接读；和旧S297不是**两个独立古希腊手稿**，不冒称古代一印校勘。
- **重要纠错**：旧R02D-C06把968c说成“Council自行立法自定权限”过强，`νομοθετεῖν`的语法主语未明确指Council；应解释为**有待未来立法授权**，其高权限仍需由其它文本争论。对X909法院与Council的后续评价、XII952c–d禁令、IX875神赐知者现实难与逻辑不可能作细分。旧档不静默覆写，见[正式更正](../05-audit/R02G-968C-ERRATA.md)。
- R02 27卡全部provisional，来源307→309，R01不动；不运行Actions/CI。

## R02-H（2026-10-31）｜Gold2022剑桥博士论文真实反方选段、Morrow1960同年书/论文目录修复

- **S310** Solveig Lucia Gold, `Justice, Piety, and Slavery in Plato's Thought`，剑桥古典学PhD **2022年6月**。开放完整PDF可获取，实读摘要/结论p151–154相关段落及第4章“Magnesia’s Expert Laws”选段，**印页p153/p154截图成功核验**；其论证重申法律最高权威、委员会`qua committee`无独立处罚权，靠哲学研究帮助解释和维护法律（并非我们读完80,000字论文）。p153脚注5–7直接**转引Morrow1960书pp507–514**，不能借论文转引冒称读过Morrow本书正文。
- **S311** 同一Glenn R. Morrow在1960年另有 `Archiv für Geschichte der Philosophie 42(3):229–246` 同题期刊论文，DOI10.1515/agph.1960.42.3.229：**只读书目，未读论文正文**。和S298`Plato's Cretan City`书第九章500–518是两个出版物，是否同文未证、不能算两个独立学者。
- 与S308 Verlinsky2016正式长文形成真反方：二人争的是`Council自身有什么法权`与`委员会成员原本任职官员能做什么`、以及968c未来立法的授权链。旧R02G关于`Council自授权`语法过强的更正继续生效。六张重点卡仅同Agent定向复核、全R02仍27张provisional；source总309→311。
- 新增[实读对读正文](../02-annotations/R02-h-gold-morrow-counterreading.md)、[权限矩阵](../03-comparisons/R02H-MORROW-GOLD-VERLINSKY-TEST.md)、[六卡状态账](../05-audit/R02H-TARGETED-REVIEW.json)。不更新其它书或旧历史审计。Draft PR#41，Actions/CI未启用/触发/运行。

## R02-I（2026-10-31）｜Morrow 同书章节公开节录与《法律篇》715d 引文坐标

- **继续使用S298同一专著资料族，不虚增独立作者**：JSTOR 1993再版卷目录公开可见Morrow1960书第IX章 *The Nocturnal Council* pp500–518、第XI章 *The Rule of Law* pp544–572和第XII章 *The Rule of Philosophy* pp573–590，各仅章首短节录；完整章节、脚注与1960第一印**未读**。索引 https://www.jstor.org/stable/j.ctv25wxcpb 。
- **原典坐标纠错**：卷目录第XI章引“法律为官吏主人”句标713d；重新核AdFontes（旧S285同源）希腊语+英语《法律篇》IV**715d**才出现该句，713c–d是克洛诺斯神代人统治。错位究竟来自JSTOR预览或Morrow实体书尚未判定，保留 LOCUS-R02I-01，不改历史审核。
- 旧S300 Klosko2008重新复读vLex可见的印页456–457，不冒称其余458–474页已读；S301 Marquez2011仍只有正式摘要和SSRN作者稿29页的目录信息（直开403），非正文。既有S308、S310原来实读范围保留。
- [R02-I新研究](../02-annotations/R02-i-law-philosophy-authority-audit.md)、[主体权限矩阵](../03-comparisons/R02I-AUTHORITY-LOCUS-MATRIX.md)、[访问日志](../05-audit/R02I-ACCESS-LOG.md)；27张R02卡仍provisional，source_cards总数**311不变**，无新卡、无首次印页或独审。仅同一Draft PR#41，无Actions/CI。

## R02-J（2026-10-31）｜直接原典扩读与既有源卡复用（新增来源卡0）

- 在原S295《法律篇》IX874e–876a实际扩读**875e–876a**：紧随知识者与次优法治之后，明言事实认定须由法庭处理、立法者难穷尽伤害案件所有裁量。不要将法庭混入夜间议事会。
- 旧S297同一篇希腊文与Bury英译原典扩读**XII951c–952d**：晨会议员审核观察者学习/荣誉，952c禁令句是规范命令、并未显式写成会议独立发禁令的表决程序，随后具名**官员与法庭**负责服从/判罪；旧R02G-E02的若干解读须由新R02J-01限缩，不重写历史记录。
- 旧S293 **VI772c–d**例外修法含官员、民众、神谕与反对者权利；旧S297/S309 **XII968c/969b**未来法定权与附条件托付仍并存，不推出议事会自己授权自己。
- 旧S285/S286句子IV**715d**已借 Tufts Bury1926及Horan现代独立英文译本交叉验证，非第二古代手稿；JSTOR Morrow XI开头 **713d** 仍待原印核，别先定罪作者。正式出版商仍只开放Klosko/Marquez摘要；Morrow1960同名论文只元数据，**未取得全文**。
- 新材料见[R02-J正文](../02-annotations/R02-j-procedural-limits-evidence.md)、[权限矩阵](../03-comparisons/R02J-PROCEDURAL-CHAIN.md)、[审计账](../05-audit/R02J-TARGETED-REVIEW.json)、[访问记录](../05-audit/R02J-ACCESS-LOG.md)。27张候选卡全部provisional，来源总数**311不变**；PR #41保持Draft，Actions/CI未运行。

## R02-K（2026-10-31）｜新原典范围，不虚增来源数

- **现有同一AdFontes来源家族再利用**：Plato《法律篇》III691b–d（年轻未受问责统治者风险）、III693d–e（君主/民主两个政体母型之混合）、VI756b–757a（普通βουλή，360名、每财产阶层90位）、VI767b–768c（司法及普通βουλή协商官员人选）、XII945b–946e（官员审查官、全城提名、公示与受审官员申诉）、XII947e–948a（审查官被控告，守法官+现任其他审查者+选任法官组庭）。Greek+Bury英译网页可读 https://adfonteslibrary.org/plato-laws ；电子校本不等于古抄本；原S285/S297等条目仍作为同来源族定位键。
- **原S287 SEP2026** https://plato.stanford.edu/entries/plato-laws/ 新读§4与审查官程序，确认普通360人Council与Dawn Council相互区分；不算一份新独立古代材料或新来源卡。JSTOR1993 Morrow同书第VI章司法、第X章混合政制公开章首可见，未读章体全文，仍沿原S298同书族登记。
- 具体论证见[R02-K研究](../02-annotations/R02-k-magistrate-audit-council-disambiguation.md)、[机构矩阵](../03-comparisons/R02K-INSTITUTION-ACCOUNTABILITY-MATRIX.md)、[访问日志](../05-audit/R02K-ACCESS-LOG.md)、[六卡审计](../05-audit/R02K-TARGETED-REVIEW.json)。**R02仍27张provisional，sources仍311**。Morrow1960纸本、现代论争论文全文和Russell1945原印均未获得；没有独审或Actions/CI。

## R02-L（2026-11-01）｜Russell XⅢ–XIV本人论证重读与《理想国》哲人归城

- **沿用S291/S11 Russell同一第四次印刷网络转录** https://studylib.net/doc/28078972/history-of-western-philosophy ：本轮实读XIII转录-104-至-107-的中后段、XIV -113-至-118-部分连续邻文、XV -119-开头；确认XIII承认多数也会出错、质疑政治智慧选任制度和训练标准；XIV -114-承认若精确治理知识和遵行可靠则柏拉图制有价值，并区分真实能力与用于公利的动机；XIV -115-强预测不应当成已证历史事实，XIV -115-至-118-价值判断难题本身作者未宣解决。**不能当1945美版/1946英版原始印页已校**。
- **旧S18/S19/S20《理想国》家族** https://adfonteslibrary.org/plato-republic 与Tufts Perseus旧译VII519c–521b：哲人依法必须返身为城邦服务，理想执政者不喜权利，提供对权力私利的作者本人伦理回应，但尚不足以外部验证真正政治智慧。
- **旧S285/S297/S287《法律篇》家族** https://adfonteslibrary.org/plato-laws 与 https://plato.stanford.edu/entries/plato-laws/ ：XII945–948官员审查/上诉/审查者自身受审，是对“谁审查有资格者”的具体制度处理，不等于现代司法独立或NC集体拥有所有其他官职权。
- 见[R02-L正文](../02-annotations/R02-l-russell-wisdom-democracy-critique.md)、[八项逻辑/原典交叉](../03-comparisons/R02L-RUSSELL-PLATO-LOGIC-TEST.md)、[访问](../05-audit/R02L-ACCESS-LOG.md)、[六张旧卡定向审计](../05-audit/R02L-TARGETED-REVIEW.json)。**本批不新增来源卡：311不变；R02 27张provisional不变。** 没有实物/古稿或独立学术终审，不使用GitHub Actions/CI。

## R02-M（2026-11-01）｜新增真正开放全文并抽核原刊页图的独立研究

- **S312** D Futter, "Plutarch, Plato and Sparta," *Akroterion*57(2012):35–51，正式期刊开放PDF https://akroterion.journals.ac.za/pub/article/view/130/199 ，全文17页可获取，**本批实读Sections I–IX，PDF页图目视核对原刊35、43、48、49、50页**。核心分层：斯巴达社会／教育制度与柏拉图理想城邦可类比、可能模板化；斯巴达混合政治机关与哲人择优政体不能作形式政府同一；VII高等数学及辩证教育更非斯巴达教法原样传承。**作者明确不确定真实历史因果先后**，别把论文当斯巴达原始档案或一致共识。
- **旧S11/S291** Russell自标第四印网络文本：本批核XII pp93–103现实与神话的区别、XIII pp104–106政治/哲学多源解释、XIV pp113–115对艺术科学衰竭的假设预测；无实体1945第一印。
- **旧S18/S19/S20《理想国》数字古典文本** Book VII522–532、VIII544c与548c、X595–607a/e希腊文+英译：数学课程、斯巴达式政体处于劣等、诗艺禁令下保留颂歌及条件性申辩；不能宣告柏拉图现代科学自由，也不能写完全禁止一切艺术/数学。
- 研究正文[点此](../02-annotations/R02-m-sparta-myth-arts-science-critique.md)、[矩阵](../03-comparisons/R02M-SPARTA-SCIENCE-CAUSAL-TEST.md)、[访读范围](../05-audit/R02M-ACCESS-LOG.md)、[六卡定向复核](../05-audit/R02M-TARGETED-REVIEW.json)。**R02候选仍27张provisional；source_cards 311→312**；未独立学术审读、未原印校勘、不启用/运行/触发Actions/CI。

## R02-N（2026-11-01）｜新增剑桥开放学术著作和原文范围修正

- **S313新**：Elaine Landry，Plato Was Not a Mathematical Platonist，Cambridge Elements in the Philosophy of Mathematics（2023-01-10）DOI10.1017/9781009313797，官方Open Access https://www.cambridge.org/core/elements/plato-was-not-a-mathematical-platonist/2FF89336EF3515936066778687EE383A 。本批实读引言、第2节对竞争学派的部分介绍及第4节涉及528c–531d的主要连续段。Landry主张数学假设/物理模型的解题方法与哲学辩证法区别；Theaetetus导师身份为推测，Burnyeat/Tait/Benson等不同学术解释不因此自动错误。**未读全书所有章/无PDF影页**，不算古典手稿独立见证。
- **旧Russell S11/S291** 同一网络第四印转录 XIV页-114-至-115-，原词almost certainly produce no art or science，保留概率限定及产出含义。
- **旧古典S18/S20** Republic VII528b–e：立体几何尚未充分开展，城邦赞助有助持续探索新发现；VII529d–530b：可见天象供数学模型；X607a/c–e：少数准入诗歌和论辩机会。电子希腊文与旧译、Perseus再现不是古抄本。
- [分析](../02-annotations/R02-n-science-innovation-probability-and-stereometry.md)、[矩阵](../03-comparisons/R02N-FORECAST-GRADES-MATRIX.md)、[访问](../05-audit/R02N-ACCESS-LOG.md)、[勘误及6卡复核](../05-audit/R02N-REVIEW-ERRATA.json)。来源卡312→313，R02卡27张全部provisional；无独审/实体印页/Actions/CI。

## R02-O（2026-11-01）｜真正读入辩证法反驳学术正文与原典范围

- **新S314**：Graciela Marcos (2022), "Dialectic and Refutation in Plato. On the Role of Refutation in the Search for Truth", Revista Archai 32, DOI10.14195/1984-249X_32_14, 官方SciELO开放HTML https://www.scielo.br/j/archai/a/GVBDkB3qzzwVWjTmtBdrvkp/?format=html&lang=en 。实读引言、§1 Phaedo/Republic对假设和VII534c反驳的论证，§2 Parmenides、§3 Sophist选段及结论。研究对哲学假设的自我反驳，**不是**柏拉图理想城邦有广泛政治言论自由的证据、也非项目独立审稿；无PDF原页图核验。
- **旧S11/S291** Russell第四印网络转录XIV -114-至-115-（行3633–3649）说哲人必须始终同意Plato，是Russell自身讽刺性政治评价，不是柏拉图希腊文成文禁令。仍无1945/1946初印图。
- **旧S18/S19/S20** Republic VII533b–534c（对基础假设和善的知识须接受反驳）、VII537d–539d（成年选拔、辩难不守法风险、限制青少年辩难）、VII539e–541a（五年研修、十五年治理与建设城邦时儿童统一再教育），数字希腊文+Shorey旧译电子校本；非古代抄本影页。
- [正文](../02-annotations/R02-o-dialectic-scrutiny-and-political-orthodoxy.md)、[矩阵](../03-comparisons/R02O-INQUIRY-AUTHORITY-MATRIX.md)、[访问](../05-audit/R02O-ACCESS-LOG.md)、[定向审核](../05-audit/R02O-TARGETED-REVIEW.json)。来源卡313→314，R02卡27张provisional，未独立学术终审，不做Actions/CI。

## R02-P（2026-11-01）｜制度化纠错与法治理由：一份真正可读的政治官职学术研究

- **新增S315** Sørensen, Anders Dahl, “Political Office and the Rule of Law in Plato’s Statesman”, *Polis*35(2)(2018):401–417，DOI10.1163/20512996-12340173；杜伦大学作者接受稿PDF https://durham-repository.worktribe.com/OutputFile/1313237 。通过web PDF抽取文本587行直接阅读导论和§1–§4关键连续段落，**PDF实际图页截图索引0/7/14被服务器403阻断，不能声称原印页图核验或所有脚注逐字完读**。作者区分传统政治官职（轮换、euthunai、限制擅权）和柏拉图《政治家篇》法律作为专家决断的次优概括；这不是解决所有法学争论的学界共识，且不是项目第三方独审。
- **复读原S19/S23** Republic VII534b–e Greek/Shorey：哲人的善需经论辩并承受反驳；不等于普遍立法提案权。**复读原S284** Statesman 293a–296e和300a–301a Greek/Fowler：296a的“先说服城邦”是一般公众立场，而真正专家如何突破成法是对话争点；无真知之官员仍受通则限制。**复读原S293** Laws VI769c–770d、772a–d Greek/Bury：允许纠补，严格限制成法后修改及异议人的权利。沿用原S297/S287核XII968c后续共同体权力仍不确定。
- [研究正文](../02-annotations/R02-p-knowledge-law-amendment-accountability.md)、[程序矩阵](../03-comparisons/R02P-KNOWLEDGE-TO-LAW-PROCEDURE.md)、[访问](../05-audit/R02P-ACCESS-LOG.md)、[定向复核](../05-audit/R02P-TARGETED-REVIEW.json)。**source_cards314→315；R02仍27张全provisional**；无Russell1945/1946实页、希腊古稿、外部独立审读，禁止GitHub Actions/CI。

## R02-Q（2026-11-01）｜希腊文发话者与法律前言实读

- **旧S284《政治家篇》Greek/Fowler扩读295e–297c** https://adfonteslibrary.org/work-plato-statesman ：296a由陌生人引述“多数人所说”（λόγον τὸν παρὰ τῶν πολλῶν λεγόμενον；φασὶ），并非陌生人不附条件宣布任何改法必须先说服城邦；296b他以真技术强制改善对其必要性提出挑战。保留300a–301a非专家政体要守法的次优路线。
- **旧S293《法律篇》Greek/Bury扩读VI771d–772d** https://plato.johnhboyer.com/Laws/book/6/ ：祭祀歌舞的试行、官员逐年调整与稳定化构成近邻；772d的各官署、全部人民、神谕与“全部一致/阻却者依法占优”确实有明文，但未直接具名个人否决权身份和程序，**ὧν πέρι**的回指范围仍有考据空间；另Horan2025公开英译可见片段核类似语意，非新的古代稿本。
- **新增正式开放全文S316** Eric Solis, “Preambular Persuasion as Proleptic Engagement: The Legislative Strategy of Plato’s Laws”, *Classical Quarterly*74(2)(December2024):485–498，Cambridge2025-04-23在线，DOI10.1017/S0009838824000922 https://www.cambridge.org/core/journals/classical-quarterly/article/preambular-persuasion-as-proleptic-engagement-the-legislative-strategy-of-platos-laws/0F8BD18EBB971C196721DAB7961487EF 。开放CC-BY HTML确实实读§1–§4及脚注7/8，主张立法前言提供前瞻性的暂时理由，让公民在实践中形成更成熟评价，不等于所有公民正式拥有批准/修法权。未PDF影页、不宣学界共识或独审。Bobonich1991仅官方摘要/部分引文，未冒称全文。
- [正文](../02-annotations/R02-q-consent-objection-and-preludes.md)、[程序对照](../03-comparisons/R02Q-CONSENT-OBJECTION-MATRIX.md)、[访问审计](../05-audit/R02Q-ACCESS-LOG.md)、[六旧卡四限缩](../05-audit/R02Q-TARGETED-REVIEW.json)。R02候选27张provisional，来源卡315→316；缺Russell1945/46实体页和独立审稿，无Actions/CI。

## R02-R（2026-11-01）｜772c–d原词回指、否决主体及补法/修法的正式论文直接对辩

- **新增S317** Jeremy Reid, “Changing the Laws of the Laws”, *Ancient Philosophy*41(2)(2021):413–441，DOI10.5840/ancientphil202141226；公开完整论文PDF https://philpapers.org/archive/REICTL.pdf ，**web可抽取335行正文、实际实读关键原刊417–421、423–427、428–437、437–440和部分注释**。PDF截图索引0/4/13尝试均403，未完成纸页图像核对，也未读尽全部脚注。作者论证：VI772c“τῶν ἄλλων νόμων/ὧν πέρι”宽/窄两解有据；772d个人veto vs公民大会/官署集体否决、甚至未明记正式投票；用ἐπανορθόω配合遗漏对象可读为**补足**，并非守法官对既有法条的单独越权重写；夜间议事会无独立法定修法权是其**有争议的学术观点**。
- **旧S293 Greek+Bury扩读** Laws VI771e–772e https://adfonteslibrary.org/plato-laws ，额外读David Horan个人现代译本**公开HTML** https://www.platonicfoundation.org/translation/laws/laws-book-6/ ：Bury译“objector”、Horan译“any dissenting group”，原Greek仅为τὸν κωλύοντα（阳性单数），不能把译者的group当古原文，亦不能依据单数推出所有居民普遍投票资格；πάντα τὸν δῆμον用集合名词指人民整体。此为不同翻译，不是另一个古代抄本。
- **旧S287 SEP2026 §6.4** 提出合法修法长期可能继续，为Reid的高度保守解释提供不同参照；旧S308 Verlinsky2016/S310 Gold2022已读部分的范围严格按原来源卡。Reid文章注释引Klosko2008、Marquez2011是**二手引用**；项目仍未取得其全文，不增加两篇源卡。
- [R02-R正文](../02-annotations/R02-r-scope-veto-and-law-supplementation.md)、[制度矩阵](../03-comparisons/R02R-SCOPE-VETO-SUPPLEMENT-MATRIX.md)、[访读日志](../05-audit/R02R-ACCESS-LOG.md)、[六张旧卡及五条范围勘误](../05-audit/R02R-TARGETED-REVIEW.json)。source_cards 316→317，R02候选仍27张provisional，未完成原印/手稿/独立审稿，不使用GitHub Actions/CI。

## R02-S（2026-11-01）｜已有全文实读来源的有方向复核（**不新增来源卡**）

- **原S287 SEP2026** https://plato.stanford.edu/entries/plato-laws/ §6.4：继续支持知识输入和一定合法修法的可能，但引用的**IX859c**经本批直接核希腊文，只见**对话起草仍在进行**，不能单独证明Magnesia建成后常态修法；不能因此否决SEP VI769–772及XII的其他独立论证。
- **原S293/S297** Laws IX859c、XII951a–952d/968a–969c Greek+Bury https://plato.johnhboyer.com/Laws/book/9/ 和 https://plato.johnhboyer.com/Laws/book/12/ ：951c巩固好法与修补遗漏同在，952a `ἐγκρίνωσιν`的直接课程对象是`μαθήματα`，952b新见闻汇报不等于颁法；952c–d官署与法院权能须分；968c立法主语有争议。不同网页不等于独立古代手稿。
- **原S308 Verlinsky2016** https://pureportal.spbu.ru/files/36426060/Verlinsky_Nocturnal_Council.pdf ：本批再读正式PDF核心原刊pp197/203–210，**成功截图目视原刊p204 (web PDF index24)**；作者反对把968c视为NC**自行**立法，却认为**未来经另行立法授权NC正式监督/修改法律**，并区别哲学学校与NC；不能列成纯无权学术派。
- **原S310 Gold2022博士论文** https://api.repository.cam.ac.uk/server/api/core/bitstreams/ca95f08b-18bb-44ac-97dd-222af1699e7e/content ：本批可读学术文字核印pp153–154，**web截图目视印p154 (PDF index158)**，强调`qua`会议无独立处罚权、成员经重叠官职依法参与解释/更新；这是Cambridge学位论文而非同行期刊研究。
- **原S317 Reid2021** https://philpapers.org/archive/REICTL.pdf ：上一批R02-R已经读关键印页413–440，**本批重新打开返回403**；仅复用已核结论（补缺/成法稳定）和公开论文摘要，未冒称本批看到更多页图或取得Morrow/Klosko/Marquez全文。
- [R02-S深入研究](../02-annotations/R02-s-four-way-law-power-source-contest.md)、[四家矩阵](../03-comparisons/R02S-FOUR-SCHOLARS-POWERS-MATRIX.md)、[访问审核](../05-audit/R02S-ACCESS-LOG.md)、[六卡与六勘误](../05-audit/R02S-TARGETED-REVIEW.json)。**source_cards仍317、R02候选仍27张全provisional**，未Russell首印/希腊古稿/独立终审，不做GitHub Actions/CI。

## R02-T（2026-11-01）｜真正的司法反例、审查官控诉成本与一篇有独立解释的学位论文

- **旧古典来源S285/S287/S293/S297** 《法律篇》X908b–909c Greek+Bury/Horan可见译本：**X909a ὁ δικαστής法官**依法判刑、夜间议事会成员探监/教化、再犯经过再次定罪方死刑；X909b更恶者由δικαστήριον法庭依法量刑。重读 XII945–948，审查官由全城选出，公开官员审查结论，被审官可向精选法官申诉；**XII948a审查官本身被控告时由守法官、其他审查官和精选法官共同审理，948b控告者不足五分之一票受按等级12/8/6/2米那罚款**，此前R02-K未计此一风险。XII948d承认法律应因历史信仰变化而变化，但指拟定新城诉讼宣誓规则，非建城后普遍随意修法权。961a成员兼官署与969b未来条件性“托付城市”也一并直接核，未得当下无限法权。
- **新增S318** Harold Graham Parker III, *Why Does Plato's Laws Exist?*, University of Pennsylvania Philosophy PhD Dissertation, 2017, supervisor Susan Sauvé Meyer, https://repository.upenn.edu/bitstreams/19d6689b-3006-4ed0-b157-d181c56b5f90/download 。该校开放PDF可部分文字读取：本批实际读标题/摘要、引言原印pp25–28、Chapter6开头pp183–187（有关NC由资深公职成员、年轻人协作，教育/分布式知识与法律保护者角色，以及审查官官职与会议成员关系）。提出区别于“全面哲人强权 vs 纯群众民主”的系统式解读；**只读选段，不等于通读全书或直接确认第七章所有细节**。PDF screenshot原索引0与225均403 Forbidden，未成功核实页面图像。博士论文非同行期刊审查，也不意味着本项目有独立终审。
- [R02-T研究](../02-annotations/R02-t-impiety-auditors-future-grant-tests.md)、[权力程序矩阵](../03-comparisons/R02T-AUTHORITY-PROCEDURE-CHAIN.md)、[访问与失败账](../05-audit/R02T-ACCESS-LOG.md)、[六项复核](../05-audit/R02T-TARGETED-REVIEW.json)。source_cards317→318，R02研究候选仍27张全provisional，Russell首印/古代手稿/外部审稿未完成，禁止GitHub Actions/CI。

## R02-U（2026-11-01）｜新现代译本见证使审查官诉讼罚款出现2/3分歧

- **新增S319** David Horan, *Laws*, Book XII, Platonic Foundation官方开放在线现代英译 https://www.platonicfoundation.org/translation/laws/laws-book-12/ ，本批实读947e–948b并选读961a、968–969。**948b第四财产等级罚款作three (3米那)**；同公开Burnet电子希腊文 https://plato.johnhboyer.com/Laws/book/12/ 的 **τετάρτου δὲ δύο** (2米那)及R.G.Bury1926旧译**two**抵牾。译本PDF页图、Horan希腊底本/校记、译者差异说明本批都未读；不能认定是希腊古稿变异或Horan显见误译。属于新的**现代译本证据**，不是独立古典原本。
- **旧S285/S287/S297家族数字古典读本再定位** V744b–745a四财产等级/土地最低份额与最高财产限制；XII948a–b不到五分之一票才罚款（不是只要败诉就罚），三档12/8/6和第四档Greek/Bury2；XII961a十资深守法官+所有奖誉者+获准出国考察者，961b年轻人30岁以上由成员推荐/合议批准，未录用信息对本人也秘密；XII968c–969b未来法定权限/城市交托未直接成即刻无限判决。财富等级资料不提供每个家庭现金/收入，不能擅算实际处罚比例。
- [R02-U正文](../02-annotations/R02-u-fine-variant-council-overlap-procedure.md)、[细节矩阵](../03-comparisons/R02U-FINE-COUNCIL-OVERLAP-MATRIX.md)、[访问审计](../05-audit/R02U-ACCESS-LOG.md)、[六旧卡+六勘误](../05-audit/R02U-TARGETED-REVIEW.json)。**来源318→319；R02 27张全部provisional**，未原印/希腊古稿/外部审稿，不启用/运行/触发Actions/CI。

## R02-V（2026-11-01）｜VI767e第二处数字争议和新历史翻译见证

- **新S320** Benjamin Jowett译《法律篇》VI767c–768b https://classics.mit.edu/Plato/laws.6.vi.html 和XII947e–948b https://classics.mit.edu/Plato/laws.12.xii.html ，两卷均真实直接阅读。VI767e故意错判法官赔受害者**一半**，与公开Greek **τὸ ἥμισυ**一致，而Bury和Horan各自英语译本为**两倍**；XII948b起诉审查官原告低票第四财产档Jowett **2米那**，与可见Greek **τετάρτου δὲ δύο**和Bury一致，Horan **3米那**。Jowett是另一个历史英译者，不是古希腊独立手稿。
- **旧S319** Horan官方译本BookVI767e本批确实扩读“double damages”，metadata read_scope追加；其本人Intro https://www.platonicfoundation.org/translation/introduction/ 证使用OCT家族但没明确给两处异文依据，Corrigenda https://www.platonicfoundation.org/translation/corrigenda/ 官方当前未列相应数额校正。**不能断定异文起源或译者错误**。正式机器可读疑点[两个数字](../05-audit/R02V-TEXTUAL-VARIANTS.json)分列。
- **旧Greek/Bury来源S293** VI767e精选法官被控故意不公，可告守法官及判赔；VI768a普通公共案件允许当事人协定三高级官员调查，不许外推XII948a特殊审查官案正式回避法。结合[研究正文](../02-annotations/R02-v-two-numerals-and-judge-remedies.md)、[矩阵](../03-comparisons/R02V-JUDICIAL-MONEY-AND-ACCOUNTABILITY.md)、[访读](../05-audit/R02V-ACCESS-LOG.md)、[审核](../05-audit/R02V-TARGETED-REVIEW.json)。来源319→320、R02 27卡全provisional、无Russell初印和希腊手稿/独审、不启动CI。

## R02-W（2026-11-01）｜校订者有名有据与具体法庭亲属排除

- **新增S321** Francisco Lisi, *Platón: Diálogos VIII, Leyes (Libros I–VI)*，Editorial Gredos/Biblioteca Clásica Gredos265，1999；公开PDF https://www.hermanosdearmas.es/wp-content/uploads/2017/12/platon-dialogos-08-leyes_-libros-I-VI.pdf 。**实读印p160编辑表与脚注55**：VI767e6 Burnet ἡμισύ，Lisi选διπλάσιον RITTER，脚注 C. Ritter *Platos Gesetze*卷II p404。文献对“已存在具名学者改读”提供正面证据，**不代表已查原Ritter书、古稿异文**。PDF screenshot索引159真实尝试HTTP400“内容22MB过大”；没成功目视PDF页图、没读整本西译。
- **新增S322** Schofield编、Griffith译，*Plato: Laws* (Cambridge2016)，官方附录 **Summary only** https://www.cambridge.org/highereducation/books/plato-laws/D2172D76D06A50CEAE4E4368F9E00479/appendix/ECFFCBAEEBB117841E8B4EA068C53D6C ：Burnet1907保守、Bury1926采较多校订、Budé更完整、A/O古稿从5.746b8后不独立。**附录真实471–475页未读、没有针对VI767e/XII948b具体校记**，只能作出版学背景，不算新古稿。
- **旧S285 Laws数字原典扩读IX878e–879a** https://www.greekmythology.com/sources/plato/laws/9-879-882 及Bury旧英译：在子女伤害父母案件中 **συγγενῶν τοῦ δράσαντος μηδένα δικάζειν** 禁止行为人亲属任法官，即使合格年龄；这是有积极文本证据的**个案法官资格排除**，不证明XII948a审审查官专庭一定同样适用。另保留原S293 VI767e法官故意错判可告守法官的实法责任。
- [正文](../02-annotations/R02-w-ritter-conjecture-and-specific-recusal.md)、[正反矩阵](../03-comparisons/R02W-TEXTUAL-RECUSAL-DECISION-MATRIX.md)、[异文状态](../05-audit/R02W-VARIANT-STATUS-UPDATE.json)、[阅读日志](../05-audit/R02W-ACCESS-LOG.md)、[六卡定向审查](../05-audit/R02W-TARGETED-REVIEW.json)。**sources320→322，R02候选仍27张provisional**，未Russell1945/46初印/古手稿/第三方独审，不创建/触发/运行/启用GitHub Actions/CI。

## R02-X（2026-11-01）｜Ritter原书未读，Laws VIII846b新实证篇内类比

- **新S323** Plato *Laws* VIII845e–846d Burnet希腊数字及Bury英语 https://plato.johnhboyer.com/Laws/book/8/ ，同时实读Horan现代VIII相应段 https://www.platonicfoundation.org/translation/laws/laws-book-8/ ：**VIII846b** 明示官员不公评定损害赔偿时受害者可请求**双倍**并向普通法庭提告（Greek τῶν διπλασίων ὑπόδικος），**VIII846c** 后辈立法者补充诉讼细则至足够完备后固定。为Lisi1999记录的VI767e Ritter改读双倍提供作品内部**不同案件的参照**，**不等于Ritter个人论证已读、也非新古代稿本**。
- **Ritter1896原书访问失败**：OpenLibrary https://openlibrary.org/works/OL16065178W/Platos_Gesetze--Kommentar_zum_griechischen_Text 扫描标识 platosgesetzekom00plat ，CiNii/HathiTrust/1898学术书评证书目、版次；本批archive.org直接详情超时、原PDF失败、TXT重定向不可访问、container下载失败，**没有原书vII404页文或PDF图**；不新增只凭元数据的来源卡、不冒称Ritter本人阐述改读动机。已实读能精确归属Ritter的仍是S321 Lisi1999表引。
- **旧S319/S320证据保持** XII948b Greek/Bury/Jowett二 vs Horan三无具体希腊校记，不能借VIII846b双倍金额解另案二/三问题。反面防止以同一本电子Burnet希腊文多网站展示冒充独立稿本。详见[研究](../02-annotations/R02-x-ritter-internal-parallel-and-source-barriers.md)、[比较矩阵](../03-comparisons/R02X-INTERNAL-DOUBLE-DAMAGES-MATRIX.md)、[实际访问](../05-audit/R02X-ACCESS-LOG.md)、[异文状态](../05-audit/R02X-VARIANT-STATUS.json)、[审核](../05-audit/R02X-TARGETED-REVIEW.json)。**来源322→323，R02 27卡仍provisional**，未Russell初印/手稿/外部学术审稿、不做GitHub Actions/CI。

## R02-Y（2026-11-01）｜27卡质量验收、原卡过时状态修复与Spinassi全文

- **新增S324** Miguel Ángel Spinassi, “En el recinto común dedicado a Apolo y Helios (Platón, Lg., 945 b-948 b)”, *Nova Tellus*39(2)(2021):73–92，SciELO开放完整HTML https://www.scielo.org.mx/scielo.php?pid=S0185-30582021000200073&script=sci_arttext_plus&tlng=es ，本批直接读导言、I–III、结语与希腊词注；作者主张Helios/Good、Apollo/One象征贯通审查官与《理想国》哲人统治，并研究Athenian euthyna历史对照。学术**象征解释不等于柏拉图明文赋予NC判刑或修法权**；古典雅典和Magnesia不能等同。官方PDF可解析文本，web截图页0/11不支持，未影页校验，正规同行评议论文不等于独立审读本仓库。
- **排除Ritter错误卷**：https://de.scribd.com/document/414241687/Platos-Gesetze-Kommentar 虽题为Kommentar，正文扉页实际`Darstellung des Inhalts`第一册，不能替代Kommentar第二册第404页。旧S321 Lisi1999的Ritter校订是合法已读的具名**间接**证据，原RitterII404未读；XII948b二/三依然没有独立Greek批判版本。
- **项目内直接审计27张原claims**，R02原7+B8+C6+D6全provisional；[机器证据门槛](../05-audit/R02Y-27-CLAIM-EVIDENCE-GATES.json)与[人工可读对照](../03-comparisons/R02Y-27-CLAIM-PROMOTION-GATE.md)。实际修R02D-C06曾宣“议事会自己决定权能”过强措辞、R02C-C05不符后来实读的旧XII flag。参[阅读日志](../05-audit/R02Y-ACCESS-LOG.md)、[审计](../05-audit/R02Y-TARGETED-REVIEW.json)。来源323→324；缺Russell初印、Greek历史手稿和独立外审，**不启用/运行/触发/创建Actions/CI**。

## R02-Z（2026-11-06）｜《理想国》与《蒂迈欧篇》儿童处置的同作者交叉证据

- **S325** Plato《蒂迈欧篇》18e–19a电子Burnet Greek与Bury1929旧译（Perseus https://beta.perseus.tufts.edu/urn:cts:greekLit:tlg0059.tlg031.perseus-grc2:19/ 和 https://plato.johnhboyer.com/Timaeus/book/1/），另实读Horan现代英译 https://www.platonicfoundation.org/translation/platos-timaeus/ ；原语 **λάθρᾳ διαδοτέον** 和随后成长、合格者可再升的制度支持**较差卫士子女的秘密转送、而非无条件全部杀死**。Bury的“本城其他部分”与Horan“另一座城”有翻译空间之别，未做古抄本原页校核。
- **S326** Desmond Lee《理想国》英译注“Promotion, Demotion and Infanticide”通过 https://erenow.org/ancient/the-republic/8.php **选段直接阅读**，明确区分较差卫士子女的阶层转送与残障、超龄、非许可出生的可能弃养/杀婴读法；该意见不代表学界一致，未核在线所示印次实体页，也未实读其提及的Adam、Popper、Levinson、Rankin著作。
- **旧S18扩核**：《理想国》V459d–461d电子希腊文+Shorey英译 https://plato.johnhboyer.com/Republic/book/5/ ，区分460c秘密藏匿、461b未授权子女及461c出生后不养育的原词与解释。
- 已实际回写 **R02-C05**，增S325/S326引用、原典定位和证据限制；不是只生成新说明。见[研究](../02-annotations/R02-z-republic-timaeus-infant-disposition.md)、[矩阵](../03-comparisons/R02Z-INFANT-DISPOSITION-WITNESS-MATRIX.md)、[访问审计](../05-audit/R02Z-ACCESS-LOG.md)、[机读复核](../05-audit/R02Z-TARGETED-REVIEW.json)。
- **来源定位卡324→326**，R02仍27张全部provisional，0张verified；Russell1945原印、古希腊手稿、外部项目审稿依旧没有完成；PR#41 Draft，不使用GitHub Actions/CI。

## R02-AA（2026-11-06）｜古希腊残障婴儿的考古证据与《理想国》“杀婴”解释分层

- **S327（指定页实读 + 部分页图实核）**：Deborah Sneed，2018，UCLA博士论文 *The Life Cycle of Disability in Ancient Greece*，https://escholarship.org/content/qt9jg5z235/qt9jg5z235.pdf ；本轮具体阅读印页**44–47、71–72、74–75**，PDF图片成功核44–47、71–72、75，74截图超时；并阅读摘要和目录，**并非整本博士论文逐页精读**。Sneed亲自比较Republic460c与Timaeus19a，认为“秘密隐藏”非字面杀害且较差卫士子女有转送路径；同时提出将残障者理解为失去社会身份的解释，不过Timaeus并未单独具体处理残障组。这是可争辩的学者推断。她另转引Liston/Rotroff2013雅典井约449名婴儿遗骸、护理器具和死亡证据，**本批未读Liston/Rotroff原论文，不能重复记为新实读来源**。井葬晚至公元前2世纪，不能证明柏拉图时代普遍实践。
- **S328（官方期刊摘要）**：Debby Sneed, “Disability and Infanticide in Ancient Greece”, *Hesperia* 90(4)(2021):747–772，https://www.ascsa.edu.gr/publications/hesperia/article/90/4/747-772 ，本批只读出版社书目和摘要。与S327**同一学者**而非独立学术作者两票；没有实际取得并阅读2021论文整篇。
- **S329（独立竞争学说，仅机构库摘要）**：Matthew P. Dillon, “Legal (and Customary?) Approaches to the Disabled in Ancient Greece”, *Disabilities in Antiquity* (2016):167–181，https://rune.une.edu.au/entities/publication/b49346e6-dfa1-4d32-8393-a7919036bc42 ，大学机构库摘要确有与Sneed相反的弃养可容许论，但完整正文与脚注未读，不能声称已最终反驳或支持任一方。
- R02-AA实质改动：原始 **R02-C05** 的 `historical_pressure` / `logical_pressure` / `revision_trigger` / `source_ids` 已修订。详见[原典与历史分析](../02-annotations/R02-aa-disability-infanticide-historical-evidence.md)、[四层矩阵](../03-comparisons/R02AA-NORM-PRACTICE-CRITIQUE-MATRIX.md)、[访问范围](../05-audit/R02AA-ACCESS-LOG.md)、[机读定向判决](../05-audit/R02AA-TARGETED-REVIEW.json)。
- 来源**326→329**，R02仍**27张provisional、0 verified**；无Russell1945/46原印页、古手稿校勘、外部项目独立审稿。仅本分书目录写入，不运行/创建/触发/启用任何Actions/CI。

## R02-AB（2026-11-06）｜发掘者原文、2018正式原页与2019反证书评

- **S330** Liston/Rotroff 2013 *Babies in the Well*，作者Liston亲自在ResearchGate上传的章PDF**HTML文字公开展示**实读印页约63–64、69–70、73–77：其2013年**449为右股骨计算的最小个体数（MNI）**，计12808件可辨认骨（排除小颅片）；大多数自然死，但作者明确不排除少量弃养/杀害，尤其明显先天异常被遗弃的强推论只是研究者历史解释。直链PDF下载404，**无该文原页图验证**。https://www.researchgate.net/publication/342082359_Babies_in_the_Well_Archeological_Evidence_for_Newborn_Disposal_in_Hel_lenistic_Greece_of_a_single_chapter_of_a_title_in_Oxford_Handbooks_Online_for_personal_use_for_details_see_Privacy_Policy_and_Lega
- **S331** Liston/Rotroff/Snyder 2018 *The Agora Bone Well*，合法出版社21页PDF预览 https://api.pageplace.de/preview/DT0400.9781621390350_A36048306/preview-9781621390350_A36048306.pdf ，**印页1已Web PDF screen index15目视核证**：逾450名、绝大多数自然死亡、井作为不循常规葬礼者的安置处、公元前2世纪第二季度；出版方2018报道概称约460人 https://www.ascsa.edu.gr/news/newsDetails/new-publication-the-agora-bone-well。书籍**第2章骨骼统计与第5章全部未读**。
- **S332** ASCSA 2018-10-04发掘者本人采访 https://www.ascsa.edu.gr/news/newsDetails/mystery-of-the-bones-in-the-well **全文读**：日常高婴儿死亡率，而非集体杀害；狗骨是否祭祀仍有解释不确定。采访不是骨骼微数据。
- **S333** W. Flint Dibble 2019 *AJA* 123.4 2018专书**全文专业书评** https://ajaonline.org/book-review/3969/ ：报告患脑积水儿童生存数月可能被照料，另一名多次伤害儿童并存；主要新风险为**缺少全套骨长原始测量，年龄模型难以第三方复算**；书评本人报13018件人骨。属于真正独立考古书评人，不是本研究项目独立哲学审稿。
- **S334** Debby Sneed 2019 BMCR *The Agora Bone Well* **完整书评** https://bmcr.brynmawr.edu/2019/2019.07.38/ ，记定本至少459婴儿/胎儿、约13019骨片、165–150BCE；与Dibble书评的骨片数**差1**，不能未经读取定本第2章就定性为一方笔误。此Sneed与既有S327/S328 **同一作者**，不多计为独立研究者。
- **S335** Maria Liston 2017 《Experimental and Therapeutic Medicine》完整访谈 https://pmc.ncbi.nlm.nih.gov/articles/PMC5639337/ ：枕骨颅内新骨形成可支持感染病因推断、但缺乏血液/软组织和个体归属，不能把病理骨片百分比写成婴儿的病原学确诊率；“第三季度”的英文季度标签与2018原书p1“第二季度”矛盾，待进一步核出版原文/含义。

R02原卡 **R02-C05** 已回写新的`historical_pressure`、`logical_pressure`、`revision_trigger`及引用S330–S335。见[研究正文](../02-annotations/R02-ab-agora-primary-reports-review-audit.md)、[判决矩阵](../03-comparisons/R02AB-AGORA-WELL-EVIDENCE-REVISION-MATRIX.md)、[访问](../05-audit/R02AB-ACCESS-LOG.md)、[机读审计](../05-audit/R02AB-TARGETED-REVIEW.json)。当前来源**329→335**，27卡仍provisional、0 verified，不运行Actions/CI。

## R02-AC（2026-11-07）｜《理想国》460c／《蒂迈欧篇》19a一致还是冲突？真正的两支古典学解释

- **S336**：A. S. Ferguson, “Marriage Regulations in the Republic”, *The Classical Quarterly* **10(4),1916:177–189**，官方Cambridge https://www.cambridge.org/core/journals/classical-quarterly/article/abs/marriage-regulations-in-the-republic/57BAD159C3526987AC4A68FB971C9A77 。本轮**实读出版社Extract及公开原刊脚注**，重点p186 n2对Tim19a转送、p188 n1–2对是否仅第三卷、p189 n1/3对总结与原对话相容性的论据；**完整13页文章主体未取得，不能称全文读毕**。这提供“跨篇协调”的确切学者解释方向。网页2009发布日期是电子上架，不是该论文最初发表年份。
- **S337**：G. M. A. Grube, “The Marriage Laws in Plato's Republic”, *The Classical Quarterly* **21(2),1927:95–99**，官方Cambridge https://www.cambridge.org/core/journals/classical-quarterly/article/abs/marriage-laws-in-platos-republic/F0ED07E46B723F3DF3466778EA462E4F 。本轮**实读出版社Extract和原刊p95 n4、p99 n3等公开脚注**：一条直接声称柏拉图主张杀婴，后一条断言Timaeus与Republic在此冲突、引Adam附录。**完整论文主体没有读到；Grube所引Adam原作也未本轮直接读取**。其将反对者归因“基督教偏见”的评价不是文献学证据，也不能拿去攻击当代学者。
- 本批真正修改原卡 **R02-C05**：**Timaeus19a的非致死转送旁证依然成立，但跨篇相容性/两者是否同一子群仍是必需证明的桥梁，不能将其作为绝对推翻Republic460c致死解释的唯一证据**。历史R02-Z/AA/AB审计保留，无虚假新verified。
- **2018《The Agora Bone Well》第二章仍阻塞**：合法21页出版社PDF预览 https://api.pageplace.de/preview/DT0400.9781621390350_A36048306/preview-9781621390350_A36048306.pdf ，本轮明确目视PDF索引7目录、10插图表、15初章p1，图24骨统计所在印p40**不在预览**；不假定13,018 vs 13,019已解决。Russell1945真正First Printing pp111–112与1946版原页亦未得到；不得将网络Fourth Printing假称首印。
- [研究正文](../02-annotations/R02-ac-ferguson-grube-conflict-of-witnesses.md)｜[最强解释竞争矩阵](../03-comparisons/R02AC-CROSS-DIALOGUE-COMPETING-READINGS.md)｜[真实访问](../05-audit/R02AC-ACCESS-LOG.md)｜[机器审核](../05-audit/R02AC-TARGETED-REVIEW.json)。来源定位卡**335→337**，R02原27卡全provisional、0 verified，不运行/触发Actions/CI。

## R03-A（2026-11-07）｜罗素的“雷电先后”批评、康德A/B第二类比与现代因果性争论

- **旧S26 1781 A版扩读**：Project Gutenberg 1781德文转录 https://www.gutenberg.org/cache/epub/6342/pg6342.html 的第二类比 **A189–203** 选段及 https://projekt-gutenberg.org/authors/immanuel-kant/books/kritik-der-reinen-vernunft-1-auflage/chapter/45/ 同期后世电子转录，核`Grundsatz der Erzeugung`“生成/按规则继起”，主观摄取与客观事件顺序区别；**不是1781初印页图，也不算两份古代稿**。
- **S338（新增，B版德文电子原典）**：康德1787 `Kritik der reinen Vernunft` 第二类比 **B232–246**，Project Gutenberg https://www.gutenberg.org/cache/epub/6343/pg6343-images.html 及另一数字转录 https://projekt-gutenberg.org/authors/immanuel-kant/books/immanuel-kant-kritik-der-reinen-vernunft-2-auflage/chapter/60/ 。本轮实读论主观扫描房子和经验客观船顺流次序、B232 `Grundsatz der Zeitfolge nach dem Gesetze der Kausalität`。A189与B232措辞不同；**没有1787实体初印影像或学术apparatus**，不冒称原印页验收。
- **S339（新增，真正开放学术正文）**：James Hutton, “Epistemic normativity in Kant's ‘Second Analogy’”, *European Journal of Philosophy* 27(3)(2019):593–609，官网OPEN ACCESS https://onlinelibrary.wiley.com/doi/full/10.1111/ejop.12424 ，**2018-12-06首先上线**。本轮直接阅读Abstract及§1–7的主干论证和Conclusion，但不冒称其所有引用文献一一实读。作者主张通过因果规则的**推论/认识规范性**解释如何赋予感知序列客观事件的时间内容，明确区别因果原则自身的真实性和推理约束；该主张尚有其他学者竞争解释，不能用它证明物自身影响的解释成功。
- **旧S24/S11**：罗素《西方哲学史》康德章约网页印页715，第四印次文字转录实际回核“先见闪电后闻雷声、无时间物自身A/B引起知觉”及其前言“何以如此排列感官材料”；**尚未核1945第一印及1946英国版实页**。S32 Stanford旧Kemp Smith英译第二类比作辅助，不算另一个德文原著。
- 已实际更新原机读卡 **R03-C05**，分清经验内的感官顺序/客观事件顺序与超经验物自身影响；前一者康德第二类比确有论证，后一者仍可支持罗素的强批评。不把Kant A/B作为同一印次，不把所谓“有第二类比”作为超验影响问题全部解决。
- 具体详见[研究正文](../02-annotations/R03-a-thunder-lightning-second-analogy-and-affection.md)、[三层逻辑矩阵](../03-comparisons/R03A-OBJECTIVE-TIME-AFFECTION-MATRIX.md)、[访问日志](../05-audit/R03A-ACCESS-LOG.md)、[机读审核](../05-audit/R03A-TARGETED-REVIEW.json)。来源卡 **337→339**，R03仍**10张provisional，0 verified**；PR#41继续Draft，不启用/触发/运行Actions/CI。

## R03-B（2026-11-07）｜物自身影响的因果范畴问题：罗素1912亲述与两种学术竞争解释

- **S340：Russell 1912独立作者原著指定章实读**，*The Problems of Philosophy* VIII “How A Priori Knowledge Is Possible”，Project Gutenberg合法全文 https://www.gutenberg.org/files/5827/old/old-2025-02-27/5827-h/5827-h.htm 。本批真实读其相关原段与脚注(1)：已将Kant物自身“引起感觉”与“范畴不能适用于物自身”当作因果一致性问题，证实此批评非1945通史才偶发；他仍肯定Kant先天综合知识问题的重要性。1912电子转录**非实体初印影像**，不能证1945首印词句完全一样。
- **S341：Oberst2015真正期刊PDF全文主体实读**，Michael Oberst, “Two Worlds and Two Aspects: on Kant's Distinction between Things in Themselves and Appearances”, *Kantian Review* 20(1):53–75，DOI10.1017/S1369415414000284，洪堡大学归档PDF https://edoc.hu-berlin.de/bitstreams/5f672936-5243-47af-8887-76b1646c4e66/download。已读§1–6关键论证和结论，Web PDF screenshot **index 0/6/17** 成功目视原印p53/p59/p70，**不是每页逐图目视**，其引用学者原作亦没有全读。区分appearing object与作为mental content的appearance，试图使某类两方面和二世界解释可以兼容；主张一种phenomenalism。**其affection/grounding因果语言仍面临Russell所提范畴适用性的解释负担**，不当成已证明康德无矛盾。
- **S342：Allison1978仅出版社完整摘要读**，Henry E. Allison, “Things in Themselves, Noumena, and the Transcendental Object”, *Dialectica* 32(1):41–76 DOI10.1111/j.1746-8361.1978.tb01301.x，Wiley https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1746-8361.1978.tb01301.x ，摘要提出**没有另一个独立的超验影响事件**，经验与先验只是对同一affection的两种考察，范畴等分析性思考不等于越出经验范围的对象知识。**没有读文章正文41–76**，不能当与S341已读全文等证据强度。此人出版社拼写“Henri E.”，更常用Henry E. Allison，是同一个人。
- **旧S26/S338扩核**：康德A19–20/B33–34感性受动、Bxxvi–xxvii对同一对象不同考虑、A251显现根据、B306–309消极本体/范畴使用限制；均为后世德文电子原语，未核1781/1787原印实体。原罗素S24仍仅第四印转制见证，非1945第一印。历史R03-A文件保留。
- 机器卡`R03-C03`已实际修改，并与前轮`R03-C05`区分：后者讨论**现象客观时间序列**，这轮重点是`P1`范畴限制+`P2`物自身作为单独因果者+`P3`相同确定性因果概念的**桥接前提**。见[研究](../02-annotations/R03-b-russell-1912-kant-affection-and-interpreters.md)、[竞争模型矩阵](../03-comparisons/R03B-AFFECTION-COMPETING-MODELS.md)、[真实访问](../05-audit/R03B-ACCESS-LOG.md)、[JSON定向审计](../05-audit/R03B-TARGETED-REVIEW.json)。
- 来源定位卡**339→342**，R03原**10张全provisional/0 verified**，R02原27张不动。Draft PR #41未合并，**不创建/运行/触发/启用任何GitHub Actions/CI**。

## R07-D（2026-11-07）｜第三位1940年代原始书评全文与人物遗漏的内在选择标准

- **新增S343，1947独立评论全文**：Georges Le Roy，“Bertrand Russell, History of Western Philosophy…”，*Revue Philosophique de Louvain*, tome45 no8 **(1947):355–357**，Persée免费逐页法语原文 p355 https://www.persee.fr/doc/phlou_0035-3841_1947_num_45_8_4116_t1_0355_0000_2 、p356 https://www.persee.fr/doc/phlou_0035-3841_1947_num_45_8_4116_t1_0355_0000_2?pageId=T1_356 、p357 https://www.persee.fr/doc/phlou_0035-3841_1947_num_45_8_4116_t1_0355_0000_2?pageId=T1_357 。**三页完整可见法文在线原文均逐页实读**；没有成功逐页目视核原刊影印扫描，不能冒称书评影像校勘完成。其评的是**1946伦敦George Allen & Unwin英国版916页**，不是1945美版或其Fourth Printing转换稿。p355–356基本肯定罗素把哲学置于科学、宗教、社会与政治背景的宏大方案；p357赞生动清楚的快速综述、但批评部分拉丁教父内容浅，并特别指出Pascal/Malebranche缺乏实质展示，及据评论者判断Condillac/Maine de Biran/Auguste Comte/Renouvier等完全缺席。此“无名”尚未由**本项目的1946UK全书索引原页**独立证成；目前另版目录只证未为其设置专章。
- **原S109与S06同一篇现代论文，不是两个独立来源**：Russell Wahl, “The Reception of Russell’s *A History of Western Philosophy*”, *Russell: the Journal of Bertrand Russell Studies* **n.s.39 (summer 2019):46–56**，非先前误写2026，https://mulpress.mcmaster.ca/russelljournal/article/download/4069/4493/11384 。本轮官网PDF**文字层实际实读p46–54重点（尤其p53–54关于Le Roy和1954 Gueroult）、浏览末页书目**，但Web PDF screenshot 0返回Not Authorized，未声称影像验收。Wahl是**2019二手研究者**，其Le Roy判断不能当1947另一原始独立评论家；1954 Gueroult法译本评论亦不计入1945–47年代样本。
- **旧S11/S24 Russell序言与导论本轮回读**：`Preface` ix–xi关于思想是社会条件的原因与结果、Spinoza/Locke篇幅按历史影响分配、刻意舍弃过短的讲解；与Le Roy质疑法国思想支脉遗漏形成**以Russell自定标准检验遗漏是否破坏影响链**。web PDF screenshot 0**成功确认**转换稿的`Fourth Printing`/PDFCROWD标记，**仍非1945第一印或1946英国版页图**。不同版本之间不作逐字等同。
- 接受史史实升级：Berlin1947与Broad1947之外，**第三位具名早期独立评论家Le Roy1947完整三页正文已经实读**；R07新四卡`R07D-C01..C04`全部provisional，另外原`R07-C02`/`C06`补其对照信息；独立项目盲审未进行，仍保持Draft。
- 研究文件：[完整研究与第四印次序言对读](../02-annotations/R07-d-georges-le-roy-1947-complete-review.md)｜[新四卡](../02-annotations/R07D-LE-ROY-CLAIMS.json)｜[选材与影响矩阵](../03-comparisons/R07D-LE-ROY-SELECTION-CRITIQUE-MATRIX.md)｜[访问日志](../05-audit/R07D-ACCESS-LOG.md)｜[定向自审](../05-audit/R07D-TARGETED-REVIEW.json)。来源定位卡 **342→343**，无Actions/CI调用。

## R07-E（2026-11-07）｜从1947书评的“法国遗漏”进入洛克与孔狄亚克真正概念改造

- **旧S11/S24本轮复读** Russell 第3卷 Part I XIII《洛克的知识论》约604–608、XV《洛克的影响》约641–642、XIX《卢梭》附近爱尔维修和孔多塞段落，第四印在线转录 https://studylib.net/doc/8038761/-a-history-of-western-philosophy.-2nd-ed.-bertrand-russel... 。罗素确实把非卢梭派法国哲学家列为洛克继承人，称伏尔泰为英国思想法国主要传播者，并在后章**真的说明爱尔维修是洛克知识论简化版本**；因此“罗素完全忽视法国经验论”**不成立**，应批评的是没有展开孔狄亚克的认知发生学。该单个完整网页`find Condillac`没有命中，**不能由此认定1946 UK原书及所有印次全文没有人名**。S11/S24仍只是网络第四印衍生、非首印影像。
- **S344 Locke 本人原著片段**：《An Essay Concerning Human Understanding》BookII.i §§2–4、II.xix相关节，Wikisource**1853后印本** https://en.wikisource.org/wiki/Page:An_Essay_Concerning_Human_Understanding_-_Locke_-_1853.djvu/83 及另一电子段落；真实实读到感觉与反省的两类经验性观念来源，不能冒`1690`首印页图。
- **S345 Condillac1746作者一手原文选页**：《Essai sur l'origine des connaissances humaines》Mortier1746卷1 II.IV（符号使用推动想象/沉思/记忆），Wikisource原刊对应djvu页95 https://fr.wikisource.org/wiki/Page:Condillac_-_Essai_sur_l%E2%80%99origine_des_connaissances_humaines,_Mortier,_1746,_tome_1.djvu/95 ；卷2 I.i行动语言原刊djvu页14 https://fr.wikisource.org/wiki/Page:Condillac_-_Essai_sur_l%E2%80%99origine_des_connaissances_humaines,_Mortier,_1746,_tome_2.djvu/14 。**读页中文字，Wikisource标`not proofread`，原1746古书影像未目视校证**；不是全两卷精读。
- **S346 Condillac1754作者自述与雕像真实选页**：1754首版《Traité des sensations》开篇`Dessein` https://fr.wikisource.org/wiki/Trait%C3%A9_des_sensations/Dessein_de_cet_ouvrage 明文承认在1746反对洛克的出生盲者视觉空间理论、后来修正；`Avis`及第一部嗅觉雕像，https://fr.wikisource.org/wiki/Page:Condillac_-_Trait%C3%A9_des_sensations,_1754,_tome_I.djvu/31 和/32（Wikisource标validated/proofread，原印p17–18）；第二部触觉获得外部空间概念 https://fr.wikisource.org/wiki/Trait%C3%A9_des_sensations/Seconde_partie 主体选段实读。**未目视实际古版扫描页图，不等原书两卷全文完读**。
- **S347** Lorne Falkenstein/Giovanni Grandi SEP《Étienne Bonnot de Condillac》2017修订 https://plato.stanford.edu/entries/condillac/ §§1、3–6及关键书目实读，指出洛克→孔狄亚克不止观念输入，还有心理能力能否经验生成、1746语言与1754视觉修订；同时保留**强/弱经验主义**的解释竞争、心灵无延展与感觉颜色有延展可能矛盾。
- **S348** Thomas Fowler《Locke》**第XII章** https://www.gutenberg.org/files/46130/46130-h/46130-h.htm 旧史学作品作者本人正文约194–200段直接读：早已把Condillac1746→1754、雕像、Helvétius、Cabanis、Condorcet、Maine de Biran乃至Comte串成历史影响链；但其“1746只是照搬Locke两源”表述过简，须用Condillac1746原段反审。非18世纪原始师承档案、书的旧印本图片未核。
- **S349 同年代关键背景**：*Le Monde* 1947-09-12《Actualité de Condillac》 https://www.lemonde.fr/archives/article/1947/09/12/actualite-de-condillac_1898241_1819218.html 直接可见段落：**同一Georges Le Roy（旧S343评论署Dijon）正编辑并作序出版Condillac著作，曾专研Condillac和Maine de Biran**；1940 Persée报道其1937《La psychologie de Condillac》 https://www.persee.fr/doc/phlou_0776-555x_1940_num_43_67_4031_t1_0311_0000_1 及SEP正式书目1970年前版本信息双向支持。专业背景提高其质疑的可理解性，**不能推其动机有问题，也不自动证明UK1946全书绝不出现姓名**。
- 本轮新增**S344–S349，来源343→349**；新增**4张R07E-C01…C04**全部provisional，并实质修订原R07D-C03（`original_work_followup`与`critic_expertise`）。[原典论证](../02-annotations/R07-e-locke-condillac-french-sensationism-impact.md)｜[影响矩阵](../03-comparisons/R07E-LOCKE-CONDILLAC-IMPACT-MATRIX.md)｜[新四卡](../02-annotations/R07E-LOCKE-CONDILLAC-CLAIMS.json)｜[实读范围](../05-audit/R07E-ACCESS-LOG.md)｜[定向自审](../05-audit/R07E-TARGETED-REVIEW.json)。不触发、创建、运行或启用 GitHub Actions/CI。

## R07-F（2026-11-07）｜1694莫利纽问题—1709贝克莱—1754孔狄亚克：触觉自我与外在世界的发生

此批**没有机械增加新候选卡**，直接修订此前`R07E-C01`与`R07E-C02`，并新增[跨作者深入对读](../02-annotations/R07-f-molyneux-touch-externality-crossmodal.md)与[论证结构矩阵](../03-comparisons/R07F-MOLYNEUX-CROSSMODAL-MATRIX.md)。来源定位卡**349→353**：

- **S350 Locke原著增加II.v与II.ix.8–9直接段落阅读**：https://barryfvaughan.org/text/philtext/locke/bk2/9.html 及 https://barryfvaughan.org/text/philtext/locke/bk2/5.html 。`II.v`说形状、空间、静止、运动可从视觉和触觉获得，`II.ix.8`却同意复明盲人无法立即认出由触觉认识的球与立方体，`II.ix.8–9`还直接讲到色影→立体的习惯性判断。这是**可真实定位的张力，也有洛克自己的习得判断模型**。莫利纽1688提出、1693再提、**1694第二版才收入**，不是1690初版已有问题；本批读开放后世电子文本，**没有1694第二版纸本页图**。
- **S351 Berkeley《视觉新论》1709 原作实读选段**：https://www.gutenberg.org/files/4722/4722-h/4722-h.htm 的§§1–3、41、132–133，论距离非视觉即时给出、视觉/触觉形状异质性与Molyneux问题对`common sensibles`的反驳；现代PG电子转录**不是1709实体一印页图**。Condillac1754第三部第四章**明确称Barclai为先行者**，不能把上述思想均算Condillac独创。
- **旧S346 Condillac1754原著本批扩读**：https://fr.wikisource.org/wiki/Trait%C3%A9_des_sensations/Seconde_partie 第二部第四章（两处自体触觉互相响应/外物无自我回应；`résistance/solidité`与内外区分），https://fr.wikisource.org/wiki/Trait%C3%A9_des_sensations/Troisi%C3%A8me_partie 第三部第一章触觉将嗅觉对象归于花、第四章批Locke/Molyneux部分正确但未推广大小/距离/方位/形状、第五章Cheselden受术者早期观察、第六章建议避免引导问题/短期不许触摸/玻璃隔间。**真法文原作全文可检索页面的指定章节实读，仍未亲眼核古本印页影像**；玻璃隔间是**拟议实验**而非已执行结果。
- **S352** Alexander Wentzell, “Locke on the Molyneux Question: A Sensible Point View”, *Canadian Journal of Philosophy*, vol54(1),**期次Jan2024:30–42，而官网实际2025-01-13在线发表、©2025**，DOI10.1017/can.2024.37，https://www.cambridge.org/core/journals/canadian-journal-of-philosophy/article/locke-on-the-molyneux-question-a-sensible-point-view/2E4DA5E309448C23692957F2BDA4F66A ，Cambridge **CC-BY开放完整HTML**：本批直接读Abstract、§§1–6和Conclusion、部分脚注；主张感觉可给最小空间点而整体图形由理解力形成，以调解Locke的`II.v`与`II.ix.8`张力，属于**一位学者的完整争论方案，不能冒充最终共识**。
- **S353** Stanford Encyclopedia of Philosophy《Molyneux’s Problem》**2026-01-08修订** https://plato.stanford.edu/entries/molyneux-problem/ 的开头、§1–2阅读，为Locke1694第二版及Molyneux1688原信的可靠历史书目定位；它是**二手研究条目，不是原信实物**。
- **旧S11/S24 Russell后世数字见证补读**：https://thephilosopher.net/russell/wp-content/uploads/sites/148/2024/10/The-History-of-Western-Philosophy-Bertrand-Russell.pdf 的《Locke》p604–608及《Berkeley》p647–655文字层，PDF screenshot index0目视到是**机器再排版目录**而不是1945原印本。Russell确实**提Berkeley1709《视觉新论》**，在讨论《海拉斯与斐洛诺斯》时述评**空间距离是经验判断而非首次视觉直接所见**；不能说全书没有视觉习得问题。本次对此PDF的`Molyneux`/`Molineux`/`Condillac`查找均没匹配，**只约束这一份后世再排版文字层**，不构成1946 UK实际印页“绝无名字”鉴定。

**实质修订**：`R07E-C01/C02`已真实写入四作者分层，保留Russell的Berkeley视觉论贡献，精确指出缺失的是Condillac身体—外部对象—感官学习—实验方案的发展性解释；洛克与贝克莱原先已有的论证不能算作Condillac独创。R07既有26张卡全部provisional/0 verified；总来源卡353，不启用/触发/创建/运行Actions/CI、PR仍Draft。

## R07-G（2026-11-07）｜孔德不是科学家的名字，而是“知识体系→社会研究→社会权威”的试验案例

- **S354 Comte原著1830首两讲真实选段深读**：*Cours de philosophie positive*, tome I, 1830，原法语PG全文（Project Gutenberg电子转录据BnF/Gallica底本）https://www.gutenberg.org/cache/epub/31881/pg31881-images.html 第一课三阶段、理论与观察循环、科学为何不能只是未经组织的事实、社会物理学；第二课科学排序（先列五类天文学/物理/化学/生理/社会物理，随后加数学作第一门成六类）、学科专门化与过度分裂、社会物理不可化作个体生理学附属、理论逻辑秩序与现实科学史非一回事。本轮**确实目视1830原刊印页1和5**：巴黎数学史课程扫描https://webusers.imj-prg.fr/~david.aubin/cours/Textes/Comte_Cours_01short.pdf ，Web PDF screenshot indices0、4成功；该短PDF仅第一课部分，未核第二课原印影像，且本项目**不是六卷全部实读**。BnF原著六卷1830–42目录 https://catalogue.bnf.fr/ark:/12148/cb30262797k.public 仅作版次确认，不是独立原著作者第二票。
- **S355 J.S.Mill1865原作者针对孔德的完整著作选段实读**：*Auguste Comte and Positivism* (1865), https://www.gutenberg.org/cache/epub/16833/pg16833-images.html **Part I 与Part II真实主体段落**（早期课程的优点、三阶段/等级分类、拒绝独立心理学与内省的缺陷、以生理/颅相学替代的争议、后期哲学家集团试图管理教育与研究的权力方案）均有直接论证；没有逐字穷读全部200页脚注，PG转录**非1865首印页图**。Wellcome公有领域原1865实体版数字馆藏 https://wellcomecollection.org/works/e8p4rpaa 只核书目信息，未打开影像。**不能把Mill本人1865的批评错称为直接实读Comte后期1851–54四卷的原作者文本**。
- **S356 SEP Comte专门条目**：https://plato.stanford.edu/entries/comte/ 首2008、**2026-01-13实质修订**，本轮读§4.1—4.4、§5相关及导论，补分类、社会学/科学史结合与早晚思想分期；该条目提Mill与Comte通信**1841–1846**以及Harriet Martineau **1853**英译传播，**本项目未直接读1841–46原信或Martineau全译本**。三阶段必然史学的证据欠缺、后期科学→宗教方案的政治争议均保留，不把19世纪实证主义直接等同逻辑实证主义。
- **原Russell旧S11/S24扩读**：后出PDF https://thephilosopher.net/russell/wp-content/uploads/sites/148/2024/10/The-History-of-Western-Philosophy-Bertrand-Russell.pdf 文字层读《General Characteristics》约492，《Rise of Science》约525–539，《The Utilitarians》约773–780，《The Philosophy of Logical Analysis》约828–836：Russell肯定科学权威可修正、局部且非政府性，也讨论Bentham、James/John Stuart Mill的伦理政治；**未讲清Mill与Comte关于科学分类、心理学和社会研究权威的争论**。科学兴起章节谈17世纪，不能单独因其中无1830 Comte判错。Web PDF首页已目视其现代重排目录，不是1945第一印或1946UK原本；在该转录里查Comte无匹配，**未核1946UK实体全文零次提名**。
- **旧Le Roy1947 S343** 的`R07D-C03`实质补充Comte原著与Mill1865的真实原论证，详见[批判研究](../02-annotations/R07-g-comte-mill-positive-science-society.md)、[多层矩阵](../03-comparisons/R07G-COMTE-MILL-SCIENCE-AUTHORITY-MATRIX.md)、[三张差异化论证卡](../02-annotations/R07G-COMTE-CLAIMS.json)。来源 **353→356**；R07旧26卡+R07G三卡=**29卡全provisional、0 verified**，没有独立哲学审读，不运行/创建/启用/触发任何GitHub Actions/CI，PR#41仍Draft。

## R07-H（2026-11-07）｜孔德后期原文直读修正密尔“精神专制”解释的过强概括

- **S357 新增实读孔德自己后期原文**：Auguste Comte, `Système de politique positive` (1851–54)，卷II（**1852**）原著具体`II,301–305, 311–321, 358–360, 372, 379–389`。加拿大魁北克大学体系UQAM《Classiques des sciences sociales》在线146页选编PDF https://classiques.uqam.ca/classiques/Comte_auguste/systeme_politique_positive/systeme_politique_positive.pdf ，**直接读法文实质段落并成功用Web PDF screen页索引50、51、52、53、57、58目视编辑版页51–54/58–59**。前一次anthropomada镜像PDF的screen0/54超时，不能算成功影像核验；本批成功图核的是UQAM原站**同一编辑选本**。编辑说明其引用1912版声称同原初版本，但编者明确**选择摘录、现代化拼写、加标题且节略多处**；故属于孔德原作者段落的**后世选编实读**，**绝不是1852初印实体页图、不是1851第一卷或1854第四卷全文**。BnF卷II1852初版书目 https://catalogue.bnf.fr/ark:/12148/cb36044428g 确认卷次与出版年，不把馆藏当正文。原卷与编辑页是两个独立页标。
- **原文决定性句意**：II311–314区别`l'un qui commande les actes, l'autre qui modifie les volontés`（一个命令行动、另一个影响意志）。II319–321**明确不许教士/哲学家掌握世俗政治权力或财富**，担忧命令行政会腐蚀其知识/道德使命。II301–305给宗教社会对国家的独立与精神性的全局连续功能。II379–389赋予集中系统教育、划定科学探索当时限度、教士/公众参与普遍教化的秩序职能。II372女性道德力量在其构想中获得尊崇同时**被限制外部劳动和家庭直接世俗指挥**。
- **旧S355 Mill1865原作者著作 Part I/II本批针对性回读**：https://www.gutenberg.org/cache/epub/16833/pg16833-images.html ，先承认社会分工、科学专门知识的普遍信任与道德教育价值，再区分这与**由中央精神团体审核所有人的独立判断、制定个人具体义务和学校教育**之间的巨大距离；PartII还承认Comte拟议制度留**言论、出版、结社自由**的部分安排。反对科学研究按眼下利益被预判为无用，有科研长期偶然成果的哲学论证。**但具体禁止某种天文/数学研究的Comte自己原句，本批卷II选摘不包含可直接逐句核对的全文位置**，不要误说Mill每一控诉都已被被批评者自述直接核证。
- **研究成果**：[R07-H法文原文与密尔双向论证](../02-annotations/R07-h-comte-spiritual-power-mill-critique.md)｜[精神/世俗权威矩阵](../03-comparisons/R07H-SPIRITUAL-TEMPORAL-AUTHORITY-MATRIX.md)。真正修订原`R07G-C03`和`R07D-C03`，**不增重复候选论证卡**；来源定位卡**356→357**，R07仍**29张全provisional/0verified**，无独立哲学审读、无1945US/1946UK原印页，PR#41仍Draft，不运行/启用/创建/触发 GitHub Actions/CI。

## R04-A（2026-11-07）｜尼采“鞭子”叙事层与1886反平权论证：2016批判校记点名Mill的早稿

- **旧S42** Russell《西方哲学史》Nietzsche章第三方印页标签约p767，“Forget not thy whip”引文后以“怕女人、九成女人会夺鞭”讽刺作者。此轮独立网页引用仅可辅助定位，**原1945美版首印/1946 UK实页均未校**。应批其**省略叙事说话者与无独立证据的心理归因**，而非给他制造“逐字断言Zarathustra直接命令鞭打女性”这句不存在的原话。
- **S358 尼采《查拉图斯特拉》德文原文一章及后续章节实读**：https://www.gutenberg.org/files/7205/7205-h/7205-h.htm 第一部《Von alten und jungen Weiblein》全篇实际读到**老妇人**讥讽查拉图斯特拉少懂女人、最后由她赠“别忘了鞭子”；第三部《Das andere Tanzlied》“生命”作为女性化角色嘲讽挥鞭只是噪音。非1883原初首印照片；Austria-Forum标1885实体数字原版 **p60** https://austria-forum.org/web-books/en/zarathustra00de1885isds/000060 正文读到、提供图片，但p61/62原场景末尾网页访问失败，**未完成整段古印影像校验**。已有S44旧英译系同作品，不算独立作者。
- **旧S43《善恶的彼岸》德国原作者正式文本§231、§237[a]、§238–239扩读** https://www.gutenberg.org/cache/epub/7204/pg7204.html 。§238明确反对`gleiche Rechte`、`gleiche Erziehung`等，以`Besitz`、`verschliessbares Eigenthum`和`Dienstbarkeit`表述女性物化与从属；§239反女性法律、经济独立。后出数字转录不是1886首印，且§237[a]可能容多种读法，不得以反讽直接抹掉§238/239实质。
- **S359 Andreas Urs Sommer2016 Heidelberg Academy权威**《Historischer und kritischer Kommentar zu Nietzsche: Jenseits von Gut und Böse》印页**655、666–671**由海德堡官方网页OCR逐页实读。https://digi.hadw-bw.de/view/nietzsche_kom5_1/0686/text_ocr 印页666原稿转写（KGW IX4 W I7,29）**曾点名“St. Mill”与“Eugen Dühring”**为女性解放同情者；印页667 https://digi.hadw-bw.de/view/nietzsche_kom5_1/0687/text_ocr 编者评述还核Mensch→Mann语境；p655 https://digi.hadw-bw.de/view/nietzsche_kom5_1/0675/text_ocr 引尼采藏书中Mill《The Subjection of Women》1872德译本与Jenny Hirsch女性解放前言；pp668–671细究JGB239古希腊、劳动和女性法律独立议题。**这是学者依据KGW档案整理的古稿异文，本项目没有自己读到KGW原稿照片**；不能误称1886成稿仍有Mill及Dühring名字。旧S244/S245亦Sommer2016同一评论著作的不同页，计一次学者。
- **S360 Mill1869本人《The Subjection of Women》第一章开篇与限制自由举证责任的作者原论证直接读** https://www.gutenberg.org/cache/epub/27083/pg27083-images.html ：反对一性法律从属、主张无权利特权和能力障碍的平等；非1869首版页图、未读全四章。**别与旧S355 Mill1865《Auguste Comte and Positivism》混成同一本书**。
- **S361 Jean McConnell Graybeal1990 Indiana University Press** *Language and “The Feminine” in Nietzsche and Heidegger* 第III章，开放出版社索引正文确可读到**老女人与“生命”反讽、`Weib`/ `Frauen`语义差异**的实质片段 https://publish.iupress.indiana.edu/read/language-and-the-feminine-in-nietzsche-and-heidegger/section/a3eef786-013f-4b0d-9910-765b0b6433ab ，但web.open动态页面只返站点壳，**不能称整本/按页完整读完**。出处元数据 https://iupress.org/9780253205896/language-and-the-feminine-in-nietzsche-and-heidegger/ ；这只是竞争文学解释，不等于其反讽读法已被Nietzsche官方认证、也不是项目独立审稿。
- **原R04-C05已实际远端修订**，见[新研究正文](../02-annotations/R04-a-whip-mill-draft-and-gender-critique.md)和[证据判决矩阵](../03-comparisons/R04A-WHIP-MILL-GENDER-MATRIX.md)。新增来源定位卡**357→361**，R04原8张全provisional、0verified，R07的29张独立保留、不叠加计算。整轮只改本书分目录，PR#41仍Draft，**未触发/运行/启用/创建Actions/CI**。

## R04-B（2026-11-08）｜§257–259真“自证”的必要性、Sommer2016逻辑反例与Russell主动加入的生物假设

- **未新增重复来源卡**：总定位源 **361张不变**，R04八张仍全部provisional、0 verified。本批实际研究成果 [正文](../02-annotations/R04-b-rank-exploitation-russell-logic.md)｜[论证矩阵](../03-comparisons/R04B-RANK-EXPLOITATION-ARGUMENT-MATRIX.md)；**真回写`R04-C03`和`R04-C04`** 的原典定位、Russell解析、逻辑压力、正面鉴赏等，不为一个论点机械创建四张新同义卡。
- **旧S43作者本人德文1886《善恶的彼岸》§§257–260完整段落直接复读**：https://www.gutenberg.org/cache/epub/7204/pg7204.html 。§257除现实社会等级/某种意义奴役外，提其产生的人格内在自我超越，末段称贵族先强在心灵`seelisch`非肉体`physisch`；§258把多数人降作`Sklaven`/`Werkzeugen`以供贵族自视社会目的；§259把剥削说成有机体生命之属性，却又容许相近成员团体内互不侵犯、限制暴力。§260两类道德也可混合。**非1886初印纸页**，旧Zimmern英译S48与S43为同一作品不新增一名作者。
- **旧S359/旧S244/S245全是Sommer2016同一部批判注释**：本批通过海德堡科学院官方版面OCR实读新印页**729–746主体选段**。具体：p731–732 https://digi.hadw-bw.de/view/nietzsche_kom5_1/0751 与 /0752 提研究者不能把§257的现实社会奴役完全“精神化”，却也区分社会外部发生条件和内部自我超越永续必要性；p737 /0757 以贵族**自我理解、拟态阶层话语**为§258竞争读法，而非无条件地认定全体社会政体应为如此；p742–743 /0762 和 /0763 **直接批§259“减少侵犯=否定所有生命活动”的二分推理**，同一贵族团体本身就须内在互相克制；p744–745 /0764、/0765 加入生物学/社会主义对话背景，Dühring作为反剥削论敌；p739–740 /0759、/0760 提到Sipo Matador误被安置在Java和较可能来自巴西的真实植物/史料问题，**本批未独立完成植物学图录证实**。部分页/0758触发网站Anubis保护，不冒称完整逐页视觉校订。读的是公开专业学术原文OCR，**不等于亲眼读1885/86 KGW/Nachlass手稿叶或1886原刊**。
- **Russell原文再读，旧S11/S42本书同一作者见证**：https://thephilosopher.net/russell/wp-content/uploads/sites/148/2024/10/The-History-of-Western-Philosophy-Bertrand-Russell.pdf 通过文本层实际读Nietzsche章原印页标签**768–771**及邻段。**Russell有明确条件标记**：`not clear whether... congenital ...education/environment`后**亲口`I shall therefore assume`**胜者/后裔具有遗传生物优越，才提出自己的`fair analysis`；不可用来证明尼采1886§257直接论证遗传人种模型。Russell严谨区分“贵族政体可以为大众福利工具”与“仅贵族幸福是目的”的伦理等级，也把现代表达成警察国的自我破坏风险限**our time**，并区分政治后果论与客观伦理问题；**这应被肯定**。Web PDF screenshot索引0可见它是现代**重排**目录，原书1945首印/1946UK具体页仍未核。没有触发、创建、运行或启用Actions/CI；[PR#41](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/41)仍Draft。

## R04-C（2026-11-08）｜Russell虚构Buddha/Nietzsche与怜悯的三种不同概念

**实质交付**：[完整研究](../02-annotations/R04-c-buddha-nietzsche-sympathy-ethics.md)｜[三类原典对照矩阵](../03-comparisons/R04C-BUDDHA-NIETZSCHE-VALUE-EVIDENCE-MATRIX.md)。**原R04-C08多字段真实修订**，只给原R04-C02增加相邻话题交叉定位而不冒称其已经完成GM I§10新研究。R04仍8张全provisional/0verified；来源卡由**361→367**，6张新增S362–S367，没有外部项目同行实质审稿、不得合并或运行Actions/CI。

- **Russell旧S11/S42本批定点真实重读**：作者Nietzsche章末重排原印标签**770–772**，第三方2024电子排版全文PDF https://thephilosopher.net/russell/wp-content/uploads/sites/148/2024/10/The-History-of-Western-Philosophy-Bertrand-Russell.pdf 。他主动将佛陀与尼采安排进《约伯记》式上帝法庭，虚构佛陀还谈Jesus、近代医生和科学；坦承赞同的是**自己想象的佛陀**，无法用科学/数学证明最终伦理取舍；**佛陀也主动肯定爱、知识、科学、医学、诗歌与美的正面价值**，没有被罗素本人写成纯求不存在。Russell断言Nietzsche的`complete absence of sympathy`若是“拒绝普遍同情最高原则”有文本根源，若是字面“没有其他人关怀”则过强。Web PDF screenshot **index0**成功，只确认**现代重排目录**，未对1945US/1946UK一印实体正文逐页影像校验。
- **S362 Nietzsche《快乐的科学》BookIV §338原作者德文完整段落实读**：https://www.textlog.de/nietzsche/schriften/froehliche-wissenschaft/der-wille-zum-leiden-und-die-mitleidigen ，第一版1882，在线文本是**后世数字转录非初印页**。Nietzsche从受苦者认识论及自主性质疑好心者不知个别遭遇就代替当事人决定，抹去其`Werth`/`Willen`；不等于一切受苦对所有人都必有益。
- **旧S358《查拉图斯特拉》第二部《Von den Mitleidigen》原作者德文全篇本轮扩读** https://www.textlog.de/nietzsche/schriften/zarathustra/von-den-mitleidigen ：Zarathustra承认曾帮助苦者、提醒施助不可让其蒙羞并尊重`Stolz`、朋友应是“硬床”式安慰，却也尖锐批评怜悯/乞丐/软弱；**人物叙事词≠尼采全部心理事实**。旧S43《善恶的彼岸》§225德文作者原段实读 https://www.gutenberg.org/cache/epub/7204/pg7204.html ，有`höheres fernsichtigeres Mitleiden`及`Mitleid gegen Mitleid`，仍属非平等精英式怜悯。旧S359与S244/S245同一Sommer2016批判注释，官方海德堡印页629 https://digi.hadw-bw.de/view/nietzsche_kom5_1/0649 已读`Mitleid der Härte`学者解释，不当作第四位独立见证；未看原实体影像。
- **S363 Nietzsche自己《反基督者》§20德文整节实读** https://www.nietzschemind.com/books/the-antichrist/read/de/ac-20/ ，连到eKGWB original coding；必须写**1888撰写、1895死后发表**（SEP Nietzsche Life and Works书目 https://plato.stanford.edu/entries/nietzsche-life-works/ 核）。Nietzsche称佛教比基督教更现实、焦点由罪转向痛苦、赞`Gütig-sein`善良与避免`Rache`/`ressentiment`，同时批佛教为`décadence`和所谓自我疗法；**不能强言彻底反佛教、也不能称他赞成佛教普遍慈悲伦理**。后出电子德文，非1895第一印页图。
- **S364 早期《慈经》Khp9＝Sn1.8具名译者Thanissaro Bhikkhu现代英语译本** https://origin.dhammatalks.org/suttas/KN/Khp/khp9.html **全文与脚注实读**：对强弱远近全部生命的善意，正直、无害与训练；他关于母子譬喻的译者注，限定对“护持无限善意之心”的修辞解释；不是早期佛陀亲笔，也不是该译者与SuttaCentral另一译文合算两名古作者。
- **S365 早期《转法轮经》SN56.11同一Thanissaro现代译者** https://origin.dhammatalks.org/suttas/SN/SN56_11.html **完整主论证与译注实读**：反沉溺享乐与自我苦行两极、八正道、苦因的**贪爱含渴求不存在**、止苦乃止贪而非杀死生命，不能将“无痛就是全然不存在”当经典主张。两个经文本身是不同材料，译者仍一个人；未读巴利实物写本或批判校本。
- **S366 Christopher Janaway**，“No-self and compassion: Nietzsche and Buddhism”，*European Journal of Philosophy* **31(4)(2023):950–966**，DOI10.1111/ejop.12826，Wiley https://onlinelibrary.wiley.com/doi/10.1111/ejop.12826 官方标**2022-09-05线上首次发表**。本轮**只读官方Abstract+出版信息**（全文按钮403），主张即使尼采和佛教都质疑独立自我，也不必推导规范意义上的普遍慈悲一致；包括与Śāntideva相关理论**只读Janaway摘要，未读寂天任何经论原段**。不声称全文已核或学界共识。
- **S367 SEP** “Ethics in Indian Buddhism”，2010首发、**2024-02-01修订** https://plato.stanford.edu/entries/ethics-indian-buddhism/ 导论及§1–3正文实读，指出佛教伦理涵盖戒行、修心、善巧实践及多样传统，`mettā`不机械等于西方`sympathy`或Nietzsche的`Mitleid`；不是佛陀一手本人写作、也没有把各宗派完整研究。


## R04-D（2026-11-08）｜怨恨发生学与反嗔恨的独立原著对读

来源定位卡**367→371**（S368–S371新增4张；总数是定位卡而非371个独立研究者）。R04仍原**8张provisional/0verified**，本轮实质回写原R04-C02和其证据账；未改R01/R02/R03/R07候选数。研究正文：[R04-D](../02-annotations/R04-d-ressentiment-buddhist-anti-hatred.md)；[推论矩阵](../03-comparisons/R04D-RESSENTIMENT-ETHICAL-JUSTIFICATION-MATRIX.md)。

- **旧S254扩读 Nietzsche GM I§§10–13** [逐节德文电子转录I§10](https://www.nietzschemind.com/books/on-the-genealogy-of-morality/read/de/gm-i-10/) 与§§11–13；非1887首印实物。§11认可贵族对外确有真实残酷，§12独立带入卓越反平庸价值，§13猛禽/羔羊涉及力量和主体同一，不应偷换“描述力量”与“压迫的正当性”。本批不重新虚增独立来源作者卡。
- **Russell旧S11/S42实读pp765–768**：2024现代转排PDF文字层，截图index0只是现代排版目录，非1945首印。Russell承认Nietzsche对恐惧型宗教德性的批评可能有效，区分“自然慈爱”和“怕惩罚的圣徒”，但又以作者自己的尼采心理恐惧归因攻击其思想，有对称的发生学风险。
- **S368 AN 5.161** [Thanissaro完整现代英译](https://www.dhammatalks.org/suttas/AN/AN5_161.html)，五种止嗔方法，包括“暂不留意”和“行为后果自负”，不等于对伤害放弃道德评价。
- **S369 Dhp3–5** [巴利/多种现代英译并列](https://nanda.online-dhamma.net/tipitaka/sutta/khuddaka/dhammapada/dhp-contrast-reading/dhp-contrast-reading-en-chap01/)：反刍受害记忆与怨恨循环；与GM的`ressentiment`只能功能比较，不作语义严格同一宣称。
- **S370 Poellner2011** Cambridge官方可见的是章节**引言节选**（不是整章！），作者自己提出发生学谬误的挑战和谱系如何补强的候选解释；前轮只通过Sommer2019二手提到该作者，这轮是直接看到原作者正式出版物的可见导论。[出版社](https://www.cambridge.org/core/books/abs/nietzsches-on-the-genealogy-of-morality/ressentiment-and-morality/FEA2777E18000E723A3C2832ADADDBE9)。
- **S371 Prescott-Couch2024** *Mind* 133(531):623–650，[出版社/DOI](https://doi.org/10.1093/mind/fzae008) **摘要与书目级**：当代对谱系价值的竞争解释（现代道德实践统一性），**未读正文**，不冒充已否决其他路线。

阻塞：Nietzsche1887/KGW实物页、Russell1945/46初印、佛典巴利专业批判校本、Poellner/Prescott-Couch全文与独立外部学术审读。仅罗素分书范围；Draft PR #41不Ready、不合并、没有创建或运行Actions/CI。


## R04-E（2026-11-08）｜认识论、真理价值与权力意志的条件推理

研究正文：[R04-E](../02-annotations/R04-e-truth-perspectivism-value-and-will.md)；[证据/逻辑矩阵](../03-comparisons/R04E-TRUTH-PERSPECTIVISM-ARGUMENT-MATRIX.md)。**旧原C01实质回写**，R04不新增机械同义卡，仍8张provisional/0verified；来源定位**371→373**，新增S372–S373两张（一件尼采作品源＋一位现代学者批判注释），不是2个独立古典哲学家。

- **Russell旧S11/S42扩读** *A History of Western Philosophy* Nietzsche chXXV 第759–761页及上一章第758–759页；2024网络文字重排版PDF https://thephilosopher.net/russell/wp-content/uploads/sites/148/2024/10/The-History-of-Western-Philosophy-Bertrand-Russell.pdf 。作者原句是没有创造新的**technical**本体论或认识论理论，且主动限定将讨论伦理/宗教，非“尼采没有任何知识论思想”。**Web PDF截图index0显示现代目录，非1945US/1946UK首印正文影页**。前章叔本华“意志优位知识下降”真实为该叙事铺垫。
- **Nietzsche旧S43 JGB1886原作者德文电子版** https://www.gutenberg.org/cache/epub/7204/pg7204.html 本轮完整定点阅读§§1–5、22–23、34、36。§1追问求真价值；§4有利生存的错误判断不等于全盘真理否定；§23将心理解释通往根本问题；§34真/表象怀疑；**§36只提出多重条件假设与尝试推演**，不能冒称已证明物理宇宙只有权力意志。还在§22有解释相争而非简单否定一切观察的文字。
- **新S372 Nietzsche FW**：§110的现代德文全文在[Textlog](https://www.textlog.de/nietzsche/schriften/froehliche-wissenschaft/ursprung-der-erkenntnis)、Projekt Gutenberg第三卷定位，属于**1882首版**；§344[Textlog全文](https://www.textlog.de/nietzsche/schriften/froehliche-wissenschaft/inwiefern-auch-wir-noch-fromm-sind)属于**1887扩充第二版新增第五卷**；eKGWB [尼采学术电子版目录](https://www.nietzschesource.org/texts/eKGWB/FW)交叉核。两节作者同书不同出版阶段，未核1882/1887实体书页。
- **旧S253扩读**：Sommer2019科学院批判注释GM III §12 **印页468–469**，[Heidelberg /0487](https://digi.hadw-bw.de/view/nietzsche_kom5_2/0487/text_ocr)及[/0488](https://digi.hadw-bw.de/view/nietzsche_kom5_2/0488/text_ocr)官方OCR直接读。该段多视角的“客观性”有正面认知意图，也可作《道德谱系学》方法自我批评；他对Leiter/Dellinger的介绍属二手，非这些学者本文原著亲读。与前R01-V的Sommer2019是同作者同书，不增独立学者票。
- **新S373 Sebastian Kaufmann**2022海德堡学院 *Historischer und kritischer Kommentar* FW§344，**印页1283–1285**，官方[数字OCR /0242](https://digi.hadw-bw.de/view/nietzsche_kom3_2_2/0242/text_ocr)及[/0243](https://digi.hadw-bw.de/view/nietzsche_kom3_2_2/0243/text_ocr)和[/0244](https://digi.hadw-bw.de/view/nietzsche_kom3_2_2/0244/text_ocr)真实读：解释科学的真理绝对承诺、求真意志的自我质疑、Walter Kaufmann–Danto–Stegmaier竞争诠释；**Sebastian与Walter Kaufmann不是同一人**，没有读所转述学者全文。
- **旧S46 SEP Friedrich Nietzsche** https://plato.stanford.edu/entries/nietzsche/ ，2026-06-25实质修订条目的第3、6.1、6.2节本轮重读；客观概述权力意志是心理／形上／价值表达等不同学术竞争，不当独立定案。 

本轮只有原件、明确已读学者OCR及综述；仍未见一印实体图、手稿、完整引用二手争论文献及外部学术独审。所有变更限定Russell分书，不创建/启用/运行/触发GitHub Actions/CI；PR #41 Draft、不合并。


## R04-F｜2026-11-08 引文原笔记真正识别

新增S374–S377，来源定位373→377，原8张R04论点卡全部provisional/0verified，不造同义卡。**Russell p763–764**实际先明引《权力意志》女性舞蹈句，来自后编§943；后一条“女性羞耻”明确引JGB§232（生前1886出版），不能混成两条遗稿。新S374读取[后编德文§943](https://projekt-gutenberg.org/authors/friedrich-wilhelm-nietzsche/books/der-wille-zur-macht-ii/chapter/8/)1922电子文本及[1906编辑者后记](https://projekt-gutenberg.org/authors/friedrich-wilhelm-nietzsche/books/der-wille-zur-macht-i/chapter/28/)数字文本；新S375读[1913 Ludovici英语§943](https://www.gutenberg.org/files/52915/52915-h/52915-h.htm)（同Russell极似但`women` vs `woman`，不得硬认特定实体底本）。新S376实读[Nietzsche原笔记1885 KSA11 35[76]](https://ksa.apoliteia.ru/11_35)，原题给`Vermischte Meinungen und Sprüche`拟写序，**非《权力意志》作者定稿**。新S377读[Claus Zittel2021原创研究](https://iris.unive.it/bitstream/10278/3745124/2/Briefaufsaufsatz_Nietzscheforschung2021.pdf)印页12–14文字层：该清单与信札、身份/掩饰有关，不能直接当JGB第九章稿本核心；PDF screenshot尝试403，不能称已视觉校勘。1901初编是否含该句其他号码、1885原亲笔和34[65]异文、1906初印及Russell1945初印仍未核。正文[这里](../02-annotations/R04-f-will-to-power-943-origin-and-russell.md)，[矩阵](../03-comparisons/R04F-WILL-TO-POWER-943-TEXTUAL-STEMMA.md)。不运行/创建/触发/启用Actions/CI。


## R05-D｜2026-11-08亚里士多德未来海战、波爱修斯与经院逻辑

来源定位卡**377→382**（S378–S382新增5张，Boethius S379/S380是同作者同一作品不同现代见证），R05此前A8/B6/C8=22候选卡，本轮新增**一个真正独立的新问题R05D-C01→23张provisional/0verified**，并定向回写既有R05B-C01。旧R05B审计快照未覆写。

- **新S378**：[Aristotle《解释篇》IX 18a28–19b4](https://aristotle.johnhboyer.com/Int/book/1/) Minio-Paluello1949希腊编辑本文与Edghill1928英译全文定点读；未来个别陈述、宿命论假设、行动商议/衣服与海战析取必然性之区分；非古代手稿影像。
- **新S379**：[Boethius《哲学的慰藉》V.6 §§25–31拉丁](https://monumenta.ch/latein/text.php?hide_apparatus=1&inframe=1&level=4&links=1&rumpfid=Boethius%2C+Consolatio+Philosophiae%2C+Liber+5%2C+++6+1&tabelle=Boethius) 1935现代版电子转录实际读，`necessitas simplex/condicionis`；不是同作者另外的《解释篇》第二评论。**新S380** [1918英拉对照](https://www.gutenberg.org/cache/epub/13316/pg13316.html)同段对译，英文来自1609 I.T.经Stewart修订，第二证人非第二古代学者。
- **新S381**：[SEP2025修订未来偶然命题](https://plato.stanford.edu/entries/medieval-futcont/)§§1–2，专业二级解释Abelard`Dialectica`211.30–32/213.17–20和Buridan`Quaestiones longe Perihermeneias`I.10的“真/假”与“确定真/假”之别；**这两部拉丁原篇本轮没读**。与旧S226的Buridan《Tractatus de consequentiis》不同书。
- **新S382** [Jason W Carter OUP DOI](https://doi.org/10.1093/oso/9780192885197.003.0002)，2024网络出版、卷标Winter2022，**只读摘要与书目**，正文访问受限；竞争读法不可称定论。
- **Russell旧S11/S58/S59**网络重排pp195–202实际读：他高评亚氏首次逻辑革新，批学校三段论僵化及2000年停滞，但没有在ChXXII具体翻译海战；本轮检验广义量词而不是纠正不存在的引文。Web PDF screenshot index0仅见现代目录，Russell1945首印没核。

[研究正文](../02-annotations/R05-d-future-contingents-necessity-and-medieval-reception.md)｜[矩阵](../03-comparisons/R05D-FUTURE-CONTINGENTS-MODAL-MATRIX.md)。仍待Russell首印、古希腊/拉丁原始手稿、Abelard/Buridan原篇、Carter全文、独立同行研究审核。未运行/创建/启用/触发Actions/CI。


## R05-E｜2026-11-08 Abelard真值与预知模态、Buridan时态语义一手升级
新增S383–S384，来源定位卡**382→384**。R05此前23张候选，这批新增两个真正有独立论证内容的R05E-C01/02，**总25张provisional/0verified**；未声称外部专家独立审核，也不冒称1945/46 Russell原印、经院古稿校勘。旧R05-D原件与结论保留。
- **S383** Peter Abelard，*Dialectica*，L.M.de Rijk1970编辑拉丁的[Logic Museum在线转录](https://www.logicmuseum.com/wiki/Authors/Abelard/dialectica/Pars_2/5)，本轮实际直接阅读 *De propositionibus de praeterito et de futuro* 至 *De fato seu providentia divina* 和 *De solutione suprapositae argumentationis*；[另站PDF](https://web.documentacatholicaomnia.eu/03d/1079-1142%2C_Abaelardus%2C_Dialectica%2C_LT.pdf)显示编辑来源/纸面/211/–/214/但仅文字层，screenshot请求502，未见印页照片。主要证据：`eventus indeterminatus`→`indeterminate verae vel falsae`，`certum`≠`determinatum`，神预知异议中`possibile`修饰域不同、`alterutra`（任一）不等于已指定一方。只有Abelard这一个古代作者，不把两个网站登记成两名。
- **S384** Roberta Magalhães Miquelanti，“Buridan on Future Contingents”，*dois pontos*18(1)，[学术期刊完整PDF](https://revistas.ufpr.br/doispontos/article/download/71998/51858/386315)，**文件印页168–176写2021，部分数字书目写2023**，本轮论文正文 I–IV全文文字层实读；其中确实引 Buridan `Quaestiones longe super librum Perihermeneias` I.10 拉丁（脚注3/4/9/13，所据van der Lecq1983版p45–49/56），**仅原作者选段引语，非原完整篇独立直读**。论文介绍`suppositio`/`ampliatio`、未来时态指称与言说/评价语境；MacFarlane2003是论文现代类比，不宣称Buridan已提出整套现代形式模型。web PDF screenshot page7超时，未完成页图核验。
- 研究全文：[R05-E](../02-annotations/R05-e-abelard-foreknowledge-buridan-temporal-semantics.md)，[跨层矩阵](../03-comparisons/R05E-TRUTH-FOREKNOWLEDGE-TEMPORAL-MATRIX.md)，[结构化候选卡](../02-annotations/R05E-medieval-future-claims.json)。保持原PR #41 Draft；不运行/创建/触发/启用Actions/CI，不合并。


## R06-D（2026-11-08）｜未来偶然命题：法拉比两解、伊本·西那原语与2025学界争论
来源定位**384→387**（只3个不同文献入口），R06候选**A8+B3+C7+D2=20张provisional/0verified**；R05保持25张不变。前R05-F van der Lecq1983 Buridan QSPH I.10仅正式出版目录/高校馆藏可见，**全文本轮没有合法读到**，依HANDOFF止损转R06，未给它杜撰新来源卡。
- **S385** Peter Adamson, “The Arabic Sea Battle: al-Farabi on the Problem of Future Contingents”, *Archiv für Geschichte der Philosophie* **88(2)(2006):163–188**，[LMU机构开放正式出版PDF](https://epub.ub.uni-muenchen.de/15825/1/oa_15825.pdf)；本批实读§I–III及结论/关键脚注，成功Web screenshot核真实印页166、177；提出法拉比在《解释篇》释亚里士多德时的A解与讨论神预知时B解（并不能无条件确认作者真信第二解）。他引用原阿语校本及Zimmermann英译，但**我们没有直接读取法拉比完整阿文编辑本/古稿**。
- **S386** Ginevra Tozzi, “Future contingents in Avicenna’s reworking of De Interpretatione”, 2025 佛罗伦萨出版者[开放论文集完整PDF](https://media.sefeditrice.it/files/4d4eaecf-b45f-4266-be9f-7ffaa80ac3de)，印pp29–49相关正文与结论实读，编辑本页标《治愈之书·逻辑·解释篇》I.10 **70.10–75.13**、II.4 **117.16–18**与英译选段。作者主张“时间/原因/条件必要性维护二值”的竞争性读法，**仍是现代学者的有界解释，非阿文本文直接通读，也未见全部校勘记**；PDF大文档Web screenshot p33超时，**无图页验收**。论文集出版社标同行评议与CC-BY-NC-ND4.0，不等于本项目有独立内容审核。
- **S387** [Ibn Sina《النجاة》阿语作者原文数字转录](https://ar.wikisource.org/wiki/ابن_سينا_–_النجاة)，本批直接读逻辑“فصل في القضيتين المتقابلتين / فصل في التناقض”p23，原文`وفي حمل الممكن المستقبل لا يتعين الصدق والكذب في أحد طرفي التقابل وإن كان لا يخرج منهما`与宰德可能行走例。证明**当下具体真假尚未指定归属**与**正反选项未被第三者突破**不可混作一个断言。数字转录未见可靠编者/古抄本校勘；Tozzi援引的Asad Q Ahmed2011是未单独亲读的现代英译，不能替换为又一作者或当作已拿到《治愈之书·解释篇》阿语章节。
- R06-D[分析主文](../02-annotations/R06-d-arabic-future-contingents-farabi-avicenna.md)、[交叉矩阵](../03-comparisons/R06D-ARABIC-FUTURES-SOURCE-MODALITY-MATRIX.md)、[结构化两卡](../02-annotations/R06D-future-contingency-claims.json)；仍待Russell1945/46初印、法拉比阿文正式校本、伊本·西那《治愈之书·逻辑·解释篇》阿文1970正文/古写本、外部独立审读。仅罗素分书目录，PR#41继续Draft，不创建/触发/启用/运行Actions/CI。


## R06-E（2026-11-08）｜真假未确定的四种语义、一个阿语异文与编辑版本卡口
本轮未取得`al-Shifāʾ al-Manṭiq al-ʿIbāra`1970编辑本的完整阿语I.10/II.4，不能称“原典校核已完成”。新增来源定位S388–S389，**387→389**；R06研究候选**仍20张全provisional/0verified**（新论点卡0、以修实质推理代替刷卡）。
- **S388** 《تأويليات》2018秋第2期印pp97–114「شرح ابن سينا كتاب (العبارة) لأرسطو」，作者阿语署名 سعاد الجوييني，出版社开放[完整PDF](https://library.mominoun.com/wp-content/uploads/2023/04/Tawelyat2.pdf)，直接读作者正文和结论并 **PDF截图index112成功核印p113**。分辨 نقل/شرح/تفسير/تأويل 在阿语句法、语言差异、模态解释中的作用；论文正文/结论不等于伊本西那《解释篇》本身已直接读。其首页注释用1952 Cairo书目与其它1970正式书目存在LOCUS-R06E-01待证，不把目录不一致写成已验证排印错误。
- **S389** Allan Bäck, 2013 [*Al-Ibārā*正式译本JSTOR预览与章节目录](https://www.jstor.org/stable/j.ctv2nrzgvg)，明确以Khudayri1970为编辑底本并指出存在编辑问题；译本Ch10 pp92–102，开头原阿语编辑页线[66,5]，绝不可把译本页标当阿语印页。未付费获取任何全文，章XML重定向，**只有目录+每章开头可见片段**。[官方CiNii馆藏](https://ge.nii.ac.jp/ncid/BA67400563)确证1970 `al-ʿIbāra`卷。NYU Princeton ACO同名1983/84扫描卷分卷未定位，不充作目标已读。
- **旧S386深入复核** [Tozzi2025正式开放PDF](https://media.sefeditrice.it/files/4d4eaecf-b45f-4266-be9f-7ffaa80ac3de) 印pp38–49（TEXT5 1970原版p72.10–14）：两对立句同时真/同时假被否，剩下“各句现在不必然真/假但真/假仍属正反两端”，**EXH≠DET≠BIV≠COND**。本轮WEB PDF截图index46=真实印p29正文首页成功，index57=印p40超时；没有1970原阿文图页。她的普遍二值结论仍是学者推论，不自动从EXH成立。
- **LOCUS-R06E-02**：旧S387 [《النجاة》](https://ar.wikisource.org/wiki/%D8%A7%D8%A8%D9%86_%D8%B3%D9%8A%D9%86%D8%A7_%E2%80%93_%D8%A7%D9%84%D9%86%D8%AC%D8%A7%D8%A9) 阿语数字文本p23显`الاختبار`（试验/检验），Tozzi经Ahmed2011英译`choice (ikhtiyār)`（一般对应`الاختيار`），现有字形/意思不同，未知是网络转录、编辑异文或翻译归因；**不静默纠错**。后续真正核其阿文可信排印版及Ahmed本。Russell1945/1946实体、独审仍缺。
[R06-E研究全文](../02-annotations/R06-e-bivalence-textual-witness-translation-crux.md)｜[矩阵](../03-comparisons/R06E-TRUTH-DETERMINACY-EDITION-MATRIX.md)｜[访问记录](../05-audit/R06E-ACCESS-LOG.md)。仅Russell分书目录；原Draft PR#41不Ready不合并，不运行/创建/启用/触发Actions/CI。


## R06-F（2026-11-08）｜局部阿文印页闭环，不冒充另一书原稿

新增S390–S393，source_cards389→393，R06候选20张全provisional、0verified（新增0）。**S390** [Fakhry1982《النجاة》原扫描](https://muslimphilosophy.com/books/najat.pdf)，web screenshot index0封面/index30印p62–63/**index31印p64–65成功**：印p64是 **الاختيار والاستعداد**、例子 **زيد يمشي**，网页S387用 **الاختبار**，PDF OCR还把يمشي错认成يحيى，不能冒当稿本异文。**S391** [术语百科p916](https://najafdesertlibrary.com/book/موسوعة-مصطلحات-ابن-سينا-الشيخ-الرئيس/v/1/p/916)同用 الاختيار、缩码كنج27,3底本待证；[p33](https://najafdesertlibrary.com/book/موسوعة-مصطلحات-ابن-سينا-الشيخ-الرئيس/v/1/p/33)列《العبارة》第三卷1970。**S392** [BL/QDL Add MS16659](https://qdl.qa/en/archive/81055/vdc_100148048612.0x000007)：1182**伊历**且据1593 Rome印本抄写，不是公元1182原稿，未读目标叶。**S393** [Google Books1952全套逻辑书目](https://books.google.com/books/about/الشفاء.html?id=nxIhzgEACAAJ)与[Perséide具体Vol3《العبارة》1970](https://femenrev.persee.fr/authority/1572798)粒度有别；旧S388 2018阿语论文web screenshot index97实际印p98脚注写1952，可能系列/具体卷混淆，未证其物理底本；该论文印p98–115而非97–114。仍未合法取得Khudayri1970《العبارة》原阿文页72、74、117；版权禁预览网站不绕过。PR Draft不合并，禁Actions/CI。


## R06-G（2026-11-09）｜双方阿文原著论辩：观察、因果本性与知识
来源S394–S395新增**两位不同阿文作者**，原来源定位393→395。旧R06B仅英译，今次真正读安萨里阿文XVII及伊本·鲁世德《تهافت التهافت》pp289–292阿文作者文本，而不以同一原文多个网站灌水。新**R06G-C01**为双方因果知识论直接对答，其它旧卡R06B-C01/C02及R06-C05只修论据；R06合计**21张provisional/0verified**。Russell及古阿文原印未核，项目无独审。
- **S394** [安萨里《تهافت الفلاسفة》第17论阿文](https://ar.wikisource.org/wiki/تهافت_الفلاسفة_(الغزالي)) 实读​`الحصول عنده/به`、对方第二`مقام`下的两`مسلك`、书变男孩知识反驳/神所造稳定知识，以及改变火或人之属性及加速变质的第二路径。另[Islam-db电子转录](https://books.islam-db.com/book/تهافت_الفلاسفه/151)早段可核；**两站同书非不同古稿，不声称纸印/古稿影页**。
- **S395** [伊本·鲁世德《تهافت التهافت》阿语编页289–292](https://ablibrary.net/book_content/b/8193/289) 真正读取；p289–290先引用安萨里，p290`قلت`后为作者回应，承认原因是否自足/需外因待查；p291火能因其它关系被阻却，强调保有真实自然作用；p292取消原因将破坏定义、证明、科学知识。[Usul并行阿文文本](https://usul.ai/ar/t/tahafud-tahafud/494)含理智知因论段。**网页是现代阿文编辑转排，不是实际书页图**。
- 旧**S76 Russell BookII PartII ChX**第四次印网络转录p425–427定位“Algazel反独立思辨/Arabic只是传递者”强史学判断，**不伪造Russell对棉花原段的直接错误译引**。新正文[这里](../02-annotations/R06-g-ghazali-averroes-causality-knowledge-primary-arabic.md)，[矩阵](../03-comparisons/R06G-CAUSATION-AND-KNOWLEDGE-DIALOGUE-MATRIX.md)。
- `al-Shifāʾ al-ʿIbāra` Khudayri1970原文目标p72/74/117本轮仍未取得；Shamela同名PDF实际`al-Safsata/al-Khataba`，非目标卷，Web截图索引0返回NO REFERER，不登记为原典来源。原PR仍Draft、不合并、不运行/启用/触发Actions/CI。


## R06-H（2026-11-09）｜因果自然本性、永恒知识及复活的两种路径
R06原21张候选新增**一张跨未来知识论问题卡R06H-C01→22张provisional/0verified**，旧R06G-C01/R06B-C02/R06-C05定向实证回写。source_cards **395→397**；所有本批原文都是后世数字转录，非中世纪抄本照片或现代原印影页。
- **S396** Ibn Rushd *Tahafut al-Tahafut*, [阿语在线编页p295](https://ablibrary.net/book_content/b/8193/295?lang=ar)等**pp293–300**(Dar al-Fikr Beirut)，实读p293/294/295/296/297/298/299/300；p301**不通，未读**。作者`قلت` p295把火致燃定为非绝对且以外部本原为条件；p300明示棉花附加性质可抗燃，p296–297讨论未来知识依`طبيعة`及神的先知，必要或多数发生；p294限制公开争论法的根本/有惩戒激烈表述。p298/299多数是`قال أبو حامد`引用，切勿误标为Ibn Rushd立场。
- **S397** al-Ghazali *Tahafut al-Falasifa*, [阿语编页p288](https://ablibrary.net/book_content/b/8257/288?lang=ar)及p289–292；在XX肉体复活案作者直接允许不经中介或经**非通常原因**两种实现，p289磁石原因的知识边界，p290/291引用哲学家“永恒神意只会循环”的反论，p292提出不同秩序。此论属于复活条件的可能性争辩，不等于作者定案一切原因都不存在。
[完整研究](../02-annotations/R06-h-causes-divine-knowledge-and-future-contingents.md)｜[因果/未来矩阵](../03-comparisons/R06H-CAUSAL-POWER-PROVIDENCE-FUTURE-MATRIX.md)｜[访问](../05-audit/R06H-ACCESS-LOG.md)。未完成Russell1945/46一印、阿文古抄本/版次校勘、外部独立审稿；Draft PR#41不合并、不Ready、不启用/运行/创建/触发Actions/CI。


## R06-I（2026-11-09）｜《فصل المقال》与法学论辩体裁
本轮来源三张**S398–S400**（397→400），分别是**一份古作者原阿文后世网络转录、一份现代学术解释全文、一份新现代英文翻译全文**，绝不能按“三部古代阿文手稿”计数。修R06-C06和R06H-C01，新增法学体裁问题R06I-C01及诠释权问题R06I-C02，R06总24张provisional/0verified。
- **S398** Ibn Rushd[《فصل المقال》阿文连贯转录](https://www.arabic-keyboard.info/books/ar/read-book/%D9%81%D8%B5%D9%84-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D9%84-%D9%84%D8%A7%D8%A8%D9%86-%D8%B1%D8%B4%D8%AF)实际读法学开场、经文/理性演绎、古代非同教著作工具、真理与`تأويل`、理论性`إجماع`与专家错误、三类受众及公众禁释；网络页面自身有明显转录错字、非古写本/学术版实体页。[IslamArchive对应分页](https://www.islamarchive.cc/ketab_content/1391/p-37)仅定位不多算独立古稿。
- **S399** Peter Adamson, “Averroes’ Decisive Treatise (Faṣl al-maqāl) and Exposition (Kashf) as Dialectical Works”, 2023 Routledge *Contextualizing Premodern Philosophy*, pp326–340；[LMU官方开放PDF](https://epub.ub.uni-muenchen.de/120150/1/10.4324_9781003309895-17_chapterpdf.pdf)，正文/结论真读，web PDF screenshot index0/5/11对应印页326/331/337成功。主张哲学合法性的文书**有意以法律类比作适合法学家的dialectic**；非作者自供、也不证明秘密相反立场。引用Jabiri1997阿本及相关Topics本但**我们未直接读到这些版本**。
- **S400** Charles E. Butterworth [Yale托管《Decisive Treatise》英译全文PDF](https://iberian-connections.yale.edu/wp-content/uploads/2019/08/Averroes-DecisiveTreatise.pdf)，对应§1–17、27–37、39–46、57–60和注释实读，web PDF screenshot index0成功；这是新现代英译见证，旧S81是1921 Jamil-ur-Rehman英译，不能合并不同译本；该大学上传PDF不是物理书版或阿语批判校勘。
- 旧R06-H [S396](https://ablibrary.net/book_content/b/8193/295?lang=ar)另本《تهافت التهافت》p294公开议论宗教原则禁令本轮只提供关联背景，**两本著作不同、不能伪造直接互引**。Russell旧S76网页转录存在通史讲述，不可称他完全没讨论伊斯兰思想。
[R06-I正文](../02-annotations/R06-i-averroes-decisive-treatise-jurisprudence-and-audience.md)｜[分层论证矩阵](../03-comparisons/R06I-DEMONSTRATION-DIALECTIC-PUBLIC-ACCESS-MATRIX.md)｜[访问](../05-audit/R06I-ACCESS-LOG.md)。原PR Draft不合并、不启用/触发/运行/创建Actions/CI。


## R06-J（2026-11-09）｜《الكشف》校订身份和正面论证第一次直接阿文全文定点
- **S401** [Ibn Rushd《الكشف عن مناهج الأدلة》阿文1998年al-Jābirī编订版数字转录](https://ablibrary.net/book_content/b/9401/118?lang=ar)。[卷首p3](https://ablibrary.net/book_content/b/9401/3?lang=ar)具名编者Muhammad ʿĀbid al-Jābirī导论/分析/注；[版权p4](https://ablibrary.net/book_content/b/9401/4?lang=ar)贝鲁特Markaz Dirasat al-Wahda al-ʿArabiyya 1998.3 first edition。读pp103–116/117–126有关kalām自明性及`العناية/الاختراع`、[p122](https://ablibrary.net/book_content/b/9401/122?lang=ar)公众专家共用论证/细节不同；pp186–194关于人自由行动与内外原因、神全因先知与实体/偶性区别；pp205–208五类释经与作者局部引用Ghazali《فيصل التفرقة》。**编辑版阿文网页数字转排，不是1998纸本照片/手稿古叶**。现代副标题“反意识形态及自由意志”等、现代括号注释不算古作者原话；[p206](https://ablibrary.net/book_content/b/9401/206?lang=ar)脚注(81)明言编辑加入§372连接短句。p122 `التفصيل`和脚注`التفضيل`仅见编者报告，没有核另一真实抄叶，状态`editor_reported_variant_only`。
- 旧**S399** [Adamson2023 LMU OA正式PDF](https://epub.ub.uni-muenchen.de/120150/1/10.4324_9781003309895-17_chapterpdf.pdf)再次读印pp332–337、**web screenshot index10/印336成功**（index7失败503）；论文主张本书更像面向共享前提的合理dialectic，既不是原作者自我声明，也不取消专家追求`برهان`的可能。仅旧源重访，不重复造新来源卡。
- R06新卡**R06J-C01**自然神学共享论据但专家加深、两层前提审查；**R06J-C02**内在行动能力＋外因＋欲望受影响与神知全因；旧R06I-C01/C02、R06H-C01、R06C-C06、R06-C06针对真正新文本回写。合计来源**400→401（一张一部新版本见证）**，R06 **24→26张provisional/0verified**；R05仍25。Russell1945/1946纸本、历史手稿与外部学术内容独审未完成，不Ready、不合并、不创建/启用/触发/运行Actions/CI。
[R06-J全文](../02-annotations/R06-j-kashf-proofs-causes-public-and-expert.md)｜[矩阵](../03-comparisons/R06J-PROVIDENCE-DEMONSTRATION-CAUSALITY-MATRIX.md)｜[访问](../05-audit/R06J-ACCESS-LOG.md)。


## R06-K（2026-11-09）｜安萨里《الاقتصاد》原语反方和因果归属
来源新**S402–404**（401→404），R06两张**R06K-C01**宇宙时始有/秩序证能与自然神学之不同结论、**R06K-C02**人的`كسب`和真实次级原因互驳，旧R06J-C01/C02、R06I-C02、R06H-C01、R06C-C06、R06-C05定向回写，R06共**28 provisional/0verified**，R05仍25。
- **S402** [al-Ghazali《الاقتصاد في الاعتقاد》Wikisource连续阿文原作者文本](https://ar.wikisource.org/wiki/الاقتصاد_في_الاعتقاد)，实读行93–152四预备/四类受众/神学论证共同义务/三种推理前提来源；153–178世界时间始有/每个始有必有原因并反无初始无限后退；270–273有序世界/器官→造物者能力；276–282神意条件下必然/自身可能/神知Zayd未来死亡；284–304自愿/颤抖、两个能力与kasb、生成因、火棉花条件与惯常伴随；310–325神意指定。电子阿文原著转录未说明版本底本，**没有作者古稿或纸本阿文照片**。
- **S403** [Usul具版次现代阿语编页p45](https://usul.ai/ar/t/iqtisad-1/45)，条目标Abd Allah Muhammad al-Khalili, Dar al-Kutub al-Ilmiyya, Beirut AH1424(2003–04), first edition，明确条件模态与Zayd；[Ahlulbayt编页8](https://ablibrary.net/book_content/b/9147/16?lang=ar)、[20–21](https://ablibrary.net/book_content/b/9147/28?lang=ar)、[26](https://ablibrary.net/book_content/b/9147/34?lang=ar)分别受众/时间推论/存在证明；两站很可能同现代基底，不造古稿独立性。
- **S404** Michael E. Marmura, “Ghazali's Chapter on Divine Power in the Iqtiṣād”, *Arabic Sciences and Philosophy* 4(2) **September 1994**, 279–315, [Cambridge出版社摘要与参考文献](https://www.cambridge.org/core/journals/arabic-sciences-and-philosophy/article/abs/ghazalis-chapter-on-divine-power-in-the-iqtisad/8B6559F87A6585420E1025B28311EC25)，**2008为网站上线不是出版年**。Marmura强读这一篇神力章为神唯一直接因，`كسب`难题；该文章有译本/具体学术批评但**本批全文没权限，不能冒称已经读译文**。它列所用Ankara1962 Çubukçu/Atay Arabic pp80–99，本项目也未取得。旧S80 Griffel2026 SEP跨作品保留神借中介因的可行性，这两个研究范围/体裁不同，暂不下全书终审。
- **排除假原著** [现代2003 Enṣāf Ramaḍān释义PDF](https://www.ghazali.org/books/iqtisad-ramadan.pdf) **web PDF screenshot index0封面实际核阅，明写`شرح وتحقيق وتعليق`**，其讲解段落与原作者需要分开，不能拿现代讲者改写的论证当直接原语印页。
[本批分析](../02-annotations/R06-k-ghazali-iqtisad-vs-averroes-causal-power.md)｜[论证/因果矩阵](../03-comparisons/R06K-COSMOLOGY-KASB-MODAL-SCOPE-MATRIX.md)｜[访问](../05-audit/R06K-ACCESS-LOG.md)。原Draft PR#41不Ready不合并，禁止创建/触发/启用/运行Actions/CI。


## R06-L（2026-11-09）｜朱韦尼三著作者阿文：早期`كسب`不同方面、后来能力产生行动、死后延迟伤害
R06新增**R06L-C01/C02**两张分明论证卡（神唯一性里的两种方面/延迟因果与责任以及作者不同著作的新效力观），旧R06K-C02、R06J-C02定向补证，R06从28→**30 provisional/0verified**。来源**404→408**，其中三件是**Juwayni不同著作的现代阿文数字证人**，一篇是现代专业摘要，非四份早期独立手稿。
- **S405** [al-Juwaynī《الشامل》p62](https://ablibrary.net/book_content/b/9275/62?lang=ar)直接读学派内有人容有作用/无作用的明确分歧，倾向后一说但不是终身唯一；[p193](https://ablibrary.net/book_content/b/9275/193?lang=ar)、[p202](https://ablibrary.net/book_content/b/9275/202?lang=ar)与p203本为**神唯一性`تمانع`论题**，区分神创人得两种不同相关方面，不是两个创造者同方面生产。现代Dar al-Kutub Beirut 440p网站转录，未见古稿/纸版照片。
- **S406** [《الإرشاد》p79](https://ablibrary.net/book_content/b/9163/79?lang=ar)–83人动作终由神有效创造、人有能力关联；[p94](https://ablibrary.net/book_content/b/9163/94?lang=ar)区分能力对物的关联/能否使之发生；[p95](https://ablibrary.net/book_content/b/9163/95?lang=ar)推石头后石移动不是人的直接效果，兼神知不会发生之事自身可能；[p96](https://ablibrary.net/book_content/b/9163/96?lang=ar)批`تولّد`并以射出箭后射手死去/箭继续伤人反例。跨时间“因果/现在动作/归责”三分是**本研究现代逻辑分析**，不是原作者的话。网站Dar al-Kutub Beirut 174p版次/稿本未独立校读。
- **S407** [《العقيدة النظامية》带现代校订注PDF](https://shamela.org/gen/b43d802ead54ebf81fbd62bb998c3df7_gen.pdf)：首页标明al-Zubaydī博士、Dār Sabīl al-Rashād Beirut版，校者前言2003年12月；PDF text网页行约3974–4224作者讨论印pp99–105，主张受造人力必须有真实效果，人的行为`واقع بها قطعا`同时出自神赐能力、欲望、因果条件/知全因，以主人授权仆人出售财物作类比。**web.screen indexes98、102都返回NO REFERER，不能标`screenshot_verified`**。编辑人自己关于“作者生前最后转向”或现代门派评价不是古作者直接引文，编者声称土耳其手稿写于作者亡后约26年未经本项目目视核查。
- **S408** Mokdad Arfa Mensia “Regards d’Ibn Rushd sur al-Juwaynī: questions de méthode”, *Arabic Sciences and Philosophy* Cambridge official [2012刊载元数据与摘要](https://www.cambridge.org/core/journals/arabic-sciences-and-philosophy/article/abs/regards-dibn-rushd-sur-aljuwayni-questions-de-methode/B17E6D6DE6C03B5B10DC3DEA45FBF7FC)；**没有全文**，不可宣称证明Ibn Rushd直接援引《النظامية》原语。2022 Gaza研究公开摘要同意“两阶段”仍受其具体学派立场约束，不做第5来源灌水。
[R06-L研究全文](../02-annotations/R06-l-juwayni-early-late-power-and-delayed-effects.md)｜[矩阵](../03-comparisons/R06L-JUWAYNI-TWO-POWERS-DELAYED-CAUSALITY-MATRIX.md)｜[访问日志](../05-audit/R06L-ACCESS-LOG.md)。仅Russell分书，Draft PR#41不合并、不触发/启用/创建/运行任何Actions/CI。


## R06-M（2026-11-09）｜死射手真正原文正反 + 1965作者误归纠正 + 法官真正原著卷九
R06新R06M-C01/C02两张**不同**问题卡、旧R06L-C02及R06K-C02定向有内容修正；来源S408→**S411**，R06 **30→32张provisional/0verified**。两部古作者文均为现代网站阿文转录、无实体图页/古抄本核校。
- **S409** [《شرح الأصول الخمسة》网站p286](https://ablibrary.net/book_content/b/9281/286?lang=ar)正面说`射者可以在箭命中前失去能力乃至生命`，正中S406 Juwayni《الإرشاد》p96反例；[p262](https://ablibrary.net/book_content/b/9281/262?lang=ar)区分直接/派生、可延迟与否、第三阻碍使原因不必产出；[p260](https://ablibrary.net/book_content/b/9281/260?lang=ar)辨Jahiz/Ma'mar/Thumama不同自然归因；[p261](https://ablibrary.net/book_content/b/9281/261?lang=ar)只有web搜索全文快照、直接open报521；p287不作为明确免责证据而是“不作为也可能有责”论证。**不可称原法官本人逐字**：专业辨识应归给Mankdim对法官原失传Sharh的`Taʿlīq`，并且网站当前数字**568页不是Cairo1965实体829页**。
- **S410** [法官本人《المغني》卷九`التوليد`网站p7](https://ablibrary.net/book_content/b/9450/7?lang=ar)、[p148](https://ablibrary.net/book_content/b/9450/148?lang=ar)、[p169](https://ablibrary.net/book_content/b/9450/169?lang=ar)原作者阿文分别为卷论纲、石/箭`اعتماد`条件反向互阻与渐弱数字例、卷末目录含pp37–64身体以外效果和pp64–86否认派生驳论；这两章正文实际不可达，不能称已读。不同原著源身份不以同题词重复记。
- **S411** Hassan Ansari & Jan Thiele *Shii Studies Review* **8 (2024)** pp260–288，[Brill正式OA PDF](https://brill.com/view/journals/ssr/8/1-2/article-p260_6.pdf)印pp260–262引言和书目实际读，追溯Gimaret1979证1965 Uthman误归法官、真实Mankdim lecture`Ta'liq`。**PDF截图index1尝试DisabledError，未图片核验**；[Madelung Iranica1982/2018](https://www.iranicaonline.org/articles/abd-al-jabbar-b-ahmad/)与Fatih Han Brill章对上述系谱有独立支持，未加同义来源卡。官方[Alexandria书目](https://balis.bibalex.org/ar/OPAC/RecordDetails/RecordDetails?bibid=205477)真实1965原编829页，提醒不可使用S409数字p286为原1965纸印p286。
- 旧S406 [Juwayni《الإرشاد》网站p96](https://ablibrary.net/book_content/b/9163/96?lang=ar)本轮成功复查：其反驳不止“死了仍杀人”还包括无障碍时的必然性/神与人能力可比性两处。研究必须先保留其更强版本，而不是仅用常识打倒稻草人。
[R06-M正文](../02-annotations/R06-m-mankdim-juwayni-archer-authorship-tawallud.md)｜[矩阵](../03-comparisons/R06M-DELAYED-ARROW-CAUSES-AND-AUTHORSHIP-MATRIX.md)｜[访问](../05-audit/R06M-ACCESS-LOG.md)。原Draft PR#41不Ready不合并，禁止创建/触发/启用/运行任何GitHub Actions/CI。


## R06-N（2026-11-09）｜S410同一真正法官古著之新段实读，不灌新来源号
未新造来源：**S410**已是Qadi Abd al-Jabbar`المغني`v9真实古典作者著作，而非错误署法官的Mankdim S409。**本轮扩读同源**[pp12](https://ablibrary.net/book_content/b/9450/12?lang=ar)–13（学派各论，包括Ṣalih Qubba火可不燃的**转述**），[p15](https://ablibrary.net/book_content/b/9450/15?lang=ar)–18和[p20](https://ablibrary.net/book_content/b/9450/20?lang=ar)人随意图与身体能力行动、恶行归人的伦理论证；[p130–131](https://ablibrary.net/book_content/b/9450/130?lang=ar)、[p133–143](https://ablibrary.net/book_content/b/9450/135?lang=ar)当中**p132未读**，涵盖`taʾlīf`跨位置的直接行为特例、愿望不由动机必生、信念不必生懊悔、媒介因＋适合受者＋无障碍才必生效果、有方向`iʿtimād`和运动非同一真正远端原因。**[p14](https://ablibrary.net/book_content/b/9450/14?lang=ar)只web搜索快照可读、open403**，其先前能力与人死去后作用的句子是在报告Abu Ali/Abu Hashim而非Qadi本人肯定。预定**p37/45/64/78仍全不可读**，不写“完整读pp37–86”。[突尼斯国家图书馆](https://www.bibliotheque.nat.tn/BNT/doc/SYRACUSE/6164944)正式目录证卷9现代编辑Tawfiq al-Tawil/Said Zayid，170页（1960年代开罗），**没有实物图/古稿页核读**。

**R06真实增长**：新增唯一独立论点`R06N-C01`（人的愿望/身体行动、恶行归责及动机非机械生成），旧`R06M-C01/C02`与`R06L-C02`、`R06K-C02`针对因果条件/方向性直接补正。source_cards**411→411**（只扩S410），R06**32→33张全部provisional/0verified**。不创建/启用/触发/运行任何GitHub Actions/CI，PR Draft不合并。
[完整分析](../02-annotations/R06-n-qadi-mughni-generative-causal-tests.md)｜[条件/伦理矩阵](../03-comparisons/R06N-ACTION-CAUSAL-SUFFICIENCY-AND-DIRECTION-MATRIX.md)｜[访问记录](../05-audit/R06N-ACCESS-LOG.md)。


## R06-O（2026-11-09）｜同一本S410真Qadi《المغني》卷九直读新章节，新增证据不灌source卡
**source_cards仍411**；旧S410 Qadi作者原书（不是Mankdim讲义）网页直接打开[82](https://ablibrary.net/book_content/b/9450/82?lang=ar)、[83](https://ablibrary.net/book_content/b/9450/83?lang=ar)、[84](https://ablibrary.net/book_content/b/9450/84?lang=ar)、[85](https://ablibrary.net/book_content/b/9450/85?lang=ar)、[86](https://ablibrary.net/book_content/b/9450/86?lang=ar)——位于本卷p64起反否认派生章**尾段**（p64–81尚未取得）；[87](https://ablibrary.net/book_content/b/9450/87?lang=ar)–90神造偶性与作用物体位置/人的有限能力；[102](https://ablibrary.net/book_content/b/9450/102?lang=ar)–[111](https://ablibrary.net/book_content/b/9450/111?lang=ar)这一段具体各页都真实open：神用中介却无需工具、不同意愿时点、神可阻断自己所创中介的效果、`تولّد`完整条件真生成vs`عادة`习惯，**p110**Abu Hashim两方案及Qadi倾向第二的同种/同一个具体结果条件，p111水流助舟并非缺全能。p91–101仅部分未覆盖，p94/95/96/99不可读；p112–124多页不可读，**非“整卷已完成”**。新证据记录在S410旧源字段中，**没有新增新古稿来源**。
另旧S406 [Juwayni《الإرشاد》p95](https://ablibrary.net/book_content/b/9163/95?lang=ar)、[p96](https://ablibrary.net/book_content/b/9163/96?lang=ar)重新完整实读，p96除了死人后箭还提出**因果结果必然→人力冗余、若人有能力为何不能不借中介**两项更强反证。**Qadi早于Juwayni**，跨书只作论证级别互评，绝非两作者本人有直接后世对答。
**实质增量**：R06O-C01神以中介行事且无工具依赖、意愿时间、因果障碍、同种同体分辨；R06O-C02同一地点多方运动、阻止他人行动与让其成为自主行动者区别。旧M-C01/C02、L-C02、N-C01定向补证，R06从**33→35张provisional/0verified**、来源411不变。网站阿文编本文字不是纸本/古写本照片；Russell首印与学术独审尚未取得。[全文](../02-annotations/R06-o-qadi-mediated-divine-power-and-agent-intervention.md)｜[矩阵](../03-comparisons/R06O-DIVINE-MEDIATED-CAUSES-AND-INTERAGENT-ACTION-MATRIX.md)｜[核读边界](../05-audit/R06O-ACCESS-LOG.md)。原Draft PR#41不Ready不合并不创建/触发/启用/运行CI。


## R06-P（2026-11-09）｜条件因果的身份判别与隐藏上游因：同一已登记作者的实质性扩读
**来源总数不增：411**，而是扩已有的S410**真实Qadi原著**和S394**Ghazali原著**实际可读定位：
- **S410** [《المغني》卷九p109](https://ablibrary.net/book_content/b/9450/109?lang=ar)直接核**先是`شبهة أخرى لهم`对方异议，`واعلم`后才是法官回答**；[p135](https://ablibrary.net/book_content/b/9450/135?lang=ar)–[136](https://ablibrary.net/book_content/b/9450/136?lang=ar)受者可接受、障碍不存在与`آلة`工具区别；[p108](https://ablibrary.net/book_content/b/9450/108?lang=ar)神能阻止其先设派生因。p64–81受限**没有读**；习惯随伴的报告/知识、饮酒/醉、吃饭/饱等是古代作者范畴，非现代医学定论。
- **S394** [《تهافت الفلاسفة》XVII Wikisource作者原阿文](https://ar.wikisource.org/wiki/تهافت_الفلاسفة_(الغزالي)) 旧已读，本轮**新直接阅Tehran Shams Tabrizi版数字印[p225](https://ablibrary.net/book_content/b/8257/225?lang=ar)–[234](https://ablibrary.net/book_content/b/8257/234?lang=ar)**，实证p227–228盲人首次睁眼见色→日落暴露未观察的阳光，哲学家`واهب الصور`是作者借对手理论做`未见的更深产生者`反问；p229第一`مسلك`神可以不造燃烧；p230书变少年的设问属于反方，p231神创造稳定经验知识是Ghazali回答；p232第二`مسلك`火/身体条件改变，不能直接推翻条件始终完全同一时的规律。**Tehran现代数字p226整段编者长脚注明确引Hume/Malebranche/Berkeley，p230–231又有解说注**，不能把18世纪作者名归到11世纪Ghazali，数字转排不是实体校勘版图片，两本转录不算独立古抄本。
- **核心原创辨析**：条件预测的成功、真实因果产生、唯一产生者识别、可另样的反事实与神意是否算全部先件，是五个不同问题。新唯一卡R06P-C01，旧O-C01/M-C02/G-C01/B-C01/B-C02回写；R06**35→36张provisional/0verified**，R05仍25。Qadi卒于Ghazali之前，未证明历史直接对话，不宣称Russell1945实体页或古阿文手稿核完。
[R06-P正文](../02-annotations/R06-p-qadi-ghazali-causal-identification-and-hidden-causes.md)｜[矩阵](../03-comparisons/R06P-CAUSE-IDENTIFICATION-HIDDEN-CONDITIONS-MATRIX.md)｜[访问](../05-audit/R06P-ACCESS-LOG.md)。PR Draft/禁CI。


## R06-Q（2026-11-09）｜S412伊本·鲁世德真正原文：原因与完备条件区别
新S412：《تهافت التهافت》第十七问题作者阿文真实[读p290](https://ablibrary.net/book_content/b/8193/290)、[p291](https://ablibrary.net/book_content/b/8193/291)、[p292](https://ablibrary.net/book_content/b/8193/292)，且[核p289](https://ablibrary.net/book_content/b/8193/289)对手“قال أبو حامد”与作者“قلت”划界。真实可感原因存在不等于自己充分；是否需外因/何时必然或通常生效仍需研究；完备知识必须把握原因不等于已穷尽所有条件。阿文网络转排见证非初印纸页或古稿，Usul.ai同书片段不算新独立古稿。新增S412一个、R06Q-C01一张：R06 36→37全部provisional/0verified，来源411→412。仍未做Russell1945/46实页、版本校勘、独立学术审核，不合并、不触发CI。
[正文](../02-annotations/R06-q-ibn-rushd-causal-knowledge-and-completeness.md)｜[矩阵](../03-comparisons/R06Q-IBN-RUSHD-CAUSE-SUFFICIENCY-KNOWLEDGE-MATRIX.md)｜[实读账](../05-audit/R06Q-ACCESS-LOG.md)。


## R06-R（2026-11-09）｜S413–S414 原典：同一行动的多因归属，未必是可替代的同一事件

- **S413 — 亚里士多德《物理学》II.3原希腊文**：[可直接阅读希腊文/英译对照](https://aristotle.johnhboyer.com/Phys/book/2/)，读195a3–8：`πολλὰ τοῦ αὐτοῦ αἴτια`，同一雕像因材料青铜与雕刻技艺存在不同类型、非偶然的因；195b7–9、195b20–29读“这尊雕像/雕像一般”以及个体因对个体结果、潜在/正在作用的原因，不能拿两个解释维度冒充两个完整的同阶制造者。MIT网页英译只是同著译文，不是希腊文独立古抄本。**访问级别：希腊作者文本在线直接实读，非印本影页/批判异文。**
- **S414 — 阿奎那《神学大全》I q105 a5原拉丁**：[Corpus Thomisticum拉丁正文](https://www.corpusthomisticum.org/sth1103.html)，读arg2反方`unus numero motus`、作者正文及ad2答`una et eadem actio`可由第一/第二层级施为而不能由两个同阶行动者施为；[New Advent英译](https://www.newadvent.org/summa/1105.htm)只辅助校义。站点注明据Leonine Romae 1889整理，并非中世纪纸本手稿。**访问级别：拉丁作者文本在线直接实读，非物理原件。**
- **跨书原创分歧**：S410法官《المغني》IX p110优先讨论“改变路径是否还是同一个具体结果”，Aquinas讨论“同一现实动作可否由分层原因共作”，Aristotle讨论“同一对象可否有多种不同性质的原因”；三者不能互相偷换，也不等于已发现全部隐藏条件。**R06 37→38张全部provisional/0verified，source_cards 412→414**，仅新增R06R-C01一张。
- [R06-R正文](../02-annotations/R06-r-aristotle-aquinas-numerical-causal-identity.md)｜[矩阵](../03-comparisons/R06R-MULTICAUSE-TOKEN-IDENTITY-MATRIX.md)｜[阅读记录](../05-audit/R06R-ACCESS-LOG.md)；Russell1945/1946实体页、希腊/拉丁古代手稿校读、独立学术终审仍缺。PR#41保持Draft，禁Actions/CI。


## R06-S（2026-11-10）｜同一位古典作者的独立正反辩：Suárez《Disputationes metaphysicae》XXVI.III–V

- **S415 唯一新来源卡**：[DM XXVI.III §1](https://www.scholathomistica.com/works/suarez-disputationes-metaphysicae?sec=14026)分类总因/部分因、同阶/异阶、结果/行动；[DM XXVI.IV §§1–20拉丁原典](https://www.scholathomistica.com/works/suarez-disputationes-metaphysicae?sec=14148)对同阶两项完整因**同时**造成同一数目效果辨别“绝对不矛盾”与“自然作用不如此”的差别：若逻辑上的双完整因出现，须有两项不同**完整行动**终止于同一个效果；自然的同时施因通常只能是**两部分因**。转述Scotus/Ockham/Cajetan非他们原书直接实读。
- [DM XXVI.V §§1–31拉丁原典](https://www.scholathomistica.com/works/suarez-disputationes-metaphysicae?sec=14149)：§1此灯换彼灯仍是否数目同一光的严格反事实；§9/§12拒绝从同样能力直接推同一个体效果；§26允许在限定条件下**不同原因分别有能力**生成数目同一效果，§27**清楚不承诺具体替换情景真的会生出同一个token**（`quid possit fieri`不等于`quid fiat`）；§28–31自然并行施因常成部分因。
- 直接拉丁网络编本文字，不把网站的“附1597 facsimile/多本校记”介绍当本轮**已看印页或已核异文**。现代[SEP Suárez](https://plato.stanford.edu/entries/suarez/)只为历史学界背景，不计为另一原典见证；旧S410 Qadi IX p110同类/同token与此构成**逻辑比较，不宣称历史直接对话**。
- 新两张真正独立论点卡 R06S-C01（**同时**多因：总因/分因、行动/效果、绝对/自然）、R06S-C02（**分离替代**多因：能力/事实/个体身份）。R06 **38→40张provisional/0verified**，全部 source_cards **414→415**，两节来自同一古典作者一书故不虚增二份独立证人。
- [正文](../02-annotations/R06-s-suarez-two-total-causes-and-counterfactual-numeric-identity.md)｜[矩阵](../03-comparisons/R06S-SIMULTANEOUS-VS-DISJUNCT-CAUSE-MATRIX.md)｜[阅读边界](../05-audit/R06S-ACCESS-LOG.md)。本轮未得到古典纸本影页、Russell1945/46实体页、学术独审。原PR#41保持Draft不合并，绝不运行/触发Actions/CI。


## R06-T（2026-11-10）｜真正奥卡姆拉丁正文与完整原因的两重限定

- **S416 奥卡姆本人**：1982年Franciscan Institute现代校订 *Opera Theologica* VI, *Reportatio III* q1印pp18–21，[Scribd可读印本OCR](https://www.scribd.com/document/396750898/William-of-Ockham-Opera-Theologica-Vol-06)。读到了对手Scotus“同阶不容两总因”的定义论证，以及奥卡姆**本人**反问“两太阳、两火各足量照亮/加热同一受者”和“两位足以维持同一静止状态”的例子，明指`idem ... effectus numero`。**现代编辑方括号标题和注释不是奥卡姆原著**；编者注释同时载旧第四卷`naturales`否定句且校记中有`idem...numero`传本省略。仅网页OCR文字，非现代实体印页或抄本图验。
- **S417 真正目视了1960印本论文页，但并非1491原书**：Harry R. Klocker, *The Thomist* 23(1)印p109，[整期PDF](https://isidore.co/misc/Res%20pro%20Deo/Journals/The%20Thomist%20%281941-2024%29/OCR-layer-only-PDFs/1960_Volume23_Number1.pdf)，截图索引108成功，脚注3明注明Ockham *Quodlibeta* I.1据1491 Strasbourg版的拉丁摘引：`causa totalis`一义为仅凭自己**充分**，一义为缺其即不能有结果的`causa praecisa`；前者允许两个足够者，后者不允许两个各自排他必需者。[萨拉曼卡大学1491版馆藏](https://gredos.usal.es/handle/10366/124499)与[列日大学1491版馆藏](https://donum.uliege.be/handle/2268.1/10455?locale=fr)已经**目录定位**，但目标1491印页没有查看；1960脚注`color`对现代学者转引Wey1980版`calor`的差异只记为待对照点，不能算校订完成。
- **S418 独立现代全文作者研究**：Susan Brower-Toland 2017 *Causation and Mental Content: Against the Externalist Reading of Ockham*，[出版前作者全文](https://philarchive.org/archive/BROCAM-4)，读可解析文本pp13–14和注30–33；直指 *Reportatio IV* q12现代OTh VII pp249–250以及 *II* qq12–13现代OTh V pp288–289，解释自然个体结果的特定原因**可致性**、神迹例外与对早期文本“表面矛盾”的自觉化解。网页截图尝试403、**未真正读这两个OTh作者原文**；不能把Brower-Toland的解释写成Ockham逐字自述。
- **R06增量**：R06T-C01 区分**充分原因**与**排他完整原因**并在OTh VI原文独立见到两个相同层级施因反论；R06T-C02保留第四卷对两个**自然**完整因的否定与该理论**内部张力**；R06 **40→42张均provisional/0verified**，来源卡 **415→418**。新内容不是第三轮转述苏亚雷斯。未Russell1945/46纸页、奥卡姆1491原印目标页、OTh V/VII直接原文与学术独审。原PR#41不Ready不合并，禁Actions/CI。
- [完整分析](../02-annotations/R06-t-ockham-total-cause-two-senses-and-internal-natural-causation-tension.md)｜[界限矩阵](../03-comparisons/R06T-OCKHAM-TWO-SENSES-NATURAL-MODAL-MATRIX.md)｜[真正实读与未读日志](../05-audit/R06T-ACCESS-LOG.md)。


## R06-U（2026-11-10）｜从因果窄题回到Russell原章，并用奥卡姆政治原典开阔研究

- **S419 Russell原书Book II Part II Ch XIV《Franciscan Schoolmen》**：[整章第三方HTML](https://erenow.org/common/a-history-of-western-philosophy/45.php)真正顺读作者对Occam的历史、政治、逻辑、Moody观点、第 XIV 章末科学/经院史的连续叙述；跨章也读[Ch X伊斯兰文化](https://erenow.org/common/a-history-of-western-philosophy/41.php)和[Ch XIII阿奎那](https://erenow.org/common/a-history-of-western-philosophy/44.php)相关段落，后两条仍属同著同一类网络转录，不冒充独立1945见证。原Russell1945/46印页仍未实物校核。
- **S420 奥卡姆《Dialogus》1 Dial 6**：英国学术院编辑项目拉丁原文与英译并列的[ch85](https://ockhamdialogus.net/t1d6f79to90.html)、[ch94](https://ockhamdialogus.net/t1d6g91to100.html)真正直接读；代表性公会议与信徒/女性有条件参与，弟子第86章反对。教师所报告的学说不必然等同作者最终一概支持，更不是现代普选。
- **S421 现代独立史学**：[SEP *Medieval Political Philosophy* §1/§12/§13](https://plato.stanford.edu/entries/medieval-political/)的中世纪多文化政治思想、Marsilius与Occam差异、自然权利起源争议。现代学者解释不冒充作者原文。
- **新卡**：R06U-C01（Russell认真写Occam、明确借Moody反对后世中心的时代错置，批其强终结判断须单测）及R06U-C02（Russell“完全民主”的有力简化，依Dialogus限制现代民主投射）。**R06 42→44 provisional/0verified，source_cards 418→421**，不重复增加两总因因果卡；OTh V/VII拉丁目标页仍blocked。
- [正文](../02-annotations/R06-u-russell-ockham-broad-historiography-and-dialogus.md)｜[比较矩阵](../03-comparisons/R06U-RUSSELL-OCKHAM-POLITICAL-CAUSAL-HISTORIOGRAPHY-MATRIX.md)｜[原典阅读边界](../05-audit/R06U-ACCESS-LOG.md)｜[新FLOW视野](../00-control/HORIZON.md)。原Draft PR#41不Ready/不合并、禁Actions/CI。

## R06-V（2026-11-10）｜历史背景如何真正进入哲学论证

- **新S422 Russell**：[Book II Part II XIII《St Thomas Aquinas》](https://erenow.org/common/a-history-of-western-philosophy/44.php)实际读开头巴黎大学/单一理智/“double truth”与后段信仰—理性、个体理智及托马斯主义制度影响；第三方HTML非1945/46首印印页。
- **新S423 Thomas独立原典**：[《De unitate intellectus contra Averroistas》序言拉丁/编辑英译](https://laydominicans.ca/aquinas/DeUnitateIntellectus.htm)，读开头说明不是**仅凭违反信仰**，仍须证明与**哲学原则**相冲突；英译属同一文本，非独立古抄本。后续整本未作古稿/文本校订。
- **新S424 教廷官方制度原文**：[Leo XIII 1879《Aeterni Patris》](https://www.vatican.va/content/leo-xiii/en/encyclicals/documents/hf_l-xiii_enc_04081879_aeterni-patris.html) §8、§17–19、§31；恢复Thomas哲学明确倡议且§31排除不合后世发现/不可信/过度琐碎的立场，不得把“倡议”直接写成“所有学校每一命题均强制、且事实上都遵守”。
- **S425、S426 不同现代学界摘要**：[Giletti2021期刊摘要](https://poj.peeters-leuven.be/content.php?id=3289285&journal_code=RTPM&url=article)要求重新界定“double truth”并重审部分拉丁作者；[Bianchi2017院校摘要](https://air.unimi.it/handle/2434/525370)强调它的谴责标签与历史构造；**两篇都没有读完整正文**，所以只是新研究方向，不定“史实真伪”的最后结论。
- **旧S419与旧S205**复用：Russell Ch XIV Occam政治→逻辑有明确转场；[Berlin1947官方校排书评](https://berlin.wolf.ox.ac.uk/published_works/singles/ReviewofRussell.pdf) 的学术表达与历史背景脱节批评，PDF第2页已web screenshot目视，和旧S101是同一个评论作者，不增加独立见证计数。
- **四张真正不同的候选卡**：R06V-C01哲学争点与制度触发、C02双重真理标签、C03 1879制度性倡议与逐条命题/实际课程分层、C04 Aquinas/Occam两章因果桥强度与Berlin解释。R06 **44→48张 provisional/0verified**；source_cards **421→426**，未改变旧卡验证等级。新[正文](../02-annotations/R06-v-aquinas-occam-historical-philosophical-bridges.md)、[矩阵](../03-comparisons/R06V-HISTORY-INSTITUTION-ARGUMENT-BRIDGE-MATRIX.md)、[阅读范围](../05-audit/R06V-SOURCE-SCOPE.md)。保持Draft PR#41，禁CI。

## R06-W（2026-11-10）｜1277文书、当事人澄清与洛克的写作/发表分离

- **S427 Tempier1277拉丁文书实读**：[Bibliotheca Augustana](https://www.tha.de/~harsch/Chronologia/Lspost13/OpinionesDamnatae/opi_dtxt.html)谴责序言写`quasi sint due contrarie veritates`，谴责者指控一些巴黎学者把哲学与信仰写成相反真理；第XVII/XVIII条提`idem numero`及复活。**原文是主教声部、不是学者自认；网页转排非古稿批判版**。
- **S428 Boethius *De aeternitate mundi*拉丁作者文本实读**：[Wikisource网络拉丁转排](https://la.wikisource.org/wiki/De_aeternitate_mundi_(Boethius_de_Dacia))§1、§7–13：自然原因的有效范围内“世界不新”可以推，但其**无条件绝对化**错误；信仰创世与自然学科有效论证并不必然矛盾。§12复生“同一个体/同一种类”还连接此前R06因果身份专题。网站明确标`editio incognita`，不得冒充历史校勘。
- **S429 独立现代背景**：[SEP 1277谴责](https://plato.stanford.edu/entries/condemnation/) §1/§3分析219条出处及传播者/作者身份不确定；论题被辩论不等于传播者必亲自赞同。
- **S430 Russell另一时代原章实读**：[Book III Part I Ch XIV《Locke's Political Philosophy》](https://erenow.org/common/a-history-of-western-philosophy/60.php) 开头将两篇著作写于1689/90革命之后，而后世史学将主体写作放至更早；**Russell关于财产权、个体同意/多数税收的论证值得保留**，不以一个年代错误否定整章。
- **S431 Locke *Second Treatise* §149/150/211–221原作者英语实读**：[Gutenberg全文](https://www.gutenberg.org/files/7370/7370-h/7370-h)对立法信托、政府解体、人民保留权利的前提设置；网络书版含后世重印/编辑元数据，非1689初刊纸本。
- **S432 Mark Goldie2026 Oxford章**：[出版商摘要](https://academic.oup.com/book/63006/chapter-abstract/565845810)强调Laslett早期成文证据与1689出版政治动机须**同时**研究；**只读摘要、未读全文**。保留1679/1681起笔与篇章顺序争议。
- **本批有内容的四条卡**：R06W-C01（谴责声部 vs Boethius原语）、C02（个体数目身份历史锚）、C03（Locke写作/出版时间窗）、C04（Locke信托和Russell个人同意/多数决批判）。R06 **48→52 provisional/0verified**、全库source_cards**426→432**。 [正文](../02-annotations/R06-w-1277-condemnation-boethius-and-locke-composition-publication.md)｜[矩阵](../03-comparisons/R06W-VOICES-CAUSES-CHRONOLOGY-MATRIX.md)｜[访问](../05-audit/R06W-SOURCE-SCOPE.md)。原PR#41 Draft，不触发CI。

## R06-X（2026-11-10）｜1680父权王权论敌、1689宽容首英译与Russell跨章研究

- **S433 初版证据限为书目**：[Grub Street/ESTC R2930](https://www.grubstreetproject.net/publications/R2930/)1700年前印本1690题名Awnsham Churchill，载Aug23 1689许可及Q帖不同排印设定；[Hart原拼写初版网页](https://www.davidmhart.com/liberty/Books/1690-Locke_TwoTreatises/Locke_TwoTreatises1690-ebook.html)仅搜索可索引，**真正打开超时，未逐段读该初版**。项目旧R01已用后出序言证洛克1689主动公开拥护William，勿假装本轮才首次发现。
- **S434 Filmer *Patriarcha*1680初版EEBO-TCP A41308英文全文直接读**：[全文](https://classicslaunch.org/works/patriarcha/read/) Ch I Ch II，谴责经院学者为拉高教皇而抬人民，主张父权/君权传承。这只是Filmer**真实指控**，不证明经院学者真实动机。Russell B3 XIV的概括/引用在此真实可对照。
- **S435 Locke *First Treatise* ch I§1–5 / ch II§6原作者英文直接读**：[1824编辑合集转录](https://nlnrac.org/earlymodern/locke/documents/first-treatise-of-government.html)，反驳Filmer“自然人不自由→父亲权威→绝对主权”；**并非1690首印原页**，但确有两位原作者辩论关系。
- **S436 Locke《Letter Concerning Toleration》1689 William Popple首英文翻译EEBO-TCP A48884完整全文直接读**：[TC键录](https://classicslaunch.org/works/a-letter-concerning-toleration/read/)，另[美国国会图书馆馆藏1689版前部转录](https://slaverylawpower.org/chapters/whig-moments/john-locke-letter-concerning-toleration/)有Oct3 1689许可，`TO THE READER`为译者/编辑声部。Locke原1685拉丁文未读。原则：限制宗教强迫，保护犹太、穆斯林、异教徒公民权；**限定**：无神论者与政治上已臣属别国统治者的特定教派、强求侵犯公民权者除外。不能改写成“洛克宽容所有人”，也不能改写成“洛克排斥所有穆斯林”。
- **S437 Russell跨书章节**：[B3 PtI Ch XIII《Locke's Theory of Knowledge》](https://erenow.org/common/a-history-of-western-philosophy/59.php)及[Ch XV《Locke's Influence》](https://erenow.org/common/a-history-of-western-philosophy/61.php)直接读，与旧S430 B3 XIV配对，检查“不专断的知识认识→逐步政治自由”史学解释，相关不等于直接证成个人性格的单向因果。
- **S438 独立现代专业背景**：[SEP *John Locke* §5](https://plato.stanford.edu/entries/locke/)与[SEP *Locke's Political Philosophy* §7](https://plato.stanford.edu/entries/locke-political/)，仅现代史学/政治哲学释义，非Locke原拉丁和项目独立终审。
- **新增R06X-C01–C03三条非同义研究卡**：Filmer↔Locke真实论敌链，宽容原则+政治排除，一体知识论—政治—影响三章的史学归因边界。R06 **52→55 provisional/0verified**，总来源**432→438**。[正文](../02-annotations/R06-x-filmer-locke-toleration-intertextual-history.md)｜[矩阵](../03-comparisons/R06X-FILMER-LOCKE-TOLERATION-HISTORY-MATRIX.md)｜[实读日志](../05-audit/R06X-SOURCE-SCOPE.md)。原PR Draft不触发CI。

## R05-G（2026-11-10）｜真正四时点原著逻辑语言论争与Russell1957亲自回应

- **S439** [Russell《西方哲学史》B3 PtII XXXI末章](https://erenow.org/common/a-history-of-western-philosophy/77.php)直接读逻辑分析哲学的历史自评、Waverley、金山、`Scott exists`及对Carnap“全部问题是句法”过强的明示反对；与旧S49同作者同文，网页HTML**非1945/46首印影印**。
- **S440 Frege** [1892 *Über Sinn und Bedeutung*原德文现代重排](https://odysseetheater.org/ftp/bibliothek/Philosophie/Frege/Frege_Ueber_Sinn_und_Bedeutung.pdf)，直接读原印页标p25–27同指异义、p32–34奥德修斯、p39–41开普勒名词指称`vorausgesetzt`**预设而未断言**；**PDF截图索引0与7成功**。现代原语重排非1892期刊实物印页。
- **S441 Russell1905** [*On Denoting*原1905 *Mind*印页JSTOR PDF](https://www.uvm.edu/~lderosse/courses/lang/Russell%281905%29.pdf) pp479–493及[同原著网页文本](https://dhspriory.org/kenny/PhilTexts/Russell/Denoting.htm)并读，**原PDF截图索引0、10（印p488）成功**；区分空描述词、存在唯一性、Scott/Waverley与`primary/secondary`宽窄否定。两种展示不是两个作者。
- **S442 Strawson1950** [*On Referring* UChicago原刊影印](https://semantics.uchicago.edu/kennedy/classes/f09/semprag1/strawson50.pdf)，**PDF截图索引0/10（印p329）成功**，§II/III直接读句型／使用／发话与“现任法国国王”指称失败后的真值空缺；大文件fitelson版截图失败后更换此正规学术镜像，不虚称失败版本目视。
- **S443 Russell1957** [*Mr. Strawson on Referring*, *Mind*66(263)385–389](https://fitelson.org/proseminar/russell_on_strawson.pdf)直接读原刊扫描，**PDF截图索引0（印p385/386）成功**；论指示词`present`与没有指示词的摹状词区别、1905固定年/math例、为技术语言的精确化辩护。PDF为双栏，OCR按单栏误排需与截图辨别。不允许把1957发表反推罗素1945已读1950反方。
- **S444 现代独立专业背景**：[SEP Strawson §2（2023修订）](https://plato.stanford.edu/entries/strawson/)指出其普通语言使用/预设批评的价值与是否真正否定Russell量词分析仍有争论，现代解释不是原著/独立审读项目。
- **四个不重复候选 R05G-C01–04**：1945通史 vs1905原定描述理论、Frege1892先有`vorausgesetzt`、1950 Strawson句型与言语行为、1957Russell亲自方法论回击；R05 **25→29 provisional/0verified**；R06**保持55**；source_cards438→**444**。[完整论证](../02-annotations/R05-g-frege-russell-strawson-reference-debate.md)｜[矩阵](../03-comparisons/R05G-REFERENCE-TRUTH-USE-TIMELINE-MATRIX.md)｜[访问日志](../05-audit/R05G-SOURCE-SCOPE.md)｜[新FLOW](../00-control/FLOW.md)。PR#41 Draft禁Actions/CI。

## R05-H（2026-11-10）｜康德A/B原德文、弗雷格1884和罗素1919的证明边界

- **S445 Kant A1781作者德文电子转录真正读**：[1781《KrV》Project Gutenberg](https://www.gutenberg.org/cache/epub/6342/pg6342-images.html)，直观公理章惯用A716附近“7+5=12”综合但非普遍几何公理、数学适用于现象之先天条件；非1781原印图页。**不要误称该数式B版才新增**。
- **S446 Kant B1787导论V德文真正读**：[后出1990编辑本网页](https://projekt-gutenberg.org/authors/immanuel-kant/books/immanuel-kant-kritik-der-reinen-vernunft-2-auflage/chapter/10/)B15–16五根手指/点作帮助说明逐次**纯直观**综合，不等于经验归纳；A/B分别存证，不是两个不同康德人物或两种独立理论立场。
- **S447 Frege1884《算术基础》原德文全文转录直接读**：[Gutenberg](https://www.gutenberg.org/files/48312/48312-h/48312-h.htm) §§3/5/6/87–91：大数算式挑战康德、莱布尼茨2+2=4暗用加法结合律、分析性定义可以扩张知识、肯定康德分析/综合与几何、§90明确未完成`lückenlose Schlusskette`全程逻辑还原。**不是1884原印实体校读**。
- **S448 Russell1919作者原作全文真正读**：[《Introduction to Mathematical Philosophy》Klement校订网页](https://courses.umass.edu/klement/imp/imp.html) Ch XIII pp131–142无穷公理在真实世界的存在资格、Ch XVII pp187–193可约性公理可疑、Ch XVIII pp194–205逻辑/数学同源但逻辑常量条件**必要非充分**且tautology未完全定义。网页2010校正、底本1920**第二印**，不能当1919首印。
- **旧S439 Russell1945通史**末章直接复读：`disproved Kant`、`merely verbal`为强修辞，需按“数学形式构造确有突破”与“公理资格及康德知识论是否全部已回答”双向评价；Russell1945/46原印未核，原R03已有康德相关卡不重复计数。
- 新**R05H-C01–C04四条不同研究问题卡**：康德A/B同例不同场景、Frege技术缺口/证明状态、Frege信息丰富的分析vsRussell“仅言词”、Russell1919自省基础公理vs1945历史宣告；**R05 29→33 provisional/0verified，R03保持10，R06保持55，来源444→448**。[论文](../02-annotations/R05-h-kant-frege-russell-arithmetic-epistemology.md)｜[矩阵](../03-comparisons/R05H-KANT-FREGE-RUSSELL-FOUNDATIONS-MATRIX.md)｜[阅读边界](../05-audit/R05H-SOURCE-SCOPE.md)。原PR Draft不合并/禁CI。

## R05-I（2026-11-10）｜1897的部分先天论、1921实践几何、1925测量与1945康德批评

- **旧S445 Kant A1781空间段新范围**：[《KrV》A23–25“论空间”德文](https://www.gutenberg.org/cache/epub/6342/pg6342.html)实读表象空间先于外部经验、纯直观与几何可能性；同一旧来源新章节，**不重复注册**。
- **S449 Kant B1787原德文**：[AA III p54，B41《空间的先验阐明》](https://korpora.org/kant/aa03/054.html)直接读§3 lines03–32，关于几何先天综合/纯直观/三维；学术文字转排非1787印页。
- **S450 Russell1897《An Essay on the Foundations of Geometry》原作者英文**：[Gutenberg完整文本](https://www.gutenberg.org/files/52091/52091-h/52091-h.htm)实读前言、Ch I §§47–50、Ch II §§52–59、Ch III-B §§176–178、末§209。1897已懂非欧体系与欧氏特殊公设的经验性，**同时仍主张部分射影/空间外在性/自由移动为先天**；网页现代键录非初印视觉校勘。
- **S451 Einstein1921《Geometry and Experience》**：[St Andrews1922英文翻译完整文本](https://mathshistory.st-andrews.ac.uk/Extras/Einstein_geometry/)实读纯形式/实践几何、近似刚体/物理杆尺、Poincaré规约方案；**未看德国1921作者原语**，亦无证据证明此文直接影响Russell1925每个步骤。
- **S452 Russell1925《ABC of Relativity》**：[Gutenberg作者英文](https://www.gutenberg.org/files/67104/67104-h/67104-h.htm)Ch VII、XII实读非欧几何、测地线、实验测量、坐标规约、张量方法/光信号尺度；现代电子全文非原1925印本图。
- **S453 Russell1945《HWP》康德章**：[Book III PtII Ch XX](https://erenow.org/common/a-history-of-western-philosophy/66.php) lines129–168实际读纯/实践几何明确二分、Königsberg/阿尔卑斯地貌例、知觉空间/物理原因结构映射。与旧S24同一作者同书，不是独立初印见证；**仍缺1945/46原页**。
- **S454/S455现代背景**：[SEP Russell](https://plato.stanford.edu/entries/russell/)提1898离开唯心/Kant式方法；[SEP Kant空间时间](https://plato.stanford.edu/entries/kant-spacetime/)提不同本体/表象/认识论问题与B版论证。皆现代学术解释而非历史作者原文。
- 四条新R05I-C01..04分属1897早期部分先天性、实践/公理几何测量与约定、1945批康德边界及作者早晚方法/因果结构。R05 **33→37 provisional/0verified**；R03保持10、R06保持55；总来源 **448→455**。[正文](../02-annotations/R05-i-russell-1897-1925-1945-geometry-change.md)｜[矩阵](../03-comparisons/R05I-GEOMETRY-CHANGE-KANT-EINSTEIN-MATRIX.md)｜[原典访问边界](../05-audit/R05I-SOURCE-SCOPE.md)。PR#41 Draft/禁ActionsCI。

## R05-J（2026-11-10）｜Russell1914/1921/1927事件认识论、James/Whitehead独立原典、Newman边界

- **S456 Russell1914《Our Knowledge of the External World》原作**[Gutenberg](https://www.gutenberg.org/cache/epub/37090/pg37090-images.html)真实直接读序言、Lecture III–IV，**网站扉页为1922重刊本**不是1914首版；作者直接把“世界是逻辑构造而非推断”的设计归功Whitehead、期待PM IV完成，但[SEP Whitehead](https://plato.stanford.edu/entries/whitehead/)核该卷**最终未出版**。
- **S457 James1904《Does 'Consciousness' Exist?》一手英文本**[York大学心理经典资料库](https://psychclassics.yorku.ca/James/consciousness.htm)实读全篇开头/§I/§V：意识不是独立实体，**认识功能确实存在**；`pure experience`不是万物性质同质的唯一普遍质料。现代转录不是1904期刊原图。
- **S458 Whitehead1920《The Concept of Nature》作者原英文**[Gutenberg](https://www.gutenberg.org/cache/epub/18835/pg18835-images.html)实际读序言/Ch II/VII/IX：事件与可识别对象、自然二分批评，**对Einstein非均匀空间/光信号特殊性有明示分歧**，和Russell1914作者明确致谢的直接文献接触不同。
- **S459 Russell1921《The Analysis of Mind》**[Gutenberg](https://www.gutenberg.org/cache/epub/2529/pg2529-images.html)真正读序言、Lecture I/V/VIII/XV：引用James/美国现实派，中性事件、感觉/意象、mnemic causation和物理/心理因果律区分。**未证所有心理因果可以还原到物理或所有主观体验不存在**。
- **S460 Russell1927《The Analysis of Matter》**[Gutenberg完整数字转录](https://www.gutenberg.org/files/77427/77427-src/77427-src.htm)实际读Preface、Ch I/XX/XXIV/XXX/XXXVII/XXXVIII：p217未见外物因果连续是**无法严格证明的科学假设**，p249结构相似公设被作者明确保留，causal lines相对独立保持知觉信息，末章区分物理形式结构和内在经验品质。非1927首印图片。
- **S461 1928 Newman《Mr Russell's Causal Theory of Perception》**[OUP原刊元数据](https://academic.oup.com/mind/article-abstract/XXXVII/146/137/950641)只拿到*Mind* 37(146):137–148题录与日期，**从未在本批直接读原文正文**，不冒充“原刊已读”；未来须真正取得论文和Russell回信。
- **S462 Pashby2015**[公开预印稿](https://philsci-archive.pitt.edu/11696/1/RussellResponseAPA.pdf)可抽文字p1–4、**PDF screenshot请求失败**，作者在稿内要求未经许可不得引用，当前只作研究内部方向提示、非正式发表可引用原典。**S463 Eilan2015**[Warwick仓储摘要](https://wrap.warwick.ac.uk/id/eprint/87501/)只读摘要；两者代表不同当代解释，绝不虚报全文/终审/一致结论。
- **旧S439《西方哲学史》末章**[HWP XXXI](https://erenow.org/common/a-history-of-western-philosophy/77.php) lines60–73复用真实Russell文本：物质/心灵是事件群，但量子哲学尚未充分发展；**同本书不新登记独立初印来源**。

新增R05J-C01–04分别为Whitehead构造与PM IV、James/Russell中性心物差别、Russell1927科学假说与Newman边界、1945高度压缩与物理理论的本体论越界。R05 **37→41 provisional/0verified**，R03仍10/R06仍55；来源455→**463**。[正文](../02-annotations/R05-j-russell-1914-1921-1927-event-mind-matter.md)｜[跨领域矩阵](../03-comparisons/R05J-EVENTS-MIND-STRUCTURE-INFERENCE-MATRIX.md)｜[访问与不能声称](../05-audit/R05J-SOURCE-SCOPE.md)。原PR Draft未合并、不运行/触发Actions/CI。

## S464–S467｜R05-K × R07 1910–1945科学价值/伦理史纵横（2026-11-10）

- **S464 Russell1910《The Elements of Ethics》VI §§37–43** [可索引作者正文](https://fair-use.org/bertrand-russell/the-elements-of-ethics/section-vi)：§37、§39、§43直接读搜索索引段落；普通HTML网页抓取仅18行框架，所以此处明确是**检索结果的作者正文段落**，不是1910首印照片/章节整体页面审读。§37承认少数最终价值分歧论证无法消解，但多数争议可由更清晰思想克服；§43仍维护内在善/客观行动对错。
- **S465 Russell1935《Religion and Science》Chapter IX《Science and Ethics》** [原作网页转录](https://russell-j.com/beginner/Religion_and_Science_1935-TEXT.HTM)真正读lines751–792及相关后续：自认非科学判词，先区分条件性手段/终极善；lines772–775对照Bentham与Nietzsche；lines775–792阐发道德愿望及政治/说教方式。网页存在OCR文字错，未与1935首印对校。
- **S466 SEP《Russell's Moral Philosophy》2026-05-03修订** [学者全篇HTML](https://plato.stanford.edu/entries/russell-moral/)实际读提要与§8.2、§8.4–8.5重要选段：愿望式反驳争端消失有部分力量，但复杂条件句/嵌入表达的推理困难；1922/1954时段描述仅**二手学者叙述**，未读两份Russell原著。
- **S467 Kant《道德形而上学奠基》1786第二版对应AA4:422/429** [Orr现代英文学生翻译数字页面](https://groundlaying.appspot.com/html/gms1786v_student_styled_white.html)直接看到**虚假偿还承诺**的实质，非德国原印图页或1785初版逐字校勘。对照旧S24/R03-C06与S111 Broad1947，不重复建R03卡。

复用原HWP作者文本旧**S42 Nietzsche章、S24 Kant章、S439终章**；旧Nietzsche德文**S43、S362**；避免将同一作者文本不同托管站误算作独立初印见证。本次新建[R05K-C01–03](../02-annotations/R05K-ethics-science-values-claims.json)共3张provisional，R05 **41→44**，source_cards **463→467**，R03=10/R06=55/R07=29未升格。详[研究](../02-annotations/R05-k-ethics-science-ultimate-value-russell-nietzsche-kant.md)、[矩阵](../03-comparisons/R05K-VALUES-FACTS-PERSUASION-TIMELINE-MATRIX.md)、[访问限定](../05-audit/R05K-SOURCE-SCOPE.md)。PR#41 Draft，禁Actions/CI。

## S468–S471｜R05-L × R07-I科学与价值项目的真正新原典（2026-11-10）

- **S468 Russell1922《Is There an Absolute Good?》**：[McMaster *Russell* 六页原刊数字PDF](https://mulpress.mcmaster.ca/russelljournal/article/download/1679/1705/1995)，作者正文印页**148–149**本轮web文本完整实读；**Alan Ryan的1986–87导论144–148是编者文字，绝不算Russell1922本人话语**。论证用不完备符号、descriptive phrase、赞同/反对集合与Occam razor辩“善”无客观性质，含primary occurrence范围及五条理由。web PDF screenshot 0/1/2均返回访问拒绝，未肉眼核原刊页图；1922手稿未读。印本“Winter 1986–87”、PhilPapers目录1986、SEP文中1988未完成协调；Ryan推定会面约3月4日与SEP称3月14日不同，先维持日期不确定。
- **S469 Santayana1913 *Winds of Doctrine* IV.iv “Hypostatic Ethics”**：[Gutenberg #17771](https://www.gutenberg.org/cache/epub/17771/pg17771-images.html)，原作者现代数字录全文§iv印页138–154实际读；既肯定Russell1910目的/手段，也以关系性质与自然利益反对超实体化的善。不是1913原印照片，也不能凭Ryan后来摘要认定某一论证直接造成Russell1922语义分析。
- **S470 Russell1954《Human Society in Ethics and Politics》**：[Routledge目录](https://www.routledge.com/Human-Society-in-Ethics-and-Politics-1st-Edition/Russell/p/book/9780203864791)只读官方可检章节标题(4/8/9/10及第二部分科学技术)，出版/重刊版本元数据；未取得作者正文、直接open403。现代研究内容由旧S466 SEP2026 §11补读，不谎称1954原书独立检证。
- **S471 Hume1751 *Enquiry Concerning the Principles of Morals***：[Hume Texts Online现代编校原作](https://davidhume.org/texts/m/full) 真正读Section I M1.3–1.7与Appendix I MApp1.2–1.10：理性查复杂事实/公共后果，人的情感使有益后果值得追求；不是情绪排除一切事实判断。未审1751/1777原印页，不虚构其直接历史影响Russell1954。

**复用S466 SEP2026§9.4/10/11而非另注册同一页**，并保留S464/465原读范围。Perkins2012只有摘要且期刊full open403、McMaster原稿馆藏只在索引见编号而网页403，未登记成“已读正文”。新增3张R05L-C01–03 provisional，R05 **44→47**，source_cards **467→471**；R07=29、R03=10、R06=55均不改。[完整研究](../02-annotations/R05-l-1922-error-theory-santayana-1954-bridge.md)｜[矩阵](../03-comparisons/R05L-1910-1913-1922-1935-1954-ETHICS-TIMELINE-MATRIX.md)｜[访问失败](../05-audit/R05L-SOURCE-SCOPE.md)。PR Draft不Ready不合并不触发Actions/CI。

## S472｜R05-M × R07-J 1954 Russell原书文本可读、Mill1865原著再核（2026-11-10）

- **新S472 Russell1954 *Human Society in Ethics and Politics* 原书**：[第三方用户上传的公开网页1992 reprint显示文字](https://www.scribd.com/document/582884189/Human-Society-in-Ethics-and-Politics)，本轮**真正读作者本人的1954 Preface pp7–11、Part I IV pp51–59 / VIII pp100–109 / IX pp110–118 / X pp119–128、Part II VI pp208–211选段**，而非继续仅靠SEP摘要。网页开头明示1954首出版、1992 paperback及John G. Slater的**后加导论**；这三类话语不能混。1992版版权仍有效、用户上传授权无法独立确认，所以只记录定位与原创短分析，不向库复制正文；不是1954首印页图或逐字版本校勘。[1992 Routledge正版目录](https://www.routledge.com/x/x/p/book/9780415083003)、[1954 Wellcome馆藏](https://preview.wellcomecollection.org/works/a79f3ymr)只证明其版本/物理页信息，非已目视初印正文。上轮S470原“仅目录”保留历史快照，本轮新增S472记录访问突破。
- **复用S355 Mill1865 *Auguste Comte and Positivism***：[Gutenberg作者原作](https://www.gutenberg.org/files/16833/16833-h/16833-h.htm)，本轮重读第一部约L389–410“专家知识值得信任但不应垄断教育与每个人具体义务”，第二部约L680–700 Comte的非行政精神权力、形式言论/出版权与组织化研究压制；来源卡S355追加本次确切阅读范围，不新建伪独立Mill来源。[Wellcome1865初印馆藏目录](https://wellcomecollection.org/works/e8p4rpaa)仅书目，未读取PDF页图，也未当Mill=Comte法文初本。
- **旧S466 SEP2026**哲学史学者对Russell1954的研究可与新作者文对校，但“1954书出版后很快反悔”的作者书信未获得，留为二手线索。

本批增[R05M-C01–03和R07J-C01共4张provisional](../02-annotations/R05M-1954-ethics-authority-mill-comte-claims.json)，R05 **47→50**、R07 **29→30**、source_cards **471→472**、R03=10/R06=55不变。[研究正文](../02-annotations/R05-m-1954-original-ethics-mill-expertise-authority.md)｜[矩阵](../03-comparisons/R05M-ETHICS-AUTHORITY-TECHNOLOGY-TRIANGLE.md)｜[访问日志](../05-audit/R05M-ACCESS-SCOPE.md)。本轮不修改非Russell路径、不运行/触发CI、PR Draft未合并。

## S473–S475｜R05-N × R07-K 法文孔德1852/英文密尔1859及1848互文（2026-11-10）

- **S473 Comte《Catéchisme positiviste》1852法文原作者对话**：[UQAM 190页PDF](https://classiques.uqam.ca/classiques/Comte_auguste/catechisme_positiviste/catechisme_positiviste.pdf)据其编辑说明2002按1852原版重排。**真正阅读且截图成功P52、P117、P125、P131、P132、P149、P154（PDF零基索引，页眉数字均多1）**；P52/p53研究无益“repression”的课程纪律、P117/p118科学天才非必教士、P125/p126精神/世俗与统一教育、P131–132/p132–133社会逐出及可撤教士、P149/p150教士不命令/不逐私利与言论讨论法律自由＋受教育公众意见排斥、P154/p155非官方学校与公共考核。**不是1852历史初印照片**，对话`La Femme/Le Prêtre`与2002编辑脚注严格分开。不用单一`répression`就声称有具体刑法禁研。
- **S474 Comte1848《Discours sur l'ensemble du positivisme》**：[Gutenberg J. H. Bridges英译1908再版](https://www.gutenberg.org/files/53799/53799-h/53799-h.htm)实际读`Liberty should be extended to Education`、公开讨论、公众意见的规范/民众认同/哲学解释机关3层；是1848作者思想在英译中真正可见，**不是1848法文初印一手原字词已阅**。Frederic Harrison1908导言不可当Comte本人说话；LOC1848法文影印链接403/超大，未完成原版截图。
- **S475 Mill1859《On Liberty》第V章**：[Wikisource](https://en.wikisource.org/wiki/On_Liberty/Chapter_5)及[Gutenberg全文](https://www.gutenberg.org/cache/epub/34901/pg34901-images.html)真正读国家确保儿童教育、贫困公共补贴、可用公开考试但不应垄断教材/学校、保障教育多样性；[1859伦敦原版PDF](https://www.davidmhart.com/liberty/EnglishClassicalLiberals/MilJS/1859_OnLiberty/Mill_OnLiberty1859_1sted.pdf)可检文字层而web screenshot p191/p192返回502，未称首印图已核。
- **复用而非虚增**旧S355 Mill1865两部分、旧S357 Comte1852《Système》PDF、旧S356 SEP2026、旧R02-L Russell1945章节和S472 Russell1954章节。Comte1852同一电子PDF多张截图只是一份书的数字见证，**不是7份原刊**。

本轮新[R07K-C01–03＋R05N-C01四张provisional](../02-annotations/R05N-R07K-COMTE-MILL-EDUCATION-POLITICAL-WISDOM-CLAIMS.json)；R07 **30→33**、R05 **50→51**、全书source_cards **472→475**，R03=10/R06=55不变。见[全文](../02-annotations/R05-n-r07-k-comte-mill-education-public-opinion.md)、[比较矩阵](../03-comparisons/R07K-SPIRITUAL-POWER-PUBLIC-OPINION-EDUCATION-MATRIX.md)、[访问日志](../05-audit/R07K-SOURCE-SCOPE.md)。原PR保持Draft、不得启用/触发CI、不合并。

## S476–S480｜R05-O × R07-L 杜威原著、1941直接反论与1940档案信（2026-11-10）

- **S476 Dewey1916《Democracy and Education》** [Gutenberg](https://www.gutenberg.org/cache/epub/852/pg852-images.html) 真正读ChVII“民主社会/柏拉图教育”第2/3节和ChVIII导入，明确赞Plato教育发现才能，指出“正义社会先需正义教育、正义教育先需正义社会”的循环，强调跨群体共享经验与人的多样性。**非1916初印图片**，不能称Dewey1916直接读过Comte1852而评论。
- **S477 Dewey1927《The Public and Its Problems》** [Gutenberg](https://www.gutenberg.org/cache/epub/71000/pg71000-images.html) 真正读ChIV p约205–210专家/穿鞋人/公众参与形成多数/信息传播，连ChV与ChVI政策作为可修正工作假设；非1927初版实页，不把受影响者需求资料当“全民有修鞋专业技能”。
- **S478 Dewey1938《Logic: The Theory of Inquiry》** [第三方Studylib原作者OCR](https://studylib.net/doc/27275776/book-logic--the-theory-of-inquiry-john-dewey-1938) 真读ChVI定义前后p104–114和引言，对实际不确定局面、问题、观察资料、符号假说与操作结果限缩Russell“组织起来都叫探究”的表述；上传权限不确定、OCR明显错字，**没看1938纸面**。[Delhi University1938馆藏元数据](https://ir.duls.du.ac.in/items/a7d9220b-917c-4d7b-8789-be694d834748/full)仅目录。
- **S479 Dewey1941《Propositions, Warranted Assertibility, and Truth》** [*Journal of Philosophy* 38(7):169–186第三方全文网页转录](https://paperzz.com/doc/9073350/journal-of-philosophy--inc.) 真读引言I、III、IV、V、VI及结尾：回应**Russell1940 *An Inquiry into Meaning and Truth***，非1945 HWP；明确`解决问题的客观条件`非私人的愿望满足，proposition是假说工具、judgment是有根据的研究完成，批Russell关于直接因果/基本命题的独立可查困难。第三方OCR有缺漏，1941原纸和版权许可未独立核验，不向库批量转录。
- **S480 McMaster大学档案1940年5月27日 Dewey→Russell信** [档案主题页含原始信全文转录+编辑说明](https://dearbertie.mcmaster.ca/letter/dewey)，本轮两种声部分开直读；原信提供Barnes基金会$6,000年薪且讲授主题自由的实质机会，策展历史证据连接Russell1941 Barnes哲学史讲课及1945 HWP部分材料。**未逐眼核手写页**，同页McMaster历史研究者的介绍不是Dewey当时信的全部原话。BRACERS 121470/121550仅书目/档案摘要。
- **旧S24 Russell HWP BookIII PtII XXX Dewey章** [作者网上转录](https://erenow.org/common/a-history-of-western-philosophy/76.php)本轮完整重读，S24 read_scope已追加，不伪造另一个1945首印来源。

增[R07L-C01–02/R05O-C01–02四张provisional](../02-annotations/R05O-R07L-DEWEY-RUSSELL-TRUTH-DEMOCRACY-CLAIMS.json)，R07 **33→35**、R05 **51→53**、source_cards **475→480**；R01原202、R03原10/R06原55不动，亦无独立学术终审。全文见[正文](../02-annotations/R05-o-r07-l-dewey-russell-inquiry-democracy-barnes.md)｜[比较](../03-comparisons/R05O-R07L-DEWEY-EXPERTISE-TRUTH-BARNES-MATRIX.md)｜[源范围](../05-audit/R05O-R07L-SOURCE-SCOPE.md)。原PR仍Draft，绝不运行/触发CI。

## S481–S483｜R05-P × R07-M：版本定位、Lippmann原文与Schudson2008接受史（2026-11-10）

- **S481** [NII美国W.W.Norton1940书目](https://ci.nii.ac.jp/ncid/BA62100358.amp)记**445页**；[ditext英国版作者目录](https://www.ditext.com/russell/meaning/truth.html)、[Google Books](https://books.google.com/books/about/An_Inquiry_Into_Meaning_and_Truth.html?id=AigNAQAAMAAJ)与[1941同期A.J.Ayer书评](https://www.nature.com/articles/148206a0)共同确认英国Allen&Unwin1940 **352页**；[Russell书志](https://russell-j.com/R2-BK-11.HTM)并列两版。**这只是书目／英国版章节目录**，没有第XXIII章完整作者正文；旧S479 Dewey1941作者脚注明引Russell`p362/401/408`不可能是英国版页数，最可能美版待核。
- **S482 Walter Lippmann1922《Public Opinion》** [Gutenberg #6456](https://www.gutenberg.org/cache/epub/6456/pg6456-images.html)原作者公版英文现代数字转录真正读ChI、XXIV、XXV/XXVI、XXVIII（电子行约123–150、1881–1903、1918–2045、2115–2138），外界与脑内世界、有来源的新闻与复杂真相、制度化记录和决策前专业分析、Plato真舵手如何识别问题。不是1922纸本照片，不夸大为已经核1922新闻事件史。
- **S483 Michael Schudson2008《The “Lippmann-Dewey Debate” and the Invention of Walter Lippmann as an Anti-Democrat》** [期刊官方PDF](https://ijoc.org/index.php/ijoc/article/download/343/229/1549)确读pp1031–1036/后续选段，web**截图原PDF索引0、5成功**，作者真实以1982/1987/1990年代Carey传播史和1922 Lippmann书面观点指出“精英统治VS人民自治绝对二分”被放大。现代学者的一方解释，**非学界终审**；Dewey1922/25原两篇`New Republic`书评只核[俄勒冈大学书目](https://blogs.uoregon.edu/whatismedia/dewey-lippmann-bibliography/)没有直接阅读原刊正文。
- **旧S479** Dewey1941真实作者原刊OCR本轮重新读p169–171、176–180、181–184原证与脚注；追加到旧卡`read_scope`，不再为同篇1941原作者文造一张“新来源”卡。

新R05P-C01一张／R07M-C01–03三张，全部provisional；R05**53→54**、R07**35→38**、sources**480→483**；R01=202/R03=10/R06=55不变。[正文](../02-annotations/R05-p-r07-m-russell-dewey-lippmann-public-evidence.md)｜[矩阵](../03-comparisons/R05P-R07M-TRUTH-EVIDENCE-EXPERTISE-PUBLIC-MATRIX.md)｜[范围](../05-audit/R05P-R07M-SOURCE-SCOPE.md)。Draft/禁ActionsCI不变。

## S484–S485｜R05-Q × R07-N：当期原刊杜威1922与李普曼1925新公开原作（2026-11-10）

- **S484 John Dewey1922《Public Opinion》书评**：[Internet Archive *New Republic*1922-05-03 Vol30 no387整期microfilm OCR](https://archive.org/stream/sim_new-republic_1922-05-03_30_387/sim_new-republic_1922-05-03_30_387_djvu.txt) 真正直接读原刊**印pp286–288**全部作者正文，网页约L4880–5385（有John Dewey署名），褒扬Lippmann对刻板印象/舆论难知事实的严密分析和专业事实机构；真正批评过度服务行政者、低估新闻与实证社会科学结合后教育公众的潜能。整期[Internet Archive归档入口](https://archive.org/details/sim_new-republic_1922-05-03_30_387)确列1940前原期/扫描性质；**原刊PDF web下载重定向500，未目视初印页图**，这只是由原刊扫描产生的OCR，可能栏位/拼写误。Unz页面一度列pp286–287不足，而本次原期OCR直到**p288**末尾署名且UO书目同列pp286–288，待页图最终校。
- **S485 Walter Lippmann1925 *The Phantom Public***：[Gutenberg#76966](https://www.gutenberg.org/cache/epub/76966/pg76966-images.html) 2025-10-02发布的作者1925原作公版数字键录，真读ChI–V、IX–XIII与XIV/XVI选段。第IX章印p107–109主张公众问“规则有缺陷吗/谁修复”，第X/XIII章强调个人可在不同议题当内行或旁观者，公众依抽样程序介入，并非固定精英阶级独裁；第XII章印p131–139以公开接受调查、规则能按经验说明及修订为检验标准，作者**坦承专家可错、双方皆接受调查便不能凭程序判谁正确**。Gutenberg有印p#文字标记但不是1925 Harcourt原印实页摄影。

**仍没有直接读到**：Dewey1925 *Practical Democracy*在*New Republic*45(574) 1925-12-02 pp52–54的**作者书评正文**；整期档案入口/Unz仅可核书目，HathiTrust另一卷可能可查，不能拿Dewey1922评论/现代学者引用代替。Russell1940两版XXIII原文也未取得（旧S481只更精准书目英版p318至326）。不要再为Lippmann1922旧书注册重复见证S482。

本批只有两张[R07N新候选卡](../02-annotations/R07N-DEWEY1922-LIPPMANN1925-COUNTERPUBLIC-CLAIMS.json)，R07**38→40**，R05**54不变**，sources**483→485**，R01=202/R03=10/R06=55不变。[正文](../02-annotations/R05-q-r07-n-dewey1922-lippmann1925-primary-crossread.md)｜[矩阵](../03-comparisons/R07N-1922-1925-1927-EXPERTISE-REVIEW-MATRIX.md)｜[访问范围](../05-audit/R07N-SOURCE-SCOPE.md)。旧PR#41仅罗素分书、Draft、禁Actions/CI不合并。

## S486–S487｜R05-R × R07-O 真读Follett1918、Addams1902两部新经典原作（2026-11-10）

- **S486 Follett1918《The New State》** [Gutenberg#73755](https://www.gutenberg.org/cache/epub/73755/pg73755-images.html)于2024据Internet Archive原书图像制成作者原文键录。本批**直接读II/III p24–42、IV共感选段、XVI p137–139、XXI p174–176、XXV p229–231及XXVI p232–239**：非机械相加或按既有偏好妥协的群体创造；强调每人贡献、专家行政与公共选民均必要；母婴卫生外聘专家+地方医生+母亲共设计、就业局需要社区家长责任，称其书内East Harlem志愿母亲委员为成功例子；也直接声称无独立于群体的个人自然权利，有少数异议重大压力。**没有独立1918原印实页或案例效果研究**，[Follett Foundation书目](https://follettfdn.org/follett-writings/)确证1918原作和1924 Creative Experience是不同的书。
- **S487 Jane Addams1902《Democracy and Social Ethics》** [Gutenberg#15487](https://www.gutenberg.org/cache/epub/15487/pg15487-images.html)2005初版/2020更新数字公版真读作者I末、II慈善探访/劳工团结、VI教育末及VII政治改革开头区议员具体经验；强调贫民互助等社会伦理不能只按工业收入评估、清廉改革者有与地方生活脱节风险，也明确批政治机器贪腐与选民私人忠诚掩盖社会不公；文本仍带`primitive/simple-minded`时代等级判断，不能重述为今天统计。未目视1902原初印图片、未核实际雇主/城市区议员独立档案；[UPenn元数据](https://onlinebooks.library.upenn.edu/webbin/book/lookupid?key=olbp33363)可做以后原印图路径。

**回用而非虚增**：旧S291 Russell1945 HWP Plato XIII原作者数字转录本批重读“best available compromise”，与Follett创生对照；旧S472 Russell1954 Compossibility和同强度满足、S477 Dewey1927受影响者技术/生活不对称。1925 Dewey《Practical Democracy》本轮由Unz目录/SIU编年确证存在，但**仍未读全文**；1940 Russell XXIII依旧书目阻塞，均不登记伪“新一手已读”卡。

新增[R05R-C01 + R07O-C01–03四张provisional](../02-annotations/R05R-R07O-FOLLETT-ADDAMS-RUSSELL-CLAIMS.json)；R05**54→55**、R07**40→43**、source_cards**485→487**，R01=202/R03=10/R06=55不动。[正文](../02-annotations/R05-r-r07-o-follett-addams-russell-democratic-knowledge.md)｜[矩阵](../03-comparisons/R05R-R07O-COMPROMISE-INTEGRATION-CASE-MATRIX.md)｜[访问范围](../05-audit/R05R-R07O-SOURCE-SCOPE.md)。原Draft PR不Ready/不合并/不运行ActionsCI。

## S488–S491｜R05-S × R07-P：1924作者原文、1894同期演讲、1895原地图与大学档案编年（2026-11-10）

- **S488 Follett1924 *Creative Experience***：[作者1924原文的公开章节](https://audeno.app/books/creative-experience/read/vicarious-experience-are-experts-the-revealers-of-truth/)第一章、《[Consent Not the Technique](https://audeno.app/books/creative-experience/read/consent-not-the-technique-of-democracy/)》第十一、《[A Participant Electorate](https://audeno.app/books/creative-experience/read/a-participant-electorate/)》十二章在本轮**实际读全部对应作者正文**；[作者引言转录](https://docest.com/doc/280609/creative-experience)及[GoogleBooks1924 303pp版次](https://books.google.com/books?id=XwkPAAAAQAAJ)亦查。真论点：准确事实不消除目标分歧，牛饲料化学／共同田野测试／当事者情境选择，雇主员工公众共收服装费，烟草5年均价起点1866/1868改变证据解释；仅签同意不足、组织中央委员会可能自利。作者引言/第一章直接点名Lippmann但具体注脚原印待校。Commons有328页1924首印PDF目录，**web click 17MB超限，未目视纸页**，未读其他十五章。
- **S489 Addams1894《Hull House as a Type of College Settlement》**：[Jane Addams Papers Archive Wisconsin会议录](https://www.fromthepage.com/chajo/jane-addams-papers/1894-hullhouseascollegesettlement)正式1894原讲稿出版pp97–115，真正读[Reel46_0636 内p16–17](https://www.fromthepage.com/chajo/jane-addams-papers/1894-hullhouseascollegesettlement/display/35532323)，当年自述已有2年ward book（童工/血汗工厂/卫生）、仿伦敦Charles Booth两类工资/民族地图，妇女八小时俱乐部与劳工社科讨论会；**档案完成转录，但未独立目视会议录照片**，作者自述不等于后来政策因果实验。
- **S490 Hull-House1895《Maps and Papers》原工资地图**：[芝加哥大学馆展原地图彩色复制图](https://burnhamplan100.lib.uchicago.edu/newberryexhibit/images/reforming1-large.jpg)本轮**实际通过web image看到**五档收入与`Total Earnings per Week of a Family`指标，指一户周总收入、非个人工资。由[Indiana University Indianapolis 1895原书数字馆藏元数据](https://cdm17475.contentdm.oclc.org/digital/collection/PRO/id/25785/)核印本含Holbrook/Kelley/Eaton/Addams等地图与社会资料；现代[芝加哥历史百科说明](https://www.encyclopedia.chicagohistory.org/pages/10871.html)标局部Polk–Twelfth、Halsted–Jefferson，$5–15主要家庭周收入；**只看一张图像，未阅读1895全230页或四张地图**。不拿原图颜色推1893法已经通过之因果、不将特定区块当全市统计。
- **S491 Jane Addams Papers Project学术编辑年表**：[官方年代线](https://janeaddams.ramapo.edu/about-jane-addams/chronology/)真读1894–1902段，确称1902《Democracy and Social Ethics》末章叙述与Chicago 19th Ward alderman **Johnny Powers**失败政治斗争，属**专业档案编辑说明**并非投票记录本人原信；另本轮看[2026 UIC Hull-House Museum另一例城市菜园历史研究](https://hullhouse.uic.edu/articles/how-hull-house-got-into-gardening/)可供下轮独立社会设施效果检验，勿混为1895地图同一项目。

新增[R05S-C01一张及R07P-C01–03三张](../02-annotations/R05S-R07P-FOLLETT1924-HULLHOUSE1895-CLAIMS.json)皆`provisional`：R05 **55→56**、R07 **43→46**，sources **487→491**，R01=202 R03=10 R06=55不变。[研究正文](../02-annotations/R05-s-r07-p-follett1924-hullhouse1895-cooperative-facts.md)｜[矩阵](../03-comparisons/R05S-R07P-COOPERATIVE-FACTS-HULLHOUSE-MATRIX.md)｜[访问边界](../05-audit/R05S-R07P-SOURCE-SCOPE.md)。原PR Draft未合并，严禁任何Actions/CI。
