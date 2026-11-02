# 可编辑论证图谱规范 v0.1

## 节点字段
id（永久唯一）；kind；label；version（A/B/A+B/secondary）；anchors（A/B 页码、项目段落 ID、必要 AA 定位）；status（verified-text/reconstruction/contested/open）；evidence_type（T/TR/A/I/C/H/E）；rationale；source_refs；revision_trigger。

节点类型：CLAIM、PREMISE、IMPLICIT_PREMISE、BRIDGE、CONCLUSION、DEFINITION、COUNTEREXAMPLE、OBJECTION、REPLY、OPEN_QUESTION、TEXT_ANCHOR、INTERPRETATION、SOURCE。

## 边字段
id、from、to、relation、status、version_scope、anchor、warrant、alternatives、revision_trigger。

关系类型：SUPPORTS、REQUIRES、INFERRED_BY、QUALIFIES、CONTRADICTS、REPLIES_TO、INTERPRETS、ANCHORED_IN、VARIANT_OF、DEPENDS_ON。

## 图例纪律
- 原文明确关系与研究者重构用不同样式。
- “支持”不默认等于演绎蕴含；溯因、类比、解释、条件必须明示。
- A/B 差异用 VARIANT_OF 连接不同文本节点，不合并成同一原文节点。
- 未核页节点不得标为 verified-text。
- 反对意见与回应分别建节点。
- 每条关键边都回链原文或具体二手来源。
- 样例图谱必须注明是 schema demo 还是已核验论证，避免把占位节点当成研究结果。

## D8 局部论证图（尚未视觉验收）

新增文件：pilot-b-d8-argument-map.json。

- 当前包含 72 个节点、89 条边，覆盖 A116–A130、B §§21–27，以及 §26 形式直观脚注的解释争议。
- 顶层状态标记为 PARTIAL_ARGUMENT_MAP_TEXT_CHECKED_NOT_INDEPENDENTLY_AUDITED_OR_RENDERED；它是有界研究图，不是已通过独立审计的完整论证图。
- 原文文本状态、研究者重构与竞争解释必须分开；B 节点当前根据学院版转录核读，不代表 BBAW 原版页图已核验。
- JSON 结构复检已通过：节点与边 ID 无重复，所有边的端点存在。详细的 39 行推论审计另见 01-sources/pilot-b-section26-premise-bridge-audit.csv。D11 新增 Kim 2023 的三任务解释节点，并明确统一争论与证明结构争论分属不同分析轴。真实渲染与视觉审查仍未完成。
- D12 新增节点：任务功能交织、章节顺序解释的推测性、形式直观桥接与例子到普遍结论的推广风险；图谱仍未独立审查或真实渲染。
- D13 新增 Pendlebury 竞争解释节点：区分 M 段形式直观推理与 L 段想象力综合推理；图谱仍未独立审查或真实渲染。
- D14 新增节点：AA III 126“同一种自发性”、McLear 两种统一、Onof 内容／生成条件区分与 Kim 的普遍范围压力测试；D16 审计依赖语义、统一规则依赖与非循环性，D17 细分 J/A/M/E/L 并重构前提链。当前图谱仍未真实渲染或独立验收。


## D19 scope extension (not yet visually accepted)

- The graph includes J/A/M/E/L text-anchor nodes and Laiho's distinction between immediate particularization and successive apprehensive synthesis.
- Current structure: 64 nodes / 79 edges; duplicate IDs and edge endpoints were checked by script, but source-by-source review, rendering, and independent audit remain pending.
- Scope discipline: do not equate nonconceptual content with noncategorial synthesis; preserve both the universal wording of B164 and its 'insofar as connected' qualifier.


## D20 scope extension (not yet visually accepted)

- The graph includes §27 nodes distinguishing thinking an object from cognizing a thought object, and an open question about Laiho's direct particularization.
- Current structure: 68 nodes / 84 edges; structural checks passed, but rendering and independent review remain pending.
- Treat §27 as a boundary text, not a decisive verdict for conceptualism or nonconceptualism.


