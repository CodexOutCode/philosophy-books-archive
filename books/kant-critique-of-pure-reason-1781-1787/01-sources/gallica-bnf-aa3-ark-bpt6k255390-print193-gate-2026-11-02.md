# Gallica/BnF AA III 卷单页影像新入口：ARK bpt6k255390（2026-11-02）

**对象**：Issue #53 次级证据门（纸印 AA III p.193:22 的 `mu` / `muß`），不是1787年作者原印B279的直接核验。本轮不触发 GitHub Actions/CI。

## 本轮确实新增的来源链

1. 加州大学圣迭戈分校哲学系 Clinton Tolley 的 [Kant online texts](https://philosophyfaculty.ucsd.edu/faculty/ctolley/texts/kant.html) 明确在 **Akademie-Ausgabe / Abteilung I / Band III** 条目直接链接法国国家图书馆 Gallica 实物扫描入口，其真实链接目标是 **[Gallica ark:/12148/bpt6k255390](https://gallica.bnf.fr/ark:/12148/bpt6k255390)**。这是继 Commons 1904 PDF、Duquesne/IA可能1911藏本之后，新的**馆藏影像定位线索**，不是第三份已阅读的正文纸面。
2. 法国国家图书馆的[官方Gallica Document API](https://api.bnf.fr/fr/api-document-de-gallica)列有 `/services/Pagination?ark=<ARK>`（查询逐页印页/扫描页关系）与 `/services/OAIRecord?ark=<ARK>`（书目身份）。[官方 Gallica IIIF API](https://api.bnf.fr/fr/api-iiif-de-recuperation-des-images-de-gallica)明确支持 `/iiif/ark:/12148/<ARK>/manifest.json` 和 `/iiif/ark:/12148/<ARK>/f<index>/full/800,/0/native.jpg` 单页影像。
3. 本轮实际尝试 `https://gallica.bnf.fr/iiif/ark:/12148/bpt6k255390/manifest.json`、`https://gallica.bnf.fr/services/Pagination?ark=bpt6k255390` 和试探性 `f200` 图片链接，**当前网页接口全部拒绝访问**；另在机构页面的 Gallica 链接返回403。故仍无纸印 p.193 真图。
4. 同轮尝试 Commons 1904 601页整本PDF，原始文件 11,554,406 B 依然超出网页PDF读取限额；Commons的首页单图可看但高页号直接 URL 返回不可访问。**不能**以旧预览替代纸面第193页，也不能把 `PDF page=193` 当作 `print page=193`。
5. 有2025年二手论文把此 ARK 记为「卷III，1900年」；与 BBAW [Academy III官方出版年份：1904，第二印次1911](https://kant.bbaw.de/de/akademieausgabe/werke) 不吻合。**不得沿用「1900年AA卷III」错误书目信息**，必须以 Gallica 自身书目及真正题名页照片确定 **1904 / 1911 / 后来再印**。目前 Gallica 藏本具体印次标 `PRINT_STATE_UNVERIFIED`。

## 必须遵循的取图顺序

- **元数据先行**：先取 `https://gallica.bnf.fr/services/OAIRecord?ark=bpt6k255390` 和 `https://gallica.bnf.fr/services/Pagination?ark=bpt6k255390`；如果可达，逐条核版次、印页号、扫描序号，不能靠常数偏移。
- **印次题名页**：调 Gallica `/iiif/ark:/12148/bpt6k255390/manifest.json` 读取每张 canvas 的真实 ID、label 与 `images[0].resource.service`，找到题名页、出版年份和第193印页的精确canvas。该具体manifest JSON本轮没有成功读取，**不指定任何 f 序号为已知的193**。
- **逐字核验**：读取印页193的正文第22行及上下文，确保图像尺寸足够、肉眼辨明 `mu` / `muß` / 断字；连同 `ark`、实物印次、实际 `f<index>`、IIIF图URL、对应句、照片证据等级一起登记。
- **必须分层**：就算 Gallica 有1904纸印 `muß`，只可判 **Bonner数字转录相较1904纸面缺字**；仍**不能**据此宣布1787 B279原印同字，后者须另一独立图证。

## 文本校勘问题保持原貌

Bonner/Korpora [AA III p193](https://www.korpora.org/kant/aa03/193.html) 第22行数字网页为 `Ob diese oder jene vermeinte Erfahrung nicht bloße Einbildung sei, mu`；同页第32行完整显示 `muß`。来自 [Projekt Gutenberg DE 1990 Meiner 编辑链](https://projekt-gutenberg.org/authors/immanuel-kant/books/immanuel-kant-kritik-der-reinen-vernunft-2-auflage/chapter/65/)的对应句用 `muß`。这是**两条电子编辑传播链的差异**；Gutenberg不构成1787原印的可视字形证明。

## 分级与停止条件

| 门 | 结论 |
|---|---|
| 新增机构全文影像定位 | `GALlica_AAIII_ARK_LOCATED`：UCSD学术来源有直接链接 |
| Gallica实物 1904/1911 印次 | `UNVERIFIED_TITLEPAGE` |
| Gallica纸印 p193, line 22 | `BLOCKED_IMAGE` |
| Commons 1904纸印 p193 | `BLOCKED_IMAGE` |
| 1787 B275–279目标页 | `BLOCKED_IMAGE` |
| 历史 `mu/ muß` 异文判定 | `NOT_ADJUDICATED` |

**本批只增加一个新馆藏入口+官方分页/IIIF取图协议；无目标页图，不升格任何哲学/校勘验收**。PR #55继续Draft，#40及#54不变，Issue #53继续OPEN；不合并，不创建/启用/触发/运行GitHub Actions/CI。
