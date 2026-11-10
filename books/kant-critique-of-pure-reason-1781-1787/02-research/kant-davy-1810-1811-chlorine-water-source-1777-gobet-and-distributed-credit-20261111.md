# 氯的身份、氧的来源与科学贡献的分工：Davy 1810–1811一手论文、Gobet 1777影印馆藏及Chérubin实验建议的比较

**日期：2026-11-11｜性质：作者侧非盲化学史／科学哲学研究。** 承接本分支 `kant-cherubin-1679-boyle-sealed-vessel-test-duclos-1667-prior-causal-models-20261111.md` 和 `kant-bayen-1775-rey-copy-transmission-lavoisier-1789-language-acid-theory-survivals-20261111.md`。不属于Issue #73独立盲审第一阶段；不读作审稿通过；不改K127暂停决定；不合并PR #66；禁止创建、启用、触发或运行Actions/CI。

## 0. 本轮真正获得的新材料、读到的层级

1. **Davy 1810原始论文的可核书目信息。** Humphry Davy, “Researches on the oxymuriatic Acid, its Nature and Combinations; and on the Elements of the muriatic Acid…”, *Philosophical Transactions of the Royal Society of London* **100 (1810):231–257**, 宣读1810-07-12。皇家学会保存1810年相关原始手稿馆藏；本轮未逐页目视当年印本及手写原稿，因此此条是`1810_JOURNAL_BIBLIOGRAPHY_IDENTIFIED / 1810_FIRST_PRINT_FACSIMILE_UNREAD`。馆藏检索可从 https://makingscience.royalsociety.org/s/rs/page/collections 继续；书目印页也见1894再版的出处脚注。
2. **1810和1811作者原文的历史重印本确已实际读到印页图。** *The Elementary Nature of Chlorine: Papers by Carl Wilhelm Scheele and Humphry Davy*, Edinburgh: Alembic Club Reprints, No. 9 (1894)。全书数字扫描：https://upload.wikimedia.org/wikipedia/commons/1/14/The_elementary_nature_of_chlorine_-_papers_%28IA_b21724908%29.pdf 。实际目视该1894实体印本**印页27、37、40、60**，并对相关相邻段阅读提取文本，分别涵盖氧的来源论证、替代实验说明、1811论文开端和`chlorine`命名。该本是Davy一手作者论文的**后世选编重印**，不是1810/1811 *Philosophical Transactions* 初印原貌，也不是未经编者干预的外交式转录。
3. **选编的删节边界不可省。** 重印说明1810原刊论文100卷pp231–257中pp251–257未照录；1811长篇论文101卷pp1–35也有部分段落删节（1894编辑脚注提示其省略中间原文）。本研究只能对**读到的已重印段落**作结论；任何“完整1810全文均无……”主张不能从选本推出。
4. **1811命名段印页60已目视。** 原文建议`Chlorine, or Chloric gas`，根据显著的**颜色**命名，特意说明即便后来证实它为含氧化合物，名称也不必被视为错误。卷首或重印本其他年代作者的后记不得误署为1811正文。1811 Bakerian Lecture于**1810-11-15**在皇家学会宣读，1811期刊刊行；必须区分宣读年与刊行年。
5. **Gobet1777再版整本数字馆藏确认，但目标原页未打开。** Zurich Zentralbibliothek / e-rara, Jean Rey, *Essays…* reprint edited by Gobet (Paris, 1777), 馆藏号 **NP 1683**，永久链接 https://doi.org/10.3931/e-rara-41988 ，PDF候选 https://www.e-rara.ch/download/pdf/12260590.pdf 。已经定位数字化整本与书目身份，**未成功目视其中Chérubin摘录的具体原印页（此前资料约p215）**。不能从“已数字化/有全文检索”升级为“目标页已目视校勘”。
6. **Chérubin1679原刊书目仍有目标页缺口。** *Effets de la force de la contiguité des corps*, Paris: Couterot, 1679，`De l’imperméabilité du verre`约始于原印p343。已有书目/旧史学引文，但**本轮仍未目视p343以下段落或1679原著具体实验数字**。不把1923 Metzger所引经1777 Gobet摘录当作1679字形直接证据。
7. 追加控制材料：Davy 1812年自己的兄弟 John Davy 发过“On a Gaseous Compound of Carbonic Oxide and Chlorine”, *Philosophical Transactions* **102 (1812):144–151**，宣读1812-02-06；提供独立发表的后续实验主体。这份1812论文的公开全文转录见 https://web.lemoyne.edu/Giunta/jdavy.html 。本轮核其开头、光照混合干燥氯和一氧化碳与竞争性说法的冲突；**其原印页图未核**，仅作为扩展线索，不能把1812后续事实倒算为1810论文已证明的事实。

