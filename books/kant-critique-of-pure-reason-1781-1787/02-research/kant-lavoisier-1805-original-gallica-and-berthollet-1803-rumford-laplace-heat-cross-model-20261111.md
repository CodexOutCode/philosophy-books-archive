# 1805《Mémoires de chimie》原始数字本终于锁定：1803 Berthollet对摩擦热反论和Laplace气体热学两则注释

**2026-11-11｜作者侧非盲新研究 R28｜位置：隔离研究分支`research/issue73-nonblind-source-audit-20261105`。** 接续本分支：
- `kant-berthollet-1803-original-seguin-citations-beretta-2001-documents-lavoisier-1805-20261111.md`
- `kant-lavoisier-laplace-1784-gas-specific-heat-1793-manuscript-1803-1805-proof-history-20261111.md`
- `kant-lavoisier-laplace-1783-1784-1789-heat-memoir-blank-control-numeric-variant-20261111.md`。
本轮原计划核`BERTHOLLET1803_V1_P151`、`LAVOISIER1805_V1_P136_137`、顺手检1783/1784/1789铁皮数据；**前两组原印图片因馆藏浏览访问问题没有目视，数值差异仍为OPEN**。本轮的新增价值是找到可引用的**1805年原始两卷数字化副本**和一条以1803第一卷为中心、此前研究遗漏的**Rumford热摩擦反论—Laplace压力温度理论**原始史料路线。严禁将书目或后世专家引用当作本代理已目视原页。

## 1. 真正新取得的1805初版**官方**数字实物识别：不再只用1862年《Œuvres》代替

**法国国家图书馆BnF原始遗著目录** `ark:/12148/cb30756760v`：
https://catalogue.bnf.fr/ark:/12148/cb30756760v 。

目录详细给`Mémoires de chimie`，`[s.l.] [s.n.] [s.d.]`、`2 vol. ([II]-416, 413 p.)`，注明Mme Lavoisier编辑、第一卷不完整，并指定两个独立数字副本：
- 第一卷**NUMM-1051310**，Gallica真实数字对象 `bpt6k10513108`，https://gallica.bnf.fr/ark:/12148/bpt6k10513108 ；
- 第二卷**NUMM-1051314**，真实数字对象 `bpt6k1051314x`，https://gallica.bnf.fr/ark:/12148/bpt6k1051314x 。
这些是**1805左右遗著原有编排**的官藏数字本，适合核第一卷**印页136—137**及第一卷封题、印张缺漏和卷II p309；它们不是1862年重新编辑的文本。**Web打开Gallica返回403**，试验单页 f145/f147、IIIF manifest亦无法检索，因此当前证据严格为`1805_ORIGINAL_BNF_COPIES_IDENTIFIED / TARGET_FACSIMILE_ACCESS_DENIED`。

**另一卷不是“1805原版”**：BnF`ark:/12148/cb390381500`对**1862—1893六卷《Œuvres de Lavoisier》**的目录：https://catalogue.bnf.fr/ark:/12148/cb390381500 ，其中卷II是**NUMM-86267**，可在Gallica内查：
https://gallica.bnf.fr/ark:/12148/bpt6k86267 （此URL末尾作为可尝试入口，但没有本轮web实际验证，**不要用作已访问证据链接**）；更可靠为上面的BnF正式目录数字卷链接。另有Google Books完整卷II1862目录 https://books.google.com/books?id=wARAAAAAcAAJ 及 https://books.google.com/books?id=qbc-AAAAcAAJ ，明确将1805第一卷**pp121—147**的《Mémoire contenant les expériences faites sur la chaleur pendant l’hiver de 1783 à 1784》另排到1862《Œuvres》第二卷**pp724—738**。页码不能简单线性加相同偏移，每版的开头、注释和字号都可能改变。

**第三份独立实物馆藏**：美国National Library of Medicine记录约1805两卷 https://www.ncbi.nlm.nih.gov/nlmcatalog/352598 ，与BnF相互独立确认遗著实体存在，但不是对数字值校订的第二票。

**当前可做和不能做**：
- 已做到`COPY_LINKING / FIRST_EDITION_VS_LATER_REPRINT`、`OBJECT_ARKS_VERIFIED`；
- 未做到`1805_P136_P137_AUTHOR_NUMERIC_TABLE_VISUALLY_READ`、`1862_P732? exact parallel page`；
- 没有`0.65`的原版计量单位、对水/固体参照、气体压力/进出温差、流量与气体纯度的亲核证据，故不得直接与1803OCR候选`0,60`比较是否超过仪器误差；
- 如有下轮能访问Gallica，需要先验证卷一序页对应第136/137号原印在哪两幅扫描，再渲染图片；绝不假设PDF scan index = print p136+10。

