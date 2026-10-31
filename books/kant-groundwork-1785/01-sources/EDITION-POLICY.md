# 底本、版本与引用政策 v0.2

## 2026-10-31 AA448编辑补字`gehörig`不能用于两种Hartknoch原印定本

根据[Orr#137](https://groundlaying.appspot.com/html/diffNotes.html)，初版/二版印p100.12均为`überhaupt beweisen`，后期1786v/1903学院版才写`überhaupt gehörig beweisen`。尽管本轮**真的看见了1903 AA第448印页原图**，它只能验证`D3_AA1903`，**绝不能升级`D3_A1/A2`**。相关初版`a`（p100.29）疑排印缺损，A1/A2`ihn/dasselbe`才是实际数字转录间变动；新[第三部分异文隔离表](THIRD-SECTION-AA446-450-EDITION-LOCI-2026.json)明确类型。对[自由理念/实践自由连续译稿](../02-annotations/AA446-450-FREEDOM-AUTONOMY-IDEA-CIRCLE-VERSIONED-CHINESE-2026.md)可优先用已图核AA1903文本作**明标编辑版工作层**，但初版校勘译注仍仅A1/A2 D1，须继续标`NOT_PRINT_VERIFIED`。

## 2026-10-31 两版p94整段差异的译文冻结禁令

[原典与哲学专题](../05-audit/AA441-445-FOUR-HETERONOMY-SYSTEMS-ORIGINAL-P94-SECOND-SECTION-GATE-2026.md)确认[Orr#133](https://groundlaying.appspot.com/html/diffNotes.html)记录初版原印p94.17–20与1786第94页**不是几个拼写差异，而是整句法重组**。目前唯D1分版转录：A1包含`an Vollkommenheit überhaupt nimmt (deren Existenz ...)`，A2/AA采用`Verstandes und der Vernunft, die ... an einem Objecte sich mit Wohlgefallen üben`。**初版`nimmt`的语法主语、`deren`的确切先行词仍待原印和语境审查，明确标`A1_TRANSLATION_GRAMMAR_UNCERTAIN`**；不得用二版或AA通行读法去“补全并锁定”初版中文句子。p93.01 `weil er`为1786v现代编辑增字，p91.17/26的`ondern/mau`疑为排印错误；三种来源类别不能合为“作者修订”。两版p90–96原页图均未见，全部新X仅D1、现有V九项D3等级不变。

## 2026-10-31 V008的「三类编辑/作者/版面」决定（重要于简单挑一版）

[V008页80细审](../05-audit/V008-AA436-PRINT80-TWO-DIFFERENT-EDITION-EVENTS-2026.md)表明，在同一印页同时出现：①历史两版都转录`Maxime`、现代AA作`Materie`的**后期编辑改字**；②历史A1`als`与A2`aus eigener Gesetzgebung`的**初版→第二版真实D1读法差异**；③枚举第一点在两版的段落**排版变化**。长线译文必须分别设`ORIGINAL_A1_A2_SHARED_D1_BUT_EDITOR_EMENDED`、`AUTHOR_EDITION_DIFF_D1`、`LAYOUT_DIFF_D1`，不以哲学文本合理性把`Materie`说成康德1786自己写了，更不应因语法冲突删除`als`。**取得两个原印第80页D3前，任何含这几个词的中文稿仍是明示版别的候选，不能锁定底本。** 1786已核的8/9单侧D3与A1仍0/9不变；Biondi2024的形质论解读属于现代哲学解释，不承担版本影像证明。

## 2026-10-31 最新证据变更（优先于下文历史版本状态）

原先1786已核V003/004/005/009，今天又从1786原书影像核出V001（印p2）、V002（p11）、V006（p7）、V007（p6），合计[作者版本异文9条中8条1786单侧D3](variant-register.json)，仅V008原印p80尚未目视。**1785首印所有目标内页尚未目视；双版原印对校不能完成，主底本仍不冻结。** A2的`Erfüllung eines Zwecks`应按“不定目的但受理性规定限制”译，A1数字`Erfüllung des Zwecks`须保留定指候选注记，见[实核报告](../05-audit/KG-1786-A2-FOUR-VARIANTS-PRINT-P2-P6-P7-P11-2026.md)。本次不在AA之外创造虚假的文本原貌，亦未接受外部独立哲学证明。更新了原[校验器](../05-audit/validate_variant_register.py)白名单，禁止任何未经图证的初版D3。

## 当前分层

- **主研究语言**：康德德文原典。
- **学术稳定定位**：Akademie-Ausgabe 第四卷 AA 4:页码，用于跨论文引用和讨论定位；**AA并非无须校勘的1785原句镜像**。
- **作者版本见证**：1785初版、1786第二版。二版可能有实际字词增删，不得混成一个无版本号的“康德原文”。1792第三版作辅助见证。
- **数字转录工作层**：当前 AA 网页转录与 Stephen Orr 的1785/1786/1903分版转录（带印页/行号）可供逐行比较，**暂用**。这是一名编校者的多版本转录，不能替代原版影像最终核验。
- **编辑改字层**：1786v 为现代理解下的校订本；1903 AA 可能采取编辑性修订。例如在 AA 4:436 将原两版的 Maxime 写作 Materie。读者必须看校勘表明白何者是作者所印、何者是编辑校改。
- **原版影像层**：BSB/Google Books的1785版馆藏已找到但其图像仍未看见；Paderborn的1786版印页12–17已直接通过其分章PDF检视，V-003/004/005/009为单侧D3-1786；影像仍未并排检查，因此暂不把任何单一数字版提升为“全书经版本校验主底本”。

## 2026-10-31 增补｜明确AA编辑层，与A1/A2作者版本差异分开

本次直接读取[Kraft / Schönecker 2000三页文本编辑专题](AA-MENZER-KRAFT-SCHOENECKER-2000-TEXTCRITICAL-AUDIT-2026.md)；原论文虽称AA总体可用，同时指明Menzer对字句、标点及校勘报告有实际编辑介入（作者报告删除两种早期版共有的500多个逗号，**本项目未独立清点这些标点**）。[Schönecker 2015词条](https://www.uni-siegen.de/phil/philosophie/mitarbeiter/schoenecker/schriften/grundlegung_zur_metaphysik_der_sitten.pdf)称1786第二版总体最可靠，是**正文底本优先级的学术意见**而不是“康德原稿仍存/每处二版即定论”的证明。初版原印影像仍缺，底本冻结门仍不放行。

因此每条研究卡现在**必须在概念上区分**：
- `A1_1785` / `A2_1786`：两部历史原印的**作者版本见证**，各自的D1/D3等级独立；
- `AA_MENZER`：1903/1911现代学院版**编辑见证**，是引用锚，但其字词及逗号不能先验等同任何历史初印；
- `MODERN_EMENDATION`：学者建议的改字，不自动是历史作者实际采纳；
- `APPARATUS_METADATA_ERROR`：校勘报告中的页码或引文归属错误，需复核而不能以其替代原版。
- `SOURCE_LOCATOR_CHECK`：论文所标AA坐标必须回查实际AA页行。已见Kraft/Schönecker文章表列`396,36`却与实际[AA395.36](https://korpora.org/kant/aa04/395.html)对应的`scheint/scheinen`读法相冲突；暂作为学术报告坐标待印本核对项。

有关不改动既有V001–V009的作者/编辑异文**独立监测表**见[AA编辑层观察JSON](aa-editorial-errata-watchlist-2026.json)。如果论证依赖具体德语逗号/分号，必须先在**该句**对照A1/A2，不得借“总计500+处”反推AA400某个特定标点必遭删改。建议继续AA作统一索引、1786作可辩护候选正文、1785作首印对照；**不因此自动改译或冻结长期主底本**。

## 每段记录格式

`KG-P002 / AA 4:399-400 / 1785:13.13-17 / 1786:13.13-18 / 1903 AA reading / editorial status / self-translation`

版本页号与AA页号必须**分别列出**，不得用 `13.16` 作为学院版页。原文转录与项目自译/重构分别存储。文本级转录确认 D1、现代校注 D2、原版影像确认 D3 不是同一个质量门槛；某个项目具有 D1 与 D2 双证据，并不自动达到 D3。

## 争议词与译文

遇到影响概念或推理的异文，至少保留：
1. 当前暂用的德文读法与版本；
2. 另一版的短德文关键短语；
3. 版本化中文候选和对论证的可能影响；
4. 实际已核的证据级别与尚未解决的理由；
5. 主研究者与独立审查的记录。

不将现代版权译文拼接为项目译文；只为说明歧义作必要短引。原典作者文本公版不意味着现代数字整理物没有自己的许可约束。

## 版本冻结门

当前定为**候选底本方案**：学术讨论以 AA 4:x 定位，正文保留1785、1786读法差异；解释文本与中文译文在重要异文处标出版本。若影像核验显示某数字文本转录失误，优先修复证据卡再改正文。

只有书目信息、正文完整度、核心页面原版影像、精确AA对齐、校勘方法及独立审查均满足后，才能冻结长期主底本和项目规范。更换底本需要可追踪的设计决策和回归检查，不能静默覆盖旧译。

详见：[版本异文观察清单](EDITION-VARIANT-WATCHLIST.md)、[机器可读登记](variant-register.json)。
## 本轮影像证据提升（2026-10-28）

原先仅D1（数字转录）和D2（现代校注）可用。本轮通过 [Paderborn 1786原始分章扫描](https://digital.ub.uni-paderborn.de/download/pdf/8078921.pdf) 在印页13/14/15/17证实V-003/004/005/009的**1786一侧读法**，故新增“D3-1786单侧证实”。只有把1785原印本相应图像也实际核对并经过独立审查，才可称“双版D3完成”。具体见 [影像验收记录](FACSIMILE-1786-VERIFIED-13-17.md)。