## 1. 1810年的核心争论：读到“有氧产出”却找错了来源

18世纪常见的分析把所谓`oxymuriatic acid`（现代氯气Cl₂）视作盐酸基或盐酸与氧的化合物；盐酸气体又可能被看作包含化合水。两种互相支撑的假设一旦联立，实验里出现的氧、水就容易全部指向待检物质自身。

Davy在1810已印的实验讨论里给出重要**竞争机制**：
- 在有水、金属氧化物参加的操作中取得氧气或水，不能直接证明氯气或氯化氢原来就含有游离或结合氧。原来投入的**水和金属氧化物**同样可能提供氧。即`OXYGEN_DETECTED_AFTER_REACTION`并不蕴含`OXYGEN_IN_CHLORINE_BEFORE_REACTION`。
- Gay-Lussac与Thénard此前的大量实验提供了重要实际事实，Davy没有假装它们不存在；他承认他们曾指出氯气可能是单质的一种解释，却并未建立这种解释为其最终认同的普遍理论。不能说这两位“从未想到”单质可能，也不能说提出候选假说=已确证。
- Davy的实验作为反向检验：在尽量隔离已知含氧物及水的条件下，尝试将氯气分解或找出必需氧；同时观察氯和氢结合所得的盐酸气体，与金属发生的不同反应。
- **对试剂本身的盘点**是本案真正推动认知的步骤：以前也观察到产物，但无法排除氧从湿气/金属氧化物迁入，后来改用无氧解释并设置可比较的反应链。这与17世纪锡金属灰增重争论中`AIR_AS_CARRIER`与`AIR_AS_REACTANT`的区分相似，而不是同一化学反应。

用今天的简式表达（**仅为现代读者的反应守恒辅助，不是1810作者写法**）：
`H₂ + Cl₂ → 2 HCl`；
`Zn + 2 HCl → ZnCl₂ + H₂`；
`HgO + 2 HCl → HgCl₂ + H₂O`。
第三式尤其表明：生成水并不意味着酸在入反应之前必然含氧；氧可来自金属氧化物。不同汞盐反应条件的准确产物和配比不能被该演示式直接替代，须按原史料逐例核对。

**结论强度的节制**：在1810的可观察条件里始终得不到某种待检氧组分，支持`SIMPLE_CHLORINE`优于`OXYGENATED_CHLORINE`；它不是从有限实验逻辑上证明“物质绝对不可再分”。1811 Davy明确使用近似`as far as our knowledge extends`的限定语，正合其证据主义立场。

## 2. 三组真实实验事实：不能把一条理论判断冒充一人全做

### 2.1 电与汞；干燥条件下的钾

1810已重印论文记载：使一体积盐酸气体在汞参与下受伏打电作用，盐酸气体被消耗，得到甘汞（calomel），氢气约为原酸气体**0.5体积**。在干燥汞上用钾的实验里，投入盐酸气体20体积，释放氢约9–11体积。这里的近似比例是一手作者报告的历史数值；没有对原器具、温压、误差、可重复性作现代独立检验。

