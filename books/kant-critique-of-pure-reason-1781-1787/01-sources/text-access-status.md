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
