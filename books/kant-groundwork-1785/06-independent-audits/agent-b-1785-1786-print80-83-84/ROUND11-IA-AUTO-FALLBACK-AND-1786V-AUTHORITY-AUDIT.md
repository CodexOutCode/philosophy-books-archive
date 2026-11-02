# Agent B 第十一轮｜IA双协议回退、印页锚点映射与作者版证据界限（2026-11-02）

## 1. 本轮执行成果（不是下一步计划）

在PR#51独立研究分支**实际更新**`ia_iiif_print_probe.py`。本地执行后用`git hash-object`确认字节，再从GitHub读回相同Git blob SHA：**`a433792bd562efc1fa2efee551be933a5099e934`**。该字节级确认仅涵盖这份IA脚本，不夸大其他工具。

### 修复的两个真实缺口

1. **IIIF API v3→v2自动回退**：原版`read_manifest`默认只访问v3，失败即BLOCKED；现在`--api auto`优先v3，若HTTP/DNS/解析失败或只返回无Canvas的JSON错误对象，再尝试官方v2 Manifest。若两条都失败，在日志中明确记录**每条真实URL和独立错误**，不是“无档案”。
2. **印页号与扫描Canvas索引显式隔离**：原`--indices`均为**零起扫描页序**，绝非原书印页数。新加`--anchor-index`、`--anchor-print-page`、`--printed-pages`，仅在研究者**先目视确认某张真实印页锚点**后建立线性候选映射。代码仍标记`ANCHOR_OFFSET_ASSUMPTION_NOT_IMAGE_VERIFIED`和每张图`D3_verified=false`，后续需要逐页目视验证每一个候选；不允许把锚点的数学差值当作实际印字证据。缺少锚点、同时提供`--indices`与`--printed-pages`都会显式拒绝。
3. **安全性细节**：示例锚点30/25是演示，不是已核历史页，已**移除示例`--download`参数**，避免直接复制示例并下载误配页面。实际影像下载需要操作人员手动给定真实锚点/索引。

### 本地真实运行检查

```text
python /mnt/data/ia_iiif_print_probe.py --self-test
Ran 13 tests ... OK
python -m py_compile /mnt/data/ia_iiif_print_probe.py
success
git hash-object /mnt/data/ia_iiif_print_probe.py
a433792bd562efc1fa2efee551be933a5099e934
```

13项离线单元测试：上轮8项，加v3→v2成功回退、JSON200但无Canvas时回退、两版本失败记录、人工锚点页序推断始终非D3、拒绝无锚点印页要求；全部PASS。**该文件真正本地运行，且代码仓库blob SHA与本地一致**。没有GitHub Actions/CI。

### 两份真实档案的联网对照（失败但可复现）

```text
1786 Lausanne/Google→IA: grundlegungzurm01kantgoog
  v3 https://iiif.archive.org/iiif/3/grundlegungzurm01kantgoog/manifest.json
  v2 https://iiif.archive.org/iiif/grundlegungzurm01kantgoog/manifest.json
  两条实际请求均 URLError [Errno -3] Temporary failure in name resolution

1785 NYPL/Google→IA: grundlegungzurm00vorlgoog
  v3 https://iiif.archive.org/iiif/3/grundlegungzurm00vorlgoog/manifest.json
  v2 https://iiif.archive.org/iiif/grundlegungzurm00vorlgoog/manifest.json
  两条实际请求均 URLError [Errno -3] Temporary failure in name resolution
```

本地分别输出`/mnt/data/ia_probe_round11_a2/evidence.json`及`/mnt/data/ia_probe_round11_a1/evidence.json`；二者`status=BLOCKED`、`D3_verified=false`、原印页图0。此次测试请求`--indices 90`仅为**检查错误记录**，绝不表示index90等于印p80。

**图像实际状态：** 未能从IA/Paderborn/BSB/Google Books获取原印p80/p83/p84可辨像素；所以原任务A1、A2三页的核心四项依然**D1/BLOCKED，新增D3=0**。

## 2. 原作者校勘者关于`1786v`年代的第一手说明

独立查阅Stephen Orr自写的[Groundlaying FAQ](https://groundlaying.appspot.com/faq.html)。作者明确说明：其“emended second edition / 1786v”**2013年首先以数字形式产生，不存在1786v原始纸版**；举例明确包括印p80的`Maxime→Materie`校订。作者也承认其1785/1786电子排印更改原书Fraktur字体、加行号并改变页眉、未严格复制原书视觉排版。

这对`p80 Maxime/Materie`证据等级具有**实质约束**：不得将网页标题中的`1786v`误认成作者参与的1786第二版，也不得把Orr重排PDF的截图上调成原印D3。另一方面，1903年AA4:436.19确有`eine Materie`及AA4:436.24的`aus eigener Gesetzgebung`，是**更晚编辑文本见证**；不能反推1785/1786纸版已经印成`Materie`。另Orr明确说“只第一、二版由康德积极参与”，提示早版对读比后世重排更优先。

来源：
- https://groundlaying.appspot.com/faq.html （FAQ，尤其关于1786v及版本视觉差异的条目）
- https://korpora.org/kant/aa04/436.html （AA1903 4:436；后期编辑文本）
- https://iiif.io/guides/guides/archive.org/ （IA IIIF URL官方文档）

## 3. 当前唯一可签的结论与停止条件

|核验对象|本轮|
|---|---|
|IA工具自动双协议回退|实装并通过13项本地离线测试|
|本地与GitHub脚本完全一致|Git Blob SHA相同，已验证|
|IA A1 1785 Manifest|v3与v2均DNS失败|
|IA A2 1786 Manifest|v3与v2均DNS失败|
|原印p80/83/84新图证|0，全部BLOCKED|
|1786v是否作者1786原印|**否**：现代数字校订，2013|
|PR#38|未修改、未合并|
|PR#51|继续Draft，未合并|
|GitHub Actions/CI|未创建、未触发、未运行|

下一步必须有一条能真正交付**原书目标页像素**的来源才有资格把四处主异文推进D3：优先现实可取的BnF SINDBAD 8页馆员协助（此时未发送）、帕德博恩真实网页viewer单页原图、或解决IA下载/IIIF DNS限制。有图后先审读题名页/版别、印页号和字形，另登记D3；不得按工具联网失败继续虚增“已验收页面”。

这轮严格独立分支修改，不运行CI，不给BnF发信或下单，不改PR#38。
