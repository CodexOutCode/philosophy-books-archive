# Agent B 第六轮｜扩大国际搜索：两版多馆藏、镜像去重与原印图像获取优先序

日期：2026-11-02。独立审计PR #51。**新增D3作者早版目标页图证为0；1785和1786印页80／83／84全部仍为BLOCKED。**

## 一、扩大范围与确实找到的新资料

本轮搜索德国BSB、帕德博恩与哥廷根、瑞士ETH/洛桑、法国BnF/Gallica、美国NYPL与Google Books/Internet Archive/HathiTrust/UPenn、维基文库、TextGrid、拍卖历史影像等路径，不是只重试现有两个入口。

### 新增：法国国家图书馆（BnF）也有1786年作者第二版实体本

- 官方原始书目：https://catalogue.bnf.fr/ark:/12148/cb30673081d
- 题名：`Grundlegung zur Metaphysik der Sitten, von Immanuel Kant. 2te Auflage`
- 出版：`Riga : J. F. Hartknoch, 1786`
- 保存位置：BnF Tolbiac, Rez-de-jardin, magasin
- **馆藏号 `R-11999`**，官方书目号`ark:/12148/cb30673081d`、FRBNF30673081
- 实际访问已打开完整BnF目录、核对出版年、版次、馆藏号与馆方存在的`Acheter une reproduction`链接：**没有可见Gallica数字影像或单页IIIF**。
- 这是相较于Paderborn1786及Lausanne1786的**另一个实体收藏候选**；本轮未收到其任何p80/83/84原印照片，不称独立文本证据D3。

### 现有BnF两份1785初版实物再核

