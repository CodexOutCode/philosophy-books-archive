# Agent B 第十六轮｜1867编辑本正文与前言交叉审校（2026-11-02）

> **第十七轮来源核查更正（2026-11-02）**：网上检索命中的另一个分章PDF `28916300.pdf` 把《奠基》p284及`Maxime`放在摘要里，但当前直接打开竟重定向到 `28916320.pdf#page=1` 的另一作品《实践理性批判》。**不可把索引文本与该次打开的错误正文认作同一份原书。** 本报告中的1867正文p252/284/286仅保留为待图像复核的搜索／派生文本候选；`28916310.pdf`直接请求又因18.6MB超限，尚不能给任何1867正文页记图像目视。已另按馆方IIIF规范建立可实际跑的[Round17取证探针](./erara_page_probe.py)，详细见[Round17审计](./ROUND17-ERARA-IIIF-API-AND-PDF-IDENTITY-MISMATCH-AUDIT.md)。已目视的Hartenstein 1867前言VI不受此次其他章节错配影响。

## 新发现：1867年仍用 Maxime，而1903年已经用 Materie

历史书目：Gustav Hartenstein编 Immanuel Kant's sämmtliche Werke，第四卷，Leipzig，1867。实体见证为ETH-Bibliothek Zürich馆藏；当前已从 [e-rara官方全集目录](https://www.e-rara.ch/zut/content/structure/28135495) 定位其第IV卷《Grundlegung》。

这轮用e-rara的[1867年《Grundlegung》PDF衍生可检索文本](https://www.e-rara.ch/download/pdf/28916310.pdf)检查编辑本正文**印页252、284、286**。网页截图接口拒绝这一约18.6MB PDF，报告 Content length is too large: 18582993。因此本轮对于正文三页只标记 PDF_DERIVED_TEXT_CHECKED，不标记 IMAGE_VISUAL。上轮1867年同一册[前言VI页](https://www.e-rara.ch/download/pdf/28916280.pdf#page=5)确已通过小PDF截图直接目视，证据层级必须分开。

### 1867年编辑本文字定位

| 1867编辑本印页 | 实际可检索文字 | 对应早版异文 | 限制 |
|---|---|---|---|
| **284** | **2) eine Maxime, nämlich einen Zweck** | A1和A2据Orr D1同为Maxime；1903 AA4:436则为Materie | 1867正文只有PDF派生文本，未目视印页 |
| **284** | alle Maximen **aus eigener Gesetzgebung** | A1 als、A2 aus（据Orr D1） | 此处1867继承的已编辑字词不等于A2影像 |
| **286** | **Demnach** muss ein jedes vernünftige Wesen | 1785 Dennoch / 1786 Demnach | 1867前言VI已独立说明 demnach st. dennoch，前言印页已目视 |
| **286** | nur nach Gesetzen **äusserlich** ... | 1785早版D1含auch；1786 D1不含 | 不能把1867视为1786原印 |
| **286** | Imperativ **allen vernünftigen Wesen vorschreibt** | 1785/1786作者两版D1均aller；后世编辑allen | 1867前言VI目视明确 allen st. aller 属编辑自己另行校订 |
| **252** | zu seiner eigenen **Belehrung** aufrichtig bestimmen will | 1785 Belohnung / 1786 Belehrung | 1867前言VI已独立说明 Belehrung st. Belohnung |

### 版本史新结论

第一，**1867编辑本仍写 Maxime，而1903学院版正文已经改成 Materie**。不能说所有19世纪版都采用 Materie，也不能凭这两册断言1903是历史上首次编辑改字；1870–1902期间其他编辑版尚未全面核查。

第二，**1867编辑本人为改 aller 为 allen**，这一项在1867前言VI已通过印页视觉确认，且与同一编辑本p286的派生正文文本一致。因此需把两组事件分离：1785→1786作者版的 Dennoch→Demnach，与1867编辑人对早版残留 aller 的校订 aller→allen。

第三，同一1867印页286另有括号 '(aller vernünftigen Wesen)'，须按 vorschreibt 的整句锚定后面的 allen，不得将两处语法位置混合。

第四，Hartenstein在前言VI说明他以1786第二版为底本，但也自行修了诸多字词。即使该编辑本正文的 aus 和 Demnach与A2 D1一致，也不构成1786原印 Fraktur 字形已经本人目视的证据。

### 真实性检查及停止门

- 独立1867前言VI：原页像素已目视；e-rara PDF 28916280.pdf零起页4。
- 1867编辑正文印页252/284/286：e-rara PDF 28916310.pdf衍生文本已核；因18.6MB截图请求被拒，**未**目视这三张编辑本印页。
- 作者真正1785/1786原印p80/p83/p84：仍六张BLOCKED；**新增D3 0**。[Issue #56](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/56)仍应OPEN。
- 1903学院版436/438实印页：此前已单独核过，不得反向投射为作者两版。
- 不改主PR#38，不合并PR#51，不触发GitHub Actions/CI，无对外联系或付费。

研究增量来自1867正文**整个三公式段**及上轮原印编辑前言的相互约束，不依赖再添同类馆藏搜索日志。
