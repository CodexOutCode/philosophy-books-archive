# K118｜牛顿推论IV/V、康德双重作用反作用法则与宇宙质心归谬：证明依赖及全局—局部缺口

**日期：** 2026-11-05  
**身份：** 作者侧第二阶段研究，承接K117/K116；不是Issue #73独立盲审。PR #66保持Open/Draft；不创建、启用、触发或运行Actions/CI。

## 0. 结论先行

K118逐层对读Newton《原理》运动定律、推论III–V与Kant《自然科学的形而上学初始根据》AA IV543–563，发现一个更精确的**全局—局部推论缺口**。

1. Newton Corollary IV不是Law III的独立证据。Corollary III明言总运动量不因内部相互作用而改变，是因为Law III给出等大反向作用，再由Law II得到等大反向运动量变化；Corollary IV在此基础上推出共同重心静止或匀速直线运动。其多体推广明确要求内部作用由两两作用组成。
2. Newton Corollary V只证明Galilean匀速直线平移不改变内部运动。原文明确限定没有任何圆周运动；它不是旋转参考系等价定理。
3. Kant的机械第三法则与Newton的力学第三法则不能直接等同。Kant机械法则讲运动传递；AA IV548–549又明确提出另一条动力学作用反作用等量法则，讨论吸引/排斥、牵引/反牵引、压力/反压力。后者更接近力的因果对称，但仍不能未经论证写成Newtonian向量力等式。
4. Kant全宇宙质心归谬在孤立双体情形有较强成立可能，但对多体宇宙的普遍两两法则并不自动充分。全局质心不动只约束所有内部不平衡量的总和；多个局部不等反作用可以互相抵消。从宇宙整体不发生绝对平动到每一对物质相互作用都等量反向，需要额外的两两可分离性、相互作用独立性或叠加原则。
5. Kant排除整个宇宙的绝对直线运动，比Newton Cor IV更强。Newton只证明质心保持原有状态——静止或匀速直线运动；Kant则不容许全世界物质整体发生绝对平动。前者不推出后者。
6. 质心不动不能决定旋转。Newton Cor V不含旋转；Kant承认真实旋转可由动力效果辨认，但Stan指出Kant对旋转的关系论解释可能依赖Huygens式非惯性旋转框架。
7. 文献升级：Eric Watkins 1997《The Laws of Motion from Newton to Kant》全文PDF已读；Marius Stan 2013《Kant’s Third Law of Mechanics: The Long Shadow of Leibniz》全文已读；Michela Massimi 2023《Normative Foundations of Kant’s Cosmopolitan Right》开放全文相关章节已读。Sheldon R. Smith 2013《Does Kant Have a Pre-Newtonian Picture of Force in the Balance Argument?》目前仅读出版商摘要。

**终态：** NEWTON_COR_IV_DEPENDS_ON_LAW_III_AND_II / NEWTON_COR_V_GALILEAN_BOOST_ONLY / KANT_MECHANICAL_VS_DYNAMIC_REACTION_DISTINCT / GLOBAL_TO_LOCAL_GAP_IDENTIFIED / ISOLATED_TWO_BODY_REDUCTIO_CONDITIONALLY_STRONG / N_BODY_PAIRWISE_SEPARABILITY_OPEN / ROTATION_FRAME_PROBLEM_OPEN / IP_EQ_OPEN / STRICT_CIRCULARITY_NOT_PROVED / INDEPENDENT_REVIEW_PENDING。

## 1. Newton：推论III→推论IV；推论V是另一条证明轨道

### 1.1 Law II、Law III和Corollary III

Motte/Cajori 1846英译本《原理》“Axioms, or Laws of Motion”：
- Law II：运动量的改变与施加的动力成正比，且沿该力的直线方向。
- Law III：两个物体的相互作用总是等大且方向相反。
- Corollary III：物体彼此作用时，总运动量不改变；Newton明说其理由是Law III使两边作用和反作用相等，再由Law II使运动量发生相等、方向相反的改变。

现代依赖图（不是把现代方程冒充Newton原文）：

\[
\text{Law III: }\mathbf F_{ij}=-\mathbf F_{ji}
\]
\[
\text{Law II: }\dot{\mathbf p}_i=\mathbf F_i
\]
\[
\Longrightarrow \frac{d}{dt}\sum_i\mathbf p_i=0
\quad\text{（闭合系统）}
\]