## D22：分解性综合竞争解释（未视觉验收）

新增 I-D22/O-D22/Q-D22 节点与 I-D22-E01–E05 关系，将 A505/B533、B160–161、B164 三组原文定位区分开，并标明 Rosefeldt 2022 **只有书目/摘要及 SEP 详细综述核读，原论文全文未直接核实**。图谱目前 72 节点/89 边。结构检查通过不等于真实渲染或独立哲学内容审查；图谱仍为研究中版本。

## D24–D25｜三论域和整体—部分优先关系（未视觉验收）

- D24 追加 `P-D24-01`（A524/B552 有界空间无限分割的原典转录事实），限定 D22 对 Onof 域转换异议的过强读法。
- D25 追加 `O-D25-01`（Onof 的更深部分条件/整体优先性异议）、`Q-D25-01`（有界可分 D2→无限给定 D3 的开放桥梁）与 `I-D25-01`（P25-A/B/C 反模型）。
- 7 条边 `I-D25-E01`–`I-D25-E07` 明确将 **分割可能性** 与 **分解机制的必要性**、**整体给定**、**普遍范畴有效性** 分开。
- 当前结构：**76 个节点、96 条边**。本结构计数以 D25 提交后版本为准；上文 D20/D22 的 68/84 与 72/89 是历史阶段快照。
- 尚无真实图谱渲染／独立视觉验收。原版页图、Rosefeldt 正式全文与独立哲学审查未完成。结构预检不等于 GitHub CI 通过。

## D26｜world-unity 的双综合（未视觉验收）

新增 `S-D26-01`（2026 SEP 正式二手解释），`I-D26-01`（分解 H + 构成 U-local/U-world），`Q-D26-01`（无限未定目标能否被构成综合），`Q-D26-02`（构成综合到范畴以及 B164 经验全称域）及 `I-D26-E01`–`I-D26-E06` 六条关系。

本轮计划图谱状态：**80 节点 / 102 边**。图谱仅为结构化论证假说，未真实渲染、未独立视觉审查、未学术内容验收；KCPR-057 是 SEP 二手解读而非 Rosefeldt 原论文。


## D27 扩展（2026-10-28）

D27 追加 S-D27-01（Sutherland 2021 第五章**官方摘要**）、I-D27-01（局部到整体量词问题）、Q-D27-01（world-unity 的穷尽式/规则式/单一模式分叉）三个节点与四条关系边；在 D27 更新时图谱为 **83 节点/106 边**。节点证据等级明确区分来源摘要、研究者反模型和未决问题。后续真实渲染/独立学术审查仍为 OPEN；此计数为快照，接手时必须重新计算。

## D28｜给予、客观判断与范畴桥（未视觉验收）

新增 `P-D28-01`（§17 给予/联结双条件）、`P-D28-02`（§19 客观判断与联想）、`P-D28-03`（§20/21 判断功能与范畴）、`P-D28-04`（§24 形象综合）及 `Q-D28-01`（W1→W2）、`Q-D28-02`（W2→W3）六节点与 `I-D28-E01`–`I-D28-E08` 八边。

本批更新后图谱为 **89 节点/114 边**（以本阶段提交时为准，后续重新计算）。其中 `primary_transcription_checked` 只表示 AA III 行号转录核读，**不是** 1787 页图验收或学术论证充分性的宣告；待独立审查和真实图谱渲染。

## D29｜对象性 G/C/J/E 目标分层（未视觉验收）

新增四个原典锚点 `P-D29-01..04`（§18 两统一，§19 偶然经验判断，§20/21 直观中对象被给予，§17 确定空间对象的画线）和 `Q-D29-01..02`（G→C/J，C/J→E），另加 `I-D29-01`（对象性目标类型分层）与九条关系边 `I-D29-E01..09`。

**最新计划规模 96 节点 / 123 边。** 注意历次节点数是历史快照；必须按当前 head 复查 JSON。主张文本核对不等于推论充分、原版印本页图或真实视觉渲染验收。

## D30｜§21 注释与 Gm/Gi（未视觉验收）

