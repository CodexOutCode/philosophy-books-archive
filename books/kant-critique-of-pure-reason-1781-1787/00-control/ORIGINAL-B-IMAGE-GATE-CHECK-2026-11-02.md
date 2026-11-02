# 2026-11-02｜1787第二版原印证据门：错版链接排除、来源等级与PR状态实核

**范围**：D65之后针对性核验，不是D66或哲学重复研究。研究使用康德 AA 德文学术转录已经在D55–65完成；本轮仅要求1787 **原印第二版**目视实证与主代理可执行的验收准则。本轮不触发Actions/CI、不重命名/合并分支。

## 1. 新发现：标注“第二版原本”的公共链接事实上指向1790年第三版

日本语维基《純粋理性批判》外部链接编号232把 `https://doi.org/10.3931/e-rara-24939` 描述为“Critik der reinen Vernunft（第２版原本）”。但直接查看其**目的地所属图书馆** ETH Zürich e-rara馆藏元数据 `https://www.e-rara.ch/zut/content/titleinfo/7834525`，可明确读到：

- 书名：`Critic der reinen Vernunft`，出版地Riga、Hartknoch；
- **出版年1790**；
- **版本 `Dritte unveränderte Auflage`，即第三次未改印版**；
- 馆藏：ETH-Bibliothek Zürich，**Rar 6368**；DOI正是10.3931/e-rara-24939。

因此这是真实的**1790年原始第三版**馆藏影印，但不是要求的**1787年第二版原始正文**。无论词句与1787几乎相同、页数同为XLIV+884、外部页面把它标作第二版，**都不可用来升级目标第二版原印视觉验收状态**。正确处理是以馆藏的出版年及版本声明优先于百科网页链接标签。来源KCPR-149/150。

## 2. 其他看似可用却不可代替的原印扫描

- Commons/BSB `IA_00073694bsb`：馆目录明确1781 Riga原始第一版，BSB **Rar.1473**，可供A版实印核对，但非1787 B。
- Commons/BSB `IA_10043577bsb`：馆目录明确**1791**年Frankfurt/Leipzig，非1787。
- Commons/BSB `IA_10044876bsb`：馆目录明确**1794**年Frankfurt/Leipzig，非1787。
- Google Books 2016 BoD `yaz1CwAAQBAJ`：现代排字、依据B本文本，虽然标题有“Zweite Auflage von 1787”，**并非1787原印页视觉证据**。
- 古书网站1787年书籍照片可核**当版题名页**，却没有从中读取 B74/B156/B275/B279/B291目标正文页。1787标题页亦不能替代第二版正文印页。
- 1904以后 Akademie-Ausgabe III Bonn/Korpora文本可以支持精确德文行号校读，但绝不能以其现代重排字形验证1787原印字体、排版、页内断行与校勘。

本轮 Wikimedia PDF只读取**文件页面的馆藏描述元数据**，没有下载/分析其PDF内页，亦没有借来源属于公共领域这一事实来声称原印目视。

## 3. 确认仍有效的唯一原印第二版指定馆藏

BBAW Kant-Edition官方页面 `https://kant.bbaw.de/de/abt-i/die-drei-kritiken` 确认：

- 1787年Riga Hartknoch第二版，**XLIV + 884页**，大学图书馆**Freie Universität Berlin G 18 <2>**；
- 对该确切馆藏确实制作了数字照片；
- 入口 `https://digilib.bbaw.de/digilib/jquery/digicat.html?fn=silo10/KANT/CrvB_1787/` 目前在文本网页工具中无法可靠读取，要求JavaScript，未能返回带可目视排版的B目标正文页；
- 新Kant Digital编辑网站与 Digicat原印图片集合是两个不同访问目标，不应当成同一个已验证正文页访问凭证。

**本轮有效新增的1787 B原印正文页目视数量：0。** 已确认**官方馆藏**存在及**数字影像集合**存在，与实际目视 B页内容属于不同证据门。尚未取得 B74、B156、B275、B279、B291的可信原印扫描对应页并逐字验对。