Corollary III是总运动量守恒，不是独立推出Law III的反证。

### 1.2 Corollary IV：质心保持原有状态

Newton Corollary IV说，两个或更多物体的共同重心不会因物体彼此的作用改变其运动/静止状态；排除外部作用与阻碍时，整个系统共同重心要么静止，要么匀速直线前进。

证明顺序：
1. 对两个互相作用的物体，按质量反比分割它们与共同重心的距离。
2. 由于Law III及Law II，双方运动量改变等大反向。
3. 因此内部作用不会改变二者共同重心的状态。
4. 推广到多个物体时，Newton明确假定内部作用要么在两个物体之间发生，要么由两两相互作用组合而成。

**关键依赖：** Newton不是先证明质心不动，再由质心不动证明Law III；而是先有两两等大反向作用，再推出质心状态保持。Cor IV可作为Law III的后果，但不能无条件倒过来作其独立证明。

### 1.3 Corollary V：匀速平移的伽利略等价

Corollary V规定，一个空间中的物体相互运动，无论该空间静止还是沿直线匀速前进，其内部运动相同。原文特别限定“without any circular motion”。

\[
\mathbf x'_i=\mathbf x_i-\mathbf U t,\qquad
\mathbf v'_i=\mathbf v_i-\mathbf U,\qquad
\mathbf a'_i=\mathbf a_i
\]

相对位置、相对速度和加速度不变，内部碰撞和冲量结果不因整体匀速平移而改变。但旋转参考系不是这种Galilean boost；旋转坐标会出现离心、科里奥利等非惯性项。Cor V不能作为旋转框架也等价的依据。

### 1.4 Newton的质心定理为何不能倒推两两第三定律

若内部作用可分解为各对力：

\[
M\ddot{\mathbf R}_{CM}
=\sum_{i<j}(\mathbf F_{ij}+\mathbf F_{ji})+\mathbf F_{\rm ext}
\]

若每对作用反作用等大反向且无外力，便有\(\ddot{\mathbf R}_{CM}=0\)。但逆命题不成立：\(\ddot{\mathbf R}_{CM}=0\)只说明所有内部不平衡量的总和为零，不保证每一对分别为零。Newton Cor IV的多体证明先证明双体，再说明两两作用组合；不是从整体定理反推局部Law III。

## 2. Kant：机械作用反作用与动力学作用反作用必须分开

### 2.1 三条机械法则的结构

- AA IV541：第一机械法则，物质量在变化中保持。
- AA IV543：第二机械法则，每一物质变化都必须有外在原因；括号中另加较接近Newton惯性定律的表述。
- AA IV545–547：第三机械法则，在运动传递中作用与反作用相等。

**Kant第二机械法则不等于Newton第二定律。** SEP 2023指出，Kant的“每一物质变化都有外因”不等同Newton惯性定律，更不等同Newton的力与动量变化比例律。Kant三条机械法则没有把Newton第二定律原样列为其中一条。

### 2.2 第三机械法则的证明重构

AA IV545–547的步骤：
1. 从一般形而上学借入：物质在空间中的外在作用是相互作用。
2. 运动是物质变化；一个物体接近另一个物体时，双方距离变化具有互惠性。
3. 双方都必须在运动传递中有份额。
4. Kant以“没有理由把更多运动量归给一方”为依据，主张双方应分得相等运动量。
5. 在Mechanik中，运动量不是Phoronomie里单纯的速度，而是物质量与速度的乘积；质量不同，速度份额按质量反比分配。

Watkins 1997将证明重构为两个阶段：先由双方状态都发生变化且物体不能自因，推出行动和反作用都必要；再由运动的对称关系与PSR推出双方份额相等。Watkins强调论证同时含有认识论和本体论前提。

Stan 2013则指出，Kant的几何构造将双方真实运动放到共同重心静止的构造框架中，并以正面碰撞、静止目标为范例；他质疑该证明是否足以扩展到斜碰撞、旋转物体和一般力的方向问题。

