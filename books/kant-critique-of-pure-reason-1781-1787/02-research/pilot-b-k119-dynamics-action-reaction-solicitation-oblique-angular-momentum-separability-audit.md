# K119｜动力学作用反作用、Solicitation与斜碰撞／旋转扩展审计

日期：2026-11-05  
轨道：作者侧研究；不构成Issue #73独立审稿结论。  
范围：Kant《自然科学的形而上学初始根据》AA IV489–500、537、548–551、555–563；Newton《原理》运动定律II/III及推论I–II、III–V；只补K118提出的局部问题，不重做思想史。

## 0. 本轮裁决

1. AA IV548–549确实另立动力学作用—反作用等量法则，不能把它并入AA IV545–547的机械运动传递法则。康德明确宣称牵引/反牵引、压力/反压力等量；但从“同一相对接近/远离关系”到两端真实力幅数值相等，仍缺独立的量值桥。
2. AA IV551的Sollicitation（瞬时作用/激发）与“加速度的瞬间”提供了局部微分式概念，但没有一般地给出Newton第二定律所需的力—运动量变化比例、方向及时间测度。不能写成“康德已经证明F=ma”。
3. Phoronomy确实包含任意斜角的运动学合成；它不等于斜碰撞的动力学解。AA IV493–494明确区分数学构造与由力造成第三种运动的机械构造；AA IV495又把Phoronomy限定为直线运动，不覆盖曲线运动。
4. AA IV498对两点相互作用规定了连接两点的直线作用方向，因而有中心作用线的文本根据；但这还不是一般刚体碰撞、偏心冲击或角动量定律。
5. 在中心双体模型中，若同时接受等大反向力与中心作用线，则内力总力矩为零；再加上Newton式力—动量变化律，才可推出总角动量守恒。康德文本提供了前两项的候选基础，却没有建立完整的力矩—角动量动力学。
6. “两两相互作用”必须拆成两两反对称、总力可加、每对作用独立于第三体三项。第三类比/共同体原则支持相互作用，不自动证明后两项。K118的全局—局部缺口继续开放，但其pairwise separability用语须作下述精化。

**总状态：** DYNAMIC_EQUALITY_TEXT=EXPLICIT；DYNAMIC_EQUALITY_PROOF_INDEPENDENCE=OPEN；SOLLICITATION_TO_NEWTON_II=NOT_ESTABLISHED；OBLIQUE_KINEMATIC_COMPOSITION=TEXTUALLY_ESTABLISHED；OBLIQUE_COLLISION_DYNAMICS=OPEN；CENTRAL_FORCE_LINE=TEXTUALLY_ESTABLISHED_FOR_POINT_INTERACTION；ANGULAR_MOMENTUM_LAW=NOT_ESTABLISHED；PAIRWISE_INDEPENDENCE=NOT_DERIVED；ROTATION_FRAME=CONTESTED；IP-EQ=OPEN；STRICT_CIRCULARITY=NOT_PROVED。

## 1. Polish：机械与动力学两条作用—反作用法则

### 1.1 AA IV548–549不是同一条法则的两种说法

AA IV548先回顾机械法则：运动传递必须以运动的共同体为条件；若A撞击B，B并非作为绝对静止者单方面接受运动，而是在共同的运动关系中获得相应的运动份额。康德随后明确转折：还有“另一条”，即物质的动力学作用与反作用等量法则，它不是一物向另一物传递运动，而是原初地赋予运动，并通过对方的抵抗同时在自身中产生反作用。

AA IV548:30–35的吸引例证结构是：
- A吸引B，B被迫接近A；
- 等价地说，A抵抗B试图远离A的倾向；
- 因为“B远离A”与“A远离B”在关系上是同一距离变化；
- 康德据此把B对A的抵抗解释为B对A的反向作用，得出牵引与反牵引等量。

AA IV549:01–06将同样结构用于排斥：A排斥B，也就是A抵抗B接近；由于谁接近谁在相对关系上可互换，B也以同等程度抵抗A的接近，故压力与反压力等量。

这一步有真实的原典增量：康德不只说“运动转移等量”，而是明文提出原初吸引/排斥的力也有等量反作用。不能再把K114–K118的问题概括成“康德只有机械碰撞论”。

