# N03 独立来源核查报告

核查时间：2026-10-24 05:58 UTC。

## 结论

N03 尚未解阻。已完成用户要求的 Z-Library 公开检索与入口读取尝试，但未取得可核实的1895年法文初版原页。另取得 University of Leeds Library 的独立实物扫描，视觉核实为1906年第11版，不能冒称1895初版。

该1906版印页80明确印着：227 pour 100.000 habitants, à 552, soit une augmentation de 133 p. 100。即 227 / 100,000 → 552，该页印为133%。同一分母下计算增长率为 (552-227)/227 ×100 = 143.171806…%。这证明该后版的实印数字与计算不一致，但不足以确认1895初版的实印字样，更不能直接判断初版的100,000/400,000异文。

## Z-Library 实际查阅范围

采用公共网页检索，无账户登录，无密码、支付或个人资料输入，无软件安装，无跨越访问限制。

执行过的查询包括：
- "Psychologie des foules" "1895" "Z-Library"
- "Psychologie des foules" "z-library"
- "Psychologie des foules" "zlibrary"
- "Psychologie des foules" site:z-library.sk
- "Psychologie des foules" site:z-lib.sk
- "Psychologie des foules" site:z-library.website
- "Psychologie des foules" site:z-library.gy
- "Gustave Le Bon" "Z-Library" French
- Z Library official site 2026

直接读取未认证入口 `z-lib.sk`，工具返回 (400) Redirect loop detected。未取得书目页或文件页，未再换镜像绕行。域名在公开百科与讨论中被提及，但没有把它宣称为已安全认证的官方网站。

上述限定书名的公开检索没有返回可核实的 Z-Library 1895法文原印条目。此为本次检索的阴性结果，不等于证明该站没有这本书。

检索命中的 `gustavelebon.org/livres/psychologie-des-foules` 标注“1895 · Project Gutenberg / z-library”，但它是重排网页文本，不提供可独立核对的1895原页图像；不能将这一来源标签当成真实 Z-Library 条目或原印证据。

## 独立实物扫描：已取得并视觉核验

馆藏：University of Leeds Library。
题名：Psychologie des foules；作者：Gustave Le Bon。
条目：https://archive.org/details/b21523812
元数据：https://archive.org/metadata/b21523812
PDF：https://archive.org/download/b21523812/b21523812.pdf
OCR：https://archive.org/download/b21523812/b21523812_djvu.txt
页序数据：https://archive.org/download/b21523812/b21523812_scandata.xml

独立来源依据：元数据将实体馆藏列为 University of Leeds Library，条码30106005042782，Leeds ID b11404085，扫描中心Euston，扫描资助Jisc and Wellcome Library；并注明原书可于该馆查阅。这不是被拒绝的Wikimedia/BnF扫描的镜像。

版本校正：条目元数据date为1907。下载PDF第7页扉页实际印有“Onzième édition”及“1906”，所以本报告按视觉原件记作1906年第11版，并保留目录差异。不得将目录年份替代原件核验。

查阅范围：条目元数据；PDF前20页OCR作版本定位；下载PDF第7页扉页图及第98页正文图作视觉核验；全文OCR只用于定位227；scandata用于页序确认。

目标页定位：正文印页80；下载PDF第98页（1-based）；IA scandata leafNum=98，pageNumber=80。IA叶序与下载PDF页序各自保留，不假定从零/一计数可简单相减。

视觉结果：
- 227
- 100.000 habitants
- 552
- 133 p. 100

OCR差异：此条目的OCR把552误作352；原图可清楚看到552。因此不能用OCR数值代替视觉核对。

本地证据：
- b21523812.pdf：来源PDF，仅公版法文旧版。
- leeds_title_pdf7.png：扉页，1906，第11版。
- leeds_1906_11ed_print80_pdf98.png：正文印页80，PDF第98页。
- b21523812_metadata.json：馆藏元数据。
- b21523812_scandata.xml：原页序数据。
- b21523812_djvu.txt、b21523812_layout.txt：仅定位用OCR。

## 其他候选及排除理由

1. Google Books / Google Play，volume ID -BJaAAAAcAAJ。
   官方公开条目：https://play.google.com/store/books/details/Gustave_Le_Bon_Psychologie_des_foules?id=-BJaAAAAcAAJ
   搜索索引标注Jan1895、Félix Alcan、200页、Get for free。图书链接：https://books.google.com/books?id=-BJaAAAAcAAJ 。网页工具未能读取；一次普通HTTP读取取得响应但解码失败，后续普通读取返回429 Too Many Requests，随后停止，未绕行。未核实馆藏原本来源、扉页或第80页，故只列为候选，不作已核原印证据。

2. Bibliothèque Sigmund Freud / CPRS Genève：
   https://bsf.spp.asso.fr/index.php?id=159199&lvl=notice_display
   目录可读，标明Paris : Félix Alcan, 1895，200页，法文；条码07006157，cote LEB，CPRS Genève，Fonds patrimonial CPRS，Consultation sur place。此为独立实体馆藏候选，未见公开扫描页，不能解阻。

3. Internet Archive https://archive.org/details/in.ernet.dli.2015.188591
   查到的DLI条目元数据为1937，来自Allahabad University，非1895初版。未下载全文。本轮最初搜索结果有将其封面标作1895的网页，不能采信为初版日期。

4. Internet Archive https://archive.org/details/psychologiedesfo00lebo
   IA公开题名检索元数据为1921，Harold B. Lee Library，非1895初版。未以其代替初版。

5. UQAC/Les Classiques des sciences sociales：
   https://classiques.uqam.ca/classiques/le_bon_gustave/psychologie_des_foules_Alcan/foules_alcan.html
   此条目明确以1905年第9版192页为底本，是电子重排文本，不是1895初版原页。
   PUF版本页面明确基于1963新版、1971二印，亦不适合作初版证据。

6. Internet Archive题名检索共19条（含无关论文、音频、现代中译与重排上传），结果存ia_title_search.json。对若干个人上传条目只查元数据；它们未能提供可靠初版/馆藏来源，因此未据其书名里的1895推定扫描版本，也未下载现代中译。

## 禁止重试对象与操作边界

本轮没有请求原先被拒绝的Wikimedia page94图像，也没有请求其Gallica bpt6k82742z原扫描或同件镜像来规避403。公共搜索自动返回了Gallica来源PDF的索引片段，但未打开、下载或将该镜像作为解阻证据。
没有使用GitHub，没有修改外部账户或提交信息。

## 后续判定标准

只有取得可合法访问、来源独立且版本可核的1895法文原印扉页与印页80图像，或用户直接提供同样的原件图像，才能解除这部分证据阻塞。对后版1906的视觉核对已经完成，可作为明确标注版本的旁证。任何编辑应分别保留“初版分母字形未核”和“后版实印133%与同分母算术不符”两个事实，不能把搜索过或后版核对算作1895原印完成。


## 整合者复核
整合者独立查看1906第11版扉页和印页80，并从原PDF重新以400dpi渲染数值区域，确认分母为100.000、终值552、印数133。此区域渲染只用于字形辨认，不替代完整原页；原页与扉页一同保留。算术仅在两数同分母前提下计算，未核Guillot原始统计，不能把此发现直接写成作者亲手计算错误或其教育因果论已被整段证伪。

Zlibrary定向检索未取得目标原页，不等于该站不存在此书。N03的1895初版校勘目标仍未验收，保持0/受阻；1906后版旁证是已取得的独立研究材料，不回填初版完成率。