**本轮修正：** 不应只说Kant“用质心证明第三定律”，而应区分：AA IV545–547先用互惠关系、PSR和质量加权运动量构造双体共同重心框架；AA IV562–563随后另用全宇宙共同重心作归谬。这两条论证相互呼应，但不能未经证明就合并成一条独立推导。

### 2.3 AA IV548–551：Kant明确提出另一种动力学作用反作用法则

AA IV548 Zusatz 2特别说明，除“运动传递中的机械法则”外，还有一条“动力学的作用与反作用等量法则”：
- 机械法则：一个物体如何把运动传递给另一个物体。
- 动力学法则：物质如何通过原初吸引/排斥力使另一物质运动，同时又通过后者的抵抗而在自身中产生反作用。
- 例子：牵引/反牵引，压力/反压力。

AA IV549注释反对把运动像液体一样从一个物体“倒入”另一个物体的transfusion模型。Kant强调，受撞击的静止物体并非纯被动地获得对方失去的运动，而是以自身实际排斥力作出反向作用，类似压缩弹簧。

AA IV551把瞬时作用称为对物体的“solicitation”，并将相应速度增量联系到瞬时加速度。它提供力—运动变化的局部概念桥，但尚未给出Newton第二定律那样完整、普遍的质量加权动量变化比例式。

**学术争议：**
- Stan 2013主要分析第三机械法则的Leibnizian/Wolffian背景，认为它不是Newton Law III的直接翻版，且缺少Newton的impressed force与Second Law。
- Massimi 2023强调Kant另有动力学作用反作用法则，认为它以第三类比的共同体原则和物质原初吸引/排斥力为基础，是更接近力的因果对称，但这不自动给出Newtonian定量向量力公式。
- Watkins 1997也反对把Kant三条机械法则直接等同Newton三条运动定律；其解释把互惠因果和运动关系对称作为关键桥梁。

因此后续必须分开验收：**机械运动传递等量关系**与**动力学力的作用反作用等量关系**，不能把其中一个当作另一个已经证明的量值公式。

## 3. AA IV562–563：全宇宙质心归谬的有效范围

Kant的论证可整理为：
1. 若绝对运动完全不涉及其他物质，则全世界物质整体的直线运动是唯一可能的绝对运动。
2. 全世界之外没有其他物质可作为相对运动参照，因此全世界整体绝对直线运动不可能。
3. 若物质相互作用中有单向推动而没有相等反向推动，全物质共同重心就会被移位。
4. 因而物质相互抗衡法则具有必然性。

这条论证不能被简单否定；它确实比单纯引用Newton Cor IV更进一步，因为Kant把“全世界整体不能发生绝对直线运动”作为形而上学限制。但从全局质心到每一对局部相互作用的推论存在可形式化的缺口。

### 3.1 孤立双体情形：归谬具有较强成立可能

如果世界中只有两个相互作用的物体A、B，且全世界共同重心必须始终不动，那么在物质量守恒、运动量按质量与速度计算的框架中：

\[
\mathbf P_{\rm total}=m_A\mathbf v_A+m_B\mathbf v_B=0
\]

任何一个物体获得的动量变化都必须由另一个物体等量反向抵消：

\[
\Delta\mathbf p_A+\Delta\mathbf p_B=0
\]

在这个**孤立双体条件**下，Kant的全局无绝对平动前提能够为两体运动量等量反向提供有力的先验论证。

### 3.2 多体情形：整体约束不蕴含每一对都相等

在三个或更多物体组成的世界中，整体质心不动只要求所有内部不平衡量相互抵消，不保证每一对都满足等量反向。

纯逻辑反模型（不是现实物理实验）：

| 相互作用 | 作用在第一物体上的力 | 作用在第二物体上的力 | 该对合力 |
|---|---:|---:|---:|
| A–B | +1 | −0.5 | +0.5 |
| A–C | −1 | +0.5 | −0.5 |
| B–C | 0 | 0 | 0 |

物体总受力为：

\[
F_A=0,\quad F_B=-0.5,\quad F_C=+0.5
\]

于是\(\sum_iF_i=0\)：整体共同重心没有加速度，但A–B和A–C两对相互作用都不满足等量反向。

**这说明：** 从全宇宙质心不动，只能推出全系统内部作用的不平衡量总和为零；不能单凭这一点推出每一对相互作用都单独满足等量反向。

