# 原文访问路径与来源状态

最后核查：2026-10-26。目标是让下一位研究者可以继续，不必重新搜索，也不会误把现代转录当成原版扫描。

## A 版（1781）

### 1. Wikisource：逐页文本与扫描链接
https://de.wikisource.org/wiki/Critik_der_reinen_Vernunft_(1781)

- 页面标记该文本已完成，并两次依据来源校对。
- 每个印刷页码都有逐页链接，可将转录与来源图像对照。
- 可从总目录进入 A84 起的“先验演绎的一般原则”、过渡部分、三种综合以及知性与对象的关系。
- 用途：首要检索与段落定位入口；关键异文仍需核验页面图像。

### 2. Deutsches Textarchiv（DTA）
https://clarin.bbaw.de/de/objects/dta%3A575/

- 元数据确认对象为 Riga 1781 年 A 版，原件馆藏号为 Staatsbibliothek zu Berlin, 8 Libri impr. rari 290。
- 页面列有 XML/元数据资源，并注明 CC BY-NC 3.0 许可。
- 用途：检索、结构化文本与机器可读数据。引用/再利用时须遵守具体许可；不要把 XML 版本默认视为页面图像的逐字外交式转录。

### 3. BBAW 原版图像
https://kant.bbaw.de/de/abt-i/die-drei-kritiken

官方描述的 A 版对象：Riga, J. F. Hartknoch, 1781；题名页、2 张奉献页、8 张序言页、856 页；8 开本；馆藏号 2 G 18。  
图像阅读器：https://digilib.bbaw.de/digilib/jquery/digicat.html?fn=/silo10/KANT/CrVA_1781/

当前文字读取器无法渲染此 JavaScript 阅读器。不能据此断言图像不可访问；需要交互式浏览器或替代图像入口。

## B 版（1787）

### 1. Bonner Kant-Korpus：AA III 可搜索学术文本
https://www.korpora.org/Kant/aa03/

- 对应《学院版》卷 III，即《纯粹理性批判》第二版（1787）的标准学术文本。
- 以 Academy 页码分页面；例如 §15 的入口在 AA III p.107，§16 跨 p.108–109。
- 用途：段落定位、论证分析和交叉表。AA III 页码不能与 B 版页码（B116、B131 等）混为一谈；最终引用需同时记录两套定位。

### 2. Project Gutenberg：便捷全文搜索
https://www.gutenberg.org/ebooks/6343

页面提供德文第二版文本，书目栏显示 Felix Meiner Verlag 1990，说明其转录层不是 1787 原版的外交式呈现。用途仅为搜索、备用文本对照，不作为最终底本文字的裁判。

### 3. BBAW 原版图像
https://kant.bbaw.de/de/abt-i/die-drei-kritiken

官方描述的 B 版对象：Riga, J. F. Hartknoch, 1787；XLIV 前置页 + 884 页；8 开本；馆藏号 G 18 <2>。  
图像阅读器：https://digilib.bbaw.de/digilib/jquery/digicat.html?fn=/silo10/KANT/CrvB_1787/

同样，图像内容尚未由当前文本读取器目验。

## 可用但必须标记为中介的资料

### 1781 A 文本加 1787 全部异文的历史合成本
https://www.digitale-sammlungen.de/de/details/bsb11173057

Karl Kehrbach 编，Reclam，约 1878 年，题名即“1781 版文本，附加 1787 版全部差异”。它是有价值的历史编辑方案，可用于研究早期编辑者如何呈现两版；但它有自己的编辑决策，不能替代原版或现代校勘装置。

### BBAW 新数字版的可用范围
https://kant-digital.bbaw.de/start.html

官方页面表示当前已开放的是学院版第一卷的全部文本；《纯粹理性批判》在学院版卷 III（B 版）和卷 IV（A 版），因此该新 TEI 数字版目前还不是本书完整的 A/B 可搜索文本。项目页面给出的目标是 2027 年底完成相关文本和补充材料上线。未来可重新检查，但当前不能假设已可用。

