# 1787 B 二版两种独立实体数字化：科堡本（2025）与根特本（2008）的身份、访问门与目标页阻塞（2026-11-02）

> **有界来源学续核，不是新增独立哲学盲审。** 关联 [Issue #53](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/53)、主研究 PR #40 与本独立 Draft PR #55。**目标 B74/B156/B275–279/B291–294 原印页仍未获得清晰可核图像**；不将全文阅读入口、书目、自动 OCR 或商家 B355 散页升级成目标原印 PASS。

## 1. 本轮首先修正的，是「新藏本」与「已登记藏本」的混淆

- 主研究 `01-sources/source-register.csv` 已有 **KCPR-103**，其源 ID 就是 Google Books `1FfQpI2rW1kC`、2025-08-14 数字化。**因此本轮不是新发现一个此前未登记的第三来源**。本次增量是精确核实物主、查到 Google Books 部分本地化界面的 **Full view** 入口并测试正文访问限制。
- [Google Books 书目：1FfQpI2rW1kC](https://books.google.com/books/about/Critik_der_reinen_Vernunft.html?id=1FfQpI2rW1kC) 的葡语本地化显示 `Hartknoch, 1787 – 884 páginas`、`Edição 2`、`Original de a Biblioteca Estadual da Baviera (Coburg, Landesbibliothek)`、`Digitalizado 14 ago. 2025`。**精确实体所有机构是 Coburg, Landesbibliothek；Bavarian State Library 是数字化提供/平台链，不应把科堡藏本误记为慕尼黑实体馆藏。** 该读法以 Google 的层级表达为准，尚无对应科堡实体签名或MDZ唯一对象ID可二次独立确认。
- [另一独立记录：qZEPAAAAQAAJ](https://books.google.com/books/about/Critik_der_reinen_Vernunft.html?id=qZEPAAAAQAAJ) 标 `Original from Ghent University`、`Digitized Feb 26 2008`、`Edition 2`、`884 pages`。对应 Internet Archive `bub_gb_qZEPAAAAQAAJ`；主研究此前已记为 **KCPR-112（扫描书目）/KCPR-113（自动OCR）**。这是与科堡本**物理来源不同**的第二数字化链，但IA OCR不等于纸面目视。

## 2. 本轮实际网页导航与返回等级

| 路径 | 实际观察 | 不得越级的限制 |
| --- | --- | --- |
| [科堡 Google 书目](https://books.google.com/books/about/Critik_der_reinen_Vernunft.html?id=1FfQpI2rW1kC) | 葡语馆录明示1787、Hartknoch、884页、科堡实体、2025-08-14扫描；含可点的 `Ver uma prévia` / PDF 下载 | `ORIGINAL_COPY_BIBLIOGRAPHY_RECONCILED`，并非题名页影印亲核 |
| [Google Books 科堡全文阅读入口](https://books.google.com/books?cad=3&id=1FfQpI2rW1kC&printsec=frontcover&source=gbs_book_other_versions_r) | 另一Google图书的版本列表将此ID标为 `Full view – 1787`；打开后页面提供 `Download PDF`、`Plain text` 链接 | `FULL_VIEW_UI_ENTRY_SEEN`，UI的公开声明不能代替目标原页实际成功返回 |
| `Download PDF` （以上阅读界面的实际下载按钮） | 链接返回 **403 Forbidden**，无法下载整卷 | `PDF_FETCH_403`，不是扫描不存在 |
| `Plain text` 下载（阅读界面的实际按钮） | 本轮返回 **403 Forbidden** | `TEXT_FETCH_403`；若能取得文本仍只是OCR/数字文字 |
| `pg=PA279` 直达 / `books/content?id=...&pg=PA279&img=1` | 本轮网页工具均报告不可访问，没有返回页图 | `B279_PRINT_IMAGE_BLOCKED`；不声称具体原印词形 |
| [根特 Google 书目](https://books.google.com/books/about/Critik_der_reinen_Vernunft.html?id=qZEPAAAAQAAJ) | 原始来源明确为Ghent University，2008数字化；显示1787、第二版、884页 | 与科堡不属于同一数字对象，且均未见 B279 目标图 |
| [1904学院版 Commons 全卷](https://commons.wikimedia.org/wiki/File:Immanuel_Kant%27s_gesammelte_Schriften._Band_3..pdf) | 可看见 Commons 首页与文献描述：1904，601个 PDF 页、11,554,406 字节；直接获取完整文件的网页渠道报容量超限；容器 HTTP 请求 DNS 失败 | **AA III 纸印第193页依旧未亲眼核读**，不能用PDF元数据推定PDF索引到印页的偏移 |
| [BBAW 1787二版馆录](https://kant.bbaw.de/de/abt-i/die-drei-kritiken) | 柏林自由大学 FU Berlin `G 18 <2>`、XLIV+884、Riga Hartknoch1787 | 该馆藏属柏林自由大学，**不是科堡/根特**实物，亦未实际读取目标原印页 |

### 额外的误归属风险

[BSB/MDZ `bsb11916159`](https://www.digitale-sammlungen.de/en/details/bsb11916159) 记录的也是 **Coburg, Landesbibliothek**，但版本是 **1781初版**（856页，2025-08-13数字化），不是科堡 Google 2025-08-14 的 **1787二版**。**不得因为同属科堡、数字化日期相邻或两者的书目挂在Bavarian State Library入口，就把 `bsb11916159` 当作1787原印图源。** 本轮未获得1787科堡本的独立MDZ对象ID。

## 3. 优先取得真正印页的行动门

1. 在可交互的图形阅读器打开科堡 `1FfQpI2rW1kC`，**先看题名页实际写的二版/1787年份，再去 B279、B275–278、B74/B156/B291–294**，记录书签、网页稳定URL、图像分辨率、原印页码、可读德文和可能残缺；如只能看Google OCR则继续 `BLOCKED_TARGET_VISUAL`。
2. 若科堡未解，按根特 `qZEPAAAAQAAJ` / Internet Archive `bub_gb_qZEPAAAAQAAJ` 找扫描序列/实际 BookReader 图片。不得仅把“934数字页”的总数拿来机械加偏移；真实扫描中前置页、封面、空白叶会影响索引。
3. 辅助线 AA III1904 `193:22` 的 `mu`／`muß`：只要没看到原纸印第193页，就不把Bonner网络转录缺字宣称为已证错字；即便1904学院版读明，也不能代替1787二版 B279。
4. **停止条件**：没有可核目标实图时，不重复测试同一OCR或多个相同全文镜像；将问题留给指定原页读取者或可交互馆藏页面，不延伸 D66 式哲学大讨论。

## 4. 本次证据等级及严格声明

- **新增的可复核事实**：对已登记的KCPR-103补充**真实藏本位置＝科堡州立图书馆**、与Ghent 2008原件的独立性分级、同一GoogleID在部分Google Books版本列表出现Full view入口以及PDF/文本下载403的实际限制；识别BSB 1781科堡数字对象可能造成误版误绑。
- **没有完成**：1787 B 二版任何 Issue #53 指定的目标正文原印页图；1904 AA III真实纸印页193；馆藏实体级逐叶一致性；任何新哲学盲审。主PR#40与Issue#54结论均不改变。
- PR #55维持 **Draft**，不建议合并前推进理论验收；**不创建、启用、触发或运行GitHub Actions/CI**。


## 5. 新增派生转录路径：Mouseia 不是新的1787纸印

[Mouseia《Critique of Pure Reason》编辑说明](https://mouseia.org/texts/kant-pure-reason)公开声明其德文来源于 Gutenberg 的公有领域电子转录；现代机器辅助译本据1787 B文本标注了原书页码，并在“六处原印有缺陷”的位置**采用1911年学院版读法**，还作了B865页码与原件误印的处理。该网站虽然自述“read against the 1787 print”，**没有在所见网页提供针对 B279 的可核原印页图、馆藏号和逐字照片**，也未证明其六处修改包含或不包含Bonner AAIII193:22争议。此自述不能代替版本影印。

- `MOUSEIA_GUTENBERG_DERIVED_WITH_AA1911_EMENDATIONS`：可作为现代底本编纂史与页码提醒，但**不是**对 Gutenberg 的第二份独立1787印本文字投票，也不能凭其宣称1787 B279原字形已目视确认。
- 不将机器辅助英文译文或在线翻译对原印的转述加入独立德文证人数量；即便文中有B页码也不代表某页纸本被当前研究者看到。
- 本轮有关`mu` / `muß` 的校勘状态严格保持 `AA1904_PRINT_UNREAD / B1787_B279_UNREAD`。
