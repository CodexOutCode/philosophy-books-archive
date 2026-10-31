# 唯一状态表（2026-10-31）

状态词：`planned` / `in-progress` / `blocked` / `review` / `merged`。这里的“已备稿”不是“已远端提交”。

| 批次 | 优先级 | 可验证目标 | 当前状态 | 依赖/下一动作 |
|---|---|---|---|---|
| R00 | P0 | 架构、底本政策、批判鉴赏协议、试验卡和脚本 | `review`（现有共享仓库 Draft PR #41，未合并/独审） | 维持罗素分书目录，正常审计和 main 验收 |
| R01 | P0 | 罗素跨文明逻辑史、哲学原创与传播审查 | `in-progress`（A7+B8+C9+D4+E7+F4+G8+H8+I6+J6+K7+L10+M10+N9+O10+P9+Q10=132卡；Q直接对Russell亚氏逻辑/斯多葛/阿语哲学三章；Diogenes VII79–81五式、安萨里Preface IV与XVII译本、Ibn Sina Strobino逻辑学新论、Ibn Rushd2025 SEP阿语接受史；明确来源层级） | R01-R/R05-D优先取得Ibn Sina Qiyās IV–VI阿语指定篇、Buridan Tractatus de consequentiis拉丁文本和R06 Ibn Rushd后继者具体原文；勿把哲学原创、传播、传译和影响等值或新开洛克无限考证 |
| R02 | P0 | 柏拉图：政治批判和原典归属 | `in-progress`（七张 S11 转录/Stephanus 原典对读卡，待独审） | 第一印次页图、完整邻章与希腊语细词；远端 Draft PR |
| R03 | P0 | 康德：知识限度、先验综合判断、物自身 | `in-progress`（10张双原典定位/批判卡；非原印版或独审） | 1945第一印次、1781 A/1787 B原页及1785《奠基》细核、独立审读、远端 Draft PR |
| R04 | P0 | 尼采：立场表述、反讽、政治归因与历史语境 | `review`（8张可追溯草稿，未独审） | 核1945印页、德文原印、KSA/KGW遗稿片段和政治接受史 |
| R05 | P1 | 逻辑谱系：亚里士多德、斯多葛、经院至现代逻辑 | `in-progress`（R05-A8 + B6 + C8，仍为22张候选） | 继续中世纪拉丁原典、Frege1879符号页、Peano1889原印、Russell同期书信，并接R06 |
| R06 | P1 | 伊斯兰—犹太哲学史与原典论证 | `in-progress`（A8+B3+C7；C读Ibn Sina I.5–7阿语选页，未经独审/古代稿校勘） | 补读I.5–7剩余页、Marmura英阿、al-Farabi以及Ghazali/后古典原著；接R07真实书评接受史 |
| R07 | P1 | 1945年以来书评及其对应原典 | `in-progress`（Berlin1947 A8+Broad1947 B10仍为provisional；R01-P新找到Cunningham1946书评正式目录，**正文仍受限、没有第三位完整书评**） | R07-C继续合法取得Cunningham1946 PR55(6):694–698或Sabine1946 AHR51(3):485–486完整页，并与Kant AA4:422/Aquinas世界永恒原典交叉审查；Broad扫描图、Berlin Mind原印未校 |
| T01 | P1 | OCR、文本版本/页标双向索引和引用管理 | `planned` | 有权使用的底本文件、单次抽样人工验证 |
| T02 | P2 | 章际论证网与可编辑源图 | `planned` | 累积 ≥3 个审定 dossier，非凭假设生成因果边 |
| T03 | P2 | 中文现代译本术语对读 | `blocked` | 合法拥有的中文版本元数据、译者和版次 |

不要将 R00 `merged` 等同 R01–R07 完成。开启新的阶段须先新任务、依赖、验收，再动正文。
