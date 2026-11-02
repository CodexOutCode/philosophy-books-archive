# D65 后原典与论证的非盲复审裁决（2026-11-02）

> 定位：已阅读 D55–D65 及 MASTER-REVIEW-D65.md 的**非盲、定点复审**。不是 Issue #54 要求的事先隔离、冻结一审结论的独立盲审；不可借本文件关闭该工单。不是对 PR #40 的合并批准。禁止创建、启用、触发、运行 GitHub Actions/CI。

## 复审范围、证据等级

本次实际对照了 Bonner Kant-Korpus《学院版》AA III 023、070、074、191–193、200 的德文网页转录，及 Dietmar Heidemann, *Material Dependence and Kant's Refutation of Idealism*, *Topoi* 42 (2023), OA 论文第 4–5 节。AA III 是 1904 学术版转录，**不是** 1787 原印 Fraktur 影像。另查询 BBAW 官方1787第二版馆藏和 Google Books/Google Play 同年版本候选，仅确认公开书目/阅读入口，**本次新增可目视1787 B正文印页 = 0**。

- AA III 023: https://www.korpora.org/kant/aa03/023.html
- AA III 070: https://www.korpora.org/kant/aa03/070.html
- AA III 074: https://www.korpora.org/kant/aa03/074.html
- AA III 191–193: https://www.korpora.org/kant/aa03/191.html ; https://www.korpora.org/kant/aa03/192.html ; https://www.korpora.org/kant/aa03/193.html
- AA III 200: https://www.korpora.org/kant/aa03/200.html
- Heidemann OA 正文: https://link.springer.com/article/10.1007/s11245-022-09837-7
- BBAW 原1787二版官方说明: https://kant.bbaw.de/de/abt-i/die-drei-kritiken

## 七项逐门裁决

| 门 | 定点证据/检核 | 本次判定 |
| --- | --- | --- |
| 1. B74 感性经验与「对象实际在场」 | AA III 074:09–20 明确区分接受性/自发性与直观/概念，并确实出现 `Empfindung (die die wirkliche Gegenwart des Gegenstandes voraussetzt)`。这一表达没有把所指`Gegenstand`直接限定为某一此刻实际存在的空间外物 token。 | **ACCEPT_TEXT_AT_AA_TRANSCRIPTION_LEVEL / ACCEPT_BOUNDED_INTERPRETATION**；拒绝由此单句签发对具体外物的反怀疑胜利。 |
| 2. B67 外感官表象构成内感官材料 | AA III070:04–10 明确说外感官的表象是内直观的重要材料，并将时间设为内在表象安排的形式条件。它是康德的正面体系陈述，不能减为「只有内心活动即可」。 | **ACCEPT_TEXT / REQUEST_SPECIFIC_REVIEW**：由材料的来源关系推出任何时刻真实外物存在，须检验额外论证，不能把康德的主张直接算作无争议前提。 |
| 3. B275 定理与证明起点 | AA III191:18–29 先提出「单纯但已受经验规定的自身存在意识」的定理，再由「我意识到自己的存在已经在时间中确定」和「时间规定需知觉中的持存者」走向外物。**这不是裸 `Ich denke`**。AA III192:13–20 区分单纯 `Ich bin` 与实际时间确定的经验认识。 | **ACCEPT_TEXT / REQUEST_SPECIFIC_REVIEW**：强解释须测试怀疑者究竟承认「我存在」还是完整的、已经客观时间确定的 T；若不处理此差别，不能说已完成非循环证明。 |
| 4. 内在持存者的排除 | AA III191:23–29 直接断言所需持存者不能在我内，必须通过外在真实事物而不是其单纯表象；AA III193:01–11 继续规定时间测定及「我」自身不具持存的直观谓词。 | **TEXT_SUPPORTED_AS_KANT'S CLAIM / PROOF_INDEPENDENCE_OPEN**：定理形式上需要这一桥梁，但其针对强内在时间基准的排他性仍待真正独立反审；不能因康德作出强断言就把有效性标 PASS。 |
| 5. 一般外部经验与个别梦象 | AA III193:13–24 明白允许梦或妄想中的似外物表象，并只将「一般内在经验必须经一般外部经验而可能」作为所证结论；具体真假由全部真实经验的标准逐案判定。 | **ACCEPT_TEXT / ACCEPT_BOUNDED_INTERPRETATION**：历史外感官材料、当前外部经验一般、当下指定 token 实存必须严格分层。 |
| 6. 同词异指「客观实在性」 | AA III023 B版序言长注把目标明确写为 `objectiven Realität der äußeren Anschauung`；AA III200:06–15 中 `der letzteren` 回指`Kategorien`、随后 `dieses Begriffs` 指实体概念。两者并非一个主语。序言 AA III023 同版的改写请求也不能标成 1781→1787 已发生的正文异文。 | **ACCEPT_TEXT / ACCEPT_GRAMMATICAL_DISAMBIGUATION**；回写任何摘要时要分别注明「外在直观」「范畴」「具体对象」三层语境。 |
| 7. Heidemann 有效竞争解释 | *Topoi* OA §4 正面从内感官材料依赖外感官及先验唯心论/经验实在论读 B证明；§5 又把有限话语认知的感性给予纳入论证。他在 §4 反对把自己的解读简单等同于 **object-dependence 的知觉关系论**，认可幻觉与错觉仍涉及直观；末段不主张终局排除对认知能力的怀疑。 | **ACCEPT_BOUNDED_SCHOLARLY_RECONSTRUCTION / NOT_CONSENSUS**。须同时避免稻草人式弱化与把其解释转述成康德已完成无争论的证明。 |

