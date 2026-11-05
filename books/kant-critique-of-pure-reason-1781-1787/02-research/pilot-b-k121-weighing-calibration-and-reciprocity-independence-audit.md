# K121｜AA IV540–541称重/天平校准能否独立于等量反作用？

日期：2026-11-05  
轨道：作者侧研究；不构成Issue #73独立审稿结论。  
范围：AA IV540–541、545–549的必要依赖；Newton《原理》Definition I、Definition VIII、Book II Proposition XXIV、Book III Proposition VI；Stan 2014对Friedman 2013的重构。只审质量比的经验校准与反作用定律之间的依赖，不重做K119第三定律全案。

## 0. 裁决摘要

**结论：天平的静态平衡本身只给出重量/力矩的比例，不会自动给出惯性物质量的比例。康德在AA IV541试图把看似动力学的称重还原成机械测量，关键是被吸引物质的抵抗使吸引者自身获得运动。按照Stan对Friedman的重构，这一质量比测量依赖康德的机械第三定律及相应的虚拟速度交换；因此它不是独立于作用—反作用理论的经验校准。**

但必须同时保留两个限制：

1. **原文直接依赖的程度：** AA IV541明说互惠抵抗与吸引者自身运动，却没有在这几行直接写出“称重证明必须先用机械第三定律”。第三定律依赖是对IV540–541、IV545–549整体结构的解释性重构，不是IV541单句的字面结论。
2. **严格循环：** 尚未证明。康德另以一般形而上学的共同体/交互作用原则为机械第三定律提供先验论证。若该证明能独立于经验质量比而成立，则质量测量依赖第三定律并不自动使第三定律的证明循环。K122将审查这条独立性。

状态：
- BALANCE_DIRECTLY_MEASURES_WEIGHT_OR_TORQUE_RATIO = YES
- BALANCE_ALONE_ESTABLISHES_INERTIAL_MASS_RATIO = NO
- KANT_IV540_EMPIRICAL_MASS_CRITERION = MOTION_QUANTITY_AT_EQUAL_SPEED
- KANT_IV541_RECIPROCAL_MOTION_ROUTE = TEXTUALLY_EXPLICIT
- KANT_MASS_RATIO_FROM_BALANCE_DEPENDS_ON_MECHANICAL_THIRD_LAW = SUPPORTED_BY_STAN/FRIEDMAN_RECONSTRUCTION
- IV541_SENTENCE_ITSELF_EXPLICITLY_CITES_THIRD_LAW = NO
- NEWTON_PENDULUM_MASS_CALIBRATION_DEPENDS_ON_LAW_II = TEXTUALLY_EXPLICIT
- NEWTON_PENDULUM_MASS_CALIBRATION_DEPENDS_ON_LAW_III = NOT_SHOWN
- ABSOLUTE_FORCE_SCALE_FROM_EQUILIBRIUM = NOT_DETERMINED
- IP-EQ = OPEN
- STRICT_CIRCULARITY = NOT_PROVED
- INDEPENDENT_REVIEW = PENDING

## 1. Kant AA IV540：质量的经验判据与“循环”回应

AA IV540:21–36是本轮的起点。康德先承认表面困难：第一命题说物质量通过给定速度下的运动量估量；附加说明又说运动量由物质量与速度共同估量，似乎在两个概念之间绕圈。

他的回应不是说质量可以直接从天平读出，而是区分：
- 一侧是概念说明：物质量就是空间中可移动者的数量；
- 另一侧是经验应用：这种数量在经验中只能通过相同速度下的运动量来证明，例如通过平衡（Gleichgewicht）。

他随后明确把物质量与吸引/排斥这种动力学性质的强度区分开。物质量是运动者的实体数量，不是某种动力学性质的强度。

**本段已建立：** 物质量的经验判据是等速度条件下的运动量比较；平衡/称重是这种判据的经验入口之一。  
**本段未建立：** 平衡为何能把重量比例转化为惯性物质量比例；这需要IV541的说明。

## 2. Kant AA IV541：把称重还原为机械测量

AA IV541:12–28把康德的理由写得相当集中：

