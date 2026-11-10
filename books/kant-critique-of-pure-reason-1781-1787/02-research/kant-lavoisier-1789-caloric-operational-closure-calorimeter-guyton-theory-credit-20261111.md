# 拉瓦锡1789：热素理论的保留条款、量热器的三种边界和“归功≠赞同”——对Chérubin/Boyle研究的实验史回扣

**日期：2026-11-11｜作者侧非盲研究单元。** 继承此前Chérubin1679／Gobet1777／Metzger1923的“全瓶称重是拟议还是实施”问题，以及Morhof1683对玻璃绝对无孔的反例、Boyle1673对不同介质通透性的自限。**原定三项目标页**：Chérubin1679 p343+、Gobet1777 p215、Guyton1778《Élémens》卷III p177；本轮继续查到 e-rara大型PDF（28.8 MB）阅读端点400、Wellcome卷III浏览器不可直接取指定页，未能把这三页误报为已目视。因而转向**确实取得连续作者原文**且能实质改善旧论证的Lavoisier1789《Traité élémentaire》卷I p5–7/卷II p387–402，并另追1777/1787 Guyton交往的原始书信索引。PR #66保持Draft且不合并；Issue #73第一轮盲审材料隔离；不创建、启用、运行、触发Actions/CI；K127已暂停，不重启。

## 1. 版本和实际证据等级：不是1789初版原印页面图

一手作者法文文本：Antoine-Laurent Lavoisier, *Traité élémentaire de chimie*, Paris: Cuchet, 1789，卷I I章及卷II第三部分第III章。本轮直接连续核读**Project Gutenberg基于1789年印本的法文转录**：
- https://www.gutenberg.org/files/52489/52489-h/52489-h.htm ，卷I印页**5–7**（热素命名、存在承诺、玻璃/各种容器透过）；卷II **387–402**（三层冰量热器、误差和数值演算），尤其390–396及398–402。
- 这里是`LAVOISIER_1789_AUTHOR_FRENCH_TRANSCRIPTION_DIRECT`，**不是**`1789_CUCHET_FIRST_PRINT_TARGET_PAGE_VISUAL`；本轮没有打开1789原刊图像，不能据此声称完成印字/图版的原印对校。数字转录中的页码是原印分页提示，不能把网页行号当成印页。
- 专业书目：*Traité élémentaire*, 1789卷I/II；1790、1801或现代排印/英译本不是同一版证据；历史作者“实际使用”与后世化学家对器具原理正确性的判断应分开。

## 2. 1789 p5–7：同一作者先允许热素非物质解释，再改用“可穿透所有容器”的物质语言

**A／命名的最低承诺（p5–6）**：Lavoisier在叙述与Morveau/Berthollet/Fourcroy一起改革化学语言时，解释以`calorique`表示热的原因；其原文明确指出这个名称能够适应不同观点，严格说来无需先假设热素真是物质，只要把它理解为一种使物质微粒分离的排斥原因，就可抽象/数学地处理效果。这种语义最小化并不是我们按现代热力学帮他附会，而是1789原著有的**真实作者保留条款**。
- `NAME_REFERS_TO_CAUSAL_ROLE` 在该段较强；
- `ONTOLOGY_OF_CALORIC_AS_SUBSTANCE_PROVEN` 并未由这一段推出；
- “所有名称一律理论中立”更不是作者结论，因为他在其他地方还以氧作为酸的共同要素赋予强分类承诺。

**B／随后具体物理解释（p6–7）**：他很快转而使用`matière subtile`，说明这种微细物质通过所知各种物质的孔隙，没有器皿可以完全防止它逸出。又在p7借对热/光关系尚未定论，建议对产生不同效果的对象暂时用不同名字。
- 这不是立即可以做出的`FORMAL_CONTRADICTION`：**词项定义容许另一种本体论**与**作者随后的优选理论模型主张**可以同时成立。但必须检查作者论证何时从`IF_CALORIC_IS_MATERIAL`转成不带条件的`THIS_SUBTLE_MATTER_PENETRATES`；这是一个明确可检的**模态/论证承诺提升**。
- 原文中热素的“通过孔隙”是**18世纪历史物理模型**，不等于现代科学已经测得一种真实物质“热素粒子”穿过玻璃，也不等于今天热传导需要材料实质有“连通孔”。
- **与Boyle1673/Morhof1683的真正比较**：Boyle限定特定受热条件与假设火焰有重微粒；Morhof限定孔隙不意味着普通空气可通过；Lavoisier将所讨论的热素作用视为普遍可透，却在下文接受实验装置能够**用可校正的热交换**进行测量。三者谈的微粒身份、实验任务和年代不同，不得从`CALORIC_PERMEATES_VESSEL`倒推`METALLIC_OXIDE_MASS_MUST_LEAK`。

