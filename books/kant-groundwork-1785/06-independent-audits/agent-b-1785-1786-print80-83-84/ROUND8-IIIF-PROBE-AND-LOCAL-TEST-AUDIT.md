# Agent B 第八轮｜IIIF原印页图提取器（实际程序交付、离线验收）与证据状态（2026-11-02）

## 本轮新增的实质成果

新建可执行工具 **`facsimile_probe.py`**（同目录）：专门从馆方**真实IIIF Manifest/Canvas Annotation**提取原印p80、p83、p84的目标单页图像URL；在网络可达时选择性下载JPEG/PNG并记录源URI、SHA-256、大小、画布序号；**始终保持D3=false，直到有人工目视验收**。

该工具通过本地独立 `python facsimile_probe.py --self-test` 的**6项离线单元测试**（来自自行构造的IIIF清单模拟，不是对原馆网页的联网集成测试）：验证有序Range的候选Canvas映射、Canvas中声明的Image Service解析、无图像服务拒绝、JPEG/PNG真实文件签名与HTML伪响应拒绝、越界页码拒绝、非HTTPS URL拒绝。并通过`python -m py_compile`语法检查。

**联网试运行：** 本地容器使用该脚本默认馆方URL运行，实测`URLError: [Errno -3] Temporary failure in name resolution`，因此**并未取得任何目标页像素**；原p80、83、84的A1/A2 D3全部仍为BLOCKED。程序测试通过不能冒充网络图像核证完成。

## 可信馆藏锚与manifest核对

- 作者A2二版：Erzbischöfliche Akademische Bibliothek Paderborn / UB Paderborn，1786年Riga Hartknoch `Zweyte Auflage`，稳定[馆藏页](https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371)。
- 原馆[IIIF Presentation v2 Manifest](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest)本轮网页工具**实际返回JSON**；在`structures`里有 `Zweyter Abschnitt.` Range，起始`8078947`与名义原印p25同序；由**已登记的序列数学对应**推算出：
  - 候选印80 → [Canvas 8079002](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079002)，索引p80-p25=55；
  - 候选印83 → [Canvas 8079005](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079005)，索引58；
  - 候选印84 → [Canvas 8079006](https://digital.ub.uni-paderborn.de/i3f/v20/8074371/canvas/8079006)，索引59。
- **注意：它们是manifest的有序Canvas候选，不能证明三幅图片的实际页码印号/文字。** 直接访问这些Canvas和馆方`/eab/download/webcache/0/8079002`仍失败，没有像素。
- 作者A1初版：BSB `bsb10926990`，[官方书目](https://www.digitale-sammlungen.de/en/details/bsb10926990)含1785年与Res/Ph.pr.705；官方[IIIF manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10926990/manifest)仍在当前环境失败。**不拿Paderborn的p25首序规则套在BSB的不同数字对象上**。
- 已登记的历史邻项A2原印p87 `an sie`只有前轮PR#51的一次目视记录，本轮对JPEG重试失败，**不记作本轮第二位独立校读者/新D3**。
- HathiTrust1785仍只有UPenn间接页图索引、尚无稳定volume ID；既不能给它生成虚假的Canvas，也不能把Hathi和NYPL Google默认为独立底册。

## 正式使用示例

在有可联网的、经许可的本地Python3环境，进入此脚本所在文件夹：

```bash
python facsimile_probe.py --self-test
python facsimile_probe.py --pages 80 83 84 --outdir ./paderborn-candidates
python facsimile_probe.py --pages 80 83 84 --download --outdir ./paderborn-candidates
```

默认Manifest为`https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest`，默认Range`Zweyter Abschnitt`，已知Range名义首印页25。工具优先读取清单中**已有的Canvas Annotation Image Service/URL**，不会从Canvas ID凭空拼造JPEG地址；即便成功下载，也只是候选图片与哈希，生成的`probe.json`把`human_visual_checked=false`、`D3_verified=false`固定为false。

需另一个馆藏时使用`--manifest-url`、`--range-label`、`--range-first-page`明确指定，**不得拿“其他馆藏同名书”就默认序号一致**。独立人工打开每张图片，确认原印页码和德文字形之后，再另写视觉验收报告（保留馆藏持有、版别、图像来源URL、印页上下文、逐字文本与难辨字）；该程序本身**不具有直接目视能力，不应自动改变仓库主登记或产生D3**。

## 增量来源筛查的质量控制

本轮另查到 `Mouseia` 自称“original German”的约1MB PDF，其站点明说德文文本据1911年学院版页图及转录整理，**不属于作者1785或1786原印页图**。后期学院版的年份标注“1785”只是原作出版年份；它不能支持P80`Maxime/Materie`与P84`aller/allen`的早版视觉验证。参 [Mouseia editions](https://mouseia.org/texts/kant-groundwork)、[BBAW AA 1903身份](https://kant.bbaw.de/de/akademieausgabe/werke)。

## 验收门

|项目|本轮实证|
|---|---|
|本地工具|实际脚本文件已提交|
|离线测试|6项通过，`py_compile`通过|
|联网集成|当前容器DNS失败，**未通过**|
|1785目标原图|0张，BLOCKED|
|1786目标原图|0张，BLOCKED|
|八个核心逐字图像槽位|全部未升级D3|
|PR#38|没有修改|
|PR#51|保持Draft|
|GitHub Actions／CI|禁止且未运行|

**本轮是对取证阻塞的工具层突破，不是对p80／83／84印字的突破。** 所有D3状态保留严谨的人工门槛。
