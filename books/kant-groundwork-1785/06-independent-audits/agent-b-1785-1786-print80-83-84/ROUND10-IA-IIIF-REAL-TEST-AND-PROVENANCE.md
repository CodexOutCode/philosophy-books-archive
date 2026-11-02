# Agent B 第十轮｜Internet Archive官方IIIF双协议路线与真正GitHub源码本地运行核验（2026-11-02）

## 本轮结论（先区分“工具成功”与“原印图片成功”）

**首次在此PR中建立了真正“本地执行代码字节 = 已提交GitHub代码字节”的测试链。** 新工具`ia_iiif_print_probe.py`已在本地容器实际运行8项独立Python单元测试，全部通过，并通过`python -m py_compile`。随后把相同源文件提交到独立分支；再从GitHub取回文件blob SHA，和本地`git hash-object`计算结果**完全一致**：

`3443276474559ef9f18ac4b17bf1c2043b57199e`，9293字节。

此前`facsimile_probe.py`的测试大部分属于独立重构原型／静态检查，**不能用这次的精确字节一致验收去追认旧脚本本身也已经真实运行**。本次完成的字节级执行证据只针对新提交的`ia_iiif_print_probe.py`。

**真正联网与图证结果**：使用脚本实测IA原1786候选`grundlegungzurm01kantgoog` Manifest，`URLError [Errno -3] Temporary failure in name resolution`；保留`evidence.json`失败记录。网页工具单独尝试IA的v2/v3 Manifest和helper链接也拒绝访问。没有新原印照片；核心四处原印p80/p83/p84的A1/A2 **D3仍为0／BLOCKED**。

## 为什么这次的新途径不同于此前6.6MB PDF下载尝试

Internet Archive自身提供IIIF Presentation/Image接口，理论上绕开`archive.org/download/...`重定向到`dn*.eu.archive.org`的大文件下载问题。2026-09-23更新的官方社区指南（IIIF Consortium）说明：

- **v2 Manifest**：`https://iiif.archive.org/iiif/{item_id}/manifest.json`
- **v3 Manifest**：`https://iiif.archive.org/iiif/3/{item_id}/manifest.json`
- **帮助页**：`https://iiif.archive.org/iiif/helper/{item_id}/`

官方指南：https://iiif.io/guides/guides/archive.org/

本站确实有两件已知谷歌扫描家族（仍然**只按两份实体扫描家族**计算，IA镜像不形成独立第三份）：

|作者印版|持有底册/扫描来源|Internet Archive ID|IIIF v3候选|
|---|---|---|---|
|1785初版|NYPL，经Google2007年扫描| `grundlegungzurm00vorlgoog`|https://iiif.archive.org/iiif/3/grundlegungzurm00vorlgoog/manifest.json|
|1786第二版|洛桑大学，经Google2007年扫描| `grundlegungzurm01kantgoog`|https://iiif.archive.org/iiif/3/grundlegungzurm01kantgoog/manifest.json|

上表的“候选链接”是根据**真实官方定义的URL结构和真实IA馆藏ID**拼出，但**本轮并没有收到对应Manifest响应**，故不宣称这两个具体馆藏已经成功启用IIIF，也不认为有实际图片可阅览。

## 新脚本的边界及本地确切测试

`ia_iiif_print_probe.py`适配：IIIF Presentation v2 `sequences[].canvases` 与v3 `items[]`；v2的`images[].resource`与v3的`items[].items[].body`；优先取实际Annotation声明的图片URL，失败时在同一画布内转向明确声明的Image Service v2/v3；仅接受真实JPEG/PNG文件签名、只保存选定画布的图片/源链接/SHA256，不做OCR，也不自动升级D3。即使下载成功，仍输出`human_page_and_glyph_check=false`、`D3_verified=false`。

**特别防误判：** 原印书的`80/83/84`是纸页上印的页码；Internet Archive的`--indices`是从零起的**扫描Canvas顺序**。它不自动把80当第80个Canvas，必须**先目视题名页和一张带可辨印号的锚定页后建立对应表**，才能请求候选图片。命令行拒绝在未显式提供`--indices`时`--download`整册，避免意外大量请求。

本地执行记录：

```shell
python /mnt/data/ia_iiif_print_probe.py --self-test
# Ran 8 tests ... OK
python -m py_compile /mnt/data/ia_iiif_print_probe.py
# success
git hash-object /mnt/data/ia_iiif_print_probe.py
# 3443276474559ef9f18ac4b17bf1c2043b57199e
python /mnt/data/ia_iiif_print_probe.py --item grundlegungzurm01kantgoog --indices 90 --out /mnt/data/ia_test_run
# BLOCKED: URLError DNS failure; saves evidence.json with D3_verified=false
```

`--indices 90`仅用于**测试工具网络错误处理**，绝非在暗示扫描index90是原印p80。可联网时先`--inspect`读取全部Canvas标签，再校准具体原印页的实际位置，最后只下载确认的候选。

**离线测试内容（8项）**：v2 Canvas顺序、v3 Canvas顺序、v2图片Annotation、v3图片Annotation、同页直接图片+IIIF服务候选及ImageService3、图片魔数/HTML拒绝、馆藏ID白名单、DNS失败留存证据JSON。另有py_compile通过。没有运行Actions/CI。

## 补充独立书目/编辑学判断，不当作原印图证

- [Siegen大学保存的德语研究介绍](https://www.uni-siegen.de/phil/philosophie/mitarbeiter/schoenecker/schriften/grundlegung_zur_metaphysik_der_sitten.pdf)明确概述：康德原书1785年发行，1786年第二版有不少小改动、通常被认为更可靠，**原手稿不存**。这是一份现代独立学术背景见证，强调原印版本区分的必要性；它**不是p80/83/84作者亲印的逐字图证**。
- [Philosophy for Future网站的1785题名页照片](https://www.philosophyforfuture.org/easyUp/image/grundlegung~1.jpg)在网页图片索引中能看到真实历史书页的Fraktur标题和1785年印记。不过**拍摄实物的机构／馆藏号不明确**，图只有约512px；因此至多是**外部标题页照片线索**，不能并到BSB/NYPL/BnF某一明确馆藏，不支持任何目标p80/83/84的D3。
- [Austria-Forum web-books 1785标签](https://austria-forum.org/web-books/en/metaphysik00de1785isds/000002)网页标“1785”但仅70页、现代节标题/页数与原印128页不同，**不要误认为另一个实际1785版Fraktur影印底册**。

## 本轮后仍然需要的图证

1. A1/1785打印p80、p83、p84：至少一套真正能读取字形的历史实物影印；
2. A2/1786同样三页，核`Maxime`、`aus`、`Demnach`、`aller`、`auch`是否缺席；
3. 将相同字串放进明确版本、持有机构与真实可复查像素路径，不依赖Orr或AA1903重排；不能依靠目录Canvas URL、PDF重排、校勘评论自动升级D3。

**状态不变：** PR#51独立Draft；PR#38未修改/未合并；没有任何GitHub Actions／CI；没有对外发送馆员请求或产生复制费用。