历史贡献：这给`muriatic acid`含氢、金属盐源于相应氯化结合提供**定量交叉线索**，但不能单凭一个比例确定所有原子论细节。现代解释的`HCl`是后见化学语言，不应当作当时Davy的完整分子结构原话。

### 2.2 John Davy的加热锡、锌实验

同篇1810作者**明确写出**其弟John Davy仔细使用加热锡、锌处理盐酸气体，同样释放约一半体积氢气，并得到与金属在旧称`oxymuriatic gas`中燃烧所得相同类型的金属盐。这是典型`EXECUTED_BY_COLLABORATOR, REPORTED_IN_LEAD_AUTHOR_PAPER`：不应把所有台上操作笼统归于Humphry个人，也不能把“弟弟完成部分实验”夸大为完整理论由弟弟单独提出。

后续1812独立论文进一步证明John Davy不仅仅是助手：对干燥一氧化碳与氯气的光反应，他直接与Gay-Lussac/Thénard及Murray的“未观察变化”说法竞争。**这属于后续独立实证研究，不纳入1810首篇已证范围。**

### 2.3 气体是否真实包含氧？干燥不等于无水绝对证明

Davy还尝试使氯气与氢气尽可能干燥、在常温下化合，反对把少量冷凝一概当成氧含量证据。他坦率承认难以完全避免凝结，且凝结程度随除水更彻底而减小。这种**承认不完美控制**比“干燥已彻底无水”更符合原始论证：某条分辨来源的实验可能提供明显支持，但仍需要其他试剂/环境下的独立汇合。

从`WATER_PRESENT`到`OXYGEN_SOURCE_IDENTIFIED`必须有源追踪，不能直接从气体名或产物名倒推。

## 3. 1811更彻底的“语言实验”：把理论赌注从名称里拿走

1894重印**印页60**实际图像载有Davy 1811讲演的命名建议：
- 用绿色外观取名`chlorine`或`chloric gas`，而不再用`oxymuriatic acid`，后者语义已经把“它是酸/含氧”的尚在竞争中的学说当成观察事实。
- 更难得的是作者**特意保留可错性**：以后哪怕证明它含氧，是个化合物，也不会使以颜色命名本身成为错误。
- 这是`NOMENCLATURE_NOT_OVERCOMMITTING_TO_COMPOSITION`的一次历史实例，但不能反推所有现代理化名称都中立；例如oxygen“成酸者”的命名历史恰好承载一个被推翻的过宽分类理论。

这直接与Lavoisier1789`faits-idées-mots`（事实—观念—词语）教学理想进行建设性碰撞：名称既可以承载当代最优分类以帮助学习，也有可能把后来错误的解释沉淀成不可见前提。Davy不是不顾命名体系，而是设计了在假说更新后仍能稳住指称的名称。

### 不得夸大的命题

1820以后我们知道`Cl₂`是元素分子，`HCl`是氯化氢。1810–1811论文中“elementary body”是**当时可分析的物质分类结论**，不能直接译成“Davy当年已提出Cl₂双原子结构”；也不能说`chlorine`这个词一改，氧酸学说就被全欧洲立即接受为错误。贝采里乌斯等化学家的后续抵抗、碘等卤素的后来分类均显示争论持续。

## 4. 五种科学功劳不能互相吞并

