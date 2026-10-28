# 1785年初版：纽约公共图书馆 / Internet Archive 实物扫描发现记录

2026-10-28。**发现并成功定位到原版整册扫描PDF；目标印页13/14/17仍未目视核验。** 不能把“有真实PDF”和“已审原版图像”混成一个状态。

## 确认的馆藏与实际访问

- 书目：https://archive.org/details/grundlegungzurm00vorlgoog
- 档案ID：`grundlegungzurm00vorlgoog`；ARK `ark:/13960/t0sq99h1h`。
- 卷册：Immanuel Kant, *Grundlegung zur Metaphysik der Sitten*, Riga: Johann Friedrich Hartknoch, 1785。Internet Archive 条目列出原件由 New York Public Library 持有，由 Google 对馆藏实物数字化、2009年纳入 Internet Archive；156页扫描。**156是扫描/PDF页数，不是原书正文印刷页数（128页）。**
- [可打开的实际扫描PDF](https://archive.org/download/grundlegungzurm00vorlgoog/grundlegungzurm00vorlgoog.pdf)：在网页工具中已成功打开，检测到156页，前几页能提取 Google Books 的封面及使用说明；这是**扫描文件确实存在**的证据。
- [档案站点现成OCR文本](https://archive.org/stream/grundlegungzurm00vorlgoog/grundlegungzurm00vorlgoog_djvu.txt)：已访问；德文Fraktur文字存在严重识别错误，尤其题名页，不得拿OCR自动裁决细致异文。
- 相应的 [NYPL Google Books书目](https://books.google.com/books/about/Grundlegung_zur_Metaphysik_der_Sitten.html?id=sVoNAAAAYAAJ) 已与该IA条目互相指向，属于**同一馆藏数字化链**，不构成两份彼此独立的影像见证。
- 注意IA元数据作者栏并列 Karl Vorländer，可能反映书目元数据混杂；**以实际扫描题名页印记和印页为最终版本判据，而不是凭外部记录唯一断言原版无误。**

## 工具执行的结果与阻碍

1. 已由德国Wikisource康德著作列表“1785年第一版”的Internet Archive链接打开以上文件夹；IA书目显示出版1785、NYPL、156页。直接点击PDF下载选项取得真实PDF URL。
2. PDF网页打开时能获得156页元数据及少量数字封面文本；但对PDF页面索引23、32、35发起截图，均因IA文件重定向到 `dn760107.eu.archive.org` 的当前不可访问地址而失败。
3. 因此**未能在本轮肉眼辨识印刷第13、14、17页，无法确认其在PDF中的具体零起索引**。不能根据1786第二版分章PDF的索引法直接推断1785整册PDF的对应索引。
4. 当前容器到archive.org等公共网络域名DNS失败；未通过下载工具绕过阻碍，也未进行OCR生成或自动扫描整本。

## 下一步最短路径（实际有望完成D3-1785）

- 在可用的常规浏览器/可访问存储中打开该PDF，先**人工确认题名页的“Riga ... Hartknoch 1785”**和印页1的扫描索引；再用实际印刷页号码对齐第13、14、17印页。
- 将V-003（13页）、V-004（14页）、V-005（17页）与 [已核1786第二版分章PDF](https://digital.ub.uni-paderborn.de/download/pdf/8078921.pdf) 并排查看，记录每个短语的字形、标点、换行、疑难读法和核对人的独立确认。
- 第一版照片清楚且可辨认后，再分别将 `variant-register.json` 的 V-003/004/005 的 `verification.facsimile_1785` 设为已核。当前仍是 `not_checked`。
- 只有两侧均经校勘且完成独立审查，才标 `two_edition_facsimile_collation_completed=true`；**仅打开整册PDF不符合门槛**。
- 只记录必要短引与永久链接；不将Google/IA整本扫描重新分发到GitHub。

## 证据表

|对象|状态|
|---|---|
|1785初版档案ID及整册扫描PDF存在|已确认|
|1785印页13、14、17的可读原始图像|**未核，访问阻碍**|
|1785数字转录的相关读法（Stephen Orr）|已核，D1|
|IA独立OCR所示原文|已看到存在，但识别质量差，**不作为异文肯定证据**|
|1786初版修订（第二版）印页13、14、17|已核原版图像，单侧D3-1786|
|1785/1786双向影像校勘及独立审查|**未完成**|
