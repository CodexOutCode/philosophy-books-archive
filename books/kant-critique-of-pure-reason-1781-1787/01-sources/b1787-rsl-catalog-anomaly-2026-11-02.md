# 1787 B 原版馆藏追索：俄国国家图书馆书名／年款／页数冲突的定点证据

日期：2026-11-02；针对 [Issue #53](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/53)，独立馆藏线索核验；**不**重开 D66 或重做 D65 哲学论证。

## 一、本轮真正新发现与证据级别

俄罗斯国家图书馆（Russian State Library / РГБ）公开目录有一条记录：
- 官方馆藏记录 https://search.rsl.ru/ru/record/01004695644
- 该页面主标题及 MARC21 `245$a`：`Critik der practischen Vernunft`；`246` 亦复写 `Kritik der practischen Vernunft`。
- 同一记录 `260` 却登记 Riga / I. Hartknoch / **1787**，`300` 登记 **XLIV, 884 页；21 cm**，责任信息称第二次修订版 `2-e hin und wieder verbess. Aufl.`。
- `001`：**004695644**；URL馆目录条目号：**01004695644**；`035`：`(RuMoELAR)18vin-00028705`。
- 馆内索书号：**FB R 109/1053**；**FB J 7/61**；**OMF 901-92/117-7**。
- 页面称有全文免费阅读器（`Документ в свободном доступе`），但**本次文本网页读取没有呈现书本首页和任何正文印页图**，因此不能推断该条目对应的物理册一定是什么，更不能登记原印目视已完成。

### 为什么值得查，也为什么不能马上宣称找到1787原版

[A：BBAW官方原版书目](https://kant.bbaw.de/de/abt-i/die-drei-kritiken)明列：《**Critik der reinen Vernunft**》1787年 Riga Hartknoch **第二版，XLIV + 884页**（柏林自由大学 `G 18 <2>`）。

[B：古书专目证据](https://ilab.org/assets/catalogues/catalogs_files_1140_rarebook80.pdf)逐项对照：
- `Critik der **reinen** Vernunft` 二版：1787、XLIV+884页，Warda 60；
- `Critik der **practischen** Vernunft` 初版：1788、292页。

由此可得**严格有界结论**：RSL 同一条记录的 *书名* 与其 *年份／版本／篇幅* 之间有显著的书目不一致，且后三项与1787 B版《纯粹理性批判》高度一致。这是一个**可能的馆藏元数据误写／混配**，也可能存在装订、合刊、索引映射或其他尚未观察到的复杂问题。未目视书本题名页时不可确定哪项元数据正确。

**本轮没有得到可以逐字核读的1787 B正文真实扫描**；`B1787_ORIGINAL_INTERIOR_VISUALLY_READ`仍为**FALSE**。RSL条目目前只是一个有价值的**待核候选**，不是 D65 的新一手文句，也不是原印证据验收通过。

## 二、与旧来源的关系（防止重复）

原 [B1787 候选账本](b1787-original-print-candidate-ledger.csv)已经记录：
- `BIMG-01/02` BBAW **真正1787二版**官方馆藏和Digicat数字原印；图像阅读界面仍受JS限制。
- `BIMG-03/04` ETH e-rara **1790第三未改版**，不能冒充1787；
- `BIMG-08` 2016现代排印版，不能冒充历史原印；
- `BIMG-09` Akademie-AA III 德文转录，不是1787印页。

此次仅新增 `BIMG-11` RSL目录异常候选，保存在随附 [RSL单独证据CSV](b1787-rsl-candidate-2026-11-02.csv)，**不覆盖**旧清单、既有判断或独立哲学盲审成果。

匈牙利 MaNDA 的 [1787版本记录](https://mandadb.hu/tetel/95001/Critik_der_reinen_Vernunft)仍有884页的免费PDF目录，馆号N/II-62；[正文PDF](https://mandadb.hu/dokumentum/164721/Critik_der_reinen_Vernunft.PDF)在本轮网页工具返回 `application/octet-stream` 不受支持，本地请求又因DNS不可访问，**没有**获得页图；不重复宣称成功。

Google Play [1787书目](https://play.google.com/store/books/details?id=qZEPAAAAQAAJ)标884页、免费阅读，仅作为访问候选；Google Books [该卷B275直链](https://books.google.com/books?id=qZEPAAAAQAAJ&pg=PA275)未能从当前接口取到目标页。电子书版次元数据并不能证明所呈现的是原印照片。

## 三、最小、可复现的下一次验证协议

1. 从 RSL 原条目中使用其**实际图形浏览器**打开“Читать онлайн”。先看**真实图像题名页**：究竟印 `Critik der reinen Vernunft` 还是 `Critik der practischen Vernunft`，并核1787 Hartknoch/第二版字样；记录完整截图或稳定图像URI与持有馆号。如果题名与原图不一致，正式更正候选。
2. 用印页 **B275 / B279** 和**B74** 直接定位书页照片，分别存对应图像索引；依字体、页码、衔接来判实际是1787二版而非1790三版或后期排印。**独立标记每页**可视与不可视，不能凭全卷封面推断内页。
3. 原页成功时与[AA III 191](https://www.korpora.org/kant/aa03/191.html)、[AA III 193](https://www.korpora.org/kant/aa03/193.html)、[AA III 074](https://www.korpora.org/kant/aa03/074.html)做短而精确的逐字校对；分清原印标点、字形、AA正文、康德1787序言的同版改写请求。
4. 保存：版次证据、拥有机构/索书号、印页B号、原始图像可复查链接、逐字读文与 `UNCLEAR` 字形、对比结果。缺任一则仍按 Issue #53 的 `BLOCKED` 验收。
5. RSL 若无法显示正文、版本与内容矛盾、或仅能看到馆藏信息：标 `CATALOGUE_AMBIGUOUS / BODY_UNVIEWED`，**停止假定**。不要凭书目推断对B275文本的新哲学结论。

## 四、验收分级与交接

- `RSL_CATALOGUE_RECORD_DIRECT_READ=YES`：目录原始MARC字段已读。
- `RSL_CATALOGUE_INTERNAL_CONTRADICTION=YES`：245/246书名与260/300年款篇幅相冲突。
- `RSL_BOOK_IDENTIFIED_AS_1787_KRV=NO`：没有原图证明，这是**推测中的可能正确身份**。
- `RSL_1787_B_PRINT_BODY_VISUAL=NO`：没有看见任何目标原书正文页。
- `MA_NDA_PDF_VISUAL=NO`；`BBAW_DIGICAT_VISUAL=NO`。
- `ISSUE_53=OPEN`；`ISSUE_54=OPEN`；`D65=AUTHOR_BOUNDED_RESEARCH_COMPLETE`；`PR_40=REMAINS_DRAFT`。

**注意**：本次独立分支只交付馆藏证据，不改原主研究PR的哲学论证，也不进行无依据的全文OCR；无CI/Actions操作。


## 五、2026-11-02 续核：以两个独立馆藏和1878校勘版限定RSL的证据位置

### 5.1 独立实物版次对照：Indiana University Lilly Library

[Indiana University IUCAT 1426377](https://iucat.iu.edu/iub/1426377) 由 Lilly Library 登记为 **`Critik der reinen Vernunft`、1787、第二版、Riga J. F. Hartknoch、xliv+884 pp.、21 cm（8vo）**，索书号 **B2775 1787**。这与[BBAW的柏林自由大学1787第二版馆藏](https://kant.bbaw.de/de/abt-i/die-drei-kritiken)书目彼此独立，构成对**正确版次书目信息**的第二机构交叉核验。

但 IUCAT 目前展示的是**实体藏本目录和阅览预约**，没有确认可直接访问目标原印扫描；因此它能作为核对 RSL `260/300` 的对照，**不能**让RSL `245` 自动被改判为笔误，更不能算作 B275 页图已看。RSL 的页数命中两家参考目录与实物本同型，很值得实核，但是**同型≠同一部书的物理身份已经核准**。

### 5.2 一个次级替代：1878 Kehrbach A/B异文装置，不代1787实物

[巴伐利亚州立图书馆 MDZ bsb11173057](https://www.digitale-sammlungen.de/de/details/bsb11173057) 目录显示，Karl Kehrbach 编辑的《Kritik der reinen Vernunft: Text der Ausgabe 1781 mit Beifügung sämmtlicher Abweichungen der Ausgabe 1787》约 **1878年** Leipzig Reclam 版，**736次扫描**，明确将1781 A版主文与1787 B版的异文并置/登记。这是**19世纪编辑整理及所据文本证人**，可作为两个版本的**校勘线索**，但经过后期编辑、排字和选录，**不是1787 B原印版，也不等于各异文已经亲自逐字验过**。

应用边界：如原印扫描继续被技术访问挡住，可先用 Kehrbach 的**编校性质**寻找 B275《观念论驳斥》在 A/B 上是否属于新增材料及其前后关联，再回校真正1787原版。若其数字阅读器仍不可视，须标 `SECONDARY_EDITION_CATALOG_ONLY`，不得假装亲眼看过本书的第几页。

### 5.3 “1787年《实践理性批判》”的一个真实历史语境，不能给RSL错误正名

[Manchester Kant WritingsData 年表](https://users.manchester.edu/facstaff/ssnaragon/kant/Helps/WritingsData.htm) 根据1786年11月21日《Allgemeine Literatur-Zeitung》书讯，记载当时即将推出的《纯粹理性批判》新版曾预告包括“对纯粹实践理性的批判”，后来该材料被移出扩写、到**1788年**另成《实践理性批判》（292页）。这是**书讯和成书史的二手史料整理**，而不是证明RSL现存藏本是混装本，也不是1787确实出版了同名独立著作。

因此必须坚持两个命题分离：
- 1786年的出版预告出现实践理性批判内容：**有二手书讯史料支持**；
- RSL MARC 245 的`Critik der practischen Vernunft`准确标记了1787出版物的题名：**目前没有原书题名页证据，且与260/300明显矛盾**。

### 5.4 检索伪阳性的实测排除

- [Wikisource `Seite:Kant Critik der reinen Vernunft 275.png`](https://de.wikisource.org/wiki/Seite:Kant_Critik_der_reinen_Vernunft_275.png) 虽为真实逐页校对历史页面，但该站明注 **1781 A版**，其印页275是“反思概念的歧义”，**与1787 B275的《观念论驳斥》根本不是同一篇**。严禁因为页面文件名正好有`275`就当作B275影像。
- [Google Books `GnUaAAAAIAAJ`](https://books.google.com/books?id=GnUaAAAAIAAJ) 搜索元数据的`Publisher=Insel-Verlag, 1787` 与“Wilhelm Weischedel Werke in sechs Bänden”并列，构成可能的数据混配风险。未核原书题名和印页，不列合格1787原印候选。
- [Google Play `Fa-LWPzjauQC`](https://play.google.com/store/books/details?id=Fa-LWPzjauQC) 标为1787，但给出**304页**，与 B 原版 XLIV+884 不符；只能作为`METADATA_DISCREPANCY`，不能简单排除某个后期电子文本，更不能拿它代替原印图。
- 1781/1790/1791/1794/1795影印和2016新排版，无论页面数、文字多接近，均不符 Issue #53 的**1787第二版**版本要求。

### 5.5 本轮对原候选置信度的变化

| 对象 | 此前等级 | 本轮新交叉核实 | 结论 |
| --- | --- | --- | --- |
| RSL 01004695644 | MARC内部矛盾、实书未见 | 新添Indiana Lilly 1787二版官方目录作对照；两者在年份、版次、页数、21cm形制相合 | **调查优先级提高，身份确定性不增加**：`AMBIGUOUS` |
| Indiana IUCAT 1426377 | 本研究未列 | 实体馆藏1787二版/xliv+884/B2775 1787官方目录 | `SECOND_INSTITUTION_VERSION_CONTROL`，未见内页 |
| BSB Kehrbach bsb11173057 | 本研究未列 | 1878编辑校勘版、736扫描记录 | `COLLATION_AID_NOT_ORIGINAL_B`，未见内页 |
| RSL在线阅览器 | 标称全卷公开 | 页面文字确认`Документ в свободном доступе`，链接由网页脚本而非可抓取静态超链接提供 | `VIEWER_NOT_VISUALLY_READ`，维持阻塞 |

**停止条件**：仅当能看到 RSL 真实题名页或 BBAW/MaNDA 的历史 B 目标印页，才升级`1787_B_FACSIMILE`；否则不再把增加书目对照误报为哲学发现或校勘完成。当前`ISSUE_53=OPEN`，`PR_55=DRAFT`，`ISSUE_54`独立哲学盲审不受此轮影响。继续严格禁止 Actions/CI。