### 3.3 Kant的论证可能如何补救？

一种更强的解释是：Kant要求任何两体相互作用都能被单独考虑；如果某一对反作用不等，就把该对作为独立物质系统，应用“世界整体绝对运动不可能”的原则。

但这需要额外说明：
- 两两相互作用可以从其他相互作用中独立抽离；
- 其他物体的影响可以被排除或分解；
- 各对相互作用贡献具有可加性，且不存在不同相互作用间的恰好抵消。

Newton在Corollary IV中明确写出多体内部作用可由两两作用组成；但他是以已经成立的Newton Law III为基础。Kant若要反向从整体质心推回局部两两法则，就必须独立证明相同的可分离性，而不能只引用Newton结果。

因此，Kant归谬在孤立双体情形有较强证明潜力；在实际多体宇宙情形需要补充两两可分离性；不能仅凭整体质心不动推出普遍局部等量反向。

### 3.4 Newton与Kant的整体运动限制不同

Newton Corollary IV允许共同重心静止或匀速直线运动：

\[
\ddot{\mathbf R}_{CM}=0
\]

Kant现象学论证则试图排除整个世界物质作为整体发生绝对直线运动。若将其理解为共同重心必须固定，那么它比Newton质心定理更强：

\[
\dot{\mathbf R}_{CM}=0
\]

这不是Newton Cor IV能够推出的。Newton Cor V甚至说明，整体匀速平移不改变内部运动，所以Newton体系允许系统具有非零但内部不可辨认的统一平移速度。

**裁决：** Kant的“全宇宙无绝对平动”是独立的形而上学限制，不能当作Newton质心定理的简单重述。

## 4. 旋转：质心参考系不能解决完整的惯性框架问题

- 质心只给出平动原点，不给出完整空间方向轴。
- 即使共同重心固定，刚体仍可绕该点旋转。
- Newton Cor V只涉及静止或匀速直线平移的空间，明确不包括圆周运动。
- Newton双球和水桶论证通过张力、离心效应区分真实旋转与表观旋转。
- Kant在AA IV561–562也接受旋转可由动力学效果识别，但试图将其解释为物质相对部分的持续径向分离。

Stan 2015/2016批评Kant为说明旋转实际上借用了Huygens式旋转参考系，而旋转参考系并非Newtonian惯性系。尤其在Kant设想地球独自在空无物质的空间中旋转时，周围缺乏可以建立非旋转物质参考系的材料。

这条批评仍是学术解释，不是最终定论。但足以说明：**把质心框架选为静止原点，不能自动补齐旋转运动的惯性方向和动力学解释。**

## 5. 最终裁决表

| 研究问题 | K118裁决 |
|---|---|
| Newton Cor IV能否独立证明Newton III？ | 不能；证明方向相反 |
| Newton Cor V是否包含旋转系？ | 不包含，只是匀速直线平移 |
| Kant第二机械法则是否等于Newton第二定律？ | 不等于 |
| Kant机械第三法则是否等于Newton第三定律？ | 不能直接等同 |
| Kant是否另有动力学作用反作用法则？ | 有，AA IV548–549 |
| 双体孤立系统的质心归谬是否有力？ | 是，条件性成立 |
| 全宇宙质心不动能否推出所有局部相互作用等量？ | 不能，需两两可分离性 |
| 质心固定是否决定旋转？ | 不能 |
| IP-EQ是否通过？ | 尚未 |
| 严格循环论证是否已经证明？ | 尚未 |

**总裁决：** K118把先前的“COM数量桥仍然开放”精确化为“整体—局部推论缺口”。康德的宇宙质心论证并非毫无价值，也不能简单判为循环；但它必须证明双体相互作用可以独立抽离，才有资格从全局运动约束推出普遍两两作用反作用法则。与此同时，Kant动力学等量法则仍可能为力的对称性提供另一条独立路线，必须单独继续研究。

## 6. K119｜Polish + Extension