1. 物质量必须机械地、通过物质自身运动的数量估量，不能直接通过原初运动力的大小估量。
2. 原初吸引作为普遍引力的原因，似乎仍能通过称重（Abwiegen）给出物质量的尺度。
3. 这种称重看起来以吸引力为基础，因而像是动力学测量。
4. 康德的回答是：在相同距离下，一物质的全部部分对另一物质全部部分的作用与部分数量成比例。
5. 被吸引者的抵抗又使吸引者自身获得运动。
6. 在相同外部条件下，吸引者自身运动的速度与其部分数量成比例。
7. 所以，称重虽是间接的，实际仍是机械估量。

这不是“天平只显示重量，因此质量等于重量”的简单论证。康德要补上的桥梁是：引力的互惠作用使原本看似只测到吸引力的操作，转化为对物质自身运动的间接比较。

### 2.1 三个不能合并的命题

- **互惠因果：** 被吸引物体的抵抗会影响吸引者，使吸引者也发生运动。
- **定量等反作用：** 双方作用/反作用的力值或相应运动量相等。
- **质量比例：** 在给定速度下，运动量的比例可以用来比较物质量。

IV541明确提到第一项及诱发的自身运动，并提出运动速度与部分数量的比例。它没有在这段文字里单独完成从“互惠因果”到“定量等反作用”的证明。不能把“有抵抗”直接改写成“抵抗力已被证明等量”。

## 3. 从天平读数到质量比：依赖链

### 3.1 静态天平首先比较什么？

设两侧物体的重力/重量为W_A、W_B，力臂为l_A、l_B。理想平衡给出：

\[
W_A l_A=W_B l_B.
\]

因此：

\[
\frac{W_A}{W_B}=\frac{l_B}{l_A}.
\]

这个结论直接比较的是两侧的重量（力）比例。仅凭静态平衡，并不能推出惯性物质量m_A/m_B相同于该比例。

若另有：

\[
W_i=g\,\mu_i,
\]

其中μ_i是物体的引力耦合量，那么天平首先确定的是μ_A/μ_B。要把它认作惯性质量比m_A/m_B，还需要证明或假定：

\[
\frac{\mu_A}{m_A}=\frac{\mu_B}{m_B}.
\]

这就是重量与惯性物质量之间的桥梁；它不能由“天平平衡”这个事实单独提供。

### 3.2 Kant的桥梁与虚拟速度

Stan在2014年评述Friedman 2013时，对康德的称重解释作出更明确的重构：平衡杠杆两侧的虚拟速度增量由各自力臂决定；康德的机械第三定律约束互动中的运动交换，从而把虚拟速度比例转换为质量比例。称重因此依赖第三定律，而不是一个先于第三定律、完全独立的质量测量。

必须注意证据等级：这是Stan对Friedman解释的二手重构，不是康德在AA IV541同一段中逐步写出的杠杆推导。原文直接给出“平衡”与“互惠抵抗—自身运动”两端；虚拟速度与力臂之间的完整桥梁由二手研究补足。

### 3.3 依赖图

\[
\begin{array}{c}
\text{天平几何与静态平衡}\\
\downarrow\\
\text{重量/力矩比例}\\
\downarrow\quad\text{尚不足以得到惯性质量比}\\
\text{互惠运动与虚拟速度交换}\\
\downarrow\\
\text{机械第三定律／运动量交换规则}\\
\downarrow\\
\text{等速度下的运动量比较}\\
\downarrow\\
\text{惯性物质量比例}
\end{array}
\]

另一条康德在IV541提出的动力学路径是：

\[
\text{原初吸引}
\rightarrow
\text{对方抵抗}
\rightarrow
\text{吸引者自身获得运动}
\rightarrow
\text{把称重解释为间接机械测量}.
\]

这两条路径彼此相关，但不能在没有额外论证时合并成同一个定律。

## 4. 两个最小替代模型

### 4.1 模型A：天平平衡不等于惯性质量相等

设：
- 惯性质量m_A=2，m_B=1；
- 引力耦合量μ_A=μ_B=1；
- 两者处于同一引力场，故重量相等；
- 两侧力臂相同。

天平可以平衡，但惯性质量比仍为2:1。

