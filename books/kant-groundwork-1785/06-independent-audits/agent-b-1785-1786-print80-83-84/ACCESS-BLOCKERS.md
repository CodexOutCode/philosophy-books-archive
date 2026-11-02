# Agent B｜访问与失败复现记录（2026-11-02）

## 本次真实获得
- [BSB bsb10926990馆方书目](https://www.digitale-sammlungen.de/en/details/bsb10926990)：**已读取**1785年份、馆藏号、数字对象号、152幅扫描、许可。
- [Paderborn 8074371馆方书目](https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371)：**已读取**1786 `Zweyte Auflage`、发行信息、CC BY 4.0。
- [Paderborn IIIF manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)：**已获取可读JSON文字**，看见第二部分Range和候选Canvas列表；JSON不含本次可辨认的实际像素。
- [Paderborn全册PDF入口](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf)：网页检索层返回约2533行派生可检索文本；其中原印页标签80、83、84与相关字样可搜索。**只获得派生文本，绝非对目标页图像的人工阅览。**
- [Orr异文注释#113–119](https://groundlaying.appspot.com/html/diffNotes.html)、[AA 436数字文字](https://korpora.org/kant/aa04/436.html)、[AA 438数字文字](https://korpora.org/kant/aa04/438.html)：逐行核对。
- PR #38研究分支上四份现有登记/审计文件：通过GitHub读取文字，未修改。

## 本次真实失败（不声称成功）
- BSB官方 [IIIF manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest) 页面读取失败；未得到目标Canvas的实际服务URI；测试BSB图像接口猜测序号也不可访问，**不保留猜测ID为合法图像见证**。
- Paderborn [第二节PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078946.pdf) 被网页访问层拒绝，原因：18941157 bytes大于限制；Paderborn [全册PDF](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf) 可得检索文字但调用PDF页面截图（目标预估PDF零起99、102、103）返回400 / `Content length is too large: 40025253`。**未截取/看到任何目标页图。**
- Paderborn [canvas/8079002](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079002)和单页PDF `/download/pdf/8079002.pdf`以及pageview入口，在本网络读取失败；`canvas/8079005`、`8079006`仅从manifest范围推算，**未伪称测试图像成功**。
- 容器侧用 `requests` 访问BSB/Paderborn域名得到DNS NameResolutionError；独立下载工具获取分节PDF失败。
- 其他馆藏中1785 NYPL/IA、根特Google Books此前在PR #38已有**书目层**记录，本次未独立获得它们的目标页可读图像；不重复列为已核。

## 下轮合法升级标准
每个条目需要同时具备：①题名页或可信馆藏链的版本身份；②实际读取像素能辨别印页号；③逐字目视读法及上下文、原印行断；④可重现的图像URI或图片来源；⑤双版结果分列且AA1903独立标记。单独的OCR/转录、目录JSON或未经阅览的页图URL全部不足以获得D3。


## 最新补录｜2026-11-02：德国BSB官方单页重扫服务确认及镜像排除

**正式新增的解决途径（不是已经取得影像）：** [巴伐利亚州立图书馆MDZ官方FAQ](https://www.digitale-sammlungen.de/de/faq)明确写明：

- 如网页数字化对象无法打开、加载错误或出现不完整/模糊页，向MDZ反馈**作品名称及具体数字对象URL**，馆方可检查；馆方提供**“Dokumentlieferung Altes Buch”古籍文献传递服务**，可以付费重新扫描单页（也可以进行更大范围的旧书复制）。
- 具体[古籍文献传递官方服务入口](https://www.bsb-muenchen.de/recherche-und-service/anmelden-ausleihen-bestellen/medien-oder-kopien-bestellen/dokumentlieferung-altes-buch/)在本次网页工具打开超时；关于其存在/支持单页的事实以MDZ FAQ为权威，**不凭服务入口超时断言馆方不提供**。
- BSB已确认的A1作者1785原印实体馆藏号：**Res/Ph.pr. 705**；数字对象：**bsb10926990**，URN：`urn:nbn:de:bvb:12-bsb10926990-7`；[官方元数据页](https://www.digitale-sammlungen.de/en/details/bsb10926990)。需要图片的**实印p80、p83、p84**，外加至少一张足以确认版别身份的题名页；不能把PDF扫描序号“80”等同于印页号80。
- **服务是否收费由馆方确认**；本分支**没有发出询问/下单/付费**。研究者可先请求**提供现有图像的可访问单页链接**，若仍不可达再索取单页重新数字化的报价，避免不必要重扫。

### 可复用的简短德文馆员询问稿（未发送）

**Betreff: Kant, *Grundlegung zur Metaphysik der Sitten* (1785), Res/Ph.pr. 705 — Zugang zu Einzelbildern S. 80, 83, 84**

Guten Tag,

für eine nichtkommerzielle philologische Prüfung der **Erstausgabe von 1785** suche ich gut lesbare Abbildungen der **gedruckten Seiten 80, 83 und 84** aus Ihrem Exemplar **Res/Ph.pr. 705**, Digitalisat **bsb10926990** (URN: `urn:nbn:de:bvb:12-bsb10926990-7`). Der Katalogeintrag ist https://www.digitale-sammlungen.de/en/details/bsb10926990.

Leider lassen sich die betreffenden Einzelbilder beziehungsweise das IIIF-Manifest in meiner derzeitigen Zugriffsumgebung nicht laden. Könnten Sie mir zunächst die **direkten Einzelbild-Links** oder eine andere reguläre Möglichkeit zum Abruf dieser drei Seiten mitteilen? Entscheidend sind die **im Druck ausgewiesenen Seitenzahlen**, nicht die Nummern der Digitalisierungssequenz. Die Frakturschrift und die Seitenzahlen müssen lesbar sein. Falls der reguläre Zugang nicht möglich ist, wäre eine Auskunft zum Verfahren und zu eventuellen Kosten einer **Einzelseitenreproduktion** über „Dokumentlieferung Altes Buch“ hilfreich. Vor einem kostenpflichtigen Auftrag möchte ich die Konditionen erfahren.

Vielen Dank und freundliche Grüße

[Kontaktperson]

### 另一路数字馆藏的误匹配排除

[德语Wikisource的《Grundlegung》DjVu](https://de.wikisource.org/wiki/Datei:Grundlegung_zur_metaphysik_der_sitten.djvu)虽提供468张可翻页扫描，文件来源页明确标注**1870年，Kirchmann编辑，L. Heimann出版**。它是真实书页图，但**不是作者1785初版/1786第二版**，不能作为A1/A2印p80、83、84的D3。将“有古德文纸页扫描”与“恰是作者早版印页”分开。另[Wikisource的康德作者目录](https://de.wikisource.org/wiki/Immanuel_Kant)将Google Books与Internet Archive以“=”关联展示，1785 NYPL与1786洛桑链接为同一扫描的分发镜像，不能重复计独立藏本。

**本轮实际网络再测**：Paderborn manifest仍可由网页工具返回IIIF JSON；原印p80候选的webcache/0和webcache/1000 JPEG仍无法获取；IA1786的v3 manifest无法获取；容器对Paderborn、IA及BSB域名DNS解析失败。**新的目标页图像0张，D3=0；PR #51继续Draft，不触发CI，不动PR #38。**
