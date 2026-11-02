# 1787 B 正文印页获取实测与 AA III 193 数字转录可靠性定点审查

日期：2026-11-02。衔接 [Issue #53](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/53) 与 [Draft PR #55](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/55)。

**性质与限制**：这是实际访问结果和文本见证人分级，不是 D66 哲学研究，不是原1787 B正文影印校勘验收，也不是独立哲学盲审。真正1787二版目标原印内页本轮可视数量仍 **0**。原研究PR #40 保持不动。禁止创建、启用、触发或运行 GitHub Actions / CI。

## 1. 目标和新方法

从此前单纯查找“有数字化”升级为**访问门与证人门双重检验**：
1. 当书目确认版次时，再单独验证能否拿到可目视的**目标印页**；
2. 当在线学院版文字被实际引用时，通过另一独立传递链/印本检查防止复制排字/编码错误；
3. 目录、二手排印、现代电子转录、真正历史正文印页分别标注，任何一层都不越级。

## 2. 本轮原印访问复查（实际发起请求，未得到合格影像）

| 目标 | 书目和档案定位 | 本次访问动作 | 可独立证实的结果 | 当前门槛 |
|---|---|---|---|---|
| **BBAW/FU Berlin 1787 二版** | [BBAW 官方书目](https://kant.bbaw.de/de/abt-i/die-drei-kritiken)；FU Berlin `G 18 <2>`，1787 Riga Hartknoch，XLIV+884 | 点击官方 `Digitalaufnahmen` 到 `https://digilib.bbaw.de/digilib/jquery/digicat.html?fn=silo10/KANT/CrvB_1787/` | 文本抓取只呈现 `digicat doesn't work! Please switch on Javascript`；没有正文像素/印页索引 | `OFFICIAL_CATALOGUE_ONLY / IMAGE_JS_BLOCKED` |
| **MaNDA / Miskolc 1787** | [MaNDA馆录](https://mandadb.hu/tetel/95001/Critik_der_reinen_Vernunft)，原藏 `N/II-62`，1787、884页、PDF | 向 `https://mandadb.hu/dokumentum/164721/Critik_der_reinen_Vernunft.PDF` 直接请求；网页工具判不可用；运行环境 HTTPS 请求返回 `NameResolutionError` | 官方目录有文件入口；当前执行环境未取得 PDF 字节，更未渲染任何目标页 | `CATALOGUE_CONFIRMED / PDF_FETCH_BLOCKED` |
| **Google Books / IA 1787候选** | Google 卷 ID `qZEPAAAAQAAJ` | 访问 [B275链接](https://books.google.com/books?id=qZEPAAAAQAAJ&pg=PA275)、[IA书目](https://archive.org/details/bub_gb_qZEPAAAAQAAJ)及[候选PDF](https://archive.org/download/bub_gb_qZEPAAAAQAAJ/bub_gb_qZEPAAAAQAAJ.pdf) | 当前分别报不可访问、timeout、不可访问；没有PDF内容。**候选链接命名不等于已经证明实际有效文件** | `NOT_FETCHED / NO_IMAGE` |
| **俄罗斯国家图书馆（RSL）** | [原始MARC](https://search.rsl.ru/ru/record/01004695644) 245/246标 `practischen`，260/300标1787、第二版、XLIV+884 | 复读原馆网页；在线阅读按钮在网页文本结果中未给稳定可核的图像页直链 | 真正馆藏书页**身份仍歧义**，没有任何题名页/正文印页目视，不能把元数据冲突判为已修正 | `CATALOGUE_AMBIGUOUS / ORIGINAL_IDENTITY_UNRESOLVED` |

本轮没有从URL格式、网络错误或目录缩略图推断任何历史德文正文字符。

## 3. 新发现：B279 注3公开学术转录出现精确字符级疑点

与另一公开B版电子文本对照时，发现一个可明确定位而**尚未凭印本确认其来源**的问题：

- [Bonner Kant-Korpus, AA III **193:22–24**](https://www.korpora.org/kant/aa03/193.html) 网页实际显示：“`Ob diese oder jene vermeinte Erfahrung nicht bloße Einbildung sei, mu`”并在下一行接“`nach den besondern Bestimmungen`”。此处 `mu` 的句法不完整。
- [Project Gutenberg 德文B版文本（§Anmerkung 3，B279对应段）](https://www.gutenberg.org/cache/epub/6343/pg6343-images.html) 对应语句为“`... bloße Einbildung sei, muß nach den besonderen Bestimmungen ...`”。Gutenberg 电子书明确说明其底稿来自**Projekt Gutenberg DE**，而不是本会话已见的1787实物。
- 前后语义均为要求逐案判别疑似经验是否只是想象，所以`muß`有明显句法优势；但从两种电子传播渠道仍**不能推出1787原版实际排字一定为`muß`，也不能判断 `mu` 是Korpora源码缺字、网页呈现故障或1904纸印本固有缺字**。

**适用的最严格标签：** `AAIII193_L22_DIGITAL_TEXT_ANOMALY_DETECTED`；`CANDIDATE_READING_MUSS`；`AA1904_PRINT_VISUAL_UNVERIFIED`；`B1787_ORIGINAL_PRINT_UNVERIFIED`。

不能把该字符疑点夸大为“改变康德B275论证”；理论判断不变。当前翻译稿如引用该处，请采用脚注记录两个电子证人的差异，**先核1904学院版纸印页，再核1787 B原印页**，才定最终历史异文性质。

## 4. 获得下一层证据：1904 AA III 原版印刷影印目录已定位，尚未校页

本次新确认完整的**1904学院版纸印本**公开数字扫描：
- [Wikimedia Commons：《Kant's gesammelte Schriften》第III卷PDF](https://commons.wikimedia.org/wiki/File:Immanuel_Kant%27s_gesammelte_Schriften._Band_3..pdf)
- 图书信息标 **1904 年 Königlich-Preussische Akademie der Wissenschaften**，Benno Erdmann，PDF **601页**，约11.02MB。
- PDF原始链接可定位，但网页工具在尝试抓取整卷时返回 `Content length is too large: 11554406`；因此**本次没有实际打开 AA III 印刷第193页图片**，不登记1904页图验收。
- 若未来能按页查看该 1904 PDF，应先目视其**纸面第193页**相应词，再决定`mu`是电子文本错误还是纸面印刷问题。注意PDF页序并不等于纸印页码193，必须先定位页序、核对纸面编号，不能猜PDF索引。
- 即使成功看到1904印页，仍不可当成1787的真实B正文影印；两个证据门分开。

## 5. 本轮可交付裁决

| 审查目标 | 新状态 |
|---|---|
| 真正1787 B版正文原印视觉 | `BLOCKED`；新增可核目标页 `0` |
| BBAW Digicat失败类型 | `JAVASCRIPT_ONLY_VIEWER`；官方原藏+数字化已登记 |
| MaNDA PDF失败类型 | `DIRECT_FILE_UNAVAILABLE / CONTAINER_DNS_FAILURE`；无下载成果 |
| RSL 目录身份 | `AMBIGUOUS`；`practischen` vs 1787/884 仍未消除 |
| 在线AA III 193:22 文字 | `mu` **确见于网页**；与另一电子传递渠道 `muß` 不同 |
| 1904学院版纸印整卷新图源 | `PRINT_SOURCE_LOCATED / TARGET_PAGE_NOT_RENDERED` |
| 1787原印所印的字符 | `UNKNOWN`，不冒充确证 |
| Issue #53 | 仍OPEN；必须见原1787正文影像才能关闭 |
| PR #40 与 Issue #54 | 不更改、不可宣称独立盲审 |
| Actions/CI | 禁止创建或运行；只用手动只读访问与常规GitHub提交 |

**下一次可切实升级状态的条件**：1904年印本第193页真实图像（解决电子转录可靠性）**或**1787第二版B275–279原版页实图（满足主目标）；如果只有新增二手搜索摘要，不再追加“已验印”结论。
