# Issue #73｜沃尔夫1731/1746：运动“定律”与碰撞“规则”的断裂，以及康德对惯性抵抗力模型的定点修正

**日期**：2026-11-09
**研究身份**：NONBLIND_COORDINATOR_HISTORICAL_MECHANICS；不是独立首轮哲学审稿报告，不得给未冻结第一阶段审稿者预读。
**工程约束**：只写在research/issue73-nonblind-source-audit-20261105；PR #66继续Draft，PR #62冻结；不启动K127、不合并、不创建/启用/触发/运行GitHub Actions或CI。

## 一、这一轮真正的新发现与阅读等级

本轮不重复Stan 2013关于第三定律继承莱布尼茨/赫尔曼的既有J4研究，而是**实际定向重读Stan 2009的一篇不同论文，并直接同康德AA IV549–550原文逐行对照**：

1. **Marius Stan, “Kant’s Early Theory of Motion: Metaphysical Dynamics and Relativity,” _The Leibniz Review_ 19 (2009), 29–61**，公开完整论文PDF：https://philarchive.org/archive/STAKET 。本轮实际读取PDF解析文本**印刷pp31–34（沃尔夫模型及“规则/定律”）、pp52–54脚注18–29**，并发起PDF零基p4、p5截图，但截图403。故证据为STAN_2009_FULL_PDF_PARSED_TARGETED / PDF_SCREENSHOT_403；不是“本轮原刊页图已目视”。
2. **康德真正原典的直接逐行德文**：[AA IV536:9–23](https://korpora.org/kant/aa04/536.html)，[IV549:6–19与作者长脚注](https://korpora.org/kant/aa04/549.html)，[IV550:1–39](https://korpora.org/kant/aa04/550.html)。此轮是原著的在线学院版德文文本，不是1786 Hartknoch初印页图校勘。
3. **正式原始典籍已定位，但未看目标节图/拉丁文**：
   - Christian Wolff, _Cosmologia generalis_，1731原著Google Books全视图/馆藏版本：https://books.google.com/books?id=4i1fAAAAcAAJ 。CNR意大利国家研究委员会ILIESI全文哲学文本库还登记了**1737年修订本的128,475词完整文本**（当事著作原著年份标1731）：https://www.iliesi.cnr.it/BD/testi.php 。数据库目录可核，未从检索界面成功获取§§302/303/309/318/346的拉丁正文，因此不能伪称直接读过目标节。
   - Wolff, _Elementa matheseos universae_, Tomus II _Elementa Mechanicae_ 1746版的原书PDF收于Wikimedia Commons：https://commons.wikimedia.org/wiki/File:Christiani_Wolfii_..._Elementa_matheseos_uniuersae_-_tomus_secundus_mechanicam_cum_statica,_hydrostaticam,_aerometriam_atque_hidraulicam_complectitur_(IA_A077240110).pdf 。473页约36.72MB，web直接读取遭大小限制。具体撞击节§§532–540**没有实际逐页目视**；1746是可定位历史版本，不是Stan使用的1748第二版按字逐句校勘。
4. **Stephen Howard, “‘Also setzen alle mechanischen Gesetze die dynamischen voraus’: Kant and his German Predecessors on Dynamical and Mechanical Forces,” _Kant-Studien_ 116(2) (2025), 248–265，DOI:10.1515/kant-2025-2012**：正式/作者目录及ResearchGate **摘要**可读：https://www.researchgate.net/publication/392248975_Also_setzen_alle_mechanischen_Gesetze_die_dynamischen_voraus_Kant_and_his_German_Predecessors_on_Dynamical_and_Mechanical_Forces 。全文未取得，绝不把下述精确§号论证归给已经读过的Howard原文。
5. **补充一条真实18世纪教科书的局部文本**：柏林—勃兰登堡科学院Kant-Digital引述**Erxleben 1772《Anfangsgründe der Naturlehre》§253、257**，原文承认气体弹性真实原因不明、低中压力下密度/施压近似比例在高压力下失效：https://kant-digital.bbaw.de/PhysGeo/separat.qul/erxl_72.htm 。这只证明当时对**特殊经验弹性规律**的测定有限度，绝不能被当作“Erxleben自己已经证明所有作用反作用仅经验有效”。

## 二、沃尔夫的两种文字体裁：哲学定律与数学碰撞规则之间存在依赖差异

依据Stan 2009原文及其脚注对沃尔夫原书的精确定位；在没有1731拉丁目标页前一律标注**SECONDARY_RECONSTRUCTION_WITH_ORIGINAL_SECTION_ANCHORS**：

| 沃尔夫原书位置（经Stan给出） | Stan所重构的角色 | 与“数值等量”的距离 |
|---|---|---|
| _Cosmologia_ §130、§138 | 物体的主动运动力(vis motrix)及被动/惯性抵抗力(vis inertiae)等基础实体属性 | 说明碰撞为什么有实体因果，不直接固定二体量值 |
| _Cosmologia_ §346（另§§341–342） | 运动者先用部分运动力**克服静止者抵抗**；两种内在力互相争执 | 为碰撞给机制图像，尚非普遍牛顿式瞬时作用力的精确量度 |
| _Cosmologia_ §302—303 | 区分运动规则(regulae)和运动定律(leges)；**数学家采用但形而上学家应证明其根据** | 实际的抽象定律与碰撞计算规则有不同推导任务 |
| _Cosmologia_ §309、§318 | 一个原则是惯性，另一个是**反作用与作用相反** | Stan特别提醒§318的“相反”不可直接当成牛顿等大反向F_A=−F_B；其力的量度尚不明 |
| _Elementa Mechanicae_ Ch.XII §§532—540 | 具体非弹性碰撞速度规则的推导；Stan判断实际计算依赖**总动量守恒＋充足理由原则** | 该推导并**未调用**此前所宣布的两条形而上学运动定律作为计算前提，存在“解释依赖”与“数值推导依赖”间的缺口 |

特别注意：Stan在2009文印刷p54、脚注29明说其数学推导的两前提**总动量守恒与充足理由原则**，且把沃尔夫那两条形而上学定律称为在这个数值推导中“没有起到演绎作用”（deductively idle）。这是一条**实际在完整同行论文中读到的具体历史判断**；不是本研究独立逐行核算了原书§§532—540，因此现阶段只能以Stan结论呈现。

**深层意义**：如果解释框架E说“主动者与被动者都存在真实力且彼此对抗”，并不自动得出数值规则N；如果后来计算N时另行输入C=总动量守恒，便不能宣称只靠E独立证明C或者等强互反。这里“本体真实、定性互反、数值推导”分离，是一种**历史上真实出现的证明结构问题**，而不只是我们给康德套上的后现代审计格式。

## 三、最直接的跨作者原典对应：沃尔夫“消耗运动力克服惯性”与康德AA IV550的拒斥

**这一交叉比通常的“牛顿vs莱布尼茨”宏观对照更实质，而且确实含有康德**的直接原文：

- **沃尔夫侧**：Stan 2009印刷p33、注21指向 _Cosmologia_ §346：运动物体为了克服静止者的被动惯性抵抗，先用掉自身运动力的一部分；余下部分推动对方。
- **康德侧**：[AA IV550:27–39](https://korpora.org/kant/aa04/550.html)明确要求从自然科学中**撤销“vis inertiae”作为力的名称**，警告它把惯性定律和真实反作用定律混为一谈，尤其否定“运动者必须先花一部分运动克服静止者的惯性，这部分成为纯损失；余力才使其运动”的图像。
- **同一文的正面替代**：[AA IV549作者长脚注](https://korpora.org/kant/aa04/549.html)说被撞而原先静止的物质不是“仅以静止身份”接收对方运动，而是在弹性/反压关系中**主动对撞击者施加相反方向的真实作用力**。随后[AA IV550:1–25](https://korpora.org/kant/aa04/550.html)将真正传递运动与先存原初排斥力联系，反对“运动或属性像水在两个杯子之间迁移”（accidentia non migrant）。
- **基础说明**：[AA IV536:13–23](https://korpora.org/kant/aa04/536.html)坚持机械的运动传递预设物质原初排斥/吸引。故康德不是只是把沃尔夫的“惯性抵抗力”更名，而是**重排了使真实反作用成为可能的物理原因**：静止者由于原初力也有真实施动资格，不能把运动的部分损耗归给被动惯性消耗。

**证据强度**：两位作者关于“主动者花一部分运动力克服被动惯性”的**论证结构高度相合且立场相反**；但在没有康德本段明确点名Wolff、或其来源/手稿旁注的情况下，最多应记为**强针对性的历史文本对照**，不可断言“康德于1786年正在逐句回应Wolff《Cosmologia》§346”。可说其公开批判命中了沃尔夫式机制的一个核心前提。

**对第三律最强辩护的意义**：这确实提升了康德的动力学D线：他不只是说“相互距离是同一数”，而且让**原来静止者通过真正原初力参与一个共同接触事件**，消除“碰撞者产生单方面运动消耗”的劣势。在二体效应的**因果来源与主动性**层面，比被动 vis inertiae 假设更清楚。

但应防止再次过度推论：从“双方都积极施加真实反向力”到**强度数值必然相等**，仍需要一个具体强度标尺或单一互动定量规则；也不能因为拒斥沃尔夫的模型就说康德已经独立解决了所有碰撞速度计算。**康德Q线尚不能自动PASS**。

## 四、Howard2025对原有“继承”故事的有效补充：并非德国教科书一条直线

Howard 2025 _Kant-Studien_ 摘要**确实**报告：Kant在物理课使用的Eberhard、Erxleben等偏Euler派的教科书，虽有不可透入、碰撞传递、弹性等接近康德的观点，却**未把动力学原初力和机械衍生力按同样方式区分**；要追根溯源反而须回Leibniz与Wolff。Howard的历史结论是：康德在原初/衍生力的**依赖顺序**上回归Leibniz，同时受到Wolff的怀疑论和Euler派教材影响。

这一摘要对本项目的真正用途：不要凭“康德所用物理教科书偏Euler派”就自动宣布他的AA IV536“机械学法则预设动力学法则”完整承袭教科书；相反，需区分**教科书经验现象与方法技术**、**Leibniz–Wolff关于实在力的形而上学奠基诉求**、和**康德对Wolff vis inertiae及动量损耗机制的具体反对**。

**不得扩张**：我们尚未实际读到Howard2025全文，也没有从Eberhard原书逐页核实其“并无原初/衍生”之术语对照。Erxleben §253/257仅提供一条关于经验弹性认识限度的实例，绝非整个Howard论证的独立复核。

## 五、有限而真正可做的下一步：停止同义反例，核原始依赖图

**必要原著核对（只在真能取得直接文本时进行）**：

1. 通过ILIESI-CNR已建立的1737修订本完整电子文本，实际取得Wolff _Cosmologia_ §§302—303、309、318、341—346，逐字检查**“相反”是否又附带数值相等声明**，及“运动力消耗”的原文比较条件。另核1731和1737之间是否有版本异文；**目前没有做这两项，不能虚报**。
2. 从Wikimedia已定位的1746 _Elementa Mechanicae_ PDF或1748另版中提取§§532—540的定量证明，明确在哪一处**先行输入动量守恒**，充足理由原则又在何处被使用。Stan2009的判断强而可信，但要提升为项目独立一手验证，必须能指出真实原文段落及所在页。
3. 若要更进一步，核Gerhardt 1860 _Briefwechsel zwischen Leibniz und Christian Wolff_ p131中Leibniz“vires non transire de corpore in corpus”的通信段。Stan2009引过，但原信本轮未逐字核对。
4. 对照AA IV549–550中康德公开的强批评，而不是另立现代两体数值反例。继续研究的唯一实质目标是：**在拒绝被动惯性消耗、改以双方原初力相互作用之后，康德是否从自己可量测的物质量/速度原则独立获得双方统一量值？**

**阶段性结论**：已有强一手**康德文本**和带原著精确节号的**沃尔夫二手解析**，足以判断“1786康德针对被动惯性抵抗的理论改动”有很高研究价值；仍不足以宣布康德有意逐句反驳§346，或已经无环证明第三定律。该研究属于NONBLIND，只在协调侧保存，首轮审稿需隔离。PR #66继续Draft，Issue #73仍未冻结首轮意见，K127暂停，NO_CI。

**证据等级**：STAN2009_P31_34_P52_54_TEXT_READ_SCREENSHOT403 / WOLFF1731_SEC_ANCHORS_FROM_STAN_NOT_ORIGINAL / WOLFF1737_ILIESI_CNR_DIGITAL_FULLTEXT_CATALOG_ONLY / WOLFF1746_MATH_SCAN_LOCATION_ONLY_36MB / KANT_AA_IV549_550_GERMAN_DIRECT_READ / KANT_VIS_INERTIAE_REJECTION_DIRECT / HOWARD2025_KANT_STUDIEN_ABSTRACT_ONLY / ERXLEBEN1772_BBAW_SELECTED_PARAGRAPHS / NONBLIND_PHASE1_ISOLATION / NO_CI.


---

## 六、2026-11-09｜前移到真正的一手争论：1710–1711莱布尼茨—沃尔夫通信与1738沃尔夫派定义

### 6.1 本轮获得了哪些可以亲读的历史资料？

**研究目标已调整**：原定直接查Wolff《Cosmologia》§318及《Elementa Mechanicae》§§532–540，现已取得一个更早、可直接查看双方真实措辞的材料链。仍然**没有**取得1731的§318、1746/1748的§532–540拉丁文目标内页，所以不能把下面结论写成“完成沃尔夫著作本体一手校勘”。

**一手作者信件（十九世纪印本文字转录，非原笔迹）**：
C. I. Gerhardt (ed.), *Briefwechsel zwischen Leibniz und Christian Wolf*, 1860，公开整本PDF：
https://upload.wikimedia.org/wikipedia/commons/a/ac/Briefwechsel_zwischen_Leibniz_und_Christian_Wolf%3B_aus_den_handschriften_der_Koeniglichen_bibliothek_zu_Hannover_herausgegeben_%28IA_briefwechselzwis00leibiala%29.pdf

本轮使用可解析的PDF文字，**实际读取印刷pp129–132（信LIX—LXI）及139–140（信LXVII）相关上下文**。web截图该PDF由于文件长10.6MB超过当前接口大小限制，无法目视真实内页；文本带OCR混淆如“Reaclionis”，因此短拉丁片段只采可识别的排印语义，不能用来判定手稿标点和书写次序。

**1738年沃尔夫学派 contemporaneous 手册**：Friedrich Christian Baumeister, *Philosophia definitiva*, Wittenberg 1738，DEFINITIONES COSMOLOGICAE, 印刷p177，DCXX–DCXXIV；e-rara PDF目标搜索索引原文：
https://www.e-rara.ch/download/pdf/12739209.pdf
本轮检索到的p177具体拉丁定义可读，但web原PDF打开时站点把链接错误改写到一个仅含“道德哲学定义”的节选（12739202.pdf），**不能说已目视p177原印图片**。证据标记：BAUMEISTER1738_P177_SEARCH_INDEX_TEXT_NOT_PAGE_IMAGE。它是Baumeister本人1738整理的沃尔夫派定义，不是Wolff《Cosmologia》§318原文。

**另一个真正可直接读取的系统文本**：A. G. Baumgarten, *Metaphysica*, §432（直接可读拉丁数字转录）
https://korpora.org/kant/agb-metaphysica/II2.html
将一般上位运动规律（leges）和下位特殊运动规则（regulae motus）区别；§433继续定义机械及机制。这说明区分不是Stan2009凭空发明的术语，但**也不是亲读了Wolff §302–303之后的结论**。

**后代历史转引**：d’Holbach, *Système de la nature*, 1770，第一卷第2章脚注，
https://fr.wikisource.org/wiki/Page:Holbach_-_Syst%C3%A8me_de_la_nature%2C_1770%2C_tome_1.djvu/33
脚注将“作用与反作用相等且相反”引向Georg Bernhard Bilfinger *De Deo, anima et mundo* §218，p241，接着援引“受作用者向施动者反作用”的定义和vis inertiae解释。**Bilfinger原书§218本轮没有直接阅读**；这只能严格记作1770年的**明确引证**，不能把整段视为Bilfinger最初著作已全文核实，更不能说Wolff §318同样用了aequalis。

### 6.2 第一手新发现：Wolff不是被动接收一个运动守恒公式，他自己追问“失去多少、对方获得多少”

Gerhardt编刊信**LX, Wolff an Leibniz, pp129–130, 落款1710年12月31日**：Wolff询问本源力如何在物质数量不变时经由碰撞改变；特别将碰撞看作一个体失去的运动力正好由另一体获得的转换规则，怀疑这就像某种实体从一份物质流入另一份一样荒谬。随后他尝试从“完整效果应等于完整原因”公理估算活力，提出同质量、倍速物体的作用度量问题。

**这是真正的新历史事实**：原来只通过Stan的论文间接说“沃尔夫混淆机械规则和形而上学原理”，现在作者1710年的信显示他**本人把碰撞中的量值转移以及活力测定作为尚待解释的难题**。不能以其疑问语气误记为已经证明自己的一套成熟碰撞律。

**信LXI, Leibniz an Wolff, 印刷pp130–132**回应：

- 莱布尼茨清楚否定“力从一物体搬到另一物体”：**vires non transire de corpore in corpus**（p131，译意：力不在物体之间直接转移）。物体已经具有自己表现出来的力；碰撞改变表达方式，并非发生实体搬运。
- 对原先静止球的碰撞，他用其固有**弹性能力**解释响应，且说明可从看不见的内部运动理解它。这同康德1786 AA IV549–550拒绝运动像水转移的说法有很强文本关联；但不能由这条相似性**反推出康德直接读过LXI信原稿**。
- 莱布尼茨随即追问Wolff用速度/行程估计力的计算：若把运动的作用按速度或冲量度量，必须说明比较的**时间范围**及为什么可用走过的空间替代时间；“原因和效果相等”这类形而上学口号不足以免除物理量的测量条件。它对本项目S（因果结构）到Q（量值等同）的区分是**一手历史依据**。

**信LXVII, Leibniz an Wolff, pp139–140，信序在1711年书信中**：谈到派生力与反作用时，莱布尼茨说反作用方向同外来施动者相反、反作用固有于受撞体，但其程度在碰撞压缩、弹性恢复的具体过程中获得规定。他明确以“Reactio ... in se indefinita”说明尚未被这一抽象能力自身量化；实际发生的物理碰撞规定其表现程度。

**禁止过读**：
1. “in se indefinita”意为**在抽象、未被具体情况决定时数值未定**，不是公开断言真实碰撞里两向作用一定不相等，也不意味着莱布尼茨已经反对牛顿第三律；
2. 莱布尼茨还保留Monad/Entelechia层的预定和谐，不能把他的“每物体自己有力”直接当作康德1786现象物质的真实相互因果模型，必须区别**单子层本体解释**和**可经验的物体碰撞层**；
3. 正因为Leibniz要求运动力强度另有时间、碰撞过程和弹性量度，不能把这封信自动视作他已在现代意义上独立证明了所有作用—反作用力值相等。

### 6.3 当代归属检验：定义中的“方向相反”与“量值相等”必须分开查

**Baumeister 1738 p177** 的相邻定义给出异常精确的历史对照：

- **DCXX**：运动规则是物体碰撞时运动力改变所遵循的特定规则。
- **DCXXI**：运动定律是运动规则的一般原则；说明了两种理论层级，**但不负责自动推出某个计算公式**。
- **DCXXII**：Reactio 是受作用者对施动者的作用，以牵绳拉石头、石头反向牵引人为例。这解释了**真实双向作用**的关系。
- **DCXXIII**：反作用在方向上与另一体作用相反（原文写 per contrariam directionem）；只凭这一句没有“aequalis”，**不可宣称该定义自身已证明数值等量**。
- **DCXXIV**：遥距作用按无接触定义；同样没有给其数值强度。

但要防止过度概括成“沃尔夫学派都不主张等量”。同在18世纪，**Bilfinger §218被d'Holbach 1770明确引成‘相等且相反’**；数值“aequalis”确实在相关德国传统被讨论。**当前不确定的是它属于何种量（方向的运动力、mv动量变化、或牛顿意义的瞬时施加力），并且是否有严格独立证明**。直接读到Baumeister定义只足以证明这个作者此处**没有写明数值等量**，而不是其整本书否认等量，更不是所有沃尔夫派一致不谈等强。

另[Baumgarten《形而上学》§432](https://korpora.org/kant/agb-metaphysica/II2.html)直接把leges和regulae分层，提供了康德可能接触的德语讲授语汇场。但不能只因为Kant读过Baumgarten著作，就推断康德1786物理学实际采纳了此节的一套完整数值系统。

**牛顿作为校准控制组**：[1687《原理》第三律拉丁原文](https://dev-newtonproject.history.ox.ac.uk/view/texts/normalized/NATP00076)同时明言**aequales**和**in partes contrarias**，并明确说在碰撞中**动量变化而不是速度变化**相等；另牛顿以第二定律和第三定律导出系统动量守恒（参[1726版推论III](https://newtonproject.ox.ac.uk/view/texts/normalized/NATP00086)）。因此拿到“方向相反”或“两个体都能运动”都不足以说自己已证明牛顿意义的Q律。这是历史原典间的比较，不是康德自动必须与Newton术语完全同一的学术裁决。

### 6.4 直接答复上一轮明确提出的两项问题

**目标一：Wolff《Cosmologia》§318是否既写相反又写等量？**
**STATUS = NOT_ORIGINAL_VERIFIED**。目前Stan2009把其概括为反作用与作用相反且数值未明确；Baumeister 1738对应定义仅有contraria；Bilfinger在1770年转引中用aequalis et contraria。三项证据已形成**学派内部差异的历史判定框架**，但不能替代直接打开Wolff 1731/1737 §318正文。原书扫描Google Books可定位；ILIESI 1737完整电子语料只查到馆藏目录，目标段未能取出。

**目标二：Wolff《Elementa Mechanicae》§§532–540哪里引入总动量守恒？**
**STATUS = NOT_ORIGINAL_VERIFIED**。Stan2009已指出其原著证明将“总动量守恒 + 充足理由原则”用作非弹性碰撞速度规则的计算前提，而非由两条形而上学运动定律推得；本轮未取得原书该节真实拉丁行，不能把Stan的判断升格为项目独立的一手复算。

**本轮真正有成果的推进**不是误报两项均完成，而是通过**本人书信**直接找到比1731原书更早的活力度量与力不转移论争；通过**1738术语定义**确认方向/数值不必同一句论证；并以Bilfinger的明确等量引文防止将某一书页定义错误概括为整所学派。现对Kant AA IV549–550的哲学史判断可更有力度：他是在有高度相似的“物体各自施力而非力如物转移”的传统中重排原初排斥和碰撞关系，**但来源途径与其独立量值推导仍开放**。

**下一轮仅建议进行一项实物核验**：如有可分段的Google Books/馆藏原始文本，实际打开1731/1737 §318与1746/1748 §§532–540，确认是否与上述一手通信及后学教材对齐；若持续访问受阻，停止重复检索，改完成Kant 1786两个证明路线的阶段性综合评价。**不得新增K127或向独立审稿人预送任何非盲素材**，PR #66保持Draft，PR #62冻结，禁用CI。

**证据状态**：LEIBNIZ_WOLFF_1710_LETTERS_LX_LXI_PRIMARY_1860_PRINT_TEXT_READ / LEIBNIZ_WOLFF_LXVII_REACTION_INDEFINITE_READ / ORIGINAL_LETTER_MANUSCRIPT_NOT_VISUAL / BAUMEISTER1738_P177_INDEXED_LATIN_NOT_IMAGE / BAUMGARTEN_SEC432_DIRECT_LATIN_READ / BILFINGER218_ONLY_VIA_HOLBACH1770 / WOLFF_COSMOLOGIA318_NOT_READ / WOLFF_ELEMENTA532_540_NOT_READ / NEWTON1687_NATP00076_PRIMARY_LATIN / STAGE1_BLIND_PENDING / PR66_DRAFT / NO_CI。


---

## 七、历史纠错：康德1758年已拒绝内在惯性力，并把反质量比等量作用列为推论

**这是真正新取到的康德一手证据，已在综合专题中全篇展开**：books/kant-critique-of-pure-reason-1781-1787/02-research/issue73-mechanics-three-laws-integrated-stage-assessment-20261109.md §9，提交 c29f03cd3338956b6149c030c3e393b8da8cd176。

- 1758《运动与静止的新学说》[AA II17](https://korpora.org/kant/aa02/017.html)讨论一切运动的相对基准；[AA II18:14–34](https://korpora.org/kant/aa02/018.html)举A质量3磅、B质量2磅、相对靠近5英尺/秒之例，把速度反质量比分配为A=2、B=3，获得质量加权两侧各6；[AA II19:30–31](https://korpora.org/kant/aa02/019.html)**直接宣布碰撞中作用与反作用等量**。因此该类构造不是1786年第一次出现。
- [AA II20:5–29](https://korpora.org/kant/aa02/020.html)已经拒绝把真实独立的“vis inertiae”当成静止体突然具有的自然力，**但允许把等强反作用形式上称为经验规律**；[AA II21:1–16](https://korpora.org/kant/aa02/021.html)进一步反对这种惯性力的独立因果机制。故上一轮“康德AA IV550对沃尔夫型惯性消耗机制进行了修正”的判断须加限定：**这种批评可追溯到1758本人，而非1786突然首创**。目前仍未证作者直接逐句针对Wolff §346。
- 新取得Falk Wunderlich 2025-12-05网络出版／2026年纸刊的 *Annals of Science* 论文完整PDF**可解析正文已读**，目标截图403；其通过Kästner/Gehler比较说明康德的第二律更注重无生命物质缺少自发改变运动的能力，而非单纯经验上“觉得物体有惯性”。不能把Wunderlich对原书的二手概述冒充1858或1786的一手版本校勘；实际1758校对基于Kant AA II17–21。
- 对沃尔夫史学结论的**新修订**：真实思想史链条应至少是Wolff1731的被动惯性力模型／Leibniz—Wolff通信的反转移问题 → **Kant1758已拒惯性力并以反质量比解释等量** → Kant1786在原初吸引/排斥、第一批判经验类比框架下重新奠基；不能缩写成“Wolff→1786康德才改正”。
- 原著Wolff *Cosmologia* §318与 *Elementa Mechanicae* §§532–540目标拉丁文仍无法一手核验，保持明确的未完成标记，不再无限重复检索；Issue #73独立盲审隔离、PR #66 Draft，NO_CI。