| 研究者/文本节点 | 真实可分功劳 | 不能因此追认 |
|---|---|---|
| **Samuel du Clos（1667旧学院记录经1923转引）** | 在细锑粉煅烧增重和颗粒粗细方面留下有意义的操作线索；猜测空气携带杂质微粒 | 不等于氧作为独立反应物的识别，亦未核1667原档 |
| **Robert Boyle（1673）** | 真实密封瓶煅烧和开瓶气流、瓶的相关对照 | 不等于已经建立封闭系统物料平衡；透玻璃解释未被实证排除 |
| **Chérubin d’Orléans（1679）** | 文本经Gobet1777、Metzger1923指向**全瓶密封前后/开瓶后称重的正确对照建议** | 目前没有其本人依建议实做并留数字的证据；开瓶吸湿机制不是正确氧化原因 |
| **Lavoisier（1774等）** | 实际跨容器/气体/固体的称重体系及由此建立空气参与煅烧的定量解释路线 | 不等于所有前人的建议均无价值，不等于1789酸都含氧全称命题为真 |
| **Scheele（1774前后实验，1777公开著作）** | 较早制得并表征后来称氯气的物质，以当时燃素观念解释其化学关系 | “发现对象”不等于已证明现代元素身份；不能静默把脱燃素等同现代精确结构 |
| **Gay-Lussac & Thénard（1809–1810）** | 大量气体和水参与的化学实验，并认真讨论氯可能为简单物质的候选解释 | “提出可容许的可能”不等于坚定公开捍卫并完成其证据链 |
| **Humphry Davy（1810–1811）** | 定量与来源反驳并列，形成可竞争的无氧解释；1811制定较理论中立的`chlorine`名称 | 不能一人独占所有前驱实验，或证明1810已经现代式彻底不可分 |
| **John Davy（1810实验、1812独立论文）** | 锡/锌等具体实验并由兄长明确致谢；后续独立研究一氧化碳与氯的光反应 | 不能因为协作实验被引用就说他单独提出Humphry的全部理论 |
| **Bayen（1775）、Gobet（1777）** | 对Rey1630旧书实物寻找、补抄、重印编辑，让旧假说进入后来争论 | 不等于自己最初发现金属煅烧增重，或他们接触的本子等于1630未改初版 |
| **Lavoisier/Paulze-Lavoisier实验工作台** | 多人实验记录、索引和文献组织使结果可复制、可争论；具体署名和笔迹仍待原件 | 无具体纸页笔迹证据不得将某条草稿删改归责给某一记录者 |

**价值评估模型（不设唯一冠军）：**
1. `QUESTION`：是否首次清楚指出真正缺失的测量或歧义？
2. `DESIGN`：是否提出能够区分竞争机制的对照？
3. `EXECUTION`：谁实际操作、记录、校准，什么数字留存？
4. `INTERPRETATION`：谁用不循环的理由确认来源/因果，排除哪类反模型？
5. `COMMUNICATION`：谁整理、发表、再版和传播，使别的研究者可独立检验？

这些坐标可以发生在不同作者、年代，也可能跨同一人多次修正；“比别人更早”不自动覆盖另一人在设计或操作中的更高独立贡献。尤其不能由`earlier similar suggestion`直接声称`later deliberate plagiarism`：影响路径需要已读、引用、藏书、通信等证据。

## 5. 三项最强压力测试，而不是给胜利者颁奖

**CM-DA-01｜有氧产物但不含氧试剂。** 若体系有金属氧化物、水，而生成水/氧，旧学派与Davy模型都可能与观察相容；只有明确试剂源、隔离/更换水和氧化物，才能提升分辨度。Davy指出来自水的备择机制，是对竞争假说的实质挑战。

**CM-DA-02｜无水条件的假阳性自信。** “已尽力干燥”可能残留水；因此一次未观察氧不能逻辑证明绝对不含氧。需多反应剂、多对照和对产物比例的收敛证据。Davy自承少量凝结，更准确的表述是证据渐强而非瞬间绝对演绎。

**CM-DA-03｜正确旧实验设计但错误旧解释。** 即使找到Chérubin1679整瓶称重建议的逐字原印，也只可提升其`DESIGN`评级；不能自动提升到`EXECUTION`、`IDENTIFIED_SOURCE`及`CHEMICAL_SPECIES`。除非发现其实际测量原始表格，必须坚持`PROPOSED_NOT_DOCUMENTED_EXECUTED`。

## 6. 康德哲学项目最有用的反哺：认识论的三种桥梁

这并不是说康德本人受过Davy影响（Davy1810晚于康德1804去世），而是用一例后出的科学案例校准我们处理**先验可说明的可能性/历史上实际操作/经验上成立的因果**时的门槛。