## 推荐核验流程

1. 用 A 版 Wikisource 与 B 版 AA III 进行全文搜索和段落级定位。
2. 记录双重定位：A/B 原版页码（如 A84、B116）和 Academy 页码（如 AA III 107）。
3. 对影响解释的句子、否定、条件、脚注、增删和章节边界，回到原版图像或高质量校勘装置。
4. 每个差异记录状态：SECONDARY_LOCATED、TRANSCRIPTION_CHECKED、SCAN_IMAGE_VERIFIED 或 UNRESOLVED。
5. 不把“转录中没发现差异”当作“原版没有差异”。

## 校正｜A/B 共同开场（2026-10-26）

在 B 版《学院版》卷 III 中，§13 位于 p.99，保留与 A 版 A84 起功能平行的 quid iuris / quid facti 法律类比；§14 位于 p.104，承担过渡；§15 才在 p.107 转入结合/综合问题，§16 跨 pp.108–109 讨论统觉的原初综合统一。因此，差异研究必须将 A84–A88 与 B §13 先做共同文本/轻微异文核验，再将 A 版三种综合与 B §15–§27 的结构重组进行比较。不能把法律类比标成 A-only，也不能把 B §15 当成整章开头。

## D6 校验更新｜2026-10-26

### A 版 A100–A107

- 本轮已实际打开并目视检查 Wikisource 页面链接的 A100、A101、A102、A103、A104、A105、A106、A107 印刷页扫描图像。
- 页面转录标记为已两次依据来源校对；图像与转录共同支持本轮定位：A100–A102 为“想象中的再生综合”，A103 起进入“概念中的认取综合”；A104–A106 讨论对象 = X、规则、必要再现和概念；A107 将经验性内感状态与先验统觉区分。
- 状态：A_SCAN_SAMPLE_CHECKED（仅限 A100–A107 的这组页面）。这不表示已完成这些页的完整逐字校勘，也不表示 A/B 两版的原版页图已完成并行检查。

### B 版 §§16–20 与 §21 注

- 本轮读取 Bonner Kant-Korpus 的 AA III pp.108–115，核对 §§16–20 与 §21 注；Project Gutenberg 1787 文本仅作全文搜索辅助。
- 重要限制：BBAW 1787 原版影像阅读器仍返回 JavaScript 提示，B 版原版扫描页图未目视核验。
- 状态：B_ACADEMY_TRANSCRIPTION_CHECKED；不是 B_SCAN_IMAGE_VERIFIED。
- §21 注说明 §§16–20 所在的前一段证明只是演绎的开端，§26 还要从经验直观的给予方式说明范畴对我们感官对象的先天有效性。因此，不能把 B §20 单独标为完整演绎的最终结论。

### 当前证据边界

A 版扫描图像检查与 B 版学术转录核读是两种不同证据。任何 A/B 具体异文仍须按条记录两版锚点、文本证据、视觉检查状态和未决问题；不能将 A 侧图像检查外推为 B 侧也已完成图像核验。

## D7 校验更新｜2026-10-26

### A 版 A110–A115

- A110、A112、A113、A114、A115 的 Wikisource 链接印刷页图像已实际打开并目视检查。
- A111 的转录页面已读取；对应图像请求超时，因此 A111 的证据状态是 TRANSCRIPTION_CHECKED，而非 SCAN_IMAGE_VERIFIED。
- A115 的页图确认第三节标题为“知性与对象的关系及先天认识的可能性”，并在开头将感官、想象力和统觉作为三种主观认识来源重新联合呈现。A110–A114 仍属于第二节，继续推进规则、因果、联想与亲和性问题。

### B 版 §§17–21

- AA III pp.111–115 的转录已核读；§§17–20 分别推进对象性、客观/主观统一、判断和范畴；§21 注明确称此前只是演绎的开端，并把“杂多如何在知性综合前被给予”留待后续论证，指向 §26。
- BBAW 1787 原版扫描页图仍未目视核验；不能将 B 的学术转录核读标记为 B_SCAN_IMAGE_VERIFIED。

