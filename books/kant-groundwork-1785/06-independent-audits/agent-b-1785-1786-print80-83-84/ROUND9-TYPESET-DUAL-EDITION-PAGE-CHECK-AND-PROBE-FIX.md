# Agent B 第九轮｜双版同页D1视觉排印核对、IIIF脚本实质修复与图证状态（2026-11-02）

**本轮实际交付（非重复书目）**：
- 新增对1785和1786两版**各p80、p83、p84共六个页位置**的已渲染PDF截图逐页核对；
- 修复本PR的`facsimile_probe.py`：**优先使用IIIF画布真实Annotation中声明的图片URL**，不再先拼一个可能失效的缩小图片URL；适配IIIF ImageService3；对异常短的伪图片响应拒绝；当Manifest或DNS失败，仍写出`probe.json`明确`D3_verified=false`；
- 本地另写一个重构实现的10项离线fixture测试，均通过；对实际仓库补丁完成了静态断言和Github回读。**不可将本地同类实现测试等同为已直接运行GitHub字节级补丁**。没有调用GitHub Actions/CI；
- 真实容器网络对Paderborn DNS失败（`URLError [Errno -3] Temporary failure in name resolution`）；**本轮1785/1786目标原印像素仍0张**，D3全部BLOCKED。

## 1. 六幅页图的身份说明：它们是**Orr重新排印**，不是1785或1786古书摄影影像

**第一版1785排印资料：** https://groundlaying.appspot.com/pdf/gms1785.pdf

**第二版1786排印资料：** https://groundlaying.appspot.com/pdf/gms1786.pdf

研究者Stephen Orr的Groundlaying网页明确把这些列为`PDF German`电子文本，带现代Times式字形/可选择文本/新排版标题与AA对照；并非由BSB、Paderborn、NYPL或BnF馆藏实际扫描得到的页图。尽管PDF重现原印页码与行号，`web screenshot`看见的只是编辑者排印，**不能作为A1或A2的D3目视校勘，也不能把两版Orr PDF算成来自不同校订者的两个D1来源**。

六页的具体截图复核记录（各站的`#page`为**人类PDF页序，原印页码为正文页底数字**）：

