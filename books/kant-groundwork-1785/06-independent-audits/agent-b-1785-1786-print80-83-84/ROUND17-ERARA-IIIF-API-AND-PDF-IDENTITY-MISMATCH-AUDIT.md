# Agent B 第十七轮｜e-rara官方IIIF页图协议、检索PDF错配防护与实跑记录（2026-11-02）

## 本轮真正执行的成果

1. 查获馆方[官方IIIF接口规范](https://www.e-rara.ch/wiki/apiinfo)及[ZB Zürich技术实现说明](https://data.zb.uzh.ch/map/books/data-map-der-zentralbibliothek-zurich/page/e-rara-iiif)：书籍Manifest采用**IIIF Presentation v2** `https://www.e-rara.ch/i3f/v20/{volumeVLID}/manifest`，真实**单张图像**采用Image API 2.1 `https://www.e-rara.ch/i3f/v21/{imageVLID}/full/0/0/default.jpg`。**volume VLID和单张image VLID不是同一个东西**，不能用书目号、章节PDF号、印页号拼造图像ID。
2. [ETH-Bibliothek馆藏的Hartenstein第四卷](https://www.e-rara.ch/zut/content/titleinfo/28137156)实际馆方Manifest入口是`https://www.e-rara.ch/i3f/v20/28137156/manifest`，与第十六轮的**分章PDF**`28916310.pdf`属于不同访问层。二者的书目/章节身份及页序必须以Manifest实际Canvas + 图像目视连接，**不能仅凭PDF章节ID推导单页image VLID**。
3. 针对这两个实际接口写成可运行的[erara_page_probe.py](./erara_page_probe.py)，在容器真实执行**10/10 Python离线单测**和`py_compile`，提交GitHub后验证**Git blob SHA与本地执行文件完全一致**：`4a3b31200de72115c146b63670fa3c573de1196e`。离线测试涵盖v2/v3 Canvas、实图直链/服务、官方Image v2.1路径、图片魔数拒绝、DNS失败持久证据，以及**不把扫描序号等同印页号**。没有Actions/CI。
4. **真实联网探针失败且留痕**：运行`python erara_page_probe.py --indices 90 --out /mnt/data/erara_probe_round17`，馆方`www.e-rara.ch`DNS解析失败，输出`evidence.json`，仍`D3_original_1785=false`、`D3_original_1786=false`。该`90`只是网络失败留痕用的测试Canvas索引，不是推断1867印p284或1786印p80的位置。
5. `web.run`尝试馆方Manifest也返回**not accessible**。即使是原书1867影印，当前没有将p284、p286的目标图像真正从Manifest/单页Image取出。

## 特别重要：e-rara检索层与PDF直开重定向存在误配风险

本轮网上检索索引发现另一个[PDF候选`28916300.pdf`](https://www.e-rara.ch/download/pdf/28916300.pdf)的结果摘要包含**1867 Hartenstein《奠基》编辑正文印页284**，甚至显示`2) eine Maxime`及`aus eigener Gesetzgebung`。**但真实调用该URL时，当前web访问层重定向为`28916320.pdf#page=1`，返回的却是《实践理性批判》`Methodenlehre`章节文本，根本不是目标《奠基》p284。** 两者不可混为一张图像或相互证明。

这可能是本访问工具的分章解析/重定向行为，不足以断言馆方PDF本体已损坏，也不能断言前次`28916310.pdf`读法全为假。区分如下：

|候选路径|本轮真实观察|允许得出的结论|
|---|---|---|
|`28916300.pdf` 搜索引擎索引|摘要出现印p284、`Maxime`、`aus`|**SEARCH_INDEX_TEXT_ONLY**，不能签图片|
|`28916300.pdf` web打开|重定向`28916320.pdf#page=1`并显示**另一篇**《实践理性批判》|**SOURCE_IDENTITY_MISMATCH**，拒绝将这个响应作为《奠基》页图|
|`28916310.pdf` web直接打开|400 `Content length is too large: 18582993`|不是“18582993字节的正文已被新看见”，**没有图片**；第十六轮记载的可检索文本仍为派生见证，后续需回查真实分章来源|
|官方v2第四卷Manifest`28137156`|官方藏本页广告此入口；web解析失败，容器DNS失败|**MANIFEST_CATALOGUED_BUT_NOT_FETCHED**，没有实际Canvas清单|

**来源学纠正**：第十六轮的“1867正文p284仍使用`Maxime`”应维持为**搜索/派生文本层的候选**, 不得提为“1867实体页p284已目视”。第十五轮**1867前言VI原印影像已目视**的`demnach st. dennoch`与`allen st. aller`不受这一不同章节PDF误配影响；但不能用它替代编辑正文页284/286的实物影像。

## 本轮对主任务的约束

- **1785 A1 / 1786 A2 实物 p80、p83、p84：目标6页全部D3仍0**；[Issue #56](https://github.com/Urizums/edit-Philosophy-book-adaptation/issues/56)不关闭。
- **1903学院版印页436、438**已经另有可辨识图片，可保持`AA1903_PRINT_IMAGE_VISUAL`，不升格作者版。
- **1867编辑前言VI**已图证；1867编辑正文p252/284/286尚未图证，且现在有检索/PDF重定向不一致的具体警告。
- 下一次真正能升级1867编辑正文时，应先从已成功读取的**官方Manifest内Canvas Annotation**获取image VLID，用官方Image API取图并人工核其印页号与`Maxime/aus/Demnach/allen`，不能再从PDF ID猜图像ID。
- 编辑本校勘可帮助翻译注释但不代替作者早版书页；优先资源仍应回到BSB 1785、Paderborn1786、BnF原印真实影像。
- 无外发馆员请求/付费，无主PR#38代码修改，无PR合并，无GitHub Actions/CI。