## 3. 1789卷II 387–402：一套比口号更具体的“封闭与误差”模型

### 3.1 把冰量热器分为三层，明确每层的功能（印页389–393）

Lavoisier承认其叙述主要取自他与**Pierre-Simon Laplace**共同的1780年科学院研究，且在印页390直说**冰球核心想法首先属于Laplace**；这点应在实际贡献归属中保留，不得把冰量热器全归一个人。

装置设内层实验腔 `ffff`、中层冰层 `bbbbb`及外层冰层 `aaaaa`，外层主要对付环境的热扰动；中层冰融水通过`xy`排到容器F，作为所测目标释放热效应的可测代理；外层融水经**另一条**管道排出。**同样叫“冰融水”，来自不同隔层却承载不同的测量归属**。若混在一起，会污染目标结果。

核心门槛：
- `EFFECT_SOURCE_SEPARATION`：中层冰水应主要由目标样本贡献，外层冰水主要来自环境；
- `DIFFERENT_DRAIN_PATHS`：要有不同排水管和不同收集；不是把所有水汇在一起称重；
- `HEAT_BOUNDARY_APPROXIMATION`：外层冰拦截环境热扰动是实际实验近似，不是“装置永远绝热”的形而上学定理。

### 3.2 特别有力的新原文：印页393–394明确要求**检漏**，否则测量失去指认力

原文说中层与外层之间不能有任何液体沟通，并特别要求**先把外层充水**来检验是否存在连通。如果外层融水能流进中层，F收集的水将不再是受测试样释放热量的单独结果。这是作者明确提出并说明原因的`BLANK/LEAKAGE_TEST`：在同一装置上**有时需要的“密闭”是液态水的隔层不连通**，而不是旧争论里“玻璃在任何物理意义下绝对无孔”。

这组文字直接改变本项目的来源审计模型：
- `SYSTEM_INTEGRITY`必须指明目标守恒/计量的**对象是什么**（锡灰质量、冰融水、气体或热量）；
- 相同装置可以在某些物料流上是开口体系，在另一些流上有意计量；
- 只有`UNRECORDED_FLUX_INTO_MEASUREMENT_CHANNEL`才构成特定观测值的归属问题；
- `ALL_FORMS_OF_EXCHANGE_ABSOLUTELY_ZERO`通常既不必要，也不现实。

**不能扩大为：** Lavoisier冰量热器本身对Chérubin1679的锡氧化称重给出独立验证、Lavoisier曾读该文、玻璃气密性已在此检漏中证明——都没有这种史料关系。

### 3.3 环境温度与受控残留误差（印页394–396）

Lavoisier报告在空气高于冰点约**9–10度**时难以完全阻止外气进入内层，通过排水管造成对流、额外融冰；关闭旋塞有所帮助，但他建议实验环境不高于冰点上**3–4度**时，额外融冰可小到难以观察。他还声称此条件下比热测定精确度约**1/40**。
- 应记录为`AUTHOR_REPORTED_CONDITIONAL_ACCURACY_APPROX_1_40`，不是由本项目独立重演后验证所有仪器/不同温度环境总能达到2.5%误差。
- 原书有原作者对`ADHERENT_WATER`（冰表面附着水）、`ICE_BELOW_ZERO`（冰起始温度偏低）和内外冰层的具体补偿说明；并不是只提出“放在冰里一切自动准确”。
- 在原有`PROPOSED_TEST`与`EXECUTED_MEASUREMENT`之间，还要注意`OPERATOR_NOTICES_BIAS`与`CONTROL_IMPLEMENTED/QUANTIFIED`的区别：认识风险是重要贡献，但不是独立确证误差已经完全消失。

### 3.4 物料开放的燃烧和呼吸试验更需要热量账（印页396–399）

Lavoisier写**确实建造两台同类量热器**：一台用于不须更新内气的试验；一台专为燃烧、呼吸等需要连续空气更新的试验设置两根通气管。`AIR_INPUT`在进入内室之前穿过冰，使其接近零度；`AIR_OUTPUT`离开时也穿过指定冰层，使其携带热效应计入融水。
- 对燃烧/呼吸而言，**人为让气体进出**是正常的实验条件，不是装置失败；
- `MATERIAL_OPEN_WITH_MEASURED_INPUT_OUTPUT`与`THERMAL_EFFECT_ACCOUNTED`可以同时成立；
- `OPEN_TO_AIR`并不自动让每次实验的数据失效，也不允许把对外开放的量热器拿来证明“所有质量输入输出都为零”。

这一新发现对前轮Morhof/Boyle定理的更强回击：一个系统的“封闭性”是**相对于所问问题定义的边界和测量许可证**，不能仅用肉眼看到玻璃壁、气孔或进出管道就判定有效/无效。

### 3.5 真实数字和仪器校准（印页400–402）

