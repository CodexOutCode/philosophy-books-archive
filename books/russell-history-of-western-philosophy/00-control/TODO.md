# 唯一状态表（2026-11-10；R05-N × R07-K：孔德法语原典、密尔教育制度与F20）

状态词：`planned` / `in-progress` / `blocked` / `review` / `merged`。这里的“已备稿”不是“已远端提交”。

| 批次 | 优先级 | 可验证目标 | 当前状态 | 依赖/下一动作 |
|---|---|---|---|---|
| R00 | P0 | 架构、底本政策、批判鉴赏协议、试验卡和脚本 | `review`（现有共享仓库 Draft PR #41，未合并/独审） | 维持罗素分书目录，正常审计和 main 验收 |
| R01 | P0 | 1941 Barnes课程速记档案/史学形成链 | `in-progress`（A–Y共202张provisional卡；Z本轮查可开放课程页受限，**没有新的原始课堂页**，已依交接停止重复登记；R02-B转做直接希腊原典，不将R02卡计入R01） | 只有取得RA3 1832 Box16.81九册任一真实课稿页/1945第一印后恢复逐字校勘；不再以馆藏目录扩增R01卡 |
| R02 | P0 | R02-AC：原R02-C05从“《蒂迈欧篇》19a反证杀婴”升级为检验跨篇共指/补充或冲突前提；Ferguson1916与Grube1927官方可见注释直接对读 | `in-progress`（27卡全部provisional/0 verified；来源337；原卡已修；2018考古定本第二章与Russell1945首印页被列为blocked，不能从目录强行解决） | 优先合法取得Ferguson/Grube完整主体、Adam原1902注、Plato460c批判校记或Russell1945/1946原页；若仍受限转R03/R07新主线，不再堆婴儿井元数据；PR继续Draft/禁Actions/CI |
| R03 | P0 | R03-B：对R03-C03作物自身致因的条件式分析；Russell1912原著已证是长期异议；Kant A19/B33、Bxxvi/B307与Oberst2015全文、Allison1978摘要对读 | `in-progress`（10张全provisional/0 verified；来源342；R03-C03已回写；S340和S341实读、S342仅摘要，A/B原印与Russell1945实体仍blocked） | 下轮优先R07真实第三位早期书评全文或R03另一新卡；若需重开R03-C03仅在取得Allison1978完整论证、A/B原印校记、Russell1945/46实页之后；Draft未合并/禁CI |
| R04 | P0 | R04-F：原R04-C06引文真实来源链，Russell p763–764→WzM§943（1906扩编）→Ludovici1913英译→Nietzsche1885 Nachlass35[76]；后一引独立JGB1886§232；Zittel2021原论 | `in-progress`（8卡全部provisional/0verified；来源373→377） | C06停止同义重复；除非取得1885笔记亲笔、1901/1906初印、Russell1945初印或独审，否则转R05逻辑史/R06伊斯兰哲学原著；PR Draft、禁CI |
| R05 | P1 | R05-N：以Russell1945《西方哲学史》柏拉图XIII/XIV守卫者教育、政治智慧认证（旧R02-L已真读）与Russell1954伦理权威标准（旧S472）作新制度型跨期回链，比较Comte1852精神/世俗分离及Mill1859教育多元，并按F20区分法定讨论、舆论实际强制、独立纠错；本轮R05N-C01为跨章候选，不重复增加R02已审27卡；Russell1945/46原印仍blocked | `in-progress`（R05 **51张provisional/0verified**，前50+N1；R03=10、R06=55，来源卡总 **475**） | R05-O优先对照可合法取得的1945/46初印及Russell1954后本人修正/回信，若仍不得转新的Plato/Comte/Mill制度对照实例，不重复同一“难识贤人”论点。Draft未合并、禁ActionsCI，独立终审blocked |
| R06 | P1 | R06-X：跨R01原著深读Filmer1680《Patriarcha》EEBO-TCP完整原拼写与Locke《First Treatise》Ch I/II的父权-王权辩论；Locke1689 Popple《Letter Concerning Toleration》首英译全文的信仰自由与无神论/外国主权例外；Russell B3 Ch XIII/XIV/XV三章对不专断→宽容→温和改革叙述；ESTC1690 R2930初版书目许可Aug23 1689非成书日期。FLOW延伸F12三角核读 | `in-progress`（R06 **55张provisional/0verified**；其批次截止时全书来源438；**当前全书来源444（R05-G新增6）**；新R06X-C01–C03三条独立跨域候选） | R06-Y已选择R05-G并真正完成逻辑语言论争研究；R06旧议题等待新的洛克/中世纪原印/原著证据，不能继续刷同一问题；只有获得Locke原拉丁与初印或新传播证据才回本题。Russell1945/46首印、历史原书全页及独立终审依然blocked；PR#41 Draft/禁ActionsCI |
| R07 | P1 | R07-K：真读Comte1852《Catéchisme positiviste》作者法文原典2002 UQAM重排PDF并成功截图选页P52/117/125/130/131/132/149/154，辨清精神教育/行政权分离、法定公开讨论自由、社会排斥可造成真正强制、公众对教士的反向制约与非官方学校空间；另读Comte1848作者作品经Bridges英译（1908版S474）和Mill1859《On Liberty》Ch V（S475，原印图失败）与1865旧S355；比较教育义务与教育垄断、公众评价与纠错独立性。新增R07K-C01–C03三张，不以Mill批评声部替Comte作者原话。 | `in-progress`（R07 **33张provisional/0verified**，前30＋K3；新S473、S474、S475；所有相关结论暂定） | R07-L优先Comte1852纸本首印校勘、Mill1859首印页图及1852–54 SPP原版对应段；若受限转独立社会教育研究与不同历史制度例，而非继续刷“法律自由vs舆论压力”同义卡。PR保持Draft、不Ready/不合并/不运行/触发ActionsCI |
| T01 | P1 | OCR、文本版本/页标双向索引和引用管理 | `planned` | 有权使用的底本文件、单次抽样人工验证 |
| T02 | P2 | 章际论证网与可编辑源图 | `planned` | 累积 ≥3 个审定 dossier，非凭假设生成因果边 |
| T03 | P2 | 中文现代译本术语对读 | `blocked` | 合法拥有的中文版本元数据、译者和版次 |

不要将 R00 `merged` 等同 R01–R07 完成。开启新的阶段须先新任务、依赖、验收，再动正文。
