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