Lavoisier用融化1磅冰的热效应作相对测量单位，且对一批金属片给出**7.7070319磅**质量、约78度冷却、融冰水**1.109795磅**以及进一步换算的实例数值，最后得到单位金属热效应比值`0.110770`磅冰。这里数字已经存在于**1789公开作者正文**，故可以说`NUMERICAL_EXAMPLE_PUBLISHED`，而不是仅给出实验建议；但其精确小数位是原作者计算性呈现，**我们尚未实核最早实验记录、器具校准或独立误差重现**。
- 对液体，他明确要求**先测容器的热效应、后从总效果扣除**；
- 对气体，他又用弯曲金属管路及进出口温度读数作校正；
- 原书声明液体实验的完整结果表**尚未齐全，未在这章列出**，不得把这种自认缺口包装成所有物质已有完整数据。

这对科学贡献评判非常重要：有公开的一组实例数值与完成一整张可推广到各种物质的精确结果表是两种不同的验收层级。

## 4. 严格对照Chérubin1679：不能拿量热器数据去填补锡灰的源追踪

旧链最薄弱的命题是`Chérubin1679_ACTUALLY_WEIGHED_COMPLETE_RETORT`，本轮仍**没有**找到任何其本人完成的封闭前后配对读数。Metzger1923经Gobet1777摘录的`il aurait trouvé`／`si l'on repesait`等条件句目前只支持实验构想。
- 即使Lavoisier1789已经详细示范了同一种`MEASUREMENT_CHANNEL_INTEGRITY`思维，也只能用于**跨时代方法论比较**，不能倒推1679人实际执行。
- 真正的锡灰增重问题还须区分`closed_total_ponderable_mass`、`solid_product_mass`、`gas_fraction_consumed`、`after_opening_air_mass`、`vessel_wall_loss`。
- **热学交换与物料质量流是不同守恒账**。不允许把`calorique`被设想能穿过任何容器，直接写成Lavoisier密封称重“必定违反质量守恒”；也不允许在现代模型中把热素当成已证的可称重分子。

可比的是**证明架构**，不是共用的物理实体现代解释：`DESIGN→INSTRUMENT→CONTROL→READOUT→INFERRED_CAUSE→GENERALITY`。

## 5. 广轴收获：Guyton1777寄书与1787尚未改宗，归功不能等同理论认可

前轮Guyton1778III p177是否为原创“Rey先见/Lavoisier理论”引文的**原页视觉**仍因网页/馆藏读取而OPEN，且Beretta1993注68的`III p177`与Tyburce2010注6的`IV p177`有版别冲突。但本轮新取得两个独立的**历史通信明确日期和页码**：

1. Lucien Scheler, « Deux lettres inédites de Mme Lavoisier », *Revue d'histoire des sciences* 38(2) (1985), pp121–130，其中实际直接读到**印页122**：Scheler经出版的通信集精确引 Lavoisier **1774-01-19**致Guyton送《Opuscules physiques et chimiques》，以及Guyton **1777-03-25**致Lavoisier送《Élémens de chimie théorique et pratique》；通信集定位分别为`Correspondance II p404`、`III p593`。https://www.persee.fr/doc/rhs_0151-4105_1985_num_38_2_3998?pageId=T1_122 。此次是`SCHOLAR_SECONDARY_CITATION_TO_EDITED_LETTERS`，**没有读1774/1777两封初始手稿或通信集原页**。
2. Lavoisier **1787-03-04**致Meusnier信，经Beretta1993关于命名法历史的公开全文及2017专业研究，明确Guyton正于巴黎参与化学名法改革，而Lavoisier仍认为他**尚未完全接受新反燃素理论**，寄望于两个月内改变其看法。此一事实显示`NAMING_COLLABORATION`先于`FULL_THEORY_CONVERSION`，但不能从单一信推确切何日转变。Beretta原文公开：https://www.academia.edu/40727085/The_Enlightenment_of_Matter_The_Definition_of_Chemistry_from_Agricola_to_Lavoisier ，另2017研究 https://www.tandfonline.com/doi/full/10.1080/00026980.2017.1418233 。**本轮没有亲自目视1787信原始手稿**。

**新历史判断的强度**：
- 即使Guyton在1778年公开公正地赞扬Lavoisier将Rey见解提升为理论，也**不代表他在1778接受氧理论的全部前提**；1777双方换书和1787改革协作恰好提示科学共同体有“尊重同人/评价方法/共同整理语言/接受理论”四类不同关系。
- 这一点不是为Guyton何时转变编造动机，也不能证明1787命名法所有内容只属于Lavoisier或只属于Guyton；已有强证据表明多个贡献者、多个不同的提案和提交日期。
- 对史学模型新增`CREDIT_GIVEN ≠ THEORY_ADOPTED`，`COLLABORATION_STARTED ≠ CONVERSION_COMPLETED`，`NOMENCLATURE_DEFINED ≠ ONTOLOGY_SETTLED`。