这个模型还可以保留每一对相互作用中的等大反向力：地球对物体的作用与物体对地球的反作用相等。也就是说，**第三定律本身并不单独推出引力耦合量与惯性质量成比例。**

此模型违反康德试图使用的“吸引作用与物质部分数量成比例”桥梁，因此不是康德全部前提下的反例；它证明的是：静态天平和平衡、甚至一般的成对等反作用，都不足以单独建立质量—重量等价。还必须有把引力耦合量与物质量联系起来的前提。

### 4.2 模型B：互惠因果不等于定量等反作用

设A与B确实相互作用，但两个方向的作用量分别为：

\[
F_{A\leftarrow B}=2,\qquad
F_{B\leftarrow A}=1.
\]

双方都对对方产生因果影响，因而具有互惠因果；但两方向作用量并不相等。

这个模型不满足康德所主张的动力学等量法则，却显示：从“彼此都能影响对方”或“彼此的距离关系相互变化”，不能不经桥梁就推出力值相等。若要排除该模型，必须给出定量等反作用的论证，而不能只诉诸关系对称。

### 4.3 绝对力尺度的剩余问题

若把天平两侧的全部重量同时乘以任意正数λ：

\[
W_A'=\lambda W_A,\qquad W_B'=\lambda W_B,
\]

平衡状态不变。因此静态平衡给出相对比例，不单独给出绝对力单位。康德若只需要质量比，这不构成致命缺陷；若要得到一般力幅的绝对标尺，则还需独立校准。

## 5. Newton对照：两种校准，不是一回事

### 5.1 Definition I：质量与重量的比例来自摆实验

Newton Definition I把物质量规定为密度与体积共同决定的量，并说物质量也可由重量得知，因为二者成比例；他以摆实验作为经验根据。

但必须向后追踪这个经验根据。Book II Proposition XXIV明确说，给定力在给定时间内对给定物质量产生的速度，与力和时间成正比、与物质量成反比，“这是第二运动定律所明示的”。其推导给出摆的物质量与重量、振动周期平方及摆长之间的比例关系。

Book III Proposition VI随后报告不同材料的摆实验：相同长度、近似相同重量、相同振动的摆具有相应的物质量比例。Newton在这里用的是Book II Proposition XXIV的推论。

因此：
- Newton的摆实验质量校准确实依赖动力学理论；
- 其直接理论依赖是Newton第二定律；
- 本轮没有发现这条质量校准必须先依赖Newton第三定律。

这使Newton与Kant的测量依赖有了更准确的区别，而不是把Newton说成完全不依赖动力学。

### 5.2 Definition VIII：平衡力是力比较，不是质量定义

Newton Definition VIII把motive force与给定时间内产生的运动量联系起来，并说重量可由恰好阻止物体下落的等大反向力确定。

这提供了重量/力的比较方式，但不要把它与Definition I的质量测量混成一件事：
- Definition VIII处理重量作为motive force的量值；
- Definition I要建立物质量与重量的比例；
- 摆实验及第二定律负责把这两者联系起来。

Newton也明确说，他在Definitions中给的是力的数学概念，不是在解释力的物理原因。

## 6. 结果：K121能裁决什么，不能裁决什么？

| 问题 | 结论 | 证据状态 |
|---|---|---|
| 天平能否比较重量 | 能 | 静态平衡关系 |
| 天平单独能否比较惯性质量 | 不能 | 需要重量—质量桥梁 |
| 康德是否提供了桥梁 | 是，提出互惠运动/自身运动路径 | AA IV541 |
| 康德的质量比测量是否完全独立于第三定律 | 否，按Stan/Friedman重构不独立 | 二手解释支持 |
| AA IV541是否逐字写出机械第三定律为前提 | 否 | 直接文本有限 |
| 互惠因果是否自动等于定量等反作用 | 否 | 最小模型B |
| Newton摆实验是否完全独立于动力学 | 否 | Proposition XXIV明示第二定律 |
| Newton摆实验是否依赖第三定律 | 本轮未发现 | Proposition XXIV依赖第二定律 |
| 质量测量依赖第三定律是否证明第三定律循环 | 否，尚不能这样判断 | 仍需审第三定律证明本身 |

### 最终裁决