|目标原印页|Stephen Orr A1 1785 PDF（截图PDF零起页）|Stephen Orr A2 1786 PDF（截图PDF零起页）|文字转录核对结论|
|---|---|---|---|
|p80|[`gms1785.pdf#page=95`](https://groundlaying.appspot.com/pdf/gms1785.pdf#page=95)（screen index94）|[`gms1786.pdf#page=95`](https://groundlaying.appspot.com/pdf/gms1786.pdf#page=95)（screen index94）|两版均有`eine Maxime`（第二点的标题大小写略有不同）；1785`als eigener Gesetzgebung`与1786`aus eigener Gesetzgebung`|
|p83|[`gms1785.pdf#page=98`](https://groundlaying.appspot.com/pdf/gms1785.pdf#page=98)（screen index97）|[`gms1786.pdf#page=98`](https://groundlaying.appspot.com/pdf/gms1786.pdf#page=98)（screen index97）|1785 `Dennoch muß` / 1786 `Demnach muß`|
|p84|[`gms1785.pdf#page=99`](https://groundlaying.appspot.com/pdf/gms1785.pdf#page=99)（screen index98）|[`gms1786.pdf#page=99`](https://groundlaying.appspot.com/pdf/gms1786.pdf#page=99)（screen index98）|1785`Gesetzen auch äusserlich` / 1786`Gesetzen äußerlich`; 两版均`aller vernünftigen Wesen`|

**校勘细节与误读风险**：
- `p80.7 Maxime/Materie`：A1与A2页80的二点标题均可见`Maxime`，1903学院版采用`Materie`；这是**后期校订层，不是作者第一版到第二版改变Maxime为Materie**。
- `p80.14 als/aus`：看上下文`alle Maximen [als/aus] eigener Gesetzgebung`。注意正文同时另有`mithin als Zweck`，**不能只搜单词als就以为否定异文**。
- `p83.23 Dennoch/Demnach`：两版有明确不同的句首连接词，语境系`[Dennoch/Demnach] muß ein jedes vernünftiges Wesen...`，影响是否更像转折/推论；仅此不能推出康德实质修订立法原则。
- `p84.6 auch`：1785在`Gesetzen`后有`auch`，1786没有。两版原有排版换行差异，必须比较完整句，避免把换行处`nur`误当作另一删除。
- `p84.13 aller/allen`：两版作者早版的Orr排印均`aller`，后期学院版`allen`，不要把1903字形反向投射到1785年。
- 本轮补充的是同一Orr转录系统内部的**PDF视图与差异说明一致性检查**，并不独立于已记载的Orr转录。因此各项证据级别**D1不变**。

## 2. 原图取证仍然BLOCKED：已实际复测的技术链

馆藏真实身份：BSB初版`bsb10926990`（Res/Ph.pr.705），Paderborn二版`8074371`（1786 `Zweyte Auflage`）；Paderborn官方IIIF Manifest：

https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest

包含IIIF v2第二节Range的连续Canvas，推得p80`8079002`、p83`8079005`、p84`8079006`。但这**仅是Manifest有序页的页码假设，不能当作实物页内数字**。原图尝试：

- https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8079002 — web工具不可访问；
- https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8079005 — 同；
- https://digital.ub.uni-paderborn.de/eab/download/webcache/0/8079006 — 同；
- 画布JSON接口直接读取也失败；容器对Paderborn域名DNS失败。

本轮没有实际打开任何A1/A2目标页Fraktur扫描图；**既往p87 `an sie` 的历史单侧图证不能替代本次p80/83/84逐页验收**。

## 3. 脚本修复的因果说明与验证范围

旧版脚本遇到Canvas JSON内同时有`resource.@id`和`resource.service`时，先拼接`service/full/!2400,2400/0/default.jpg`。若服务器对自造的图像缩放路径不响应，则会直接失败，**没机会尝试馆方已明确给出的原始资源URL**。

已在同一Draft PR实际更新`facsimile_probe.py`：

1. 优先选用Annotation声明的HTTPS `resource.@id`；若无，才根据明确声明的`service.@id`和API版本推导图片URL；
2. IIIF 3的`ImageService3`采用`/full/max/0/default.jpg`，IIIF 2使用`/full/!2400,2400/0/default.jpg`；
3. 响应少于16字节时拒绝认作JPEG/PNG候选；避免短HTML/伪图片冒充；
4. 新增源路径回退：直接图片URL下载失败或返回伪图片时，再尝试同一Canvas真正声明的IIIF Image Service，逐一保留失败原因；\n5. Manifest读取、页序定位失败也写`probe.json`，记录异常，整体仍`D3_verified=false`；
6. 将脚本内离线测试扩为10项（原6项+直接资源优先+v3服务+DNS失败留痕+直接资源失败时回退Image Service）。补丁经GitHub回读及静态结构校验；同时在本地重构实现进行了10/10 fixture测试与`py_compile`检查。**此处不宣称仓库脚本本身已被下载到本地执行**（当前从GitHub连接器到离线容器无法自动文件同步）。

测试均是离线虚构机构`example.edu`的fixture，绝非对1786官方馆藏实际图片的联网集成通过。联网探针实际运行失败；不能升级D3。

## 4. 人工图证升级门槛（不变）

需真正的1785/1786作者早版照片像素、能识别馆藏实物/版别、实际印页80/83/84和目标字形，且第二位读者可重新打开/查看；Blur/无页码/仅电子排印继续BLOCKED。Orr排印PDF、AA1903、Google Books词云或IIIF目录绝不冒充作者版D3。

本轮没有联系BnF馆员、创建付费复制请求、触发/运行Actions或合并PR。PR#51保持Draft，PR#38主研究不改动。