新增 `P-D30-01..04`（准确附于 §21 的脚注、感性材料独立给予、§18 主观经验联想的派生性、§21 对 §26 的预告）、`I-D30-01`（Gm/Gi/C/J/E 目标类型）、`Q-D30-01`（§20 条件 U→§21/§26 人类感性 H→§26 经验 E），`O-D30-01`（主观联想条件依赖不等于客观判断），以及 `I-D30-E01..08` 八条边。

本轮图谱 **103 节点/131 边**；这是结构性研究图谱，不是已渲染或独立审查的完整哲学论证。文本来源为 AA III 德文转录，B 1787 印本影像尚未核验。

## D31｜§27 预成论与客观必然性（未视觉验收）

- `P-D31-01` §24 形象综合与经验联想的区别；`P-D31-02` §26 同一种自发性及领会必须符合；`P-D31-03` §27 排除预成论式主观联结。
- `O-D31-01`（CM31-P：恒定的主观习惯不保证对象中的因果必然性）与 `Q-D31-01`（K41 必要性许可证 N）并列，不以同源自动替代规范/构成条件。
- `I-D31-E01`–`I-D31-E07` 连接 §24、§26、§27 与 D30 的 U→H→E；批次内期望计数 **108 节点/138 边**。
- 原典是 AA III 学术转录，B 1787 原印页图、独立学术评审和图谱真实渲染仍待完成。

## D31X｜必要依赖链的细粒度压力测试（未视觉验收）

在原 D31 108 节点/138 边的**历史快照**之后，追加 `I-D31X-01`（可能知觉→领会→先验形象综合→范畴规则候选链）、`Q-D31X-01`（同一种自发性≠事件同一/规则必然性）、`Q-D31X-02`（现象表象本体论前提的客观有效性）、`O-D31X-01`（§24 将范畴写入定义的循环风险）及 6 条关系边。

提交本轮后的图谱计数预计 **112 节点/144 边**，具体数字以最新 head 的 JSON 结构复检为准。结构预检、原文转录核读不等于学术独立验收、1787 原印页图或真实图谱渲染。

## D32｜心理预成论与对象必要性（未视觉验收）

新增 `P-D32-01`（§18/19 客观统觉 vs 经验联想）、`P-D32-02`（§27 心理预成论反驳）、`S-D32-01`（Ferrini 2023 正式开放全文的史学背景）、`I-D32-01`（S-psych/S-trans/O-causal 区分）、`O-D32-01`（主观一致的反模型）与 `Q-D32-01`（§24/26 正面许可 N），另新增 8 条边。当前结构预计 **118 节点/152 边**。来源 KCPR-063 是二手哲学史研究，不能作为康德原版页图或 N 许可证成功证明。未独立视觉/学术验收。

## D33｜客观必然性许可证 N*（未视觉/学术验收）

- 增加 I-D33-01（仅限可能经验知觉的范畴连接）、P-D33-01（§19 客观形式不担保经验谓词）、Q-D33-01..04（适用域、范畴规则、客观性、全称域）、O-D33-01（四组逻辑反模型）。
- I-D33-E01..10 将 N* 关联 D28–D32 既有原典前提和开放问题。
- 预计 D33 图谱规模 **125 节点/162 边**；以最新 head 的 JSON 自检为准。图谱结构有效不等于原典 1787 页图、内容独立审核或真实视觉渲染通过。

## D34｜跨版形式法则性与经验规律（未内容/视觉验收）

- 新增 `P-D34-01`（A126–128 已区分自然一般法则性与特殊经验规律），`P-D34-02`（B 自然 material/formal 与 §19 判断偶然），`I-D34-01`（L-F/L-E/T-E 三分法），`O-D34-01`（CM34-A/B/C/D 的限度）。
- `I-D34-E01`–`I-D34-E05` 链接 D33 的 N*、N3、N4 开放许可证。
- 预计当前图谱 **129 节点/167 边**；只有结构验证，不等于真实可视化、独立审查或 A/B 印本校勘。