**Kant的称重程序不是一个独立于作用—反作用理论的纯静态质量测量。** 天平先给出重量比例；康德要通过互惠运动和运动量交换把它转换成物质量比例。Stan/Friedman的重构表明，这个转换依赖机械第三定律。

然而，这只证明了测量程序的理论依赖，不证明康德第三定律的先验论证必然循环。康德在AA IV545明确把一般形而上学的共同体原则作为证明资源；该原则能否在不借用经验质量比的情况下推出定量等反作用，是下一轮必须单独核对的问题。

## 7. 学术取证与证据等级

- Kant AA IV540–541、545–549：本轮直接核读Korpora Academy版德文数字转录；不是1786 Hartknoch初版逐页影像校勘。
- Newton Definition I：本轮直接核读Motte/Cajori 1846验证转录，Wikisource第79页。
- Newton Book II Proposition XXIV：本轮直接核读Motte/Cajori 1846验证转录，第309–310页。其证明明确援引第二运动定律。
- Newton Book III Proposition VI：本轮核读Motte/Cajori 1846译本数字转录（Book III约第394–395页）；不是1687初版逐页校勘。
- Marius Stan 2014, “Once More Unto the Breach: Kant and Newton,” Metascience 23:233–242：本轮直接通读相关论证。该文是对Friedman 2013专著的评述；其“虚拟速度—力臂—质量比”解释应标为二手重构，不伪装成康德逐字明说。
- Zvi Biener & Chris Smeenk 2004, “Pendulums, Pedagogy, and Matter”：本轮直接核读摆实验、Newton第二定律及Newton—Cotes往来相关部分，用于限制Newton质量校准的独立性主张。
- SEP, “Kant’s Philosophy of Science”（2023修订）：核对Mechanics与Laws相关章节，用于确认康德第三定律的通常重构与学界争议背景；不代替原典。

## 8. 终态与K122 handoff

K121结论状态：
- WEIGHT_RATIO_FROM_STATIC_BALANCE = ESTABLISHED
- INERTIAL_MASS_RATIO_FROM_BALANCE_ALONE = NOT_ESTABLISHED
- KANT_RECIPROCAL_MOTION_BRIDGE = TEXTUALLY_PRESENT
- KANT_THIRD_LAW_DEPENDENCE_OF_WEIGHING = SUPPORTED_INTERPRETATION
- DIRECT_TEXTUAL_DEPENDENCE_ON_THIRD_LAW_IN_IV541 = NOT_EXPLICIT
- NEWTON_MASS_CALIBRATION_DEPENDENCE = LAW_II
- NEWTON_LAW_III_DEPENDENCE_FOR_PENDULUM_CALIBRATION = NOT_SHOWN
- STRICT_CIRCULARITY = NOT_PROVED
- IP-EQ = OPEN
- INDEPENDENT_REVIEW = PENDING

### K122｜康德第三机械定律的证明是否独立于质量比的经验校准？

只处理一个问题：AA IV545–549的第三定律证明，是否在关键步骤中预设了必须靠第三定律才能得到的质量比？

任务：
1. 逐句重建IV545–547：一般形而上学共同体原则、相互位移、逆质量比例分配速度、等量反向运动量。
2. 区分相对距离变化相等、绝对速度分配、运动量相等、作用力相等四个层次。
3. 检查证明中质量比是概念上已给定，还是必须由天平/虚拟速度交换经验校准。
4. 构造反模型：两物质相互改变彼此的距离，但没有定量等反作用；再测试康德额外前提能否排除。
5. 对照Stan 2013《Kant’s Third Law of Mechanics: the Long Shadow of Leibniz》、Watkins 1997/1998b/2019及Friedman 2013；只在实际取得全文时升级证据等级。
6. 区分动态原初吸引的双方等量，与机械运动传递中的作用—反作用，不把两条证明链混成一条。

**不得重复：** K102定义循环初审、K119斜碰撞/角动量/多体分析、K120一般力值测度、K121称重校准总表。K122只审质量比在第三定律证明中的逻辑地位。

**盲审与工程：** Issue #73第一阶段继续禁止预读K121主稿及proof map §41；PR #66保持Open/Draft、不合并；不创建、启用、触发或运行GitHub Actions/CI。