### 1.2 但“关系同一”与“力幅同一”之间仍有桥梁问题

康德的推理最强处是：相互作用不是单边因果，另一端并非纯粹被动；抵抗属于关系的另一端。最弱处是：从同一相对距离变化可由A趋向B、也可由B趋向A来描述，为什么两端真实动力强度必然有相同数值？

需区分三种读法：

- 关系读法（文本最直接）：两端描述的是同一相对接近/远离关系，故作用与反作用不能被分割成单边事件。
- 力值读法（康德明示的结论）：牵引/反牵引、压力/反压力不仅互惠，而且“等量”。
- 测度读法（仍未完成）：必须说明两端力的强度如何由同一可比较量测定，以及为何关系对称必然约束这个量值，而非只约束方向或相互依赖。

因此本轮不撤销康德的动力学等量主张；争点是论证是否足以支持其量值结论。把“康德没说等量”当批评是错误的；把“康德说了等量”当作证明已经完成也同样错误。

### 1.3 AA IV549的反“运动灌输”论证

康德反对把运动看成从一物逐渐“灌输”到另一物、移动者损失多少接受者就得到多少的模型。其注脚指出，若假定绝对硬体，运动灌输模型会产生与经验及自身应用不合的结果；弹性碰撞中，静止者并非单纯接受移动者让出的运动，而要在压缩弹性物质时施加反向抵抗。

这加强了康德对“真实反作用”的坚持，但仍没有给出任意材料、任意方向和任意时间过程下的通用冲量定律。它是对碰撞机制解释的批评，不是Newton II的替代公式。

## 2. Solicitation：是否隐含Newton第二定律？

### 2.1 Kant文本能确认什么

AA IV551的一般力学附注定义：
- 运动力在某一瞬间对身体的作用，是该身体的Sollicitation；
- 由该Sollicitation所产生的速度，如果能够与时间按相同比例增长，就是“加速度的瞬间”（Moment der Acceleration）；
- 该瞬间必须只含无限小速度，否则会在给定时间内产生无限速度；
- 连续的加速度瞬间依赖惯性法则。

同页又区分表面力与穿透力：压缩空气支撑重量时，表面力本身以有限速度作用，但赋予有限质量物体的速度增量只能是无限小；康德用无限小物质量的有限速度与有限质量的无限小速度作运动量比较。

AA IV537已把机械估计的运动量写成物质量与速度共同决定；AA IV551则把瞬时作用、极小速度增量和时间比例联系起来。这些内容不是空泛词汇，确有局部量化意图。

### 2.2 为什么仍不能认定Newton II已被证明

Newton《原理》第二定律的原文是：运动的改变与施加的动力成比例，并沿施力直线发生。它在《原理》中既处理碰撞瞬时冲量，也处理连续作用的力；George Smith的SEP考证特别提醒，不能把它不加说明地改写成现代F=ma。Newton在定义中还区分加速量与动力量，后者与给定时间内的线性动量变化相联系。

康德AA IV551没有完成以下完整链条：

1. 将每一时刻的Sollicitation定义为可跨不同物体比较的同一力值；
2. 给出该力值与质量加权速度增量之间的一般比例；
3. 给出该关系如何沿力的方向成立；
4. 将瞬时关系积分或组合为任意有限时间的冲量/连续力规律；
5. 说明多力同时作用时，作用量是否按矢量相加。

所以结论不是“康德没有加速度概念”，而是：局部加速度瞬间的概念存在；一般质量加权的力—运动量变化定律未由该段文本建立。

更严格地说，Newton第二定律本身也不能被简单缩成现代F=ma。这里比较的是“力的量值如何决定运动改变”的结构，而非把现代公式倒灌给十八世纪作者。

## 3. 斜碰撞：Phoronomy已经有向量合成，但没有完整动力学

### 3.1 运动学部分：康德确实处理任意斜角

AA IV489–490把同一点的运动合成分为三种情况：同一直线同向、同一直线反向、以及不同直线成角。AA IV492明确说第三种情形的夹角可以是直角，也可以是任意斜角；AA IV493用对角线表达合成运动的方向和速度。

