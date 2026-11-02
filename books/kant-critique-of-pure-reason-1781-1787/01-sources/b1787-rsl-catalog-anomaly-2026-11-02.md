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