## D35｜图型与第二类比的依赖方向

新增 P-D35-01（先验时间图型）、P-D35-02（事件客观时间序列）、I-D35-01（演绎 D / 图型 S / 原理 P 的分层）、O-D35-01（CM35-A/B）、Q-D35-01（因果唯一性与全范畴表未证）和 I-D35-E01–E07。**当前总量 134 节点/174 边**，但这仅是结构图，不是已完成的图谱视觉验收或独立哲学审核。原印页图仍待核。

## D36–D37｜图型、因果客观事件顺序与 A/B（尚未真实渲染）

- D36 新增 `P-D36-01/02`、`O-D36-01`、`Q-D36-01`、`I-D36-01` 和六条边，审查 A189–191/B232–235 的局部原则差异、图型非图像、事件时序的因果排他性 N3-EX。
- D37 新增 `P-D37-01/02`、`O-D37-01` 与四条边，审查 A192–196/B235–240 的房屋／船／规则／反归纳连续性与未知具体原因 vs 一般原因条件的区分。
- 当前读回图谱预计 **142 节点 / 184 边**；此处为单次提交快照，后续须按精确 head 重新计算。图谱尚未独立学术审核或视觉渲染；A/B 原印页图尚未校验。

## D38｜时间定位与同时因果（结构快照，非视觉验收）

D38 新增 6 节点、7 边；在 D37 的 142/184 基础上为 **148 节点／191 边**。区分原典直接支持的对象时间规则、同时性文本，以及研究者尚未证成的 N3-EX 因果唯一性；CM38-T/S 不等于康德已认可的现实事件。A202–204/B247–249 才是同时性异议所在；不是 B242–245。仍未真实渲染图谱、目视 A/B 原印本或独立哲学审查。

## D39｜行动—力量—实体与循环风险（作者侧结构快照）

D39 新增 5 节点/6 边，在 D38 的 148/191 基础上成为 **153 节点／197 边**。原文 A/B 均提到 `fehlerhaften Cirkel` 并给出经验行动判据，研究者单立 C39-DEP 考察先验许可证是否预先建立；经验力量不可先天获知与变化形式可先天地分析是不同目标。尚未完成原印影像、图谱真实渲染与独立哲学审查。

## D40｜先验持存、因果前提与连续变化四前提（作者侧快照，非视觉验收）

在 D39 的 153 节点/197 边上新增 D40 的 8 节点与 10 边：**161 节点／207 边**。P-D40-01–04 为两版转录的有限原文锚，I-D40-01 为推论结构解释，O-D40-01/02 为研究者反模型，Q-D40-01 为新开放证明许可证。必须将 `时间连续`、`现实性可具任意中间度数`、`原因连续作用`、`实际变化遍历所有中间度数`分开。无实际图形渲染、独立内容/视觉审查或原版印影逐页验收；数字是本次结构计数，不是项目完成率。

## D41｜四 Gate 与重叠参照量词模型（未视觉验收）

新增 7 节点/9 边，D40 161/207 → **168 节点/216 边**；现有 `S-D41` 均**摘要级**，`O-D41-01` 是裸量词反例，不是康德经验论域的哲学否证。G41-1–4 均 OPEN，原印影像/独立审查/真实渲染尚未完成。

## D42｜单一时间标准 vs 唯一实体与 Landy 全文（未独审）

在 D41 168/216 上增加 8 节点/10 边至 **176 节点/226 边**；S-D42-01 为论文 PDF **全文可提取文本已读、原页截图 403 未视觉核验**，不得误写「仅摘要」或「已完成图像审查」。EXH/STD/BEARER/COVER/QUANT 仍 OPEN；CM42-PATCH 可形成统一数学读数序列但其可能经验中的同步正当性仍待证明。图谱本身依旧未真实渲染/视觉验收。

## D43｜第三类比与重叠时钟的隐藏依赖（作者侧结构快照）