## 2. 1803 Berthollet又有**一份独立的完整原印数字副本**，不只ETH e-rara的结构PDF

**先前已完成的原印目视状态（不可覆盖）**：ETH Zürich *Essai de statique chimique* 1803，卷I**p153**、卷II**pp25,37**，已通过e-rara小章PDF截图核Seguin引注；卷I**p151只数字OCR**，截图反复超时。上次仓库文件`kant-berthollet-1803-original-seguin-citations-beretta-2001-documents-lavoisier-1805-20261111.md`记完整。

**本轮新增真正的独立印本**：多伦多大学Fisher藏1803年Berthollet第一卷，Internet Archive识别符`essaidestatiquec01bert`，现有Wikimedia Commons提供其**560页、25.97MB**完整原始扫描：
https://commons.wikimedia.org/wiki/File:Essai_de_statique_chimique_(IA_essaidestatiquec01bert).pdf ，备选Internet Archive数字书 https://archive.org/details/essaidestatiquec01bert ，完整源 https://archive.org/download/essaidestatiquec01bert/essaidestatiquec01bert.pdf 。
- 初刊1803巴黎Firmin Didot，仍是第一卷（不是未来多卷重排）；Commons标记2026-10-17上传，源实际2024数字化；
- web点击25.97MB完整PDF失败，错误`400 Content length too large`，container下载/直连也失败；因此**没有视觉目视多伦多本p151、p245—250、p522—523的目标页**；
- 其真正价值是**新增加另一图像提供者**：如果ETH数字断点限制仍在，可从Commons每页缩略图/IA书本页面查询目标印页，以实现两家机构对照；本轮仅为`ALTERNATIVE_ORIGINAL_COPY_DIGITIZATION_CONFIRMED`，不得写`PRIMARY_NUMERIC_VERIFIED`。

## 3. “18世纪热学史”新横轴：Berthollet1803在同一本书参与了Rumford炮筒钻削争论

**可公开完整阅读且已用Web PDF screenshot目视现代学术印页422**：
Robert Fox, `What was ‘crucial’ about Rumford’s experiments on the nature of heat?`, 意大利 *Memorie di Scienze Fisiche e Naturali* (2005) pp415—425，PDF
https://media.accademiaxl.it/memorie/S5-VXXIX-P1-2-2005/Fox415-425.pdf 。

- Rumford**1798**钻制黄铜炮筒，摩擦不断生热；将铜屑和原黄铜比热相等当作关键反证，认为如果热从金属内储热提取，比热本应下降，因此他倾向将热解释为**运动**。两步应分开：`CONTINUED_HEAT_REPORTED`和`MATERIAL_THEORY_DISPROVED`不是同义。
- Fox2005印页**422脚注22**直接指向**Berthollet1803第一卷pp247—250**的具体反驳：即使钻削压缩金属时比热**暂时**降低，事后释压重新膨胀也可能使碎屑比热**恢复**原先状态。因而测量**钻削后的**比热相等，不能证明**钻削发生时**比热没有下降。
- 这一说法属于Berthollet对Rumford论证的**竞争反模型**，原1803 pp247—250仍未目视，现阶段`BERTHOLLET_ORIGINAL_ARGUMENT_REPORTED_BY_FOX2005_VISUAL`，**不是**`BERTHOLLET1803_P247_250_DIRECT`。
- 再反过来，`TEMPORARY_SPECIFIC_HEAT_CHANGE_POSSIBLE`≠`TEMPORARY_CHANGE_ACTUALLY_MEASURED`。Berthollet只是表明Rumford所作观察**不足以唯一识别热的本体论**，它没有独立证成热素是一种称重的物质。
- Fox作为2005历史学家提出**并不存在当时人人同意的“唯一热素理论”**：Lavoisier的热素观、Boerhaave系微细流体运动说、单纯物质微粒振动说并存，Rumford在一部分特殊前提下攻击单一版本，不等于一个实验推翻所有竞争模型。Fox讲述这条历史的学术评价**可与其他学者竞争**，但Berthollet引原印的页码是可验的。

