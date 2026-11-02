# 原印扫描页取证的可执行交接：1787 B275–279 / 1904 AA III193

**日期**：2026-11-02；**独立取证 PR**：#55；**受影响验收**：Issue #53、主研究 #40；**状态**：目标页仍 BLOCKED，已新增可离线复现的图像定位工具。该文件是工具/证据门，不是D66哲学论文，也不是页图校勘通过。

## 本轮新的实质性执行成果

- 新增 `01-sources/tools/scan_contact_sheet.py`：接收已经合法获取的本地 PDF，不接网、不跑 OCR、不以文件偏移猜原书页数；能将PDF**物理扫描序号**做成接触表图像，并显式标注“PRINTED PAGE: verify by eye”；指定 `--select` 后按220dpi导出选中扫描页，文件名始终带 `UNVERIFIED_PRINT_PAGE`。
- **本地测试实际运行**：用 PyMuPDF 构造了含5页与大字模拟印页号191–195的 **TEST_ONLY 合成PDF**。`--start 1 --end 5 --select 3 --label TEST_ONLY` 产生820×650的5页缩略索引及1100×1559高清PNG；`python -m py_compile`通过，所生成图像用本地文件类型检查为JPEG/PNG。**这个测试并未运行在1787/1904原书上，不可记作原印目视。**
- 该工具目前是源代码和合成样例下验证；需要有人在能下载PDF的环境实际执行以确认真实档案扫描的页面顺序与分辨率。在没有可用PDF的本会话，不用虚构截图/页面号。

## 取证目标和已经失败的接口