D43 新增 7 节点/9 边，**183 节点/235 边**。将第三类比的 B 版原典（AA III 180–183）作为主观可逆领会≠经验对象共时的文本锚；两条竞争重构 HL/HR 都为 OPEN，独立 R* 不存在已验收证明。无 A 版页图对校、独立学术盲审或图谱实际视觉渲染。

## D44｜第三类比 A/B 有界校勘与双向因果反模型（作者侧）

D43 183 节点/235 边，D44 新增 8 节点/10 边至 **191/245**。B256–258 新证明段与 A/B 共有反隔绝实体主干独立标注；O-D44-01 延时双向影响只反证状态同刻的过强释义。原印影印、完整校勘、独立哲学审核、真实图谱视觉渲染未完成。

## D45｜四道互惠因果证明门与传播时差模型（作者侧）

D44 191/245，新增 D45 6 节点/8 边，合计 **197 节点/253 边**；G45-P/I/C/U 全部 OPEN。CM45-G 只比较连通与完全网络，CM45-S 只区分远端信号的发出/接收时刻与远端当前状态，不是 Kant 可能经验原理的直接反证。Guyer 文献 S-D45-01 仅正式出版商摘要级。未做原印影像/独审/图谱视觉渲染。

## D46｜两种学术全文与因果互惠排他性（结构快照，非独审）

D45 197节点/253边，D46新增 7节点/9边至 **204节点/262边**。Watkins 2010 KCPR-082 已从 D44 摘要级升至大学 PDF 完整章节文本、印页165–166视觉已核；Al-Fadli 2024 KCPR-084 为正式原刊论文**全文可提取文本但页面截图失败**。CM46-ECHO 仅反驳往返时间无传播定律就必有唯一远端时刻，不是康德第三类比的全面否证。图谱仍未真实渲染，原版康德印影和独立哲学审查未做。

## D47｜MFNS 原典显式借入一般形而上学的前提方向

D46 204/262，D47 新增 6节点/8边至 **210节点/270边**。P-D47-01/02 为 AA IV543–545 中 Kant 明言的两条借前提，不能倒作 CPR 第一/二/三类比的独立证明；P-D47-03 是质料与质量/相对运动的附加条件，I-D47-01 明确一般先天/物质特定先天/经验特定三层。CM47-W 是抽象逻辑关系分离，不是直接推翻第三机械律。图谱还未实际渲染、原版印影未核、独立哲学盲审未做。

## D48｜机械第一律的持存借前提与数量测量许可证

D47 210节点/270关系，D48 +8节点/+11关系→**218节点/281关系**。原典 AA IV541–542 显式借 CPR一般实体持存后指定物质的空间可动者量，C48-DEF（概念定义）/EPI（经验测量）/TRANS（跨书反向论证）区分。OLL PDF KCPR-088 只是**英译页图真实目视**，不等于1786德文原印。Q-D48-01 G48-E/M 仍 OPEN。源/边完整性结构核查≠图谱渲染、哲学独审或历史印本校勘。

## D49｜间接机械称重与内感官边界

D48的218/281增加7节点9边至225/290；康德允许称重，但需要引力比例/相同外部条件。内感官程度衰减不是“灵魂已被证明湮灭”。Guyer只有出版社摘要，原德文影印/独立审查/图谱可视化未做。

## D50｜A/B“原则句新增 Quantum”与B版外直观/称重校准桥

D49 225节点/290边，新D50 8节点/10边，合 **233节点/300边**。A185烟灰守恒示例与B224原则句Quantum明确增强不得混同；B278/B291–294关联物质、内直观与客观时间/量的适用桥。S-D50-01 Friedman正式公开Cambridge PDF xx–xxi(索引19、20)页图实核，学者条件解释非康德原句。CM50-BAL只是数学上检验校准前提。未核历史原印/独立哲学盲审或图谱实际视觉渲染。

## D51｜1781 原始印页首次真实目视与 B278–279 梦境/现实三层门

