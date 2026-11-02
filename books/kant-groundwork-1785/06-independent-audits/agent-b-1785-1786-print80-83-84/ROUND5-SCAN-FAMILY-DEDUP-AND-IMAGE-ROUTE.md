# Agent B 第五轮｜消重独立原印证据链与目标页图像获取复测（2026-11-02）

> **状态：原定p80/p83/p84四处版别异文未新增D3。** 这轮实质成果是发现两个被多网站重复发布的**相同原始扫描链**，纠正把平台入口算成独立实物见证的风险，并查明1786年洛桑本有约6.6 MB的原始PDF、失败点为IA文件重定向而非“没有扫描”。

## 一、纠正前轮“可能另一个独立馆藏”之不确定性：互联网档案馆是镜像，不是第二实物

|实体藏本及扫描家族|机构与数字化|平台入口|独立性判断|
|---|---|---|---|
|**A2-LAUSANNE-GOOGLE-20071115**，1786第二版|University of Lausanne，Google于2007-11-15扫描|[Google Books CV4OAAAAQAAJ](https://books.google.com/books?id=CV4OAAAAQAAJ)、[Internet Archive grundlegungzurm01kantgoog](https://archive.org/details/grundlegungzurm01kantgoog)、[Open Library OL20439612M](https://openlibrary.org/books/OL20439612M/Grundlegung_zur_Metaphysik_der_Sitten)|**同一份洛桑藏本与2007年Google扫描**。IA元数据明写“Book digitized by Google from the library of University of Lausanne and uploaded to the Internet Archive”；并直接列源URL，含ID CV4OAAAAQAAJ。三个链接≠三个独立底本。|
|**A1-NYPL-GOOGLE-20070913**，1785初版|New York Public Library，Google于2007-09-13扫描（IA元数据日期），Google页面登记Sep 14 2007|[Google Books sVoNAAAAYAAJ](https://books.google.com/books?id=sVoNAAAAYAAJ)、[Internet Archive grundlegungzurm00vorlgoog](https://archive.org/details/grundlegungzurm00vorlgoog)|**同一份NYPL实物与Google扫描**；IA元数据明确写“Book digitized by Google from the library of the New York Public Library”，并列出对应Google Books ID。|
|**A1-BSB-MDZ-20131018**，1785初版|Bayerische Staatsbibliothek，Res/Ph.pr.705，本馆2013年扫描|[BSB对象bsb10926990](https://www.digitale-sammlungen.de/en/details/bsb10926990)|与NYPL保持**不同馆藏／不同扫描家族**；但目标原印p80、83、84图片仍未可阅览。|
|**A1-GHENT-GOOGLE-20080214**，1785初版|Ghent University，Google2008年扫描|[Google Books f3MPAAAAQAAJ](https://books.google.com/books?id=f3MPAAAAQAAJ)|另一个不同持有机构／数字化链；本轮无目标页像素。|
|**A2-PADERBORN-UB-2025**，1786第二版|Erzbischöfliche Akademische Bibliothek Paderborn / UB Paderborn数字项目|[馆藏8074371](https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371)|与洛桑持有机构不同；IIIF总manifest能读，但本轮p80、83、84图像仍打不开。|

**源声明精度**：持有机构不同是“独立物理藏本候选”的依据，不保证印版细小差异或经过独立目视。BnF两份1785实体馆藏8-R-42361、Z FURSTENBERG-143仍只见书目；不能加到“已有可校照片”的分母。此前ROUND2把IA1786列为“可能独立候选”，此处依源URL**明确修正为同一洛桑数字化镜像**；历史文件仍保留取证过程，最新判定以本报告为准。

## 二、找到实际存在的小体积原印PDF，区分下载阻碍

[IA 1786整项文件目录](https://archive.org/download/grundlegungzurm01kantgoog)实际列出：
- `grundlegungzurm01kantgoog.pdf`：**6.6MB**，真实归档文件，而非不存在；[下载入口](https://archive.org/download/grundlegungzurm01kantgoog/grundlegungzurm01kantgoog.pdf)。
- `grundlegungzurm01kantgoog.djvu`：**7.2MB**。
- `grundlegungzurm01kantgoog_tif.zip`：**10.5MB**，为全本单页TIFF汇总。**不是本轮已经下载/打开单页**。

本轮点击1786 PDF后，服务端重定向至`dn760109.eu.archive.org`的文件主机；网页工具对该重定向地址不可访问。1785 NYPL PDF亦相同，跳到`dn760107.eu.archive.org`后失败。因此**障碍是重定向/访问环境，而非“档案不存在”**；这为后续有真正浏览器/网络的取证者提供直接可重试地址。任何一页都未从该PDF实际截图，不能提升D3。

## 三、重新检查帕德博恩单页路径

[官方1786 IIIF总manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)当前可直接读取JSON，第二节Range按序包含`8079002`、`8079005`、`8079006`。根据从印页25、Canvas8078947开始的逐页顺序，可暂对应p80、83、84，但**这是目标定位，不是原书页像素确认**。

本轮实测：
- [p80的JPEG原图候选](https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8079002)：返回访问错误；
- [p83的JPEG原图候选](https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8079005)：返回访问错误；
- [p84的JPEG原图候选](https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8079006)：返回访问错误；
- `/download/pdf/8079002.pdf`、`8079005.pdf`、`8079006.pdf`及Canvas页面同样未取得原书图；
- 本轮尝试重新访问上轮报告的[第87印页JPEG](https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8079009)也返回访问错误。**本轮不能作为对上轮p87 D3报告的独立再见证**，仅保留其此前的图像核证日志，等待另一阅览者复核；
- BSB官方manifest依旧未能读取；容器直接请求帕德博恩域名仍遇DNS错误。

**本轮四项核心异文仍全部A1/A2图像核验BLOCKED**：
1. p80.7 `Maxime/Materie`；
2. p80.14 `als/aus`；
3. p83.23 `Dennoch/Demnach`；
4. p84.13 `aller/allen`；p84.6 `auch`亦仍D1。

## 四、另一个防误版的反证

[Open Library OL20620199M](https://openlibrary.org/books/OL20620199M/Grundlegung_zur_Metaphysik_der_Sitten)页面顶部带有“An edition ... (1786)”这一作品级标签，但该条目的**实际出版年登记为1797**、IA ID `grundlegungzurm00kantgoog`，不能因为页面抬头中的1786就当成作者第二版。这与洛桑1786 `grundlegungzurm01kantgoog`绝不相同。

本轮网页检索另出现e-rara的1867–1868年《康德全集》PDF；已经读取其扫描首页，确系**后期全集**而非1785作者初版，故排除，不用于D3。

## 五、下一次继续取证的单一最有希望路径

1. 用可访问Internet Archive文件重定向的浏览器取得**洛桑1786原始PDF（6.6 MB）**，核题名页、PDF页序及原印80/83/84；**必须逐页目视**，不能复用OCR片段。
2. 并行用帕德博恩馆藏的真实viewer导航到原印p80/83/84，再由页面自身导出原JPEG Image Service链接（不要只从manifest ID猜URL）。
3. 对1785优先BSB官方manifest/页图，其次NYPL/IA（注意其与Google NYPL是一份扫描）、Ghent Google；逐字与1786页图平行核证。
4. 交付证据必有版本题名页、印页号可见、图片可重现链接、图中读法、上下文、核验者和时间；无图/字形糊一律BLOCKED。

**不触碰PR#38译文、主异文/版本登记或论证模型；PR#51保持Draft；无GitHub Actions／CI调用，也不合并。**