### D7 证据状态

- A110、A112–A115：SCAN_IMAGE_SAMPLE_CHECKED。
- A111：TRANSCRIPTION_CHECKED，SCAN_IMAGE_PENDING（图像请求超时）。
- B AA III 111–115：ACADEMY_TRANSCRIPTION_CHECKED。
- 这些检查支持章节边界和主要论证功能分析，不等于完整逐字校勘，也不等于 A/B 原版图像的双边校勘。

## D8 校验更新｜2026-10-27

### A 版 A116–A130 与 A111 状态修订

- A116–A130 的 15 张 Wikisource/Wikimedia 印刷页图已逐页打开并目视检查。
- A111 图像在 D7 时曾请求超时；D8 已成功打开该页的扫描图像并目视核对。因此，D7 记录中的“SCAN_IMAGE_PENDING”是当时的历史状态，现已由本条更新为已检查。
- A116–A119：纯粹统觉与想象力综合；A120–A125：领会、再生、联想、亲和性和生产性想象力；A126–A128：范畴与自然法则性；A129–A130：演绎总结及《原理分析论》的章节边界。
- 状态：A_SCAN_IMAGE_SAMPLE_CHECKED（A110–A130 这一段现已全部检查；不等于 A 版全书逐页校勘）。

### B 版 AA III pp.115–129

- 本轮核读了 §§20–27 相关转录，重点为 §21 注、§§22–25、§26 及 §27 总结。
- §21 注明确指出此前只完成演绎的开端，尚未说明杂多如何先于知性综合而被给予；§26 从空间、时间中的经验直观与领会综合推进，并明确宣称演绎目标到此完全达到。
- §26 的空间脚注区分直观形式与形式直观，称后者的统一先于概念但预设不属于感官的综合。该处在学界有智性主义/范畴概念论与非概念论/感性论等竞争解释。
- 状态：B_ACADEMY_TRANSCRIPTION_CHECKED；BBAW 1787 原版扫描页图仍未目视核验。

### D8 的判断边界

文本层面可以确认康德声称 §26 补足 §21 的任务；哲学层面仍须独立审查从纯粹直观形式到范畴客观有效性的推论是否充分、是否有循环风险。SEP 来源用于定位争论，不替代原文或代表性论文。

  
## 2026-11-01｜D55 Internet Archive 1787 B版扫描与 OCR 路径

