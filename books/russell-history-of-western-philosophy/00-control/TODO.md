# 唯一状态表（2026-11-07；R07-D增量）

状态词：`planned` / `in-progress` / `blocked` / `review` / `merged`。这里的“已备稿”不是“已远端提交”。

| 批次 | 优先级 | 可验证目标 | 当前状态 | 依赖/下一动作 |
|---|---|---|---|---|
| R00 | P0 | 架构、底本政策、批判鉴赏协议、试验卡和脚本 | `review`（现有共享仓库 Draft PR #41，未合并/独审） | 维持罗素分书目录，正常审计和 main 验收 |
| R01 | P0 | 1941 Barnes课程速记档案/史学形成链 | `in-progress`（A–Y共202张provisional卡；Z本轮查可开放课程页受限，**没有新的原始课堂页**，已依交接停止重复登记；R02-B转做直接希腊原典，不将R02卡计入R01） | 只有取得RA3 1832 Box16.81九册任一真实课稿页/1945第一印后恢复逐字校勘；不再以馆藏目录扩增R01卡 |
| R02 | P0 | R02-AC：原R02-C05从“《蒂迈欧篇》19a反证杀婴”升级为检验跨篇共指/补充或冲突前提；Ferguson1916与Grube1927官方可见注释直接对读 | `in-progress`（27卡全部provisional/0 verified；来源337；原卡已修；2018考古定本第二章与Russell1945首印页被列为blocked，不能从目录强行解决） | 优先合法取得Ferguson/Grube完整主体、Adam原1902注、Plato460c批判校记或Russell1945/1946原页；若仍受限转R03/R07新主线，不再堆婴儿井元数据；PR继续Draft/禁Actions/CI |
| R03 | P0 | R03-B：对R03-C03作物自身致因的条件式分析；Russell1912原著已证是长期异议；Kant A19/B33、Bxxvi/B307与Oberst2015全文、Allison1978摘要对读 | `in-progress`（10张全provisional/0 verified；来源342；R03-C03已回写；S340和S341实读、S342仅摘要，A/B原印与Russell1945实体仍blocked） | 下轮优先R07真实第三位早期书评全文或R03另一新卡；若需重开R03-C03仅在取得Allison1978完整论证、A/B原印校记、Russell1945/46实页之后；Draft未合并/禁CI |
| R04 | P0 | 尼采：立场表述、反讽、政治归因与历史语境 | `review`（8张可追溯草稿，未独审） | 核1945印页、德文原印、KSA/KGW遗稿片段和政治接受史 |
| R05 | P1 | 逻辑谱系：亚里士多德、斯多葛、经院至现代逻辑 | `in-progress`（R05-A8 + B6 + C8，仍为22张候选） | 继续中世纪拉丁原典、Frege1879符号页、Peano1889原印、Russell同期书信，并接R06 |
| R06 | P1 | 伊斯兰—犹太哲学史与原典论证 | `in-progress`（A8+B3+C7；C读Ibn Sina I.5–7阿语选页，未经独审/古代稿校勘） | 补读I.5–7剩余页、Marmura英阿、al-Farabi以及Ghazali/后古典原著；接R07真实书评接受史 |
| R07 | P1 | R07-D：完成第三位1947独立评论家Georges Le Roy法语原评p355–357逐页全文实读，正反评价与Russell序言自定影响力选材标准对照；Wahl期刊年份订正2019 | `in-progress`（新增S343，来源总343；Berlin/Broad/Le Roy三位同时代评论家已有内容级阅读但影像验收程度不同；新R07D四卡provisional、0 verified；1946英版全书索引未校） | 下轮用原始Condillac/Comte等与Russell相关章节核具体影响链，而非继续数人物；须外部独立哲学审读，Draft不合并/禁Actions/CI |
| T01 | P1 | OCR、文本版本/页标双向索引和引用管理 | `planned` | 有权使用的底本文件、单次抽样人工验证 |
| T02 | P2 | 章际论证网与可编辑源图 | `planned` | 累积 ≥3 个审定 dossier，非凭假设生成因果边 |
| T03 | P2 | 中文现代译本术语对读 | `blocked` | 合法拥有的中文版本元数据、译者和版次 |

不要将 R00 `merged` 等同 R01–R07 完成。开启新的阶段须先新任务、依赖、验收，再动正文。