- `FORMAL_POSSIBILITY`：一种实验设置在逻辑上可区分两个来源；
- `ACTUAL_PERFORMANCE`：有人在真实器具、材料、环境中完成操作并产生数据；
- `CAUSAL_IDENTIFICATION`：数据经适当反模型比较支持某一物质来源；
- `LAWLIKE_GENERALIZATION`：结论是否跨物种/场景或满足后来的更一般的理论？

前者不能自动推出后者。比照K121–K126的`mass ratio`、`action–reaction`，形式对称和测量装置建议不是一般力值等同已经证明；现实的经验量值桥梁仍应独立论证。别用历史成功事例假装已解除康德第三定律IP-EQ开放问题。

## 7. 本轮验收、限制与下一深广研究

**作者侧成果真正已获得：**
- 1894 Davy历史重印原页目视印页27/37/40/60，和正文相邻节核读；建立1810–1811宣读/刊行、后世重印和删节三层元数据。
- 明确1810 Davy亲自承认Gay-Lussac/Thénard的来源实验与简单物质备择；同篇明确署名弟弟John Davy锡/锌实验，不再单人英雄叙事。
- 1811命名原页确见：名字按可观察颜色而不把未定元素性强行写进名称。
- 1777 Gobet实物再版的机构扫描**已定位**且馆藏号确定，尚未成功打开Chérubin目标页图；1679 p343也仍未实读。
- 保持`PRIMARY_AUTHOR_TEXT_IN_1894_REPRINT`与`ORIGINAL_1810_JOURNAL_IMAGE`、`1894_EDITORIAL_OMISSIONS`分别标记，不混证据等级。

**仍不能宣称：**
- Chérubin1679 p343实物/1777 Gobet特定摘录印页的目视校勘、1679曾执行整瓶称重；Davy1810/1811原刊逐页外交式对校；18世纪其他实验者全部器具的数据完整复测；任何独立盲审通过。
- 绝不声称“氧气参与氧化反应的拉瓦锡理论全错”：已被推翻的是**氧为一切酸的必要组成部分**这种过宽全称学说。

**下一完整研究单元，深广各一条：**
- **深轴**：尝试e-rara馆藏图像/全文的指定页段读取（Gobet1777含Chérubin印页），平行寻找1679原初印p343+。拿到真实页图才做`1679→1777→Metzger1923`三层逐句异文，特别检索“实际称量数字/过去时动作词”，没有图则冻结为`IMAGE_GATE_PENDING`。
- **广轴**：核1810–1811 *Phil. Trans.* 初刊全段并与1894选编删节比较；再读1812 John Davy光照CO+Cl₂实验及1814 Gay-Lussac在氯解释中的后续接受，把`ORIGINAL_PROPOSAL / DATA_OWNER / THEORY_ADOPTION / LATER_ACCEPTANCE`分开。避免只在同一位人物处无限延展。
- **交接安全**：此文只保存在`research/issue73-nonblind-source-audit-20261105`非盲分支，不得供Issue #73第一阶段盲审者预先阅读；PR #66维持Open/Draft未合并，K127暂停，禁Actions/CI。


## 8. 新广轴实读：John Davy独立辩论与Murray的最强替代理论

本轮又直接读取Andrew Lacey, **“New Light on John Davy”**, Lancaster University作者稿公开PDF的引言、助研关系和**John Murray论战的连续论证段**（原稿约印页14–16），https://eprints.lancs.ac.uk/id/eprint/133844/1/New_Light_on_John_Davy_final_revised.pdf 。这是一份**现代档案史研究的作者公开稿**，引用了新发现的John Davy私人手稿和书信；**本轮没有直接目视这些18–19世纪手写原件，PDF目标页图工具未能显示，读的是检索出的出版页文字**。因此在证据账里属于`MODERN_ARCHIVAL_SCHOLARSHIP_TEXT_READ`而非`JOHN_DAVY_MANUSCRIPT_VISUAL`。