## 实质审稿结论：三种「外在」不可互换

**新增编辑硬要求 M65-R1：** 在论证摘要里显式说明 B275 的「空间中我之外的对象」是康德的**经验意义上的外部对象**论题，不能无独立论证将其替换为「物自身或认识条件之外的实在」。Heidemann 对超验唯心论与经验实在论的并存作了明确辩护（OA §3–4）。同理，证明「一般外在经验必要」与证明「某个当前视觉画面所指空间对象真实」不是同一量词主张。建议 D65/主审总结保留 `EMPIRICALLY_OUTER`、`THING_IN_ITSELF`、`PRESENT_TOKEN` 三个不互通的类型标签。

**新增审稿硬要求 M65-R2：** 将「B74 感觉预设对象在场」拆分为（a）康德对真正经验性感觉的构成性叙述和（b）怀疑者是否认可某次自报经验满足这一构成标准。若无法在不调用待证结论的情况下证成（b），不能单靠（a）宣称 B275 已非循环。Heidemann 的强版本可能走材料依赖、已确定时间 T 和持存参照的联合路线，故这个反对只关闭**弱单步推断**，**不是**对完整论证的直接反驳。

**新增审稿硬要求 M65-R3：** 在 B275 proof map 中分出 `I-AM` / `EMPIRICALLY-TIME-DETERMINED-T` / `PERMANENT-PERCEPTIBLE-P` / `REAL-OUTER-E`。来源 AA III191–193 支持其为康德论证的有序职能；`I-AM→T` 的前提正当化及 `T∧P→E` 的无循环性必须保留「独立评审待验」。不应误称这些仅是推理图里自造的哲学立场。

## 阻塞、停止条件与行动边界

1. **1787 B版正文原印**：BBAW FU Berlin `G 18 <2>` 馆藏/数字化存在的书目信息得到再次确认；未能取得目标 B74/B156/B275/B279/B291 的可核对原印页图。Google Play `qZEPAAAAQAAJ`虽列1787、884页、可免费电子阅读，但本次没有实际打开并目视印刷内页，**不得将元数据/电子书入口冒充视觉核页**。Issue #53 仍应保持 OPEN/BLOCKED_BY_ACCESS；不能用1790第三版、1904学院版、1787标题页代替。
2. **独立哲学盲审**：本复审者已读 D65 与控制文档，属于**知情复审**；Issue #54 的「先独立冻结原典判断」条件对本复审者**不成立**。不得将此文件登记为该工单的盲审完成。
3. **阶段裁决**：D65 原典转录核读和边界论证可以 **ACCEPT_BOUNDED**，但不接受「B275非循环性完整证明已经通过」。原印视觉=BLOCKED；外部独立哲学盲审=OPEN；图谱真实视觉审查、全A/B逐句校勘亦未由本次完成。
4. **PR #40**：保持 **Open+Draft、未合并**；不触碰其他书籍目录、不更改工作流/Actions设置、不运行CI。不继续生成 D66 同主题复述。只有合格原印影像、新的独立冻结评议或精确指出的文本错误才开启针对性修订。

## 再次交接的最短输出

**非盲原典审稿结论：** `ACCEPT_TEXT_AT_AA_LEVEL` + `ACCEPT_BOUNDED_INTERPRETATION` + `REQUEST_SPECIFIC_REVIEW(T,P,E)` + `BLOCKED(B1787_PRINT)` + `OPEN(BLIND_REVIEW)`。

**不可误报：** `NOT_CI_PASS`、`NOT_MERGE_APPROVAL`、`NOT_INDEPENDENT_BLIND_ACCEPTANCE`、`NOT_1787_BODY_FACSIMILE_READ`。
