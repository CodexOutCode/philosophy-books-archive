# 初版与再版原始扫描：精准访问与核验协议（2026-10-28）

## 2026-10-31 新图像挑战：Paderborn p80目标仍不可取，另增原印p83连接词

重新查询[Paderborn1786 IIIF总manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)及p80候选Canvas`8079002`、单页导出；[第二节原印PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078946.pdf)持续因`18941157`字节超出网页PDF抓取限额失败，Canvas及IIIF测试URI均不返回可读页图；独立容器侧请求亦遇到DNS不可解析。没有任何“已看到p80”的新证据。另一新增重点：原印p83.23作者两版连接词A1`Dennoch`/A2`Demnach`经[Orr#117](https://groundlaying.appspot.com/html/diffNotes.html)数字转录对比，当前**A1-D1/A2-D1**，待获取两侧p83原页图之后才可升级，见[独立X登记](ADJACENT-SECOND-SECTION-EDITION-LOCI-2026.json)。1785新版根特/BSB/IA书目没有因此获得可读原印页，不冒充D3。

## 2026-10-31 V008 p80访问回归：已经定位目标Canvas，但本轮仍没有图片

直接打开[Paderborn1786第二节分章PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078946.pdf)，得到**文件长度18,941,157字节、超出网页抓取上限**；本轮尝试直接打开[IIIF Canvas候选8079002](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079002)与[zoom页面](https://digital.ub.uni-paderborn.de/eab/content/zoom/8079002)均不可访问。真实可读的[总manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)的有序Section II范围从印p25的`8078947`延至印p96的`8079018`；按顺序对应印p80的Canvas应为`8079002`，但**画布ID和图像内的页码/文字不是一个证据级**。[BSB1785官方manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest)、[NYPL/IA原PDF](https://archive.org/download/grundlegungzurm00vorlgoog/grundlegungzurm00vorlgoog.pdf)仍打不开。新[页80两类读法校勘](../05-audit/V008-AA436-PRINT80-TWO-DIFFERENT-EDITION-EVENTS-2026.md)基于Orr D1完成概念与版别分层，**绝不标p80已D3**。

**状态更新（2026-10-28）：已成功取得1786年第二版第一部分的分章PDF，并肉眼检查印页12–17的扫描图像；1785年初版仍未取得可见影像。** 该文献列出可复核的访问路径、优先核验页与工具阻碍；**不能**把“找到Canvas”当作“核实该Canvas里的德文”。

## 2026-10-31 P001版别突破：1786原印p6/p7真实页图，1785初印p6仍缺

已直接截图并**肉眼实看**[Paderborn第二版第一部分PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078921.pdf)零起p6/p7，两页图上分别确为原书**印6/7**；p6见`Wissenschaften (die ... zu seyn scheinen)`（复数、括号前无逗号），p7见`wo anders...zweckmäßig`条件与`nicht das einzige und das ganze`。与[AA4:395.36](https://korpora.org/kant/aa04/395.html)及[Orr1785印6 D1](https://groundlaying.appspot.com/html/gms1785_table.html)对照；最新单侧证据**D3-1786-P6/P7**，不改原V003/004/005/009。BSB manifest与IA PDF本轮仍无法取得1785可读原印内页，**A1-D3=false、双版D3=false**。详见[页图审计](../05-audit/P001-1786-PRINT6-7-SCHEINEN-MISOLOGIE-TELEOLOGY-2026.md)。注意Commons中1794原书PDF与1903 AA文件**均不能被当作1785初印**。

## 2026-10-31 单侧A2原印扩大至8/9条异文（不等于1785突破）

本轮再次查看[Paderborn 1786第二版原印第一节PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078921.pdf)零基与印页一致的p2/6/7/11，并直接识读V001/002/006/007原短句，令1786单侧D3从4条升为**8/9**（只有V008原印p80仍未读）。详情[四项检查记录](../05-audit/KG-1786-A2-FOUR-VARIANTS-PRINT-P2-P6-P7-P11-2026.md)。1785 BSB正式manifest直接请求仍不可用、IA原扫描PDF仍被外站重定向拒绝；所以**A1-D3 0/9，双侧对校FALSE**。不可利用馆藏元数据推断初版页图或原版标点。下文旧的受阻记录仍用于追溯历史访问，不代表此时1786第2/6/7/11印页尚未目视。

## 实际检查的原始馆藏

### 1785第一版：BSB / Münchener DigitalisierungsZentrum
- 书目与馆藏（确已打开）：https://www.digitale-sammlungen.de/en/details/bsb10926990
- 德文全书：Riga: Johann Friedrich Hartknoch, 1785；8叶前置，128印页，152图像；馆藏权利提示 No Copyright - Non-Commercial Use Only。
- **官方IIIF Presentation v2的API构造规则**：https://api.digitale-sammlungen.de/iiif/presentation/v2/{object_id}/manifest（[馆方接口说明](https://www.digitale-sammlungen.de/de/schnittstellen)）。
- 因此可尝试的特定请求：https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest ；但**当前网页读取直接请求失败**，没有获得序列和单页Image服务，绝不可按假定的图像序号拼凑或声称看过第13印页。
- 待核：找到manifest后，先解析Canvas标签和图像服务URI，逐页确认印页13、14、17，另核题名页及第一部分开篇。印页与数字图索引必须分开。

### 1786第二版：帕德博恩大学图书馆
- 实际打开的馆藏页：https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371
- 书目确认“Zweyte Auflage”，Riga: Hartknoch, 1786；8叶前置、128页正文。馆方提供CC BY 4.0图像许可。
- **确已通过网站链接打开的IIIF Manifest**：https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest
- 此前的IIIF障碍已有部分解决：馆藏内容目录的第一部分单章PDF可打开，网址为 https://digital.ub.uni-paderborn.de/download/pdf/8078921.pdf 。PDF索引13/14/17对应印页13/14/17，已肉眼核验V-003/004/005，详见 [1786影像实核记录](FACSIMILE-1786-VERIFIED-13-17.md)。
- Manifest 的 First Section Range 为 `8078921`，其Canvas依次从 `8078922`（印页1，推定）至 `8078945`（印页24，推定），共24张。下表是由该有序范围**推导**的“待看画布地址”，**尚未查看画布实际图像或页码印字**。

|预期印页|Canvas ID（manifest中确有）|Canvas查询入口|优先目的|
|---|---|---|---|
|13|8078934|https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8078934|V-003：第二命题显式Maxime|
|14|8078935|https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8078935|V-004：Wirkung / Thätigkeit|
|15|8078936|https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8078936|第三命题邻文与敬重|
|16|8078937|https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8078937|敬重及长脚注|
|17|8078938|https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8078938|V-005：通过练习趋近法则的附文|

- 当前单Canvas接口仍无法访问，整本约40MB PDF仍不可提取；**但单章PDF可以截图，印页12–17已经按印刷页码与PDF索引核对，不能继续将1786版全部写成“图像尚未查看”**。
- 若将来获取图像，应在真实网页浏览器从Canvas的 annotation `resource.service.@id` 找图像URI，并按馆方IIIF Image API请求单页，勿一次批量下载整本。

## 2026-10-31 补找新1785馆藏；第80页单页接口仍失败

**新发现一个此前未列的馆藏**：[Google Books ID `f3MPAAAAQAAJ`](https://books.google.com/books?id=f3MPAAAAQAAJ)，其页面明列Riga/Hartknoch **1785**、128页，数字化来源**Ghent University（根特大学），2008-02-14**。这是相对BSB和NYPL/IA的**另一份1785初印馆藏候选书目**，需要先核目录/题名页；当前工具对`?pg=PA80`及图像查看请求失败，**未取得1785印80页的原印影像**。也查得Google Books另一旧候选 `DtNRAAAAcAAJ`，其印页参数同样无法返回可读扫描。不可因为馆藏页面的`Full view`标记即升级D3。

**再试1786精确页下载**：[Paderborn1786 IIIF manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)所列Section II候选Canvas `8079002`，除原先失败的分章PDF(18.9MB)、Canvas JSON和zoom外，还尝试了`/download/pdf/8079002.pdf`、`/download/jpg/8079002`、`/eab/content/pageview/8079002/1`及IIIF图像URI的直接网页访问，**都未取得可读像素**。这些是访问失败日志，不是新原印。继续保存V008第二版`facsimile_1786=not_checked`。

已将可用D1工作转为[AA436–437完整中文译稿+原印p80脚注](../02-annotations/AA436-437-V008-THREE-FORMULAE-VERSIONED-CHINESE-CONTINUOUS-2026.md)；必要时由有网页图像访问能力的授权浏览器分别取得两版**实际图像**后再按印页+原文升级。

## 第三种候选及临时工作文本

- 1785原版Google Books馆藏：https://books.google.de/books?id=DtNRAAAAcAAJ （馆藏元数据已核，PDF/图像在当前环境不可读）。
- 1792第三版（仅辅助，不替代1785）：https://www.e-rara.ch/zut/doi/10.3931/e-rara-25009。
- **用于先行研究**：Stephen Orr 的1785与1786分版德文数字转录、印页行号与差异清单。证据等级D1（转录），不等于D3（原始图像），详见 [异文观察清单](EDITION-VARIANT-WATCHLIST.md)。

## 可移交的三页人工验收卡（按优先级）

1. **P0 / V-003**：在1785第13印页与1786第13印页确认“und er”/“sondern in der Maxime”之间真正的文字差异，记录上下文与行断。参照转录13.14–20。
2. **P0 / V-004**：在两版第14印页确认“meines Willens”/“und nicht Thätigkeit eines Willens”，核对代词 `sie` 的指代，尤其区分1786原版与1786v编辑改字 `es`。
3. **P1 / V-005**：在第17印页敬重脚注相应处查1786加的括号文字；不要把一段新增文本自动解释成康德的规范性理论发生根本转向。

每张验收卡需保存：馆藏永久地址、IIIF Canvas URL、画布显示的印刷页、原文短引（两版）、核验日期、审稿人及疑难字形说明。无图像就留下 **blocked / image-unverified**，不将D1提成D3。权限条件优先于技术便利性：此项目不把扫描页或版权现代译本整份传GitHub。

## 本轮明确的阻碍记录

- 容器网络域名解析失败，不能直接取得IIIF JSON和图像文件。
- 网页可取得帕德博恩完整manifest但在读取特定Canvas URI时返回不可访问。
- BSB manifest直接网页请求失败；网站viewer为JavaScript应用，文字工具不能看完整画面。
- 1786全书PDF（约40MB）超出网页工具抓取上限；**已改从第一部分25页分章PDF实际逐页截图印页12–17**。尚未执行OCR，未下载全书或复制扫描入仓库。

## 2026-10-28 另外两份1785年原版数字化目录

下述属于**不同持有机构**的初版扫描候选（馆藏元数据），不能因为“Google Books”同一平台就认定独立影像已经核过：

- **根特大学（Ghent University）馆藏**：J. F. Hartknoch, 1785, 128页，2008-02-14数字化；Google Books ID `f3MPAAAAQAAJ`，[书目入口](https://books.google.com/books/about/Grundlegung_zur_Metaphysik_der_Sitten.html?id=f3MPAAAAQAAJ)。查到1785年版书目，但经网页工具直接访问 `?id=...&pg=PA13` 时没有获得可辨识印页图像。
- **纽约公共图书馆（NYPL）馆藏**：J. F. Hartknoch, 1785, 128页，2007-09-14数字化；Google Books ID `sVoNAAAAYAAJ`，[书目入口](https://books.google.com/books/about/Grundlegung_zur_Metaphysik_der_Sitten.html?id=sVoNAAAAYAAJ)。同样只完成目录核验，`PA13`图像当前不可读。
- 书目多样化不等于文本校勘独立性，且不能用“1785年元数据”替代实际版本题名页、印页和字形。二者在取得可见扫描前均保持 `metadata_only`。
- 下轮应首先考虑馆藏自己的公开接口/下载路径；若可从这些馆藏得到13/14/17页图像，再与已核Paderborn1786印本作双侧D3核验。


## 2026-10-28 延续性V-008印80页影像搜证结果（不把卡点当审批关口）

- **确实重新抓取并核读** [Paderborn 1786第二版IIIF Manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)：在已返回的manifest第二部分`range/8078946`中，Canvas序列由印页25对应的`8078947`依次覆盖至印页96对应的`8079018`；**实际在JSON见到`canvas/8079002`**，按馆藏有序、逐印页排列应是原版印80的Canvas。这里的“印80”是由顺序计算的**馆藏页图目标定位**，不是读取了该图印刷页号。
- **实际图像读取结果**：访问[Canvas端点](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079002)仍不可读取；[第二部分PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078946.pdf)是19MB量级，网页读取因超出长度限制拒绝，下载工具失败。因此**未目视V-008二版印80页**，不得升级该异文到D3-1786。
- **1785初版**：[BSB数字馆藏](https://www.digitale-sammlungen.de/en/details/bsb10926990)书目152幅扫描已核，但正式[IIIF manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest)在本环境仍无法取得JSON；[NYPL/IA书本PDF](https://archive.org/download/grundlegungzurm00vorlgoog/grundlegungzurm00vorlgoog.pdf)重复尝试亦未成功。**绝不通过假定BSB扫描图号、Google Books现代版外观或章内PDF页号声称初版页80已核**。
- **当前处理策略**：继续接受[Orr数字转录](https://groundlaying.appspot.com/html/diffNotes.html)的1785/1786`Maxime`与1903编辑`Materie`为**D1工作假说**；同步可开展[康德GIII哲学审计](../05-audit/O1-GIII-FREEDOM-AUTONOMY-RECIPROCITY-CIRCLE-AUDIT.md)，不因馆方接口局限停掉其他研究。若实际获得图像，则须记录Canvas稳定ID、原版印字、截图索引、页码及审阅者后才能更改`variant-register.json`中的证据等级。**无需人工批准即可继续哲学/文本两线工作，但不存在用推理代替未见影像的许可。**


## 2026-10-30 实际访问回归：BSB-1785独立馆藏仍是“已有目录见证”，不是本批新D3

- **纠偏避免重复计功**：本项目在2026-10-28就已经登记[BSB馆藏](https://www.digitale-sammlungen.de/en/details/bsb10926990)，不是本次才第一次发现。2026-10-30重新查其官方元数据，明确**原实物持有人Bayerische Staatsbibliothek München、馆藏号Res/Ph.pr. 705、对象`bsb10926990`、URN`urn:nbn:de:bvb:12-bsb10926990-7`、VD18 14482908、[8]叶+128印页、152数字图像、BSB于2013-10-18自有馆藏数字化**。与NYPL持有、Google2007扫描、IA156数字页的同名1785馆藏属于**独立馆藏/独立扫描链**，非同一份图像重复上传。馆藏书目层多一名实物见证，**不等于**多一项已读原版内文字。
- 官方[IIIF接口说明](https://www.digitale-sammlungen.de/en/interfaces)真实规定`https://api.digitale-sammlungen.de/iiif/presentation/v2/{object_id}/manifest`；**实际再次直接访问**[BSB本书manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest)失败，BSB[viewer](https://www.digitale-sammlungen.de/en/view/bsb10926990?page=5)显示JavaScript/manifest fetch错误，故**没有拿到canvases与特定页图**，绝不可推算印页13、14、17、80的具体零起图序来充数。
- [NYPL/IA 1785原扫描书目](https://archive.org/details/grundlegungzurm00vorlgoog)当前可复核156页目录，但本次[原PDF](https://archive.org/download/grundlegungzurm00vorlgoog/grundlegungzurm00vorlgoog.pdf)下载又重定向到不可读取的archive文件主机，**未目视1785目标内页**。
- 本轮另核[Wikimedia Commons单张1785题名页](https://commons.wikimedia.org/wiki/File:Kant_Groundwork_Title.jpg)：馆藏登记未提供该张图的具体原实物馆藏系谱，至多作**孤立题名页的辅助图证**；它**不能代替**BSB/NYPL同一册的连续页及V-003/004/005和V-008的影像D3。
- **实际等级决定**：BSB和NYPL均`metadata_confirmed / target_page_unseen`；1786 Paderborn印页12–17维持此前真实D3单侧，1785印页13/14/17（另80）均仍未核；V008 1786印80也未目视。文献与版本证据不以网页工具错误为人工验收中止理由，但不能为赶进度假装照片已见。BNB/Warda书目号与本馆完整馆藏系谱另见[Warda编号说明](https://users.manchester.edu/facstaff/ssnaragon/kant/Helps/Warda1919.html)（1785为#90，1786为#91）。
