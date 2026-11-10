# 唯一状态表（2026-11-10；R05-L × R07-I：1922错误论、桑塔亚那/休谟原典与F18）

状态词：`planned` / `in-progress` / `blocked` / `review` / `merged`。这里的“已备稿”不是“已远端提交”。

| 批次 | 优先级 | 可验证目标 | 当前状态 | 依赖/下一动作 |
|---|---|---|---|---|
| R00 | P0 | 架构、底本政策、批判鉴赏协议、试验卡和脚本 | `review`（现有共享仓库 Draft PR #41，未合并/独审） | 维持罗素分书目录，正常审计和 main 验收 |
| R01 | P0 | 1941 Barnes课程速记档案/史学形成链 | `in-progress`（A–Y共202张provisional卡；Z本轮查可开放课程页受限，**没有新的原始课堂页**，已依交接停止重复登记；R02-B转做直接希腊原典，不将R02卡计入R01） | 只有取得RA3 1832 Box16.81九册任一真实课稿页/1945第一印后恢复逐字校勘；不再以馆藏目录扩增R01卡 |
| R02 | P0 | R02-AC：原R02-C05从“《蒂迈欧篇》19a反证杀婴”升级为检验跨篇共指/补充或冲突前提；Ferguson1916与Grube1927官方可见注释直接对读 | `in-progress`（27卡全部provisional/0 verified；来源337；原卡已修；2018考古定本第二章与Russell1945首印页被列为blocked，不能从目录强行解决） | 优先合法取得Ferguson/Grube完整主体、Adam原1902注、Plato460c批判校记或Russell1945/1946原页；若仍受限转R03/R07新主线，不再堆婴儿井元数据；PR继续Draft/禁Actions/CI |
| R03 | P0 | R03-B：对R03-C03作物自身致因的条件式分析；Russell1912原著已证是长期异议；Kant A19/B33、Bxxvi/B307与Oberst2015全文、Allison1978摘要对读 | `in-progress`（10张全provisional/0 verified；来源342；R03-C03已回写；S340和S341实读、S342仅摘要，A/B原印与Russell1945实体仍blocked） | 下轮优先R07真实第三位早期书评全文或R03另一新卡；若需重开R03-C03仅在取得Allison1978完整论证、A/B原印校记、Russell1945/46实页之后；Draft未合并/禁CI |
| R04 | P0 | R04-F：原R04-C06引文真实来源链，Russell p763–764→WzM§943（1906扩编）→Ludovici1913英译→Nietzsche1885 Nachlass35[76]；后一引独立JGB1886§232；Zittel2021原论 | `in-progress`（8卡全部provisional/0verified；来源373→377） | C06停止同义重复；除非取得1885笔记亲笔、1901/1906初印、Russell1945初印或独审，否则转R05逻辑史/R06伊斯兰哲学原著；PR Draft、禁CI |
| R05 | P1 | R05-L：真正直接读Russell约1922《Is There an Absolute Good?》身后刊出的作者全文（1986–87期刊pp148–149，web可提文字但PDF截图403），对照1913 Santayana《Winds of Doctrine》IV.iv原典反驳Russell1910的绝对善；1922不完备符号将伦理判断认作声称客观性质却为假，1935改为愿望表达；对属性可任意析取、否定作用域和动机→存在的跨桥提出反方，同时核1954仅出版社目录/现代学者SEP§11、无作者正文；F18加入语义/存在/动机/传播分层，Hume1751原著为独立伦理学广角 | `in-progress`（R05 **47张provisional/0verified**，前44＋L3；R03仍10、R06仍55、R07仍29；全书来源 **471**） | R05-M优先合法取得Russell1954《Human Society》第一部分4/8/9/10章作者正文及其亲笔重新放弃论证的信件；若不可得以Russell1905摹状词作用域或Hume/Mill/Comte新原典深化，不重复1922同义卡。1922首印期刊页图、1922稿纸、1945/46实体页与独立学术终审blocked；PR Draft/禁ActionsCI |
| R06 | P1 | R06-X：跨R01原著深读Filmer1680《Patriarcha》EEBO-TCP完整原拼写与Locke《First Treatise》Ch I/II的父权-王权辩论；Locke1689 Popple《Letter Concerning Toleration》首英译全文的信仰自由与无神论/外国主权例外；Russell B3 Ch XIII/XIV/XV三章对不专断→宽容→温和改革叙述；ESTC1690 R2930初版书目许可Aug23 1689非成书日期。FLOW延伸F12三角核读 | `in-progress`（R06 **55张provisional/0verified**；其批次截止时全书来源438；**当前全书来源444（R05-G新增6）**；新R06X-C01–C03三条独立跨域候选） | R06-Y已选择R05-G并真正完成逻辑语言论争研究；R06旧议题等待新的洛克/中世纪原印/原著证据，不能继续刷同一问题；只有获得Locke原拉丁与初印或新传播证据才回本题。Russell1945/46首印、历史原书全页及独立终审依然blocked；PR#41 Draft/禁ActionsCI |
| R07 | P1 | R07-H Comte/Mill社会伦理与科学教育既有29张provisional。本次R05-L × R07-I真读**Hume1751道德原则研究**Section I / Appendix I：理性调查公共后果、自然情感参与目的选择，为1954 Russell经SEP转述的共同赞同伦理方案提供**独立作者原典对照**；同时真读Santayana1913对Russell1910目的/手段与价值自然关系的批评。两本均原作现代数字版，不是初版实图；不冒称Hume直接影响Russell1954这几章 | `in-progress`（**R07仍29张provisional/0verified**，交叉成果记在R05-L，不重复建卡） | R07-J：取得Mill1865/Comte对应教育/专家权力真原典与Russell1954第10章、第Ⅱ部科学技术章节，对“科研知识可否赋予制定公共价值的授权”建立制度对比。拿不到正文则不凭目录虚增结论；Draft/禁ActionsCI |
| T01 | P1 | OCR、文本版本/页标双向索引和引用管理 | `planned` | 有权使用的底本文件、单次抽样人工验证 |
| T02 | P2 | 章际论证网与可编辑源图 | `planned` | 累积 ≥3 个审定 dossier，非凭假设生成因果边 |
| T03 | P2 | 中文现代译本术语对读 | `blocked` | 合法拥有的中文版本元数据、译者和版次 |

不要将 R00 `merged` 等同 R01–R07 完成。开启新的阶段须先新任务、依赖、验收，再动正文。