- [`8-R-42361`](https://catalogue.bnf.fr/ark:/12148/cb326369696)，1785，FRBNF32636969，馆方记录`Riga, J. F. Hartknock, 1785`（注意这里是**书目字段拼写**，不冒称页图上的真实出版者拼法）。
- [`Z FURSTENBERG-143`](https://catalogue.bnf.fr/ark:/12148/cb32298817q)，1785，FRBNF32298817，旧纸封面记录。
- 二者各自独立馆藏号，不可因为同一BnF机构就把两件真实馆藏并成一册，也不可由此推断有在线数字图。官方入口有复制申请服务，但**未创建采购、订单、预约或给馆员发送信息**。

## 二、目前已确认/候选的实体扫描家族总览（只按来源独立性统计）

|版本|独立机构、馆藏/扫描家族|目前证据|当前目标p80/p83/p84实物图|
|---|---|---|---|
|A1 1785|BSB, Res/Ph.pr.705, bsb10926990，2013数字化|官方书目及152 scans数目|BLOCKED|
|A1 1785|NYPL，Google `sVoNAAAAYAAJ` = IA `grundlegungzurm00vorlgoog`|一组Google2007扫描多个镜像，**算一个扫描家族**|BLOCKED|
|A1 1785|Ghent University，Google `f3MPAAAAQAAJ`，2008|Google馆藏链|BLOCKED|
|A1 1785|BnF，`8-R-42361`|实体馆藏书目，复制入口|BLOCKED|
|A1 1785|BnF，`Z FURSTENBERG-143`|另一实体馆藏书目，复制入口|BLOCKED|
|A2 1786|Paderborn，`8074371`，2025数字化|官方IIIF、分节PDF；此前PR#51记录p87的A2单侧D3，但**本轮未重新看到目标p80/83/84**|BLOCKED|
|A2 1786|University of Lausanne，Google `CV4OAAAAQAAJ` = IA `grundlegungzurm01kantgoog` = Open Library `OL20439612M`|**同一扫描家族**，PDF归档存在但重定向阻塞|BLOCKED|
|A2 1786|**BnF `R-11999`**|本轮新独立核实的实体馆藏|BLOCKED|

> 现有**8个按机构/馆藏标识区分的物理收藏或扫描家族候选**（A1五个、A2三个）。这只是“可去哪里取得原印图”的八条取证路径，**不是8套已通过D3独立目视对校**。尚不清楚HathiTrust的1785藏本是否与这些已登记扫描镜像重合，所以**Hathi没有计入独立家族分母**。

## 三、HathiTrust线索升级：确有1785页图目录入口，但卷号未知

- [UPenn Online Books Page作者目录](https://onlinebooks.library.upenn.edu/webbin/book/search?amode=start&author=Kant%2C+Immanuel%2C+1724-1804)确实将 `Grundlegung zur Metaphysik der Sitten. (J. F. Hartknoch, 1785)` 与`page images at HathiTrust`放在同一条。独立于其对1792/1797等版本的目录项。
- 网站完整详情页在本轮打开时超时，HathiTrust本书**准确catalog record URL、volume ID、上传者/底册归属都还不知道**；不能把文字“page images”冒充实际可视原书第80页。
- 后续只有拿到Hathi volume ID与具体影像，且确认不是NYPL/Ghent已有扫描的复制，才新增独立扫描家族。

## 四、真正进行的图像/PDF尝试与结果

1. Paderborn 1786 p80原印候选[单页原始JPEG](https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8079002)及[IIIF Canvas](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079002)：本轮网页请求失败。p83 ID`8079005`与p84 ID`8079006`继续保持仅由官方manifest的有序位置定位。
2. BSB [1785官方manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest)：网页环境请求失败，BSB前端浏览器阅读显示JS初始化错误；未得到原始page annotation image URL。
3. Paderborn[1786整册原印PDF](https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf)：本轮实际打开PDF的**派生文字索引**，但尝试用网页PDF screenshot工具提取预计p80/83/84三个PDF页（零起99、102、103）全部返回`400 Content length is too large: 40025253`。**无图片、不计D3**。
4. Paderborn[1786第二节PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078946.pdf)：约18.9MB，仍超截图读取大小限制。
5. 容器侧确实尝试使用Python requests访问`archive.org`、`digital.ub.uni-paderborn.de`、`api.digitale-sammlungen.de`，三域均因DNS NameResolutionError失败，无权说已通过程序下载原始PDF。
6. 尝试扩大数字馆藏（德国Wikisource版本总索引；ETH的1792第三版；GDZ1797；互联网档案馆的小体积洛桑PDF等）。截至本轮，**没有新的可目视p80/83/84像素**。

## 五、拦截假阳性：不能把“1785作品年份”或网站的版本总标题当古籍底本

- [Wikimedia Commons AA卷IV](https://commons.wikimedia.org/wiki/File:Immanuel_Kant%27s_gesammelte_Schriften._Band_4_-_Grundlegung_zur_Metaphysik_der_Sitten.pdf)虽然作品描述出现`(1785)`，来源明确是**1903学院版**，不可充当作者1785原印。
- [Google Books Princeton `VUYZAAAAYAAJ`](https://books.google.com/books?id=VUYZAAAAYAAJ)书目显示出版年`1786`，但出版者是**Philipp Reclam**、长106页、编辑Theodor Fritzsch，不符合Riga/Hartknoch **128印页**的作者二版身份；**禁止作为A2实体原印**。
- [Open Library OL20620199M](https://openlibrary.org/books/OL20620199M/Grundlegung_zur_Metaphysik_der_Sitten)顶部说同一作品1786，但该**具体条目出版年1797**，不可误用。
- [GDZ](https://gdz.sub.uni-goettingen.de/id/PPN671877194)是1797， [ETH e-rara](https://www.e-rara.ch/zut/doi/10.3931/e-rara-25009)是1792第三版；二者均排除在1785/1786主对照外。
- [TextGrid 1785元数据记录](https://www.textgridrep.org/browse/253p5.1?mode=gallery)的对象格式为`text/tg.inputform+rdf+xml`，是知识图/文本元数据，不是1785原书扫描。

## 六、下一轮实际取得页图的具体工作单（按成本与确定性排序）

**P0 — BnF双版复制请求的准备，而非擅自下单。** 三个实体库存号：A1 `8-R-42361`、A1 `Z FURSTENBERG-143`、A2 `R-11999`。只需分别索取书名/版别题名页与**印页80、83、84**（可附相邻页以核上下文），请求提供像素清晰度及页面/册号信息。用户未授权付费/外发，因此本轮**仅给官方可复核入口，不替用户创建订单或请求**。

**P1 — Hathi1785**：获取具体catalog/volume ID→查同一扫描镜像关系→用真实页图确认p80/83/84。未取得ID之前不得上报新“独立第三方图片”。

**P1 — Paderborn 1786**：利用真实viewer/图形浏览器从印页p80/83/84按`JPEG original`实际点击，不能再把仅由Canvas序号合成的URL视作本页可读；页87的曾见D3保留历史记录，复核优先。

**P2 — 洛桑/NYPL Archive.org**：已存在PDF，但下载重定向到`dn*.eu.archive.org`受到当前环境限制；换真正浏览器/网络后分段取得相应原印页的扫描，不用OCR充数。

## 七、交接及验收

四处仍以Stephen Orr数字分版转录D1为暂行读法：`Maxime/Materie`、`als/aus`、`Dennoch/Demnach`、`aller/allen`；邻项p84.6`auch`亦同。**A1、A2目标p80/83/84的双版原印照片未见，0条主异文可从本轮升级D3。** 另将实体持有/书目、网页图像/页码、OCR、1903编辑文本独立分层，不在原版见证之间交叉冒充。

本轮只向独立Draft PR#51增加审计资料；**不直接改写PR#38主异文表、译文或哲学模型、不自动合并、不运行GitHub Actions或CI**。