D50 233节点/300关系，D51新增 **8节点/10关系**，共**241节点/310关系**。S-D51-01/02 来源 KCPR-094 是 **1781 A182/A185 实际显示和目视的原始 Fraktur 历史扫描页**，与以往单靠A校对转录不同；但不代表A完整原版或B1787/MFNS1786历史影印全核。CM51-COMB仅现代木氧气参与的系统边界反模型；CM51-DREAM是外在一般必要与特定表象现实的量词区分。G51-OUT/APP/CRIT继续OPEN；图谱本身未实际渲染或哲学独审。

## D52｜A183/A184原印真实核页与B279实际经验标准

D51 241节点/310边，D52新增8节点11边，合**249节点/321边**。真正目视1781A183/A184两张Fraktur页（累计A182–185四张）；不可声称B1787已目视：BBAW Digicat JS阻断。A376/1783 AA IV290/B278–279 真梦辨别的出版顺序与证明位置不同；B266现实第二公设并非局部自洽就行。G52-O/P/T证成仍OPEN，无实际图谱渲染/独立哲学盲审。

## D53｜1781 A376 真图与 A376 现实规则对因果表象/对象的不同许可证

D52 249/321，D53 +7节点/9关系→**256节点/330关系**。S-D53-01 A376历史Fraktur页图确实真实显示并目视（共A原印五页）；S-D53-02 1787 BSB原版书目、1790 ETH第三次印书目、1787 Gutenberg衍生电子文等级互不混同，1787 B版**尚无页图目视**。CM53-AFTERIMAGE仅反驳从真实刺激触发合法表象即可得其外指对象真实的过弱准则，不代替康德真实知觉与客观经验法则的完整理论；图谱未渲染、独立哲学盲审未做。

## D54｜Bxxxix–xli个案规则、外感官材料依赖与三类比的统一经验

D53 256节点/330边，D54新增9节点/12边→**265节点/342边**。S-D54-01与P-D54-01记录康德在1787序言Bxxxix–xli亲自要求每个具体直观的外物对应/外感官归属按经验与想象规则逐案判断，外在经验一般始终为基础；P-D54-02/B272实际性需要有意识感觉和按经验类比联到实际知觉，P-D54-04将B279第三公设的必然性与实际性区分。I-D54-01是Heidemann2022质料依赖解释；O-D54-01保留Chignell/Dicker/Watt竞争路线。S-D54-02仅1787 B标题页图可视，B224/B278–279内页仍未核。Q-D54-01将G54-O/P/I接回D42/D43三类比时钟问题；图谱尚未真实渲染、没有独立哲学盲审。

  
## D55｜B224/B278–279 actuality and analogy dependency map

- New local map: `d55-actuality-dependency-argument-map.json`; 19 nodes / 20 edges.
- Scope: G55-O general outer experience, G55-P casewise object-reference, G55-I indirect actuality; P1 persistence, P2 objective succession, P3 coexistence/reciprocity; Chignell 2010 and Watt 2017 full-text interpretations.
- The map is separate from `pilot-b-d8-argument-map.json`; do not add its counts to the D8 graph or the prior D54 graph count.
- Source state: IA 1787 scan metadata and OCR page anchors are verified; target B224/B278–279 page images are **not** visually inspected. Chignell full text and Watt accepted manuscript full text read; Dicker 2011 remains abstract-only.
- Structural status: graph IDs, edge endpoints, allowed relations and source references are checked by `validate_workspace.py`; this does not constitute visual rendering, independent philosophical audit, or facsimile collation.
- B223–224 明确将三类比标记为调节性原则（regulative），不是构成具体对象或直观内容的原则；D55 图以 T-D55-03 → P-D55-03 的 QUALIFIES 边记录此限制。
- D55 新增 G55-M（内感官内容对外感官材料的依赖）、Heidemann 2023 与 Chignell 2011 两个全文解释节点；另以 O-D55-02 明确区分历史内容来源与当前个案对象真实性。D55 图现为 19 nodes / 20 edges。

 
## D56｜P1 与 B275：依赖边的语义标注