真正新增的问题并非“谁先发现氯”，而是**怎么可能在既有实验数据面前，仍有一位合理对手坚持另一解释**。Edinburgh化学家**John Murray**（1778–1820，勿与同名出版商混）在1811/1812仍提出如下反模型：

- 假定独立的盐酸气体含有作为本质组成的**结合水**，那么氯（其时`oxymuriatic acid`）和氢形成盐酸时，产物水可以说来自氯里原本所含的氧；这不是仅靠气体总体积一条事实就可直接驳倒。
- 木炭在某些条件下不使氯如预期发生变化，也可以用“木炭未能提供形成盐酸所需水”的辅助假设解释，而不是承认氯无氧。重要的是把辅助假设摆到台面上，指出**同一阴性实验的不同预期条件**。
- John Davy怀疑Murray气体**纯化和干燥不足**，因此将争论重新落在可检查的实验控制上。1812秋在爱丁堡College Laboratory，在多位科学家观察下使盐酸气与氨反应；其报告称只出现近乎不可见的微少露滴，反对产物必须显著含水的模型。完整实验结果后来以John署名文本发表于**1813年** *A Journal of Natural Philosophy, Chemistry, and the Arts* 34:68–72。

这里务必区分`EXPERIMENT_DATE_1812`、`PUBLICATION_DATE_1813`、`REPORTED_BY_JOHN`、`ENDORSED_BY_HUMPHRY`。Humphry 1812-10-25信鼓励弟弟就Murray断言写短文，不能据此让Humphry自动占有John亲身操作和另文论辩的功劳。Lacey列出John在1811/1812于Nicholson期刊**多次正面回击Murray**，说明他不仅是1810兄长论文里一位“被提及的助手”。

尤其不应把所谓“争论已结束”作为客观结论：Lacey指出那是Davy兄弟及其支持者的看法，**Murray其后继续提出反对意见**。由此新增方法`PARTICIPANTS_DECLARED_SETTLED` ≠ `RIVAL_ACCEPTED` ≠ `SCIENTIFIC_COMMUNITY_CONSENSUS`。科学证明、公开见证、竞争者接受、后来教科书定论具有不同时间索引。

**与1790前历史线的互证，不是年代混同：** Chérubin正确建议未实际执行，Lavoisier建立密闭多时点称重；1810 Davy实际多路线分辨反应来源，但不同学派仍能用未独立鉴别的“结合水”作补充解释；John Davy于是将争论推进到明确可质疑的纯化条件和公开重演。四件事在历史细节上完全不同，但都是从`可能正确的解释`到`可挑战的分辨试验`再到`公开传播`的案例。

未完成：尚未直接读Murray1811原刊全文及John1813实物印页，也未实核Lacey所引John私人笔记笔迹；所述学术史叙述不得冒充亲验历史材料。

## 主要资料链接（核查指路）

- Davy 1810／1811本人作者文本的1894扫描重印：https://upload.wikimedia.org/wikipedia/commons/1/14/The_elementary_nature_of_chlorine_-_papers_%28IA_b21724908%29.pdf （尤其1894印页27、37、40、60；附编辑省略脚注）
- 皇家学会1810原稿馆藏：Royal Society catalogue Davy, “Researches on the Muriatic Acid...” （原件身份线索，未读手稿页）
- 原始1810期刊DOI：https://doi.org/10.1098/rstl.1810.0016
- John Davy1812历史论文转录：https://web.lemoyne.edu/Giunta/jdavy.html
- Gobet1777数字化馆藏：https://doi.org/10.3931/e-rara-41988 （目标Chérubin页尚未目视）
- 现代/后出研究辅助：Thorpe, *Humphry Davy: Poet and Philosopher* 1896，https://www.gutenberg.org/files/54862/54862-h/54862-h.htm ；不能把此后世传记冒充1810实验记录。