但康德强调，Phoronomy的“合成”不是两个运动作为原因产生第三个运动，而是两个运动与一个合成运动在数学构造中呈现同一关系。AA IV493:11–29明确把几何构造与机械因果构造区分；AA IV494:28–40指出，若要把斜向运动解释为两种力共同造成，就必须引入持续外力或两个力的合成，这属于机械执行，不是纯数学构造。AA IV495又限定Phoronomy只处理直线运动，曲线运动因方向连续改变而需要原因。

因此，K115若把“斜碰撞”概括为“康德没有斜向合成”，应予修正。真正的缺口是斜向运动合成如何转成斜碰撞中的力、冲量和碰后速度。

### 3.2 Dynamics提供作用线，但没有完整接触解

AA IV498将一物质赋予另一物质的运动，在两者都被视为点的条件下，规定为沿连接两点的直线；该直线上只有相互接近或相互远离两种运动。AA IV498–500又把吸引、排斥及排斥造成的弹性/膨胀性质接入物质理论。

这给出一个重要的中心作用线原则：在点相互作用模型中，作用方向不是任意的，而沿两点连线。对于理想点粒子的无摩擦碰撞，这条线可以充当碰撞法线。

然而，斜碰撞的完整解仍需要：
- 将入射速度分为法向与切向分量；
- 确定法向冲量/速度改变；
- 说明切向分量是否因摩擦、接触形状或切向力改变；
- 对弹性、非弹性、持续接触等材料差异给出边界条件。

在额外假定“点粒子、无摩擦、中心接触、没有其他外力”时，切向动量可保持不变，法向变化由接触冲量决定。这是现代模型的条件性推导，不是康德在AA IV498–500中已完成的斜碰撞定律。

## 4. 角动量与旋转：可以搭出条件桥，不能说已经完整建立

### 4.1 中心双体作用的条件推导

设A、B之间的力沿两点连线，且双方等大反向：

\[
\mathbf F_{A\leftarrow B}=-\mathbf F_{B\leftarrow A},\qquad
\mathbf F_{A\leftarrow B}\parallel(\mathbf r_A-\mathbf r_B).
\]

则关于任意原点的双体内部总力矩为：

\[
\begin{aligned}
\boldsymbol\tau_{\mathrm{int}}
&=\mathbf r_A\times\mathbf F_{A\leftarrow B}
+\mathbf r_B\times\mathbf F_{B\leftarrow A}\\
&=(\mathbf r_A-\mathbf r_B)\times\mathbf F_{A\leftarrow B}=0.
\end{aligned}
\]

因此，在另行给出力矩与角动量变化的动力学关系后，中心双体内部作用不会改变系统总角动量。这条条件推导很重要：康德的AA IV498（中心作用线）与AA IV548–549（宣称等量反作用）确实提供了两个关键前提的文本候选。

### 4.2 仍缺少的理论结构

要建立一般角动量理论，至少还需：
- 一般力—动量变化律，才能把力矩连接到角动量变化；
- 对延展物体的质量分布与力作用点作积分；
- 对偏心碰撞、力偶、切向摩擦等非纯中心情形给出规则；
- 对刚体给出转动惯量张量及角速度关系。

在本轮核读的MFNS范围内，康德没有给出一般的力矩方程、角动量守恒定律或刚体转动惯量理论。不能把“有中心力、又有等量反作用”直接等同于“已证明全部旋转动力学”。

### 4.3 旋转参考系问题仍是独立争点

Stan公开稿《Absolute Space and the Riddle of Rotation》进一步批评：康德在真旋转分析中使用相对于旋转材料框架的潜在运动，并把离心作用理解为Huygens式、相对于旋转框架的离心力；Stan认为这种框架是非惯性框架，相关力不符合Newton第三定律。这是对康德旋转理论的强批评，不应伪装成无争议共识，但它足以阻止我们把IV555–563说成已完成Newtonian旋转理论。

**裁决：** 康德能借动态效果识别旋转，也能提出中心相互作用的候选基础；但从现象学旋转识别到惯性系、力矩、角动量守恒及刚体转动的完整推导仍未完成。

## 5. 两两可分离性：本轮对K118作关键术语精化

### 5.1 必须区分三种命题

**A. 两两反对称：**

\[
\mathbf F_{ij}=-\mathbf F_{ji}.
\]

每一对相互作用的贡献等大反向。

