# B1787 B144–B169：原印页图来源与访问审计（V1）

**状态：** PARTIAL_SOURCE_IDENTIFICATION_COMPLETE / PAGE_IMAGE_AUDIT_BLOCKED  
**审计日期：** 2026-11-03  
**审计者：** 作者侧研究 Agent（非独立盲审）  
**目标对象：** Immanuel Kant, Critik der reinen Vernunft, zweite, hin und wieder verbesserte Auflage, Riga: Johann Friedrich Hartknoch, 1787.  
**目标页：** 印刷页 B144–B169，覆盖先验演绎 §§21–27及下一编起始页。

## 1. 结论摘要

本轮完成了1787年第二版的书目身份复核，并找到BBAW官方数字影像之外的三条Google Books馆藏扫描记录。B版原印页图的可复现入口比上一轮更充分，但当前读取环境无法取得可目视的B144–B169内页图像。

因此本报告是**来源身份、页码导航和访问障碍审计**，不是已经完成的逐页影像校勘。所有26个目标印刷页均保留 NOT_VISUALLY_CHECKED。没有记录任何“原印与转录一致”或“原印存在异文”的结论。

## 2. 版本身份与馆藏证据

### 2.1 BBAW / Freie Universität Berlin：官方首选影像

BBAW Kant-Edition页面明确说明，第二版依据1787年Riga、J.F. Hartknoch出版的版本，书目描述为XLIV、884页、8°；其数字影像来自柏林自由大学图书馆藏本，馆藏号 **G 18 <2>**。

- 说明页：<https://kant.bbaw.de/de/abt-i/die-drei-kritiken>
- 数字影像查看器：<https://digilib.bbaw.de/digilib/jquery/digicat.html?fn=silo10/KANT/CrvB_1787/>

**实际访问结果：** 本轮打开查看器后，页面返回 “digicat doesn't work! Please switch on Javascript or notify the server administrator!”。没有取得扫描序号、图像永久链接或任何B144–B169内页图像。该官方馆藏仍是首选校勘对象，但不能将入口存在写成图像已检查。

### 2.2 Google Books：根特大学藏本（KCPR-155）

- 记录：<https://books.google.com/books/about/Critik_der_reinen_Vernunft.html?id=qZEPAAAAQAAJ>
- 书目字段：Edition 2；J. F. Hartknoch, 1787；884 pages。
- 原始馆藏：Ghent University。
- Google Books数字化日期：2008-02-26。
- 页面显示题名页选页及预览入口。

**限制：** 书目身份可核实，但当前工具无法取得目标内页图像；PDF/文本下载端点返回403。该记录不能替代BBAW馆藏页图，也不能据此宣称B144–B169已视觉核验。

### 2.3 Google Books：巴伐利亚州立图书馆藏本（KCPR-157）

- 记录：<https://books.google.com/books/about/Critik_der_reinen_Vernunft.html?id=1FfQpI2rW1kC>
- 书目字段：Edition 2；Hartknoch, 1787；884 pages。
- 原始馆藏：Bavarian State Library。
- Google Books数字化日期：2025-08-14。
- 页面列出题名页及其他选页。

**限制：** 当前访问只取得书目字段和页面结构，没有取得B144–B169内页图像。Google Books的预览页面不能被误写成已开放的完整影像。

### 2.4 Google Books：巴塞尔大学图书馆藏本（KCPR-156）

- 记录：<https://books.google.com/books?id=Fa-LWPzjauQC>
- 书目字段：Edition 2；Bey Johann Friedrich Hartknoch, 1787。
- 原始馆藏：University Library Basel。
- Google Books数字化日期：2024-04-22。
- 页面所列长度为304页；目录导航列出Section 9于144页、Section 10于157页。