- 新局部图：`d56-p1-refutation-proof-dependency-map.json`，14节点/16边，独立于 D8 主图与 D55 局部图。
- 三个层级：文本明确命题/研究者隐含桥/二手竞争解释；由节点证据等级与 source_refs 回链控制。Bennett、Guyer、Sacks 等非全文资料不能标记学术全文验收。
- 图内 P1→外在经验关系仅反映候选论证依赖，**不等于**恶性循环结论。真正的正当化循环须独立证明各环边是互为证明前提，而非后续应用、解释性关联或论域条件。
- 1787 B历史印页仍未目视；Korpora逐行转录和 D55 OCR 不能冒充原印图。未进行真实图谱渲染或外部哲学盲审。

## D56X补充图（与 D56 主图隔离）

- `d56-first-analogy-refutation-map.json` 是同批 D56X 作者侧补充图，14节点/16边，全部 IDs 在 D56X 专属命名空间，不与 `d56-p1-refutation-proof-dependency-map.json`（14节点/16边）合并。
- 补充强调 Bxxxix 同版本作者修订、B66–70 的经验现象/物自身边界、主观时间索引与客观确定时间区分；图谱中学术转录、竞争性现代解释、研究者反例分层。
- 结构可检验不等于图像渲染、1787 原印视觉或独立哲学评审验收。


## D57｜经验判准延后与真实外物判别

- D57 local map: d57-empirical-criterion-outer-reference-map.json (10 nodes, 11 edges), distinct from D8/D55/D56/D56X.
- A188–189/B231–232 principle-to-empirical-criterion edge stays QUALIFIES, not an automatic implication to token-object reality.
- All relevant B1787 historical printed page images remain pending; text anchors refer to Academy transcription. Interpretive inference edges are OPEN and require independent scholarly review. No visual rendering or Actions/CI.

 
## D58｜行动到现实性的五道门

- d58-criterion-gates-argument-map.json = 独立局部15节点15边；不与主图D8、D55–D57等局部图混算，也未视觉渲染。
- 边含义严格分离：P1规定持存原则；P2以**已具有客观资格的行动**经验判认现象实体；P3互惠连结；第二公设由实际知觉及类比联结许可间接现实性；B279逐案区分梦与现实。
- A204–206原印页图已目视，B249–251未目视。解释性QUALIFIES、DEPENDS_ON、SUPPORTS不等于已证明演绎或外部审稿。

 
## D59｜事件/现实性分层

- 局部图 `d59-objective-event-actuality-proof-gates-map.json`（19节点23边），不与D8主图及D55–58局部图合并计数或冒称渲染。
- 刻意区分四种边的哲学角色：形式事件规则 L59-RULE、经验假说 L59-HYP、真实知觉材料 L59-ANCHOR、先验外在经验一般 L59-GLOBAL；新增 AA III172 表象指向另一表象的回归警戒及 III174 对规则确定对象时间位置的实据；个案真实性 L59-TOKEN 仍在 B279 实际经验判准下，不能由形式规则自动推出。
- QUALIFIES/DEPENDS_ON 关系为作者侧解释而非已验真的演绎证明；来源 KCPR-128正式OA全文，KCPR-129学术转录，B1787原印内页图仍未目视。无独立学术审查。

 
## D60｜I-think与经验时间确定的图谱语义

- 局部图 `d60-inner-time-externality-proof-gates-map.json` 16节点19边，仅当前作者侧依赖分析；不与 D8主图及 D55–D59 局部图混算。
- 保持 I-think → 想象综合 → 内感性给予 → 已客观确定内在经验 → 外在现实存在 各边分立。**变更意见P60-AMEND → P60-MAIN 为 QUALIFIES**：1787 B前言作者对该B版正文的修订请求，非A/B版版本差异，不能标为已完成印刷修订。
- 学术德文转录已读；1787 B原版目标Fraktur正文影像未核，亦无外部学术盲审或真实图谱渲染。形式模型不等于完全有效的康德先验论证。

 
## D61｜范畴客观实在性与外物token存在不可混淆

