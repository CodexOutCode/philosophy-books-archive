# F续研｜Réville 1890 原文的「期号—页码—扫描」精确定位与访问边界

> **【2026-11-02 新原印证据已纠正本篇历史状态】**：本文件过去反复称「Guillot 印页314仅OCR／目标页不可视」，**现已过时**。通过合法可读的 Gallica/BnF 选章原书扫描，直接目视到六组数字及对 `tableau XIX` 的引用实际印于**第312页**（选章PDF零基第5页），且原印315页承接说明；**并非第314页**。见 [新原印逐行核查](F-GUILLOT-PRINT-P312-VISUAL-AUDIT-20261102.md) 及 [有来源等级的新版关系图](SOURCE-NETWORK-F-20261102.json)。下文旧“未见p314”“仅OCR”只是历史查找快照，不再代表当前状态；Réville印页520–527、官方tableau XIX原表及勒庞数值转引仍未核。


2026-11-01。接续[F-CHAIN-EDGE-RECHECK.md](F-CHAIN-EDGE-RECHECK.md)、[旧 SOURCE-CHAIN](SOURCE-CHAIN.md) 和[原关系图](SOURCE-NETWORK.json)。本轮**未实读Réville原文520–527页**；产物是更细、可重试一次合法来源的定位链及避免混淆的记录。

## 一、三种独立书目线索的交叉

| 资料 | 本轮确切可见内容 | 证据层级 |
|---|---|---|
| [Criminocorpus / Farcy](https://criminocorpus.org/fr/bibliographie/ouvrages/88944/) | Marc Réville，《La criminalité et l'instruction. À propos d'un livre récent》，`Revue politique et littéraire / Revue Bleue` **3e série, tome 19, 1890上半年，印页520–527**；条目明确列Guillot书名 | 学术索引 **书目可读**；**非**Réville页图/正文 |
| [1890年4月26日整期旧刊售书条目](https://www.abebooks.com/book-search/title/revue-bleue-politique-litteraire-27e/author/collectif/) | 以「27e année, n°17, 26 avril 1890」列主要文章，**包含 Réville 同题文章**；该期印页范围 **513–544** | **二手商业目录信息**，非原期实物；可用作调阅定位，不能证明文章具体内容 |
| [Google Books Princeton来源的卷目录](https://books.google.es/books?hl=es&id=7cMaAAAAYAAJ&lr=) | GoogleBooks记录《Revue politique et littéraire: revue bleue》卷19、1890、Bureau des revues；**来源实体为Princeton University，扫描日期2008-05-14** | 目录/数字化元数据可见，**未看到520–527页印图或文字层** |

**期号推断的强度**：Réville文章印页520–527包含于26 April 1890的513–544期号范围，且售书目录标题在当期内容中直接点名「La criminalité et l'instruction par Marc Réville」。这两条书目彼此支持「应调阅 **27e année n°17, 26 avril 1890, pp.520–527**」；但售书元数据不是本项目视觉核查原期，正文、数字、转引层仍未实见。

## 二、Google Books 已知访问与未作的事

已打开Google Books 1890年卷19、Princeton扫描的书目页，记录内有「Vista previa」和 PDF/ePub入口；点击文字版页面返回 **HTTP403**。**到此停止该被拒内容，不换域名或镜像绕限，不以能看目录推成能读全文**。这是不同于旧IA Guillot p314空白页的问题，原图与页文均还需要正常合法访问路径。

可供图书馆正规查询的最小书目信息：**Revue bleue / Revue politique et littéraire，3e série tome XIX（亦常被总卷号标为45），27e année n°17，26 avril 1890，pp.520–527，Marc Réville**。若从Google Books列中查，应先确认1890上半年卷/期和原稿页码、不是误落1904年卷41。

## 三、此发现能升级哪条证据链？

- **可以升级定位清晰度，不升级引用内容**：G03的检索位置从「1890上半年、卷19、520–527」细化到**26 April 1890、当期513–544、n°17**（期号依卖家目录，尚待刊物原版确认）。
- **不能升级 LB→G01 或 G01→TABLE**：此时依然不知道Le Bon说的`travail récent`究竟哪篇；Guillot印页314本来只OCR，`tableau XIX`的报表题名与年份未定。
- **不能反演 785/2227 → 3000/1000**：近似比率不是原文直接转引。需Réville原文中是否给出被告、案件、犯罪者的明确单位，尤其是否真转述Guillot p314。
- **Dupuy不是Réville**：已实见的Dupuy 1890《Revue pédagogique》456–457属于**同时代二手报道**，新定位不允许把其原句、分母或逻辑错误归到Réville原文。

## 四、下一Agent最短直接证据条件

如果正常有权限获得该期原印，则按以下顺序核证而不是继续漫游：先看**期刊封面/页眉（日期、n°17）**，再看文章页 **520、521、526、527**，如果成功则补读520–527完整8页并记录所引统计表/书名/页码；相关句短引须带原印页码，确认之后再更新旧[关系图](SOURCE-NETWORK.json)；若依旧不可看全文，应保留书目级并停止。可合法通过馆藏取得的原期扫描、读者证或用户提供的授权页均属于新证据；不重复受限端点访问。

**目前完成**：至少两条跨目录书目相互定位到具体期、页，未伪装为直接史料全文核查。**未完成**：Réville原文章内容、Guillot p314原图、table XIX原始报告、227/552/133最终出处。静态/内容审查为同Agent自核，未创建、启用、触发或运行GitHub Actions/CI。