1. 深读AA IV548–551动力学等量法则：吸引/排斥、牵引/反牵引、压力/反压力如何从原初力与抵抗概念推出等量；区分概念互惠与可计算的力值相等。
2. 研究Kant的Solicitation、瞬时加速度和运动量定义是否足以提供某种隐含Newton第二定律；对照Watkins、Friedman、Stan，不预先接受任何一方。
3. 检查Kant的Phoronomy平行四边形规则、Dynamics接触排斥力，能否确定斜碰撞作用方向和角动量变化；核对Stan的限制是否被Kant自身材料补足。
4. 研究Kant能否为两两相互作用的可分离性提供独立形而上学证明；构造多体相互作用可抵消与不可抵消模型。
5. 比较Newton双球/水桶与Kant地球落石实验，检验质心原点、非旋转坐标轴和时间标准能否在Kant体系内同时确定。
6. 继续寻找Watkins 1998b、2019相关章节、Warren 2010及Smith 2013全文；本轮Watkins 1997、Stan 2013、Massimi 2023已核读，Smith 2013目前仅摘要。

**工程边界：** K119继续作者侧研究；Issue #73第一阶段独立审稿仍禁止预读K118/K119作者稿；PR #66保持Draft、不合并；禁创建、启用、触发、运行Actions/CI。

## 7. 主要原典与研究入口

- Newton, *Principia*, Laws II–III and Corollaries III–V, 1846 Motte translation:  
  https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/Axioms,_or_Laws_of_Motion
- Newton, *Principia*, Motte 1846, page 94, Corollaries IV–V:  
  https://en.wikisource.org/wiki/Page:Newton%27s_Principia_(1846).djvu/94
- Kant, MFNS AA IV543–551:  
  https://korpora.org/kant/aa04/543.html ; https://korpora.org/kant/aa04/544.html ; https://korpora.org/kant/aa04/545.html ; https://korpora.org/kant/aa04/546.html ; https://korpora.org/kant/aa04/547.html ; https://korpora.org/kant/aa04/548.html ; https://korpora.org/kant/aa04/549.html ; https://korpora.org/kant/aa04/550.html ; https://korpora.org/kant/aa04/551.html
- Kant, MFNS AA IV562–563:  
  https://korpora.org/kant/aa04/562.html ; https://korpora.org/kant/aa04/563.html
- Watkins 1997, *The Laws of Motion from Newton to Kant*:  
  https://www.tau.ac.il/~corry/teaching/histint/download/Watkins%20on%20KantNewtonLaws.pdf
- Stan 2013, *Kant’s Third Law of Mechanics: The Long Shadow of Leibniz*:  
  https://www.academia.edu/9995512/Kants_Third_Law_of_Mechanics_the_Long_Shadow_of_Leibniz
- Massimi 2023, *Normative Foundations of Kant’s Cosmopolitan Right*:  
  https://www.cambridge.org/core/journals/kantian-review/article/normative-foundations-of-kants-cosmopolitan-right-the-overlooked-legacy-of-kants-metaphysics-of-nature/9A0CED25076B2C67552636C09C4EAECA
- SEP 2023, *Kant’s Philosophy of Science*:  
  https://plato.stanford.edu/archives/fall2023/entries/kant-science/
- Stan 2015/2016, *Absolute Space and the Riddle of Rotation*:  
  https://www.academia.edu/9995522/Absolute_Space_and_the_Riddle_of_Rotation_Kants_Response_to_Newton

**K118终态：** AUTHOR_SIDE_NEWTON_KANT_DEPENDENCY_AUDIT_DELIVERED / GLOBAL_TO_LOCAL_GAP_IDENTIFIED / KANT_DYNAMIC_LAW_SEPARATED / IP_EQ_OPEN / STRICT_CIRCULARITY_NOT_PROVED / INDEPENDENT_REVIEW_PENDING.



## K119术语精化｜Corollary IV的两两聚合不等于强两体独立性

K118 §1.2/§1.4中“Newton多体推广假定两两分解”应作严格限定：Corollary IV的证明以双体相互作用为基本步骤，再将其聚合到多体系统；Law III提供两两反向作用，Corollaries I–II提供力的合成结构。但这不等于Newton已在Corollary IV中证明每一对力只依赖该两体、完全不受第三体影响。应区分（1）两两反对称，（2）总力按两两贡献可加，（3）每一对作用独立于第三体。K119 §5用平移不变三体势说明全局质心守恒与强两体独立性可以分离。此项是K118表述精化，不撤回其全局—局部推论缺口。
