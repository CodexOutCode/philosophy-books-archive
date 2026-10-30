# BK3 证据纠偏｜Kahn「必要理由」与 Keeling「二阶理由归属」不得混推（2026-10-31）

**范围**：对既有 `BK3_C5/C6` 的原作者全文复查与 E03/E05 **原位修订**，不是新项目、不是第五轮或新的独立哲学审稿。首批仍限AA4:393–400/P002 AA397–400；AA4:407为跨段文本约束。AA版文本仅 D1 数字转录，1785原印及V008两版原图未取得新证据，独立0/7。

## 1. 从原作者条款开始，而非从我们偏好的反事实形式开始

[Kahn 2026, §1第110–115段](https://onlinelibrary.wiley.com/doi/full/10.1111/phin.70036)把一次从义务出发的**主要动机**定义为「认识到行为有义务」是做它的充分理由，把**次要动机**定义为「认识到行为被允许」是做它的必要理由；又明确区分动机强度与其在实际 `Maxime` 中的角色。后者准则须同时含有非道德的正向理由、以及道德法则的限制性理由。**Kahn没有在该处把「必要理由」明文定义成「去掉许可认识以后，外在的肢体动作绝对不发生」的固定动作结果 `but-for` 条件。** 同样，不能直接断言他**明确**选用“理由化动作token”或“具体目的选择”作为反事实对象；本文对此作三个**研究者竞争形式化**，一概OPEN：

- `K-DEED`：必要性目标是相同外在可见动作是否发生；
- `K-ACTION-QUA-MAXIM`：必要性目标是行动者是否**以该实际准则/理由结构**做了此次行为；
- `K-END-WITHIN-PLAN`：必要性目标是作为该计划的一部分选择同一受允许的正面目的。

若只在`K-DEED`上构造反例，却声称已反驳Kahn的整个准则理论，就是将争议性的行动个体化作为预设。三个形式化不是他论文亲给的形式逻辑，因此都不应标`AUTHOR_ASSERTED`或`EXEGETICALLY_SETTLED`。

## 2. Keeling有两个必要的组成条件：E03旧标记过强

[Keeling 2024, §3.1](https://onlinelibrary.wiley.com/doi/full/10.1111/phpr.13069)明确采用**混合式二阶归属**：
1. `CAUSAL_SUSTAINING`：某二阶理由实际导致/维持主体**依据某一阶理由**行动；
2. `DOXASTIC_APPRAISAL`：主体基于二阶理由倾向于把该一阶理由视为「此情境中合宜的理由类别」。这种倾向无需每次明确意识到，但不是焦虑、压迫或习惯的纯物理关联就足够（§3.1关于brute force的反例）。

[Keeling §3.2.1](https://onlinelibrary.wiley.com/doi/full/10.1111/phpr.13069)另外讨论**排除性二阶理由**：它真正在动机上排除本会起作用的一阶理由，还要有「这个理由类别不合宜」的规范性倾向。不能将`VETO_IN_MAXIM_TEXT`、`OUTWARD_ACTION_CHANGES`、`ACTUAL_EXCLUSION`、`NORMATIVE_REASON_KIND_APPRAISAL`混为一项。Keeling也区分主体响应**貌似**理由与客观存在的有效理由（§3.2.2）；主观合理化≠法则实际有效。

**明确纠错**：原E03设定`A_0=A_1`而`reason_0≠reason_1`，这只证明外在行为与行动理由可以分离。在原设定**没有额外给出**主体基于该高阶理由作合宜类别判断的证据，故`KEELING_HYBRID=NOT_ESTABLISHED`；旧`ACTIVE_STIPULATED`（容易被理解为完整二阶归属）下调为`CAUSAL_REASON_SHIFT_STIPULATED_APPRAISAL_NOT_ESTABLISHED`。即便有了两项，也**不能**推出Kahn所说的必要理由或AA400严义`aus Pflicht`。

## 3. E05的双重否决不能单靠一个but-for探针认证

原E05刻意设定两个限制同时存在：去掉其中一个，受限选项仍因另一个而未出现。单一`BUT_FOR(A)`结果不变，**不能推出**被移去的限制没有作用；但反过来，**也不能仅由“有两个禁令”或文本中的限制性条款，证明两种动因已在此次真正发挥排除作用**。它们可以在思想实验中被另行设定为真实起作用，但这时“真实”是**情景前提，不是测试的结论**。

在[Keeling2024 §3.2.1](https://onlinelibrary.wiley.com/doi/full/10.1111/phpr.13069)框架里，须检验「假若没有相关排除理由，主体会不会依那一阶理由行动」以及限制何以保持某理由不被采用；有过度决定、背景变动或真正无法观察的反事实时，`EXCLUSION_BASING`维持`NOT_ESTABLISHED`，不杜撰现代因果推断的唯一答案。E05的机读字段现在要明确标`MORAL_VETO_STIPULATED_NOT_INFERRED_FROM_SINGLE_REMOVAL`，并检查`DOXASTIC_APPRAISAL=NOT_ESTABLISHED`。

## 4. 原典上限与现代模型的关系

[康德AA4:400.10–16](https://korpora.org/kant/aa04/400.html)谈`aus Pflicht`所要求的原则决定地位；[AA4:407.01–15](https://korpora.org/kant/aa04/407.html)断言经验和严格自省仍不能使我们完全确信内在行动准则**仅仅**基于道德根据。Mandle2024 [§3](https://www.cambridge.org/core/journals/kantian-review/article/maxims-responsibility-and-causal-laws/8CBAFBAD3236878341721ABCE6CABA87)将有限的反事实行为作为可撤销的准则归属证据，而非绝对证明。现代二阶理由哲学可以给对抗模型提供机制，却不能替康德完成G₂客观法则权威或BK3_SCOPE_SECONDARY历史归属。

## 5. 四步可执行审稿协议（已落实在旧JSON和校验器）

1. 为比较固定`TARGET`：外显动作、理由化行动或计划目标。没有固定对象不得声称`NECESSARY`已经检验。
2. 对Keeling分别核`CAUSAL_SUSTAINING`与`DOXASTIC_APPRAISAL`；只满足一项不得归作完整二阶理由归属。
3. 若是排除型，额外审`EXCLUSION`与理由类别判断；一个禁令没有改变外显结果，不得单独作为其真实作用的正证或反证。
4. 独立核`OBJECTIVE_C`、康德AA400真正决定根据与行动价值归属；保持`UNDETERMINED`合法。AA407要求不通过现实行为/自述宣称纯粹心理机制得到确定证明。

**结果**：E03/E05从“可能被看成已证明”降级到“反例只否定特定无效蕴含”；`BK3_C5/C6`继续OPEN，原10案例/16负例保留、不无限增长案例数。下一研究可有界检查「到底如何个体化行动」以及Herman对许可动作严义价值争议，不把旧疑问重新包装成已证。PR#38仍Draft，不自动Ready/merge，不触发GitHub Actions/CI。