**可迁移的明确因果结构**：
`MEASURED_AFTER_EXPERIMENT` ≠ `ALL_TRANSIENT_STATES_KNOWN`；
`SAME_POSTSTATE_SPECIFIC_HEAT`与`DURING_EXPERIMENT_COMPRESSION_CHANGE`可以同时成立；
`MODEL_NOT_EXCLUDED`≠`MODEL_TRUE`；
`SINGLE_CRUCIAL_EXPERIMENT`仅在各竞争机制事先给出真正不同的**可观测**预测时成立。

这不是只围绕1779/1789热素再讲人物，而是直接检验前轮在1783呼吸和1789量热器发现的`BLANK / ERROR_CORRECTION / OBSERVABLE_STATE`框架能否控制更强的竞争理论。

## 4. 同一本1803 Berthollet还含Laplace**亲自署名/贡献的两则气体热学注释**，有精确原印页码

**重要新史学书目证据**：
`Complete Dictionary of Scientific Biography`，`Pierre-Simon Laplace`词条学术文献表，在`[1803c]`列：
> `Two notes on the relation of pressure to temperature among the molecules of an enclosed gas, contributed to Claude-Louis Berthollet, Essai de statique chimique, 2 vols. (1803), I, 245–247, n.5; I, 522–523, n.18; OC, XIV, 329–332.`

可核页码原文来自 https://mathshistory.st-andrews.ac.uk/DSB/Laplace.pdf ，本轮通过PDF文本直接读到完整书目，且通过web screenshot目视其正文其他页，但**1803一手第245—247/522—523并未目视**。这里不是Berthollet借用了Laplace的名字，而是专业文献把两项法文正文确认为**Laplace在1803专门交给Berthollet的技术注释**。

**比“1803文献提过 Laplace”更强的方法转折：**
- 1783 Laplace/Lavoisier共同建立冰量热器、围绕可测融冰研究热量；
- 1803 Laplace 在Berthollet书内直接讨论封闭气体的**压强—温度—微粒作用**，不再限于融冰计量；
- 1895年物理史文献Pierre Duhem`Les Théories de la chaleur`还指出这些思想与气体迅速压缩/膨胀、声速理论后来发展的关系：https://fr.wikisource.org/wiki/Les_Th%C3%A9ories_de_la_chaleur/01 ；这是**1895历史回溯**，不是1803原论文独立证明现代声速公式在当年已经完善。
- 因而1803卷I**pp245—250**其实形成了一个**物理史论证交叉点**：Laplace注释讨论气体热力学，Berthollet紧接着回应Rumford炮筒摩擦热（Fox2005指247—250）；可研究两个论证**是否同一段直接逻辑连续**。但现在只知道页码相邻，**不能假装已经读过相邻段**或编造“Laplace亲口回应Rumford”的同段对话。须等1803原印pp245—250实见。

**可复核定位**：
- 1803 Berthollet第一卷p245—247，note5：Laplace气体热学第一段；
- 同卷p247—250：Fox2005所指Berthollet对Rumford的反模型；
- 同卷p522—523，note18：Laplace气体热学补充；
- 1860年代《Œuvres complètes de Laplace》卷XIV pp329—332可作后期重印对照（书目可信但未经本轮实读）；
- 1803 Berthollet第一卷p151仍是氧性气体比热`0,60`候选OCR，未实页。

这构成下一轮一个**可结案的小包**：优先拿1803 p245—250原印图和文，结合Fox原文判断模型与测量时序；再查1803 p522—523与Laplace全集重印是否有异文。它不应无限扩大为19世纪全部声学史。

## 5. 数字待校：不偷换数值、单位和实验

| 对照 | 当前实际证据 | 保留的未证主张 |
|---|---|---|
| Berthollet1803 volI p151 `0,60` | 前轮e-rara历史OCR候选，页面截图超时；本轮新找到Toronto同版独立扫描、打不开 | 其原版字形是否真`0,60`以及单位、是否与1805同批实验 |
| Lavoisier遗著约1805 volI pp136—137 `0.65` | Morris1972专业论文注83引，**BnF NUMM-1051310 原始数字化实物已识别**但页面访问403 | 1784年2月气体比热具体计算、基准/校正，及两数是否真异文 |
| 1783/84/89铁皮`0.109985/0.110770` | 19世纪Laplace论文重印转录 vs 1789法文作者数字转录，输入质量7.7070319/温差78/融冰1.109795，算式指向0.11076747 | 1783、1784原版和1789初版印页没并排目视，不能认定历史作者算错或最终校改 |