## 4. 附加真实GitHub合并状态检查

先前D65后补充审计记录了 main 比研究分支新增两次提交，`compare_commits`显示：其触及的唯一文件是 `books/le-bon-1895/00-control/TODO.md`，而PR #40修改的151文件全位于 `books/kant-critique-of-pure-reason-1781-1787/`。二者**路径无重合**，不能从此前 `mergeable=false`直接认定实际内容冲突。

2026-11-02本轮初次读取 GitHub PR API 在当时head `7b66513e8f242378e16d1a527fcd47e71b14a800` 报告 `mergeable=true`、`open`、`draft=true`。这与早前false形成有意义的动态状态差别，说明**API合并可能性的显示不能直接当作永久的冲突结论**。它也不是学术验收合格、许可自动合并或CI通过；新增本文件后需以**最新head再检查**，不能沿用当时快照。

## 5. 主代理验收门：下一步仅能从真实新证据开启

| 门槛 | 本轮事实等级 | 验收判定 |
|---|---|---|
| 原1787 B版馆藏和官方数字化照片存在 | BBAW官方书目直接确认 | `CATALOGUE_CONFIRMED` |
| 1787 B74/B156/B275/B279/B291 原印正文图实际目视 | 没有任何指定正文图被成功打开和阅读 | `BLOCKED_PRINT_IMAGE` |
| 1790第三版和1781/1791/1794异本来源身份 | 官方和馆藏元数据明确 | `EXCLUDED_AS_B1787` |
| D62术语异指：B前言的外在直观实在性 vs B291范畴客观实在性 | AA III023、III200一手德文转录 | `TEXT_CORRECTION_ALREADY_IN_MASTER_REVIEW` |
| PR分支结构隔离 | 已获真实compare输出；最新head需每轮复读 | `PATHS_DISJOINT_AT_AUDIT_TIME` |
| 哲学非循环证明和独立盲审 | 本轮无新的独立学术意见或原印图片 | `OPEN / MASTER_REVIEW_REQUIRED` |

要宣称`B_ORIGINAL_BODY_VISUALLY_READ`必须同时保存：**来源馆藏明确1787第二版**、目标正文**印页编号Bxx**、能直接看到字形的真实页图URL/馆藏索引、逐字核读结果与学术转录差异；缺一标`BLOCKED`。**不能再把1790 “第三未改印版”当作1787本，哪怕句子相同。**

本文件不是在后台委托主代理执行；研究稿已可直接用于下一位接手者做一次性验收决策。禁止 GitHub Actions/CI；PR保持Draft直至各类证据与主代理审阅完成。

## 可直接验证的目录与误标链

1. BBAW 1787官方书目：https://kant.bbaw.de/de/abt-i/die-drei-kritiken
2. 原印B Digicat入口：https://digilib.bbaw.de/digilib/jquery/digicat.html?fn=silo10/KANT/CrvB_1787/
3. 日本语维基外部链接说明：https://ja.wikipedia.org/wiki/%E7%B4%94%E7%B2%8B%E7%90%86%E6%80%A7%E6%89%B9%E5%88%A4
4. 1790第三版 ETH 权威馆目录：https://www.e-rara.ch/zut/content/titleinfo/7834525
5. 1781 影印BSB：https://commons.wikimedia.org/wiki/File:Critik_der_reinen_Vernunft_(IA_00073694bsb).pdf
6. 1791 影印BSB：https://commons.wikimedia.org/wiki/File:Critik_der_reinen_Vernunft_(IA_10043577bsb).pdf
7. 1794 影印BSB：https://commons.wikimedia.org/wiki/File:Critik_der_reinen_Vernunft_(IA_10044876bsb).pdf
8. 现代文本控制：https://books.google.com/books?id=yaz1CwAAQBAJ