## 6. 方法推广到康德项目但不能冒称哲学证明已过

这一案例可帮助原有康德`IP-EQ`/第三定律作者侧研究避免把“理想模型存在”当成“经验装置全部输入输出已核”：
- 若理论术语用`calorique`抽象指排斥原因，功能性定义不证明特定物理机制真实存在；比对康德`Kraft`时也要问文本是否只给功能条件，抑或已提出量值分配的具体前提。
- 量热器外中层融水是否隔开、排水管是否混流、温差与进出气是否计入都属于**实际的测量许可**；它们不能由“任何经验对象原则上可有规律”自动推出。
- 此处只是有界的**跨领域方法压力测试**，不是1789拉瓦锡阅读康德后采用其理论的历史证明，亦没有关闭K126的`IP-EQ`开放桥梁或替代Issue#73独立审稿。

## 7. 本轮真实验收／未解和停止条件

**完成**：
- 法文1789作者原文转录的连续实读，不只是标题索引：卷I p5–7，卷II p387–402，具体找到两层隔水检漏、温度导致的流动误差、进排气热校正、容器本身热效应扣除及公开数字。
- 重新区分`MATERIAL_BOUNDARY / THERMAL_BOUNDARY / MEASUREMENT_CHANNEL_BOUNDARY`，以及`THEORY_NEUTRAL_NAME / PARTICULAR_PHYSICAL_MODEL`。
- 检验Guyton交流关系：1774 Lavoisier寄书、1777 Guyton回寄书、1787年尚在理论转型且参与命名改革。该分工关系是专业研究引原始通信，尚非我们的原信手稿视觉。

**未完成且不得在后续静默标成PASS**：
- Chérubin1679原印p343+；1777 Gobet摘录p215；Guyton1778卷III p177原印法文图；Rey1630原版末张；Lafont2016 pp194–202馆藏鉴定全篇；Boyle1673 p68–71原印实页。
- 1789 Cuchet*Traité*原印第5–7/387–402页视觉；1780 Laplace–Lavoisier第一份冰量热器实验学会原刊；1787 Meusnier亲笔信/1774、1777交换书信直接影印。
- 没有现代热学对历史量热器的重新实验复现，文中1/40精度和数字是**作者公开报告**，不是本轮实验验证。

**下一高收益任务**：先以**1780 Laplace–Lavoisier原始论文 pp355+**对照1789量热器改写，确认外层隔热/漏水测试及数据是否原样保留；同时若能取得1778 Guyton卷III p177就核对Beretta/Tyburce脚注的卷号、完整法文及上下文。此前Chérubin原始p343和1777 p215仍是核心障碍，不因本轮成功读1789就消失。

**状态**：`LAVOISIER1789_PRIMARY_FRENCH_TRANSCRIPTION_P5_7_P387_402_READ / CALORIC_NAME_CAN_BE_FUNCTIONAL / SUBTLE_MATTER_MODEL_STRONGER_COMMITMENT / ICE_CALORIMETER_WATER_LAYER_LEAK_TEST / TEMP_3_4_DEGREES_AUTHOR_REPORTED_1_40 / TWO_MACHINES_GAS_FLOW_AND_HEAT_CREDIT / PUBLISHED_NUMERIC_EXAMPLE_NOT_ALL_DATA / GUYTON_1774_1777_BOOK_EXCHANGE_SECONDARY_LETTER_CITATIONS / MARCH1787_NAMING_COLLABORATION_BEFORE_CONVERSION / GUYTON1778_P177_STILL_BLOCKED / NONBLIND_AUTHOR_ONLY / PR66_DRAFT / K127_PAUSED / NO_ACTIONS_CI`.

## 来源

1. Lavoisier1789法文原文转录：https://www.gutenberg.org/files/52489/52489-h/52489-h.htm （原印卷I pp5–7，卷II pp387–402）。
2. Scheler1985印页122（书信传播二手引证）：https://www.persee.fr/doc/rhs_0151-4105_1985_num_38_2_3998?pageId=T1_122 。
3. Beretta1993公开原文，科学名法与Guyton接受史：https://www.academia.edu/40727085/The_Enlightenment_of_Matter_The_Definition_of_Chemistry_from_Agricola_to_Lavoisier 。
4. *The Méthode de nomenclature chimique (1787): A Document of Transition* (2017)：https://www.tandfonline.com/doi/full/10.1080/00026980.2017.1418233 。
5. Wellcome官方1777–1778 Guyton三卷著录：https://wellcomecollection.org/works/bhy92wsx ，卷III p177仍未目视。
6. e-rara Gobet1777大型正文PDF：https://www.e-rara.ch/download/pdf/12260599.pdf （本轮失败，非来源已读）。
