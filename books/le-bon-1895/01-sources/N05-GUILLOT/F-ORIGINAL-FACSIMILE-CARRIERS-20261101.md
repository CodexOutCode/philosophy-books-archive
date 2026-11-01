# F｜找到两种1890历史扫描载体，但目标印页仍待图像检视

> **【2026-11-02 新原印证据已纠正本篇历史状态】**：本文件过去反复称「Guillot 印页314仅OCR／目标页不可视」，**现已过时**。通过合法可读的 Gallica/BnF 选章原书扫描，直接目视到六组数字及对 `tableau XIX` 的引用实际印于**第312页**（选章PDF零基第5页），且原印315页承接说明；**并非第314页**。见 [新原印逐行核查](F-GUILLOT-PRINT-P312-VISUAL-AUDIT-20261102.md) 及 [有来源等级的新版关系图](SOURCE-NETWORK-F-20261102.json)。下文旧“未见p314”“仅OCR”只是历史查找快照，不再代表当前状态；Réville印页520–527、官方tableau XIX原表及勒庞数值转引仍未核。


> 2026-11-01 按用户要求直接寻找原始页。**只按实际取得的层级汇报**：1890年书与期刊原始扫描载体均找到可定位的数字档案；本环境此次**未看到Guillot原印314或Réville原印520–527的实际页图**，所以不升级SOURCE-NETWORK引证边。E另已在独立PR#43通过1895勒庞扉页＋印页80原印目视，此F不能因此冒称表XIX已解决。

## A. Guillot 原书：完整扫描 PDF 的新开放馆藏载体

- [意大利博洛尼亚文化馆藏公开静态PDF](https://assets.culturabologna.it/9f8e6315-c98c-47e6-97d7-bd5def6ec718-adolphe-guillot-paris-qui-souffre-les-prisons-de-paris-et-les-prisonniers-1890.pdf)，网站URL直接指向 **Adolphe Guillot, Paris qui souffre. Les prisons de Paris et les prisonniers, Paris, E. Dentu, 1890**。
- 2026-11-01本轮可读取该PDF的标题文本及内部若干 OCR 片段（例如原印76–78、342–348），其**扉页文本**写 `ADOLPHE GUILLOT` / `E. DENTU` / `1890`，页段语境也确实属于这部书。**“PDF文本能读到”仅为OCR层，不等于本人已看清图页314**。
- 针对该PDF发出的图像截图请求分别尝试PDF第0、第315、第341零基页，**服务端均返回“Content length is too large: 19853674”**，无法在此环境渲染对应原印页；该PDF页码与原印页码存在前置页差异，**不能将尝试第315/341页等同见到印页314**。
- 优点：这是公开可定位的**另一个书内扫描载体**，不再只有早年IA BookReader错误返回空白的叶341，以及Google Books部分预览；日后有正规PDF浏览器或图书馆机器，即可在该文件中找到**印页314的页码标识**、影印字形、表头、脚注和与印页315的连续性。**目前仍不可断言该PDF的印页314一定无缺页/完整可见。**
- 明确排除同名异书：[1888年《Paris qui souffre: la basse geôle du Grand-Châtelet et les morgues modernes》](https://commons.wikimedia.org/wiki/File:Paris_qui_souffre_-_la_basse_ge%C3%B4le_du_Grand-Ch%C3%A2telet_et_les_morgues_modernes_(IA_b21959171).pdf)有可读原始扫描，但**不是**本项目所需1890年《Les prisons de Paris et les prisonniers》，不可拿1888年同主标题下第314页替代。

## B. Réville原刊：1890年整卷真实影印文件首次找到确切ID

- [Wikimedia Commons《La Revue bleue, tome 45, 1890.djvu》](https://commons.wikimedia.org/wiki/File:La_Revue_bleue,_tome_45,_1890.djvu)，页面可见 **1890年出版、832张扫描叶、约29.54MB、源Gallica ARK `bpt6k2148218`**；[Gallica馆藏原ID](https://gallica.bnf.fr/ark:/12148/bpt6k2148218)。这是具体的**法文原刊影印载体记录**，不再只是Google Books/BNF书目入口。
- 根据[Criminocorpus / Farcy研究书目](https://criminocorpus.org/fr/bibliographie/ouvrages/88944/)，目标Réville《La criminalité et l'instruction. À propos d'un livre récent》在原刊**3e série, t.XIX（总卷45）, 1890-04-26 第17期，印页520–527**；[1890年原期售书](https://www.abebooks.com/magazines-periodicals/REVUE-BLEUE-POLITIQUE-LITTERAIRE-27e-ANNEE/21868969110/bd)进一步支持期号与题名对应。
- Wikisource所能读到的这份DjVu已校对第542与543扫描叶内容属于后面的其它文学文章，**不是Réville**；不能因同一卷的别页被校对就说520–527目标页也校对。具体**扫描叶序号/印页偏移**未独立核证，不能胡乱指定DjVu n530必定就是原印520。
- **此次未见**Réville正文或其具体引用数字；下一步在可显示多页DJVU的正常阅读器中先核卷首/当期封面，再跳到**印页520–527**逐页读8页，不依据图页编号猜真实印页。

## C. 不允许的证据升级与回写条件

| 关系 | 此次确证 | 仍需目标原印页 |
|---|---|---|
| Guillot 1890书目、扉页信息 | **1890 PDF文本层＋馆藏条目可读** | 原印314实际图，核六行的单位、符号、转折与`tableau XIX` |
| Réville文章存在、原刊卷信息 | **原刊影印卷元数据+独立书目定位** | **原印520–527影印逐页目视、摘要数字和论证** |
| Dupuy 1890 p456–457评论 | 历史N05已视图；本文不重做 | 若比Réville必须独立拿到Réville原文，不能倒灌Dupuy句 |
| Le Bon → Guillot p314 / tableau XIX | **仍未闭合** | 直接写明的可核转引链；不能拿785/2227≈3000/1000冒充 |
| 227/552/133百分比 | E已独立核1895勒庞原印，分母**100.000** | 统计数列更早的表源、具体年度/人数定义、作者归责 |

## D. 实际访问与版权

本轮成功打开的是**公开扫描档案的书目/全文OCR入口与元数据**，目标页图像因文件尺寸超出当前截图服务限制而没有成功打开；没有通过代理、绕令牌、伪造页图或宣称已完成章/书全文核读。此文件只是**新增实物扫描载体定位**，不代替已存在的[F-CHAIN-EDGE-RECHECK.md](F-CHAIN-EDGE-RECHECK.md)或[来源图](SOURCE-NETWORK.json)。保留作者自检、出版年、版本、页位、访问失败原因，待可验证图字形再改边。GitHub Actions/CI **未创建、启用、触发、运行**。