**三个维度必须先验清楚**：`NUMERIC_GLYPH`、`PHYSICAL_QUANTITY_AND_UNIT`、`PROTOCOL/CONDITIONS`。近似小数即使相差8%左右（0.60 vs 0.65）也不能默认是同一气体同一归一化方法或同一次实验的版本校订；也不能因为1780年代仪器约1/40精度声称“这差别必在仪器误差内”。

## 6. 完成、未完成、下一轮、隔离

**本轮真正达成**：
1. 找到约1805原始遗著在BnF的**两卷完整数字实物**与确切Gallica ARKs，替代过去只用1862重编作为唯一可寻史料；但**直接视觉仍BLOCKED**。
2. 发现Berthollet1803**多伦多大学另一完整原版图**，保留替代e-rara单章图路径；25.97MB原PDF及镜像仍无法本轮取图。
3. 实读+Web PDF截图目视Fox2005第422页，得到原始Berthollet1803**pp247—250**的具体Rumford竞争反模型，而且分清对方模型“可行”不等于“真实”。
4. 查出同卷Laplace **I pp245—247 注5 / pp522—523 注18**的精确史书引文，并建立`CALORIMETRY_1783→GAS_COMPRESSION_HEAT_1803→HISTORICAL_SOUND_THEORY`的可核**论文传播**路径；不声称已实读1803原文。
5. 对前轮核心`0,60 vs 0.65`及铁皮`0.109985 vs 0.110770`维持诚实的`UNRESOLVED`，不伪造结果，不借新的理论支线掩盖失败页面。

**下轮精确最短路径（有价值且有限）**：
- 官方BnF `NUMM-1051310/bpt6k10513108`一卷印页136—137图；Berthollet1803多伦多/e-rara原版印页151图；
- 若图依旧不可达，先拿Berthollet1803**p245—250与p522—523**，现代Fox2005、Laplace词典已给明确对照坐标；或取Laplace19世纪全集卷XIV pp329—332。
- 取Séguin汇编卷II p309验证1803 Berthollet卷II p25脚注所引是哪篇实验。
- 1783/1784/1789铁皮数据原始印页、Chérubin1679 p343+、1777 Gobet p215、Guyton1778 III p177等保持独立OPEN；若无新的实际页证，不要再说“研究已完成校勘”。

**工程限制**：本专题只在`research/issue73-nonblind-source-audit-20261105`，非盲作者分析不写入Issue#73审稿输入；PR#66继续Draft仅同步FLOW/HANDOFF/ACCEPTANCE简要新规则，不合并非盲正文；K127暂停；GitHub Actions/CI额度已用尽，禁创建、启用、触发和运行。

## 引用资料

1. BnF原始1805遗著目录（两个数字卷对象）：https://catalogue.bnf.fr/ark:/12148/cb30756760v ；第一卷 https://gallica.bnf.fr/ark:/12148/bpt6k10513108 ，第二卷 https://gallica.bnf.fr/ark:/12148/bpt6k1051314x （页面403，非已阅图）。
2. BnF1862–1893《Œuvres》目录及卷II数字卷：http://catalogue.bnf.fr/ark:/12148/cb390381500 。
3. Morris1972原始1805 p136—137引证：https://www.cambridge.org/core/journ/british-journal-for-the-history-of-science/article/abs/lavoisier-and-the-caloric-theory/F37091B910E43FF7D61373A2EE2EAFE3 （**此路径拼写需优先使用下方正确值**：https://www.cambridge.org/core/journals/british-journal-for-the-history-of-science/article/abs/lavoisier-and-the-caloric-theory/F37091B910E43FF7D61373A2EE2EAFE3）。
4. Berthollet1803 ETH第一卷 https://doi.org/10.3931/e-rara-20614 ，多伦多原版完整扫描 https://commons.wikimedia.org/wiki/File:Essai_de_statique_chimique_(IA_essaidestatiquec01bert).pdf 。
5. Laplace Dictionary全文PDF：https://mathshistory.st-andrews.ac.uk/DSB/Laplace.pdf ，历史书目`[1803c]`，p245—247 & p522—523。
6. Robert Fox2005原版学术论文，印页422实际视觉：https://media.accademiaxl.it/memorie/S5-VXXIX-P1-2-2005/Fox415-425.pdf 。
7. Pierre Duhem1895历史学术回顾：https://fr.wikisource.org/wiki/Les_Th%C3%A9ories_de_la_chaleur/01 。