| 证据级别 | 来源 | 本轮实际情况 | 下一项具体动作 |
| --- | --- | --- | --- |
| **1787 B原印（首要）** | [根特大学原1787扫描，经IA `bub_gb_qZEPAAAAQAAJ`](https://archive.org/details/bub_gb_qZEPAAAAQAAJ)，KCPR-112/113 | 当前文本网页渠道尝试 `/download/..._scandata.xml`、`/metadata/...`、`/details/.../page/n300/mode/1up`均返回不可访问；没有可核目标图 | 在常规图形浏览器下载完整 PDF 或 IA 影像，再用接触表核实实际B275–279印页；不能依据OCR定位直接确认 |
| **1787 B原印（另一实体藏本）** | [科堡州立图书馆 Google Books `1FfQpI2rW1kC`](https://books.google.com/books?id=1FfQpI2rW1kC)，KCPR-103 | 先前核明原版书目和Full-view UI线索，但下载或B279直达在当前网页接口受限；本轮没有新页图 | 在交互式阅读器中先核1787二版题名页，再定位B279；PDF被阻就记录实际阻塞 |
| **1787 B原印（独立馆）** | [BBAW/FU Berlin G18<2>](https://kant.bbaw.de/de/abt-i/die-drei-kritiken) | 官方确认馆藏与1787二版，Digicat图形阅读器当前仍不能返回目标页 | 取得机构阅读器的原页或有效IIIF image地址才可升级 |
| **1787 B原印（独立馆）** | [MaNDA Miskolc N/II-62](https://mandadb.hu/tetel/95001/Critik_der_reinen_Vernunft) | 1787/884页可直接核书目，PDF先前octet-stream/网络阻塞；未见B279 | 下载完整PDF后手动确认证书、题名、B印页号 |
| **1904 AA III 印页193（次级）** | [Commons 1904 Benno Erdmann 第III卷](https://commons.wikimedia.org/wiki/File:Immanuel_Kant%27s_gesammelte_Schriften._Band_3..pdf)，原PDF [公开永久图源](https://upload.wikimedia.org/wikipedia/commons/1/1d/Immanuel_Kant%27s_gesammelte_Schriften._Band_3..pdf) | 本轮点击确切文件原始链接后网页接口返回**11,554,406 bytes超大小上限**；首页与PDF第3页缩略图可视，尝试任意较后PDF页接口被拒；本地 requests对upload.wikimedia.org DNS解析失败 | 在常规联网机器合法下载这份约11MB、601扫描页的PDF，用接触表先查PDF扫描页185–225的实印页号，若未包含AA III193就调整范围，切勿认定193=PDF序193 |
| **次级数字文字** | [Bonner AA III193](https://www.korpora.org/kant/aa03/193.html) / Gutenberg B电子文 | 仅确认 `mu` vs `muß` 数字差异；同页 `muß` 正常显示表明非全页字符集失能 | 仍须1904原印193或1787原印B279图片；不能把数码文字投票当成字形判决 |

## 可执行命令（只用于本地，不能以此宣称本轮原印检查成功）

获取原PDF并在合适的机器上确认其实际题名页后，例如：

```bash
python -m pip install pymupdf pillow
python books/kant-critique-of-pure-reason-1781-1787/01-sources/tools/scan_contact_sheet.py \
  --pdf /local/AA-III-1904.pdf --output /local/review-1904 \
  --start 185 --end 225 --label AAIII_1904_CANDIDATE

# 仅在人工确认「PDF扫描页第 N 幅」确实印有纸面页码193以后，再替换N：
python books/kant-critique-of-pure-reason-1781-1787/01-sources/tools/scan_contact_sheet.py \
  --pdf /local/AA-III-1904.pdf --output /local/review-1904 \
  --start 185 --end 225 --select N --label AAIII_1904_CANDIDATE
```

注意：185–225是**辅助浏览的候选PDF扫描范围，不是已经证实的印页/扫描偏移**。若目标不在该区间，继续按接触表寻找；`--select N` 是**说明文字占位符**，不可照原样执行。1787原版PDF先从合适的大范围找出 B印页号对应的实际扫描序号，不给出未经检查的定值。

## 验收表必须一图一证

每个真正通过图像读取的页面独立留存：`physical_source/holding_identifier`、`title_page_edition_year`、`digitization_identifier`、`pdf_scan_index_1based`、`original_printed_page`、`image_path_or_stable_url`、`visual_reading_exact`、`AA_edition_and_line_witness`、`difference`、`unclear_parts`、`reviewer`、`status`。没有题名页/印页/逐字实读时维持 `BLOCKED`；字形不清为`UNCLEAR`。禁止把1790本/1781 A279/1904学院版当1787 B原印。

## 与当代二手文献/新学院版关系

- Claus-Peter Wirth 2022草稿 `Notizen zu Kants „Critik der reinen Vernunft“` ([PDF](https://w2.cs.uni-saarland.de/p/KrV/all.pdf)) 在其德文引述说明里明确自称不追随当时拼字和标点，且学者有独立解释/评论：**因此其印有B页码的引用不能当外交式1787原纸印的字形见证**。本轮尝试PDF页的网页截图接口超时，未完成本稿视觉审阅，只作可检索正文引述及证据等级。
- [BBAW新 Kant-Edition 当前发布说明](https://kant-digital.bbaw.de/start.html) 表示拟在2027年底项目完成后推进 Abt.I 更多资料，现在线已公开 Band I 与部分 Band VI 辅助材料；不可将重新校订的计划视为现已可下载B279原印。

## 操作边界

- 新工具与本文只进入独立 PR #55 `01-sources/`，与主 PR #40的D65有界停止规则一致。
- **本轮仍无1787 B275–279任何目标页实际视觉、无1904 AA III193纸面实图。** Issue #53 OPEN，主研究#40与独立哲学审查#54不作PASS判定。
- 仅本地 `py_compile` 和合成PDF离线功能测试；**不创建、启用、触发、运行任何GitHub Actions/CI**。PR继续Draft，不合并。


## 2026-11-02｜Digilib 官方接口纠错（修复已提交脚本，不是取得页图）

**已发现上一提交 `fetch_digilib.py@54c2af2` 有两个具体参数错误，已在后续修订 `e3eeda8` 更正：**

1. BBAW 公开机构图像引用采用 `https://digilib.bbaw.de/digitallibrary/servlet/Scaler` 作为 servlet base；不是工具旧例子的 `https://digilib.bbaw.de/digilib/servlet/Scaler`。可复查 [BBAW原版馆藏页面](https://kant.bbaw.de/de/abt-i/die-drei-kritiken) 的1787二版馆录与 [引用同一BBAW digilib域名的独立历史研究材料](https://callingchristians.com/wp-content/uploads/2020/11/the_insignificance_of_corrections_in_ear.pdf) 中的 `digitallibrary/servlet/Scaler?fn=...` 实例。**这验证公共可见的URL语法，不代表当前域名所有目标文件实际可取。**
2. Digilib [官方Scaler API](https://robcast.github.io/digilib/scaler-api.html)明确 `cont` 是**对比度数值**（不可填 `jpg`），`mo` 可用逗号分隔 `fit,jpg,errcode`。现改为 `mo=fit,jpg,errcode`；后者能够尽量把服务端错误作为HTTP状态返回，避免错误图片被误记为真实原书。原代码默认示例与生成URL路径均已纠正。
3. 新增 `--dry-run`，只打印构造的URL并声明未取回任何原页，以便由可联网代理先核参数再尝试。默认 `--base` 也改为机构实际context；`pn` 起始必须大于等于1，符合官方目录编号说明。

**本次实际限制：** 网页工具尝试纠正后的 `digitallibrary/servlet/Scaler?fn=/silo10/KANT/CrvB_1787/&pn=1...` 与 `pn=335`，均返回访问不可用；没有任何1787页图返回，不能声称服务端证明目录`pn`的目标索引，也不能认定Script真正端到端通过。1904 AAIII193仍未目视。

**证据门不变**：`B1787_TARGET_PRINT_VISUAL=BLOCKED`、`AA1904_III193_PRINT_VISUAL=BLOCKED`。修复只是**原工具明确缺陷的静态API核对**；不得把功能修复写为「原印页已拿到」或「1904纸面\`muß\`已经证实」。Issue #53保持OPEN，PR #55 Draft，不触发 CI/Actions。
