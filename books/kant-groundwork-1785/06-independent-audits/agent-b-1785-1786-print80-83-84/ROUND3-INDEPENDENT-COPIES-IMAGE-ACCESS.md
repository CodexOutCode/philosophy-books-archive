# Agent B 第三轮｜独立早版实物链与可读图像获取审查（2026-11-02）

**结论：新增洛桑1786扫描来源与BnF1785实体藏本线索；但初版／第二版印p80、83、84实际可视页图依然0。所有原印目视等级D3维持BLOCKED。**

这是PR #51增量独立审计，不能改变PR #38的 `variant-register.json` 中的图像等级。本轮只是增加**有归属的独立实物/数字化来源**，不称之为“已独立逐字校读”。

## 1. 本轮新核的独立收藏与版本身份

| ID | 明确辨别的版本与持有人 | 官方或平台原始记录 | 当前可核状态及警告 |
|---|---|---|---|
| A2-LAUSANNE-GBOOKS | **1786第二版**，Riga: Johann Friedrich Hartknoch；Google Books馆藏元数据列明 **University of Lausanne**，2007-11-15数字化，128印页；Google Books ID `CV4OAAAAQAAJ` | https://books.google.com/books/about/Grundlegung_zur_Metaphysik_der_Sitten.html?id=CV4OAAAAQAAJ | **确实打开官方元数据**：标记“Edition 2”及“Original from University of Lausanne”。尝试点击“PDF herunterladen”实际返回**403 Forbidden**。该卷的原印p80/83/84**未见像素、未核题名页**。其数字化链不同于2025年帕德博恩数字平台；不可推断它的具体扫描底册与IA候选同一。 |
| A1-BNF-8R42361 | **1785初版**，Riga, Hartknoch；Bibliothèque nationale de France目录 `ark:/12148/cb326369696`；Tolbiac馆藏 **8-R-42361** | https://catalogue.bnf.fr/ark:/12148/cb326369696 | **法国国家图书馆官方目录实际核读**，有出版年1785、印128页、该馆馆藏号。目录显示预约/复制服务，不是馆方数字实拍内页；**任何目标页图均BLOCKED**。 |
| A1-BNF-FURSTENBERG | **1785初版**，BnF独立书目 `ark:/12148/cb32298817q`，实物号 **Z FURSTENBERG-143** | https://catalogue.bnf.fr/ark:/12148/cb32298817q | 本轮检索确认该目录记录及馆藏号；重新打开时网络超时。**仅限元数据登记**，不把它认成可访问的数字图像。若将来下订复制，需要分别记录其是否为与8-R-42361不同的物理底册。 |
| A1-HATHITRUST-DISCOVERY | UPenn Online Books Page列有`Grundlegung ... (J. F. Hartknoch, 1785)` 的“HathiTrust page images”转引 | https://onlinebooks.library.upenn.edu/webbin/who/Kant%2C%20Immanuel%2C%201724-1804 | **目录线索**，尚未取得HathiTrust真正的独立volume ID、可读原书页图或归属馆藏，不得合算原印照片。 |

**已有基线**（非本轮首次发现）：BSB1785对象 `bsb10926990`／Res/Ph.pr.705（152扫描），Paderborn1786 `8074371`／`Zweyte Auflage`、NYPL及Ghent1785 Google Books馆藏、IA的1785 NYPL和1786候选。此处“新增”只指洛桑独立馆藏、BnF两条实物号和HathiTrust发现路径，**不重复统计已发现的馆藏**。

## 2. 再试的访问链：区分数据级与像素级

| 目标 | 本轮实际尝试 | 实测返回 | 能否升级D3 |
|---|---|---|---|
| BSB1785 | https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest | web工具返回不可访问，容器requests对BSB域名为DNS解析失败 | **否**；只保留真实书目与馆藏号 |
| Paderborn1786 p80单Canvas | https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079002 | web工具不可访问；但总manifest可读且有此候选canvas | **否**；Canvas在manifest有ID不是原印文字证据 |
| Paderborn1786第二节 | https://digital.ub.uni-paderborn.de/download/pdf/8078946.pdf | 服务器返回18,941,157 bytes，超出PDF抓取上限；容器下载亦失败 | **否**；没有成功打开可截图的PDF页面 |
| Paderborn1786整册 | https://digital.ub.uni-paderborn.de/download/pdf/8074371.pdf | 单卷约40MB；网页处理限制、没有可操作的页图截图 | **否** |
| Google Books A2 Lausanne PDF | 直接从馆藏页面的“PDF herunterladen”真实点击 | **403 Forbidden** | **否**；下载按钮存在不能算下载成功 |
| Google Books A2 Lausanne `?pg=PA80` | https://books.google.com/books?id=CV4OAAAAQAAJ&pg=PA80 | web工具拒绝访问；没有原印p80图像 | **否** |
| 本地容器外部网络 | requests尝试BSB/Paderborn/IA目标域名 | DNS NameResolutionError | **否** |

**没有新的PDF页截图可取得**，因而没有可进行视觉核读的新页。严格执行“无法清晰看见Fraktur印字就BLOCKED”；不会通过从OCR转成图片、重新排版文本、目录canvas或现代转录假冒影印目视来填补证据。

## 3. 来源交叉污染警戒：三类特殊误判

1. **出版社年份不等于图片证明**：洛桑1786真实书目信息能确认一个候选收藏，但未看图，不能声称p80为`Maxime`等；那仍来自Orr D1，不是洛桑新证据。
2. **Google Books“常见词组”非页码行证**：洛桑页面词云出现`dennoch`等词，不表示p83.23的作者二版读法是`Dennoch`；不以全书词云否定Orr定位到的`Demnach`。
3. **版本=1785的元数据不等于共享扫描**：BnF两条实体记录、BSB、Ghent、NYPL可能是独立实物，但尚无影像证实各自版片、后配页或印刷状态；须保留机构+实物号+扫描图唯一链路。

## 4. 对四处主异文与p84.6邻项的实际影响

- p80.7 `Maxime/Materie`：A1/A2作者早版仍Orr D1，AA1903的`Materie`仍为编辑见证；**没有新原印照片证明**。
- p80.14 `als/aus`：仍是作者初版与第二版之间的D1候选差异，实际字形未核。
- p83.23 `Dennoch/Demnach`：仍是作者早版D1候选差异；洛桑Google Books词云不能当作页83证据。
- p84.13 `aller/allen`：早印A1/A2`aller`、1903`allen`的分类保持；未升级。
- p84.6 `auch`：上轮新增D1差异仍保留；未升级。

## 5. 路线决策与验收门

首选从持有机构取得可直接辨认字形的单页文件，**不再只以目录页面是否能被访问为进展**。有图后必须同步记录原书题名页/版别（或馆藏稳定的版本链）、实印页码80/83/84、单页像素图URL、上下文逐字、是否符合Orr、书页与PDF序号关系、审读日期及不确定字形。无图无D3。

这意味着本轮实质研究进展是**新的数字化持有机构与两份实体馆藏线索**，不是原任务的最终图像验收突破。PR #51继续Draft；主研究PR #38原位不动；没有启用或执行Actions/CI。
