# 底本与版本政策 v0.1

## 三层见证，不混合页码

| 见证 ID | 版本身份 | 用途 | 已核证程度 |
|---|---|---|---|
| RUS-US-1945 | New York: Simon and Schuster, 1945, *A History of Western Philosophy and Its Connection with Political and Social Circumstances from the Earliest Times to the Present Day* | **拟定主底本**，以初版英文表达、初版序言与章序列为优先 | 书目级已核；未对整本扫描逐页核 |
| RUS-UK-1946 | London: George Allen & Unwin, 1946, *History of Western Philosophy* | 同时期英版平行见证；查题名、印次、拼写、段落和历史更正 | 书目级已核；未证实任何具体异文 |
| RUS-ROUTLEDGE-2004 | Routledge Classics reprint, 2004；出版社页另列 1996 著作权/版次信息 | 稳定可购买/馆藏的现代阅读辅助，定位和译词参考 | 出版社目录级已核；**不能**据页数认定文本异文 |

主底本先选 1945 版，是政策选择而非校勘成果；在得到实际合法可读页前，所有引文/页码状态均 `unverified`。页标强制使用 `witness_id + printed_page + paragraph_or_excerpt_locator`；扫描 PDF 页序与书籍印页另列，不得以现代 792 页版代替初版约 895 页版的页码。

## 待核细节

- 1945 美版、1946 英版的序言与导言是否相同；若不同，分别保留证据和相邻上下文。
- 1945 各印次是否存在删改；目录/封面/前言所显示的第几印次必须记录。
- 电子转录/OCR 的连字符、注脚、希腊文、数学/逻辑符号、索引与引文符号是否准确。不得用 OCR 结果冒充版面实核。
- 同一思想家原典用专业学界的稳定引文定位；不同翻译不得凭汉语词形相同就判意义相同。

## 获取与著作权

可以从出版社、大学/公共图书馆、馆际互借、Open Library/Internet Archive 的实际可用合法借阅、本人购买的实体/电子书获取研究访问。Z-Library 类网页的可获得性**不等于文件获授权或可再分发**；不保存可疑下载直链为正式证据，不指导绕过付费或访问限制。不将整本受版权保护的英文本、现代中译本或论文 PDF 推到 GitHub，哪怕是私仓。

1945 版不能未经核查就当作美国公版。美国旧作品版权期限需按出版/续展等实际法律状态判断；最保守策略一律不上传完整文本，研究中仅保留必要、适度引文与自有分析。文献存在、能访问、可靠、能支持某一具体命题、能再分发是五个不同维度。

## 标准书目与落脚地址

- Simon & Schuster 官方：https://www.simonandschuster.com/books/History-of-Western-Philosophy/Bertrand-Russell/9780671201586
- Routledge 官方：https://www.routledge.com/A-History-of-Western-Philosophy/Bertrand-Russell/p/book/9780415325059
- 1945 版本馆藏：https://openlibrary.org/books/OL58871315M/A_History_of_Western_Philosophy
- 1946 图书馆目录：https://catalogue.nli.ie/Record/vtls000459004/StaffViewMARC
- 美国版权局：https://www.copyright.gov/help/faq/faq-duration.html

## 证据的负向规则

没有取得原文，不写任何“Russell p.xx 原句为……”；馆藏书目页不能证明两本内容相同；PDF 搜索命中不能替代检查邻段及脚注；不能以 Wikipedia、Google Books 的关键词统计代替原文阅读。

## R01 序言异文发现（尚未判定版次）

在 S11（自标 1945 版权、Simon & Schuster 第四印次的**网页转录**）与 S12（2009 年转录，原具体版次未标）中观察到序言组织与文字不同。这个发现足以建立校勘任务，**不足以断言为 1945/1946 或 1961 哪两版之差**。此外，Stanford Encyclopedia of Philosophy 书目明列 1961 revised edition，故应将它纳入必要的第三版次见证；具体字词需实页比对。

[开放的五项异文检查](R01-PREFACE-COLLATION-OPEN.md)。

## R03 见证追加说明

新增 S24 虽文件扩展名为 PDF，但页面实际是 Pdfcrowd 将网站文本再次转成 PDF，不是原始书籍的影印版。其 P464、P466、P467、P471 已目视，仅证明该转录可读；不赋予 `physical_pages_checked` 身份。康德使用 BBAW 1781/1787 原版入口和 AA 著作目录；《奠基》4:421–429用 AA 引用，不能标成 KrV A/B。见 [R03访问日志](../05-audit/R03-ACCESS-LOG.md)。