- 新增 KCPR-112：Internet Archive `bub_gb_qZEPAAAAQAAJ`，记录为 Riga 1787 第二版，印刷页数为前置罗马数字页加 884 页，整本数字扫描可检索。
- 新增 KCPR-113：扫描派生 DjVu OCR，已定位 B224、B266、B272–280。它是自动 Fraktur OCR，不是外交式转录。
- B224 的 Quantum、B272–273 的实际知觉/间接对象、B278–279 注3及 B279–280 第三公设均可在 OCR 中定位，并与 Korpora B版德文转录交叉核对。
- **视觉状态不变**：B224/B278–279 原印页图尚未实际显示并目视；不得将整本扫描记录、OCR 页标或 B版标题页图算作正文页图验收。
- 直接入口：[扫描记录](https://archive.org/details/bub_gb_qZEPAAAAQAAJ)；[扫描派生 OCR](https://archive.org/stream/bub_gb_qZEPAAAAQAAJ/bub_gb_qZEPAAAAQAAJ_djvu.txt)。

  
## 2026-11-01｜D55 Heidemann 与 Chignell 2011 全文

- KCPR-116：Heidemann 2023《Material Dependence and Kant’s Refutation of Idealism》，Springer Topoi 开放获取版本记录，已全文阅读；主张内感官内容对外感官材料的依赖，并将其与 mental content externalism 联系。
- KCPR-117：Chignell 2011《Causal Refutations of Idealism Revisited》，ResearchGate 作者上传全文，已阅读；对 Dicker 2011 的 re-encounterability 和 correlation principle 作回应。
- KCPR-110 Dicker 2011 本文仍只有出版社摘要；Chignell 2011 是对该回复的间接报告与反驳，不得登记为直接读过 Dicker 全文。
- 新增 G55-M：内感官内容的材料依赖。它强化外感官材料来源的论证，但不能直接等同于 G55-P 的当前对象真实性判定。

 
## 2026-11-01｜D56 B1787正文历史原印目标页访问记录

- 原典文字已重新核读 `https://www.korpora.org/kant/pi2/3-test.htm` 中 B223–225、B275–279 原页锚及 AA 对应行段：这是**可靠德文转录核读**，不是1787年印刷图像目验。
- Internet Archive `bub_gb_qZEPAAAAQAAJ` 目录可见；点击PDF时重定向到无法由当前Web阅读器访问的 `dn721907.ca.archive.org` 下载端点；其BookReader需要JavaScript。尝试Google Books原版 B224/B278页锚，当前接口不能打开。
- 新增学术资源：Jędrczak2026 OA出版全文可访问；Bennett/Guyer Cambridge原书章节页面可见的是节选/书章摘要，Sacks2006 和 Dicker2012只摘要。直接阅读等级与历史印本视觉等级分开记账。
- **验收结论**：本轮新增 B1787 正文原印目标页目视 **0张**；后续获得具体图像之前，不标记 SCAN_IMAGE_VERIFIED。


## 2026-11-01｜D57 跨版文本与原印状态

- 实际核读 A版《纯粹理性批判》学术转录 AA IV124–128（A182–189），B版 AA III162–166（B224–232），B275–279 所在 AA III191–193。
- 实际核读另一部 1783 年《未来形而上学导论》§§47–49 所在 AA IV334–337，严格标记为**不同著作**，不是 A/B异文。
- 两版均有“经验判准延后”文本。**1787 B版原印正文目标页图仍未目视**，不能从 Academy/Korpora 的后世学术转录推断完成原印视觉核验。
- 本轮补充三条来源 KCPR-123–125；此前扫描目录、OCR 与标题页的访问限制继续有效。

 
## 2026-11-01｜D58 首版 A204–A206 真印视觉升级

- 本轮实际打开三张1781初版德国 Fraktur 原版影像：A204 https://upload.wikimedia.org/wikipedia/commons/a/a8/Kant_Critik_der_reinen_Vernunft_204.png；A205 https://upload.wikimedia.org/wikipedia/commons/b/bd/Kant_Critik_der_reinen_Vernunft_205.png；A206 https://upload.wikimedia.org/wikipedia/commons/2/22/Kant_Critik_der_reinen_Vernunft_206.png。可见页码204、205、206，原印字形和行动、力、实体、循环警告以及充分经验判准段落；来源登记KCPR-126。
- A版原印本轮新页=3；此前A182/183/184/185/376的历史视觉记录保留，不作新计数。B1787原版正文页仍未目视，AA III176–177、182–183、189–193 只是学术转录，不是B版影像校勘。
- 1783《导论》AA IV290 注III被重新核读以定位真梦判别，与§49 AA IV336–337严格区分。Michael Bennett McNulty 2023 Cambridge OA全文KCPR-127已阅读。

 
## 2026-11-01｜D59 实际知觉与客观事件源级

- **原典文字实读**：KCPR-129，1787 B版 AA III169–175、189–193 的 Bonner Kant-Korpus 德文 Academy 逐页转录。**1787历史正文页图本轮仍未取得、目视0张**。未用A版原印页冒充B版视觉验证。
- **学术全文实读**：KCPR-128 James Hutton, *Epistemic Normativity in Kant's Second Analogy*, 2018年12月6日首次出版线上，2019年期刊卷27(3):593–609，Wiley OA全文、关键论证及脚注已读。
- Internet Archive IIIF指南提示按物件ID可请求manifest.json；针对本项目 B 1787 物件尝试 https://iiif.archive.org/iiif/bub_gb_qZEPAAAAQAAJ/manifest.json 当前 web 接口读取失败，**未能获得或展示目标原印正文页图**。
- Georges Dicker 2008/2011正式期刊元数据/摘要仍可见，但不能据此登记为全文直接阅读；保留既有访问等级。

 
## 2026-11-01｜D60 B150–159与B前言同版修订文本状态

- KCPR-130：直接核读 Bonner Kant-Korpus AA III119–124，1787 B版的§24/25自我感发、形象综合、时间线、I am与经验时间确定。KCPR-131：AA III023 1787 B前言Bxxxix–xli同版作者修订请求。KCPR-132：AA III191–193 B274–279《观念论驳斥》三注。
- 这些是**后世学术德文文本转录**，并非1787原印本对应B150/B156/B275等正文Fraktur图片。历史B正文原印页本轮新增目视0张。
- B前言“此持存者不能为我内之直观”的替代建议需在以后审稿档案中作为**B版作者订正提议**单列，而不是标 A→B 修订。来源中如见其他译本只能为理解辅助，不升级为原印图验证。
- Dicker2008/2011全文未取得；当前其摘要级状态不变。已读Heidemann/Chignell/Watt等的先前访问等级沿用，不声称此次新读全篇。

 
## 2026-11-01｜D61 B291–294一手德文核读等级

- KCPR-133 AA III200–201（B291–294）Bonner Kant-Korpus 德文文本逐页直接核读；实体/因果/共同体的“范畴客观实在性需要外在直观”、B292内感官无持存直观以及B293–294确认先前驳斥的明确原文。
- KCPR-134 AA III121–122（B154–156）再次与 D60材料对照：在思想中描画时间线作为纯综合形式，且真实对象空间运动不能仅先天地断言；内在感官时长/时位借外物变化规定。AA III122单页阅读接口不稳定，以 Korpora整卷 `https://www.korpora.org/kant/pi2/3-test.htm` 的 [op 156] 标记核读。
- **1787 B印版对应正文页图没有目视**；这是后世学院版文字转录级证据，不是原版Fraktur图验。此次未下载/核对其它版本或独立审稿稿件。


## 2026-11-02｜D62 范畴客观实在性与现实性原典等级

- KCPR-135：Bonner Kant-Korpus AA III188–189、199德文文本直接读；虚构能力是否有可能经验对象、纯范畴无法独立认识对象，均有逐句锚点。
- KCPR-136：AA III189–194/B272–279第二公设、驳斥及第三公设文字直接读；一般外在经验与token真实性、有条件经验状态必然性分开。
- KCPR-133旧来源：AA III200–201/B291–294本轮再对读，可直接定位范畴“objectiv Realität”的主语与“前文驳斥”之确证性措辞。
- 本轮再次查看 BBAW 官方1787 B版数字馆藏**目录** https://kant.bbaw.de/de/abt-i/die-drei-kritiken ；网页可证存在馆藏与影像入口，**不能当作已目视 B272/275/291/294正文印刷页图**。B正文历史图验证继续为0。本轮无独立审稿资料或Dicker原文全文的新取得。


## 2026-11-02｜D63 B277外感官星号脚注与前言核读

- KCPR-137：AA III192 注1及*脚注原德文学术转录本轮直接读，区分“证明直接外物存在”与“外感官接受性和自发想象的概念差异”；不是1787历史原印图核验。
- KCPR-138：AA III023/Bxxxix–xli同版作者订正建议及外感官/想象区分、逐案对象真实性原典再核。无印刷实物正文图片。
- KCPR-139：AA III074–075感受性/知性自发性引文的德文学院版文本直接读。KCPR-140为旧论文Heidemann2023全文再核、非新独立盲审（先有KCPR-108）。
- 本轮B1787原印正文Fraktur目标页目视仍0；没有将官方目录、学院版转录或任何现代书评等同原印核验。Dicker2008/2011论文仍未获完整合法全文；按旧等级保持。


## 2026-11-02｜D64 Heidemann全文重审及康德B279前次经验再现

- 直接读康德学院版德文：KCPR-141 AA III070/B67–69（外感官表象材料与内在时间自我感发）；KCPR-142 AA III193/B279注3（过去真实外感官经验可在梦中再现而当前token不真实）；KCPR-143 AA III023/B前言与III192/B277（材料来源、时间确定、直接外物意识为待证）。
- Heidemann《Material Dependence and Kant’s Refutation of Idealism》 Springer OA网页全文第4–5节及注7、22–25直接重新核读，本文2022-12-16在线发布、2023 Topoi 42:21–34。**本研究早期已有KCPR-108直接读全文，KCPR-140为再核记录；此次并非另一篇学术全文。**
- 学院德文逐行转录与现代 OA 学术论文都不能冒充康德1787 B版原印Fraktur页图；B版历史正文图**本轮目视0张**。未取得Dicker2008/11全文；无新外部独立盲审。


## 2026-11-02｜D65 双源认识与对象实际在场的原典源级

- KCPR-144：AA III050–052（B33–38）原典德文学院版电子转录直接核读：`Empfindung`与客体感发，经验材料a posteriori及空间外感官/时间内感官之分。
- KCPR-145：AA III074–075（B74–76）直接核读：接受印象与概念自发；`Empfindung (die die wirkliche Gegenwart des Gegenstandes voraussetzt)` 的原文括注确认**感觉在构成意义预设对象实际在场**，但未由此独立确认某命名外部物体当前实存。
- KCPR-146：AA III120–123、189、192–193再次直接核读：生产/再生想象，时间线纯综合，T需要经验条件，现实知觉公设，B279历史外部知觉再现与token区分。
- Heidemann2023 Springer OA全文§4–5本轮再次查看，仍与旧KCPR-108/140为**同一学术论文**，不得称“新增独立审稿”。本轮**无1787 B原印版目标正文历史印页图像的目视核验**；学术德文转录不是Fraktur原版视觉证据。Dicker2008/2011全文仍未新取得。


## 2026-11-02｜B前言与B291语法对象分级及1787原印再探

- KCPR-147：AA III023:22**外在直观**作为`objectiven Realität`的所指；AA III200:6–15**范畴与实体概念**作为同词在该段的所指。可作为原典德文学院版文本直接核读，**不是1787原印页图核验**。本轮一手实核见`00-control/MASTER-REVIEW-EVIDENCE-UPDATE-2026-11-02.md`。
- BBAW图文目录明确1787二版与FU Berlin索书号G18<2>，Digicat入口在可用阅读器下仅返回JS报错；Google Books 1787馆藏B275页链接无法访问，Archive镜像超时。**本轮可视觉阅读的1787正文原印页0张**。须区别原版标题页、1790第三版影像、1781初版与1794印本，均不能填补本证据门。
- 2022 Wirth德文批评笔记PDF一页图像虽在网页阅读器可视，属**现代评论/重新排版**，不是1787 Kant原印页：本轮不登记为B原印文字目视。


## 2026-11-02｜正本B版影印误标签与异本排除

- KCPR-150：日文维基`第２版原本`指向ETH e-rara DOI`10.3931/e-rara-24939`，ETH馆目录确证此本**1790第三未改印版**（Rar6368）；版本误标已经归档。另Wikimedia/BSB元数据确证1781 A、1791、1794真实古印本；只审来源书目HTML，没有实际PDF内页目视，均**不可登记1787 B原版正文目视**。
- 目标正确版次：1787 Riga Hartknoch第二版、FU Berlin馆藏`G 18 <2>`；BBAW官方数字化存在但viewer未能直接提供B74/B156/B275/B279/B291实印页。本轮正本B目标正文影像`VISUAL_READ_COUNT=0`，所有原印校勘等待正确版次真实页图。详见`00-control/ORIGINAL-B-IMAGE-GATE-CHECK-2026-11-02.md`。
