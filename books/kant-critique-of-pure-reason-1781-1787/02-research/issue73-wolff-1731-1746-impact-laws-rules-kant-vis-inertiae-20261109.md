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
