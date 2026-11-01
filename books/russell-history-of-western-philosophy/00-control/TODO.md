# 唯一状态表（2026-11-01）

状态词：`planned` / `in-progress` / `blocked` / `review` / `merged`。这里的“已备稿”不是“已远端提交”。

| 批次 | 优先级 | 可验证目标 | 当前状态 | 依赖/下一动作 |
|---|---|---|---|---|
| R00 | P0 | 架构、底本政策、批判鉴赏协议、试验卡和脚本 | `review`（现有共享仓库 Draft PR #41，未合并/独审） | 维持罗素分书目录，正常审计和 main 验收 |
| R01 | P0 | 1941 Barnes课程速记档案/史学形成链 | `in-progress`（A–Y共202张provisional卡；Z本轮查可开放课程页受限，**没有新的原始课堂页**，已依交接停止重复登记；R02-B转做直接希腊原典，不将R02卡计入R01） | 只有取得RA3 1832 Box16.81九册任一真实课稿页/1945第一印后恢复逐字校勘；不再以馆藏目录扩增R01卡 |
| R02 | P0 | VI767e赔偿校订与VIII846b篇内双倍法的对读；Ritter原书仅馆藏定位未原页读取 | `in-progress`（R02-X原1896 Ritter《Platos Gesetze》开放IA扫描/纯文本下载访问失败；Lisi1999归Ritter διπλάσιον仍是唯一具名已读原条；直接核Greek/Bury/Horan VIII846b不公赔偿官员明文双倍、VIII846c后辈补细则后固定；新S323为同一本Laws另一个实读段落，不是新古稿；XII948b二/三仍未解决。R02 27provisional、source323） | R02-Y优先经合法图书馆数字访问实读Ritter原vII404，若仍受限则停止重复请求；继续核VI767e与VIII846b受案条件差异及其他真权威批判校记，XII948b须具体版本校记才结案；Draft/不合并/禁CI |
| R03 | P0 | 康德：知识限度、先验综合判断、物自身 | `in-progress`（10张双原典定位/批判卡；非原印版或独审） | 1945第一印次、1781 A/1787 B原页及1785《奠基》细核、独立审读、远端 Draft PR |
| R04 | P0 | 尼采：立场表述、反讽、政治归因与历史语境 | `review`（8张可追溯草稿，未独审） | 核1945印页、德文原印、KSA/KGW遗稿片段和政治接受史 |
| R05 | P1 | 逻辑谱系：亚里士多德、斯多葛、经院至现代逻辑 | `in-progress`（R05-A8 + B6 + C8，仍为22张候选） | 继续中世纪拉丁原典、Frege1879符号页、Peano1889原印、Russell同期书信，并接R06 |
| R06 | P1 | 伊斯兰—犹太哲学史与原典论证 | `in-progress`（A8+B3+C7；C读Ibn Sina I.5–7阿语选页，未经独审/古代稿校勘） | 补读I.5–7剩余页、Marmura英阿、al-Farabi以及Ghazali/后古典原著；接R07真实书评接受史 |
| R07 | P1 | 1945年以来书评及其对应原典 | `in-progress`（Berlin1947及Broad1947仍是两位已读完整评论家；**新增Birker Nature1947实际开头可读，full_read=false**；已核1945–47 Hook、Somerville、Kaufmann、Muratore、Boas、Franciscan Studies等书目和原稿库，所有未读文章不写立场） | 第三篇完整评论仍未取得；R07-D合法获Nature 159:723–724或Cunningham1946、Sabine1946、Hoover Hook Box47/F18文章，逐字对读Russell具体原典；不要把Birker开放开头冒充全文 |
| T01 | P1 | OCR、文本版本/页标双向索引和引用管理 | `planned` | 有权使用的底本文件、单次抽样人工验证 |
| T02 | P2 | 章际论证网与可编辑源图 | `planned` | 累积 ≥3 个审定 dossier，非凭假设生成因果边 |
| T03 | P2 | 中文现代译本术语对读 | `blocked` | 合法拥有的中文版本元数据、译者和版次 |

不要将 R00 `merged` 等同 R01–R07 完成。开启新的阶段须先新任务、依赖、验收，再动正文。
