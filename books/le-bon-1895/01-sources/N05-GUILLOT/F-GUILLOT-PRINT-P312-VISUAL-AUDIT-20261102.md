# F 关键证据突破：Guillot 六组数字与 tableau XIX 在原印 **312** 页，而非误标的314页

> 核验日期：2026-11-02；任务 F（N05 Guillot 引证链）。本轮**确实打开1890年出版信息的Gallica/BnF原书影印选章PDF的图像**，逐行目视定位；此前本库多份记录称“Guillot印页314仅OCR”，已经被**更高等级原印影像**纠正。这份证据**只解决Guillot本人原文写了什么及准确印页**，不因此冒称Réville或官方tableau XIX原表已见。

## 一、来源与直接页图路径

- 公共学术站点“Enfants en justice”存档的 **Gallica/BnF《Paris qui souffre》原书选章影印**（含现代站点引文封面、Gallica说明、原书章节11 *Les Enfants* 印页310–340）：[选章PDF](https://enfantsenjustice.fr/IMG/pdf/les_enfants_et_la_prison_a_paris_a_guillot_1889_-2.pdf)。
- **真正已经目视**：PDF零基页 **3**（原印310章节起始），零基页 **4**（原印311），零基页 **5**（清晰印刷页码 **312**，下半部分含全部目标统计和“tableau XIX”），零基页 **6**（整页插画），零基页 **7**（背透字迹、正面几乎空白），零基页 **8**（清晰印刷页码 **315**，承接312页最后一句）。[印页312直达 PDF 第6页（1-based）](https://enfantsenjustice.fr/IMG/pdf/les_enfants_et_la_prison_a_paris_a_guillot_1889_-2.pdf#page=6)；[印页315直达 PDF 第9页（1-based）](https://enfantsenjustice.fr/IMG/pdf/les_enfants_et_la_prison_a_paris_a_guillot_1889_-2.pdf#page=9)。
- PDF封面/二级引文标成“Dentu **1889**，499p，章节 IX”，但PDF Gallica题签实际标“Guillot 1890”，原书影印章节页首为 **CHAPITRE XI**。**这是二级书目元数据互相不一致**，不能根据选章封面反推原书真实扉页年份/章节编号；另旧N05已独立保存1890 E.Dentu实物扉页信息。本轮页图结论限定这份影印材料的纸本**印页312/315**，不声称独立目视了整册扉页，亦不擅自解决1889/1890的刊记差异。

## 二、原印312页可直接核查的原文语义

原书确实用 `Ainsi, dans la dernière statistique (tableau XIX)` 引入数字，说明这是“按所被追诉的行为性质分类的 **accusés** 的受教育程度”，随后说 `entre autres constatations`，即只是**六项选录例子**，并非完整统计表或全体罪犯总体。

| Guillot p312 原文选录类别 | 不识字列（原文类别） | 识字及较高教育列（与其对照） |
|---|---:|---:|
| assassinats | 73 | 218 |
| parricides | 5 | 14 |
| infanticides | 67 | 113 |
| attentats aux mœurs | 214 | 610 |
| avortements | 15 | 56 |
| vols qualifiés | 411 | 1216 |
| **六项机械合计，非书中单独印出的合计** | **785** | **2227** |

**页图目视已确认**六项全部12个数字、类别及原印页码312；旧[NUMERIC-CHECKS.json](NUMERIC-CHECKS.json)中原先标为“p314 OCR”的数字内容**恰好与本次核图相符**，因此数字不需重算或篡改；**必须更改的是页位和影像证据等级**。原图中没有整幅“tableau XIX”的表格，只有作者对一张“最近统计”表XIX的明确**文字引用**；该表的机构、年份、原本、栏目口径仍然未知。

- 页312结尾是对统计报表立场的转述：`Bien que le rapport exprime cette idée que la brutalité accom-`，它被夹在插图与空白扫描页之后，**续在原印315页开头**（后者从 `pagne souvent l'ignorance` 接续）。所以之前扫描成员0341“空白”并**不能证明缺失了p314关键统计文字**；目标统计文字**事实上在p312**。
- 页315可见Guillot自己的更强论述，如识字与暴力犯罪不互斥，以及引用Henri Joly《La France criminelle》；但本次只核这两处附近的实际文字，不将Guillot的断言当作统计因果识别已成功。

## 三、这改变了哪条证据边？哪些还不能升级？

| 关系或节点 | 旧状态 | 目前可证的新状态 |
|---|---|---|
| G01 Guillot本人作品 | 扉页/p315有图；“**p314** OCR仅文字” | **原印p312六行数字/accusés/tableau XIX均直接图像见证**；p315也有连续原页图 |
| **G01 → TABLE** | OCR声称“tableau XIX”，未见该书该句原印 | **直接核实Guillot p312确实指名“tableau XIX”**；但**TABLE所指官方报告的书目身份及表格原本仍未取得** |
| G02 Dupuy→G01 | Dupuy1890原页历史见685/2227？ | **历史见785/2227，现可用G01 p312数字做跨原件印页对照**。这是统计数列一致，不能因此虚称Dupuy亲自看过G01同一纸本 |
| G03 Réville | 仅书目精确定位1890 Revue bleue 520–527 | **仍未目视原印520–527八页**；不能用Dupuy引述当Réville亲笔 |
| LB Le Bon→G01/TABLE | Le Bon点名Guillot却未给书名、p312或表号 | **直接转引链接依然未证**；不能因为785/2227和3000/1000近似便把它们写成确定出处 |

本轮查阅[Criminocorpus Réville书目](https://criminocorpus.org/fr/bibliographie/ouvrages/88944/)仍仅证明1890年相关原期文章pp520–527位置；另已确认Gallica扫描源对应[《La Revue bleue》1890总卷45 DjVu](https://commons.wikimedia.org/wiki/File:La_Revue_bleue,_tome_45,_1890.djvu)，但**未成功在浏览器中目视Réville原印520–527内容**。不得说“已核原文反驳”或“引文闭环”。

## 四、版本差异、研究留痕及验收

- 选章PDF第一屏由现代编者错误/不一致地引用为“1889、章节IX”，而影印原页目录是章节XI、Gallica题签1890；**先记录冲突，留待真实扉页与另版逐对**，不以网站文件名里的1889硬覆盖原书元数据。
- **本轮已达的验证标准**：Guillot目标12数字、六类别、统计对象“accusés”、明示表XIX的引用、真实印页312、与315页断行续接，全部可在可访问PDF页图人工复核。这是有效的F任务**实物原始页交付**，不是“又找一处馆藏目录”。
- **仍缺**：1890 Réville原刊8页全文实见、tableau XIX官方统计原表年份与真实页面、Le Bon 227/552/133来源、Guillot与Le Bon直接数字引用链。
- 历史旧文件中的“p314仅OCR”保留研究过程，但须在页首显著标记**已被本新一手证据取代**，免得后续Agent误复用。G01→TABLE的“提及关系”可升级，但**TABLE节点本身仍是未核**；单独制作带来源页的新网络数据，不静默改冻结原网。作者自检，非第二名Agent独立审稿。
- **操作边界**：未上传PDF二进制，不捏造本地SHA256；归档的是明确可访问的原图PDF、目标页坐标及逐字核对结果。GitHub Actions/CI 未创建、启用、触发或运行。