**B. 总力可加：**

\[
\mathbf F_i^{\mathrm{int}}=\sum_{j\ne i}\mathbf F_{ij}.
\]

一个物体的总内部作用可以表示为各对贡献之和。

**C. 两体独立性（强可分离性）：**

\[
\mathbf F_{ij}=f(\mathbf r_i,\mathbf r_j),
\]

第i、j对之间的作用不依赖第三个物体k的状态。

A、B、C不是同一个假设。尤其C比A、B更强。

### 5.2 全局质心守恒不推出强可分离性

构造一个对称三体势作为最小结构测试：

\[
U_3=\lambda\left(
r_{12}^{\,2}r_{23}^{\,2}
+r_{23}^{\,2}r_{31}^{\,2}
+r_{31}^{\,2}r_{12}^{\,2}
\right).
\]

它只依赖三体相对距离，因此平移不变；由此总内部力之和为零，系统质心可保持匀速。但某一对之间的力贡献会依赖第三体的距离，例如对r12的导数含有r23与r31。其混合偏导不为零，故不能写成三个彼此独立的二体势之和。

这个模型说明：整体质心守恒可以与真正的三体依赖并存。它并不反驳两两反对称，因为这个三体势仍可把梯度拆成相互抵消的成对贡献；它反驳的是更强的“每对作用只由这一对决定”的独立性。

K118中AB、AC不等量但整体抵消的三体代数模型仍可用于说明“全局总和为零不蕴含指定每对等量”；但它是抽象逻辑反模型，不应冒充一个已建立的、平移不变的Newton式物理势。两种模型回答不同问题，应并列而不混用。

### 5.3 Kant的哲学原则能否补出C？

第三类比的共同体原则与AA IV544–549的互惠论证，能够支持物质间真实相互作用，不只是彼此外在并列。AA IV498也给出两点相互作用的连接线。但这些原则没有直接给出：
- 多体总作用按两体项相加；
- 任意一对作用可以在其他物质保持不变时独立抽取；
- 该对的力幅不受第三体影响。

Phoronomy的合成对象是运动，不是作用力；不能从速度合成自动推出力的叠加。Newton《原理》推论I–II明确处理合力的平行四边形合成与斜向力的合成/分解，而康德的Phoronomy刻意把数学运动构造与机械因果生成分开。

**裁决：** 尚未找到康德哲学中能独立授权强两体可分离性的原则。共同体≠两体独立性；中心作用线≠力的叠加律；全局质心守恒≠局部每对等量。

### 5.4 K118的措辞修订

Newton Corollary IV的证明确实以两体互作用为基本步骤，再向多体系统作聚合；Law III提供两两等大反向作用，Corollary I–II则提供力的合成结构。但这不能被说成Newton Corollary IV已经证明了每一对力都不依赖第三体。后者是更强的两体独立性问题。

因此K118中的“Newton多体推广假定两两可分解”应精确理解为：其证明采用两两互作用的聚合记账；不等于它证明了独立二体势或排除了三体依赖。K119只修正这一术语，不撤回K118发现的全局—局部推论缺口。

## 6. 学术文献取证等级

- **Marius Stan 2015/16，Absolute Space and the Riddle of Rotation**：本轮实读公开稿中关于Huygens式离心力、旋转非惯性框架、Newton第三定律张力及Earth模型的关键段。此为强批评性解释，不是无争议结论。
- **Sheldon Smith 2013，Does Kant Have a Pre-Newtonian Picture of Force in the Balance Argument?**：本轮仍只核对出版商摘要与书目；其论点是反对Warren把balance argument判为前Newton式力概念。未取得全文，不把摘要当作对AA IV548–551的直接裁决。
- **Daniel Warren 2010，Kant on Attractive and Repulsive Force: The Balancing Argument**：本轮仅核对书目记录，全文未取得。
- **Eric Watkins 1998b，Kant’s Justification of the Laws of Mechanics；Watkins 2019相关章节**：本轮未取得可完整阅读的全文。不得将章节预览、目录或二手引用升级为全文阅读。

本轮新增Newton Law II的历史解释采用George Smith的SEP Winter 2024版本；Newton原典则采用Motte/Cajori 1846验证转录，明确不是1687初版影像校勘。