- `d61-outer-intuition-inner-clock-proof-map.json` 独立局部图17节点19边，不并入既有D8/D55–D60图或宣称已经渲染。
- **L61-CAT（范畴客观实在性）与 L61-EXIST（特定外在对象实际存在）是不同命题。** B293–294说该段确认前面的《观念论驳斥》；图谱依赖边是解经性CORROBORATIVE或QUALIFIES，不能无独立论证写为证明B275存在结论的有效推导。
- 四类内钟明确标记主观节拍、重复内在表象、身体物理钟、纯内强客观钟，后者为OPEN待核，不夸大已被否定。1787正文原版页图/图谱视觉渲染/外部学术盲审均未完成。


## D62｜范畴客观实在性与经验存在门槛

- 局部图 `d62-category-objectivity-actuality-proof-map.json`：19节点20边，仍与D8及D55–D61所有局部图**独立**，无视觉渲染。
- G62-CAT（范畴的客观实在性/认识适用）、G62-FORM（外在空间直观的形式）、G62-GIVEN（已给的实际知觉）、G62-GLOBAL（由T到E一般的驳斥）、G62-TOKEN（某件物实存）不是彼此同义。QUALIFIES用于阻断“形式→实际对象”的无证提升；CORROBORATIVE/INDEPENDENCE_NOT_SHOWN是作者侧证据等级，不等于正式逻辑决定或学术外审通过。
- AA III201明说 B291–294确认先前驳斥，图的边不能用“独立证明”标注。没有1787 B版正文原印页图、未运行Actions/CI。


## D63｜外感官能力、一般外在现实与个案真实性三门

- `d63-outer-sense-imagination-reality-proof-map.json`：独立局部18节点21边；不与D8或D55–D62任何局部图机械合计，也未视觉渲染。
- A63-CAP（感官接受能力有别于自发想象）为**文本有界通过**；B63-GLOBAL（真实外在经验一般的无循环存在证明）仍**OPEN**；C63-TOKEN（具体外在表象经验鉴别）只有**方法有界通过**，绝不自动生成某个现存token。AA III192脚注说直接存在意识不是前提而是结论，防止外感官概念直接代替存在论证。
- QUALIFIES、DEPENDS_ON之图边表示检验/风险，不是已经通过独立外审的形式推导。1787 B正文原印页图未核；不运行Actions/CI。


## D64｜历史材料来源与当下外物存在分开建模

- 独立图`d64-material-dependence-time-indexed-proof-map.json` 20节点23边，非D8主图合并版本，也未渲染为图片。将过去真实外感官输入t0、现在复现的表象内容t1、外感官接受能力、现在实际外部输入、一般外部经验E、具体token x 分不同节点。
- B279注3在文字上证明**历史输入可能与当下梦象并存而当前对应token不存在**；图中QUALIFIES表示限制推论效力，不是已证明当下没有任何真实外物。
- Heidemann的FINITE/DISCURSIVE→SENSORY-GIVEN作为认真实读的第二条正面路径，不能仅靠PAST→NOW反例抹掉；从一般感性给予到特别空间外感官真实输入需D65继续审查。AA级原典非1787原印图，作者侧图谱非学者盲审。


## D65｜终点证明门与主代理审稿用途

- `d65-sensible-givenness-outer-reality-gates.json` 独立作者侧局部图20节点24边，非D8主图更新、**未视觉渲染**；主代理应使用`MASTER-REVIEW-D65.md`的源级审查。
- G65-GIVEN（一般感性给予）、G65-SPATIAL（空间对象的外感官条件）、G65-MATERIAL-SPECIAL（内在客观T特别需要外材）、G65-ACTUAL（真实外在经验一般）、G65-TOKEN（具体外物实在）的每条关系带源ID。**“B74感觉预设对象实际在场”不直接等价于“每个自报似外物表象都真实对应某个目前存在空间token”**。
- QUALIFIES/DEPENDS_ON是缺口或需要条件的作者侧标记，不能误认已执行独立形式证明；旧梦材料反例也不否定真实外在经验一般的康德论证。图谱及主代理接力标记`MASTER_REVIEW_REQUIRED`，不无限扩展D66，禁Actions/CI。
