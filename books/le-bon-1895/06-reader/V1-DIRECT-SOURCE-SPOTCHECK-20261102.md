# V1定点史料复核｜法文分母异文与弗洛伊德的群体纽带（2026-11-02）

> 研究目的：只处理已经进入V1正文的两个**可直接核验的具体风险点**。对公开数字文本的直接核对，不等于1895/1921原印全页目视。上一轮E和X03的实物核验成果可引用但不能据此虚称本轮再次目检。冻结N01–N32未改。

## 1. 1895第80印页：`400.000`／`100.000`与原书133%

| 证据载体 | 本轮直接见到的文本 | 能支持 | 不能直接支持 |
|---|---|---|---|
| [Wikisource Alcan1895逐页转录 / DjVu索引94](https://fr.wikisource.org/wiki/Page:Le_Bon_-_Psychologie_des_foules,_Alcan,_1895.djvu/94) | “de 227 pour **400.000** habitants, à 552, soit ... 133 p. 100” | 当前Wikisource**文字转录**确有400.000 | 原印图形必写400.000；原书有统计真值 |
| [Project Gutenberg #24007 第80页](https://www.gutenberg.org/cache/epub/24007/pg24007-images.html) | “de 227 pour **100.000** habitants, à 552, soit ... 133 p. 100” | Gutenberg**电子转录**确有100.000 | 官方基表是否为227/552、历史人口分母经档案认证 |
| [E 原印证据PR #43](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/43) | 此前作者原印影像记录为**100.000**，有来源登记 | 可追溯的项目原印图证结论（本轮**没有重新目视原印**） | 绝不能把本轮转录比对冒充新作的原印目视 |
| 同一算术表达 | (552−227)/227 = **143.17%**，文本写**133%** | 条件：两项分母口径和观察期一致时存在明显算术偏差 | 不能由算错直接推出教育致罪/否认原事件发生 |

**判断**：V1继续以E影印记录+Gutenberg100.000为当前工作读法，但必须显式登记Wikisource的400.000是竞争的**数字转录**而不是另一份独立核验后的原印字形。更重要的是，即使某文本更改人口分母，也不自动将“133%”变成对227→552的正确增长计算。

## 2. 1921弗洛伊德：“联结物”究竟是不是作者自己的话？

- [Freud 1921 Project Gutenberg德文文本第II章](https://www.gutenberg.org/files/30843/30843-h/30843-h.htm)在长引Le Bon之后，确实使用 *Bindemittel* 一词质疑将成员结合为统一体的因素，随即说Le Bon未回答。这是**直接具名原文评论**；与[X03 #47](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/47)此前数字编辑本的结论相符。
- [Sigmund Freud Edition 1925文字版](https://freud-digital.github.io/frd-static/sfe-1921-001__1925.html)第二章§14的参考脚注将弗洛伊德引用Le Bon的德文来源记为**Rudolf Eisler 1912年第二版翻译**。因此这条评论属于Freud1921，不应将其所引的德文逐字当Le Bon1895法文原印。
- Freud另行提出受压抑的无意识以及后来的联结机制，不能倒灌进Le Bon原书，也不能以“Freud提出解释”代替现代可复现的因果验证。

## 有界收束

本次选择**两个已经直接影响读本正文理解**的来源冲突，不重开19世纪群体思想史大全；不重做N01–N32。下一步是最新源章和全卷严格一致、更新GitHub blob指纹、检查23+文档链接；既有PR仍Draft，main未合并，外部Webhook/CI未核而不转Ready或Merge。