## 7. 终态与未完成项

| 项目 | 状态 | 本轮判断 |
|---|---|---|
| 动力学作用反作用文本 | 已核 | AA IV548–549明确宣称等量 |
| 等量力幅的独立证明 | OPEN | 关系对称到量值相等仍有桥梁 |
| Solicitation → Newton II | 未建立 | 有瞬时加速度概念，无一般力—动量变化律 |
| 斜向运动合成 | 已核 | Phoronomy包含任意斜角 |
| 斜碰撞完整动力学 | OPEN | 缺冲量、接触材料及切向规则 |
| 中心作用线 | 已核 | AA IV498点相互作用沿两点连线 |
| 角动量完整定律 | 未建立 | 只能给出附加前提下的条件推导 |
| 旋转参考系 | OPEN/有争议 | Stan非惯性框架批评仍须独立审查 |
| 强两体可分离性 | 未找到独立依据 | 共同体与中心作用线均不够 |
| IP-EQ | OPEN | 不把可能循环写成已证成 |
| 严格逻辑循环 | NOT PROVED | 尚未证明形式循环 |

## 8. 本轮来源

### Kant原典
- AA IV489–495，Phoronomy：  
  https://www.korpora.org/Kant/aa04/489.html  
  https://www.korpora.org/Kant/aa04/490.html  
  https://www.korpora.org/Kant/aa04/491.html  
  https://www.korpora.org/Kant/aa04/492.html  
  https://www.korpora.org/Kant/aa04/493.html  
  https://www.korpora.org/Kant/aa04/494.html  
  https://www.korpora.org/Kant/aa04/495.html
- AA IV497–500，Dynamics：  
  https://www.korpora.org/Kant/aa04/497.html  
  https://www.korpora.org/Kant/aa04/498.html  
  https://www.korpora.org/Kant/aa04/499.html  
  https://www.korpora.org/Kant/aa04/500.html
- AA IV537、548–551，Mechanics与一般附注：  
  https://www.korpora.org/Kant/aa04/537.html  
  https://www.korpora.org/Kant/aa04/548.html  
  https://www.korpora.org/Kant/aa04/549.html  
  https://www.korpora.org/Kant/aa04/551.html

以上为学院版AA数字德文转录，已直接核读；不是1786 Hartknoch初版逐页影像校勘。

### Newton原典与研究
- Motte/Cajori 1846 translation, Laws II–III, p.83:  
  https://en.wikisource.org/wiki/Page:Newton%27s_Principia_(1846).djvu/89
- Motte/Cajori 1846 translation, Corollaries I–II, p.84:  
  https://en.wikisource.org/wiki/Page:Newton%27s_Principia_(1846).djvu/90
- George Smith, “Newton’s Philosophiae Naturalis Principia Mathematica,” SEP Winter 2024:  
  https://plato.stanford.edu/archives/win2024/entries/newton-principia/
- Marius Stan, “Absolute Space and the Riddle of Rotation”:  
  https://philarchive.org/archive/STAASA-9v7

## 9. K120 handoff

K120不再重做斜碰、旋转和Phoronomy。下一轮只解决一个更基础的问题：

**康德有没有独立于Newton II、第三法则和现代对称势的“力值测度”？**

优先任务：
1. 将AA IV537的质量/运动量、IV548–549的动力学等量、IV551的Sollicitation、IV547/550的原初力前提放在同一张量化依赖图中。
2. 检查康德是否能给出两端力幅的共同测度，而不先借入动量变化率或对称势。
3. 对照Newton Definition VIII的motive quantity、Law II与现代冲量表达，明确每个概念在历史语境中的可比范围。
4. 用K119的三体势模型区分总力可加、两两反对称、强两体独立性，不把三者合并。
5. 仅在合法全文实际取得时升级Watkins1998b/2019、Warren2010、Smith2013的证据等级。

**不得重复：** K100–K119已完成的A/B思想史、Newton Corollary IV/V、Phoronomy斜向运动合成、Stan旋转批评。  
**盲审：** Issue #73第一阶段继续禁止预读K119及proof map §39；不改变其原有允许材料范围。  
**工程：** PR #66保持Open/Draft、不合并；不创建、启用、触发或运行GitHub Actions/CI。
