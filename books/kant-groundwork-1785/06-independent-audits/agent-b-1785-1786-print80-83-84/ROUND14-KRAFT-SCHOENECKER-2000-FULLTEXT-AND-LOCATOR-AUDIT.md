# Agent B 第十四轮｜Kraft–Schönecker 2000论文全文实读、独立早版旁证与学术定位错误（2026-11-02）

## 实质突破

此前`ACCESS-BLOCKERS.md`第十二轮只能核实Kraft/Schönecker 2000文章**书目、被摘要化的检索片段**，明确记为未读全文。本轮找到德国锡根大学官方公开**三页完整原文PDF**，真实用网页PDF`screen`逐一目视印页**20/21/22**（PDF零起0/1/2），并逐段核对学院版网页AA4:395、404的真实行号。此项新的独立编辑学材料可以交给主代理；**不能归入1785/1786原书实物D3**。

- 作者：Bernd Kraft / Dieter Schönecker, `Kants Grundlegung zur Metaphysik der Sitten in der Edition der Akademieausgabe`.
- 期刊：`Kant-Studien` 91 (2000), Sonderheft, pp.20–22。
- 公开机构保存的[PDF原文](https://www.uni-siegen.de/files/default/media/documents/2026-01/2000_kants_grundlegung_zur_metaphysik_der_sitten_in_der_edition_der_akademieausgabe_0.pdf)。
- 原[较老的机构URL](https://www.uni-siegen.de/phil/philosophie/mitarbeiter/schoenecker/schriften/2000_kants_grundlegung_zur_metaphysik_der_sitten_in_der_edition_der_akademieausgabe.pdf)的截图服务返回503；本轮**成功目视的是2026-01媒体路径**，网页`screen`三页均成功。只存来源与笔记，不在仓库上传论文PDF。
- DOI的[出版方索引](https://doi.org/10.1515/kant.2000.91.s1.20)。
- 校验用AA电子行文：[AA 395](https://korpora.org/kant/aa04/395.html)、[AA 396](https://korpora.org/kant/aa04/396.html)、[AA 404](https://www.korpora.org/kant/aa04/404.html)。它们是学院版文字位置索引，不是作者1785原印摄影。

## A. 与本项目V-007直接相关的独立编辑学旁证

论文**印20页**列举一条被Menzer学院版遗漏的A1异文：

|论文列印的位置|论文所列AA读法|论文所列A1读法|本轮二次定位|
|---|---|---|---|
|`396,36`（论文原样）|`scheinen`|`scheint`|校勘确切位置**AA4:395.36**，不是AA4:396.36|

**差错复核**：[AA395.36数字正文](https://korpora.org/kant/aa04/395.html)在`Luxus des Verstandes zu sein scheinen`处出现`scheinen`，[AA396.36](https://korpora.org/kant/aa04/396.html)却是`fähig ist, sollte dieses ...`，不涉及`scheinen`。因此论文的`396,36`**很可能属于论文自身行号误写**，不能据其引用位置将已有V-007改错。当前[主PR#38 V-007](https://github.com/Urizums/edit-Philosophy-book-adaptation/pull/38)已经把此处定位成**AA4:395.36–396.01**，主登记定位正确，暂无需主代理修号。

这一独立文章**确实直接陈述A1 `scheint`与AA `scheinen`对照**，因此可作为**独立于Stephen Orr数字分版页面的学者级旁证**，但范围**仅此词位**。作者此处并未展示1785原印像素，也未在同条直接指名1786 A2是否为`scheinen`，故建议证据标签：
`INDEPENDENT_EDITORIAL_ATTESTATION_A1_vs_AA_NO_A1_IMAGE`。不能把学者文章推成“1795/1786双版D3”或将V-007的A1影像字段更新为checked。

**重要：本文完全没有点名p80.7、p80.14、p83.23或p84.13这组本Agent负责的AA4:436/438异文。不能因为“已取得另一编辑者全文”便称这四项都已获D2独立认证。**

## B. 新增值得主研究者留意、但不擅自扩大主V分母的AA404.22旁项

同一**论文20页**直接列出[AA404.22](https://www.korpora.org/kant/aa04/404.html)：

- 学院版读`zu seiner eigenen **Belehrung** aufrichtig bestimmen will`（AA404.22网站独立核到相同数字文本）；
- 论文指出初版A1读`zu seiner eigenen **Belohnung** aufrichtig bestimmen will`，并说这是学院版**没有提示的版本异文**；
- 注意此处是**两种读法在语义上可能非常不同**，但目前只有这篇**学者论文的A1见证**，没有本Agent亲见1785实物印页，且论文没有指明A2原印全文读法；
- 后续如主代理计划扩大校勘，可以另做`X-404-BELOHNUNG-BELEHRUNG`邻项，最好再比Orr转录与1785早印摄影。**本轮不碰主V-001..009冻结分母，也不建“已核A1”字段。**

## C. 学术权威也不是无误可用的“校勘万能答案”

作者全文指出AA1903/1911仍可作为重要可靠底本，并非认为它全面失效；与此同时，他们提供多种历史版本处理的注意事项：

- AA在部分位置漏列实质性A1异文，如上述`scheint/scheinen`、`Belohnung/Belehrung`。
- **两版A1/A2原书都已有的逗号，Menzer的学院版又删去了500多个**；作者指出其中只有41处原本位于左括号之前，其余多数发生在复杂从句中，**可能**影响解释。文章没有宣称这500多处全部导致语义偏差。
- Menzer在两版规范/标点上的选择未严格贯彻自己的A1/A2偏好；他对两个早版之间的细节说明有校对错误，如`444,2`应为`444,5`（文中p21）。
- 这对主线译本的真实要求是：**标点需视为第三独立证据层**（真实早印标点、编辑版标点、现代翻译标点），不能拿1903断句直接称之为作者1785/1786停顿；校对复杂条件句时优先实印或本版D1，必要时注释现代标点选择。

## D. 本轮证据升级与停止门

|证据/任务|本轮结果|
|---|---|
|Kraft/Schönecker 2000论文全文|**3张原出版印页20/21/22 PDF截图目视完成**|
|V-007 `scheint`（A1）vs `scheinen`（AA）|**新增一条独立编辑学旁证**，不改变原版影像验收|
|论文把`scheinen`写作AA396.36|**定位错误已用AA395/396查明**|
|AA404.22 `Belohnung/Belehrung`|新增**待核邻项**，不记D3|
|Agent B负责作者原印p80/83/84|**新像素0、D3=0、六页BLOCKED**|
|PR#38主线|未编辑；只做独立审计资料|
|PR#51|保持Draft；本轮研究直接入独立分支|
|GitHub Actions/CI|未创建、未启用、未触发、未运行|

## E. 交接判断

主代理可以**立即**将V-007新增的学者级旁证标记为不同于Orr的`EDITORIAL_SECONDARY`，并根据需要在AA404.22新建待核候选；可在断句敏感的哲学论文注释中保留“AA编辑标点与两种早印可能不同”。但不得因这份文章而宣布A1原印页已见、A2原印页已见或任何p80/83/84文字已D3。

Agent B[外部影像工单 #56](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/56)继续OPEN，目标仍是取得作者1785／1786的p80、83、84各三张**真实历史纸本图片**。没有对外发送邮件/复制申请或产生费用。