**可直接测试的目录页入口：**
- [Google Books巴塞尔藏本：目录定位第144页](https://books.google.com/books?cad=2&id=Fa-LWPzjauQC&pg=PA144&source=gbs_toc_r)
- [Google Books巴塞尔藏本：目录定位第157页](https://books.google.com/books?cad=2&id=Fa-LWPzjauQC&pg=PA157&source=gbs_toc_r)

**价值与限制：** 该记录提供了一个可能覆盖B144、B157及相邻§§的页码导航候选，适合后续尝试直接定位。但304页记录并非已确认的完整884页连续影像；当前未取得任何目标内页图像，不能据其目录导航推断页面完整性。

### 2.5 其他辅助资料

- UQAM目录：<https://classiques.uqam.ca/classiques/kant_emmanuel/Critique_de_la_raison_pure/Critique_de_la_raison_pure_sommaire.html>。它提供B版分节页码锚点，但德文底本为Gutenberg转录，只能导航。
- Gutenberg 1787全文：<https://www.gutenberg.org/cache/epub/6343/pg6343-images.html>。它能定位§§21–27文字及§26形式直观脚注，但其文本来自Projekt Gutenberg DE，不能替代原印页图。

## 3. B144–B169页码工作表

下表的分节范围由UQAM目录的B版起始页锚点推定，仍须由原印图像上的实际印刷页码逐页确认。

| 印刷页 | 当前导航归属 | 核验重点 |
|---:|---|---|
| B144–145 | §21 Anmerkung | 注文、星号脚注、证明边界 |
| B146–147 | §22 | 经验对象与范畴的使用范围 |
| B148–149 | §23 | 超出经验的范畴使用限制 |
| B150–156 | §24 | 形象综合、想象力、内感官 |
| B157–158 | §25 | I think、自我直观、自我认识限制 |
| B159–164 | §26 | 形式直观、空间/时间统一、房屋与水冻结例子、§26末段 |
| B165–168 | §27 | 发生论、经验来源论与预成系统 |
| B169 | 第二编开始 | Die Analytik der Grundsätze 起始 |

**形式直观脚注：** Gutenberg转录中，§26末段关于“formale Anschauung”的脚注出现在§26正文之后（Gutenberg HTML第877–879行附近）。这只确认转录结构，不确认脚注在1787原印本上的精确印刷页、版面位置或脚注标记形态。后续必须逐张查看B159–B164，不能预先指定某一页。

## 4. 转录文本的辅助定位结果（非原印验收）

Gutenberg 1787转录中，§26从以下命题开始：解释范畴如何使我们感官中的对象依其联结法则而非仅依直观形式被先天地认识；随后依次讨论领会综合、空间/时间作为直观本身、先天综合统一、房屋知觉与水冻结例子、自然一般法则性及特殊经验规律的经验依赖。

转录第877–879行的形式直观脚注区分：
- 作为直观形式的空间：给予杂多；
- 形式直观：给予表象统一；
- 该统一先于概念，但预设一种不属于感官的综合；
- 该统一使空间/时间作为直观本身先天地被给予。

这些是**转录可定位的文本事实**，不是原印版面核验，也不是本轮对该论证的哲学充分性裁决。

## 5. 逐页校勘状态

逐页CSV：[B1787-B144-B169-page-visual-audit.csv](../01-sources/B1787-B144-B169-page-visual-audit.csv)。

- 目标页数：26。
- 已目视目标内页：0。
- 已记录扫描序号：0。
- 已确认图像永久链接：0。
- 已记录原印与转录异文：0。
- 全部目标页状态：NOT_VISUALLY_CHECKED。

不得将BBAW、Google Books或Gutenberg的书目记录/页面链接等同于实际页图目视。

## 6. 明确访问障碍

1. BBAW Digilib查看器需要JavaScript；当前网页读取工具只能取得错误提示。
2. Google Books可读取版本书目、目录和选页入口，但当前工具对PDF/文本下载端点返回403，未能取得内页图像。
3. 当前没有取得Google Books各扫描页的稳定图像URL、扫描序号或IIIF manifest。
4. 不得猜测BBAW图像文件名、Google Books扫描序号，或把1790、1791、1794、1795年近似版本替代为1787年第二版。

## 7. 下一步可执行方案

1. 由具备正常桌面浏览器图像访问能力的审读者打开BBAW官方查看器，确认题名页、馆藏号G 18 <2>，再定位B144–B169。
2. 同时尝试Google Books巴塞尔记录的B144、B157目录锚点，判断其304页记录是否实际包含完整目标范围；若页面预览被限制，则仅记录访问限制。
3. 若BBAW与Google Books均不能提供目标页图，向Freie Universität Berlin图书馆或相关馆藏机构申请B144–B169局部数字复制；记录请求日期、馆藏号和答复，不推定已获许可。
4. 逐页记录印刷页码、扫描序号、稳定URL、核验者、日期、差异、证据等级。
5. 优先核验B159–B164，特别是形式直观脚注的标记、正文与脚注分界、页间续接和实际页码。
6. 取得图像后再对照AA III与Gutenberg，逐项记录拼写、否定词、量词、模态、句读、脚注和排版差异。

## 8. 本轮交付边界

本轮完成了1787版书目身份复核、额外馆藏扫描入口发现、B页码导航矩阵和访问障碍记录。**没有完成B144–B169逐页原印视觉核验。** 本文件不能被标记为“facsimile audit passed”，也不能作为PB-09–PB-11哲学证明已通过的证据。

作者侧审计不替代Issue #59的独立盲审；本轮没有运行或触发GitHub Actions/CI，没有修改作者正文，也没有合并PR #40。


## 9. AA III与Gutenberg转录交叉定位（非原印页码换算）

本轮进一步打开AA III 124–128逐页转录，确认：

- AA III 124：§26标题与开头；
- AA III 125行28–30：**形式直观脚注**；
- AA III 126行37：另一条关于领会综合与统觉综合“同一自发性”的脚注；
- AA III 127行01–32：想象力双重依赖、自然一般法则性及特殊经验规律边界；
- AA III 128：§27标题及结果论。

这纠正了可能把§26两条脚注混为一谈的风险。AA III 125是学院版页码，不能直接换算为1787原印B页码。

AA III 125–126与Gutenberg §26转录之间还发现若干大小写、历史拼写和标点差异（如Gegebenen/gegebenen、giebt/gibt、Apperception/Apperzeption、nothwendig/notwendig，以及若干逗号/括号位置）。逐项清单见 [B1787-AAIII-Gutenberg-section26-transcription-crosscheck.md](B1787-AAIII-Gutenberg-section26-transcription-crosscheck.md)。

**裁决边界：** 这些目前只是电子转录之间的呈现差异，不能称为1787原印异文。所有差异仍OPEN，须在BBAW或其他确切1787第二版原印页图上逐项核验。
