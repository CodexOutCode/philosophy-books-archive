# 唯一状态表（2026-11-10；R06-T奥卡姆双重总因与自然因限定）

状态词：`planned` / `in-progress` / `blocked` / `review` / `merged`。这里的“已备稿”不是“已远端提交”。

| 批次 | 优先级 | 可验证目标 | 当前状态 | 依赖/下一动作 |
|---|---|---|---|---|
| R00 | P0 | 架构、底本政策、批判鉴赏协议、试验卡和脚本 | `review`（现有共享仓库 Draft PR #41，未合并/独审） | 维持罗素分书目录，正常审计和 main 验收 |
| R01 | P0 | 1941 Barnes课程速记档案/史学形成链 | `in-progress`（A–Y共202张provisional卡；Z本轮查可开放课程页受限，**没有新的原始课堂页**，已依交接停止重复登记；R02-B转做直接希腊原典，不将R02卡计入R01） | 只有取得RA3 1832 Box16.81九册任一真实课稿页/1945第一印后恢复逐字校勘；不再以馆藏目录扩增R01卡 |
| R02 | P0 | R02-AC：原R02-C05从“《蒂迈欧篇》19a反证杀婴”升级为检验跨篇共指/补充或冲突前提；Ferguson1916与Grube1927官方可见注释直接对读 | `in-progress`（27卡全部provisional/0 verified；来源337；原卡已修；2018考古定本第二章与Russell1945首印页被列为blocked，不能从目录强行解决） | 优先合法取得Ferguson/Grube完整主体、Adam原1902注、Plato460c批判校记或Russell1945/1946原页；若仍受限转R03/R07新主线，不再堆婴儿井元数据；PR继续Draft/禁Actions/CI |
| R03 | P0 | R03-B：对R03-C03作物自身致因的条件式分析；Russell1912原著已证是长期异议；Kant A19/B33、Bxxvi/B307与Oberst2015全文、Allison1978摘要对读 | `in-progress`（10张全provisional/0 verified；来源342；R03-C03已回写；S340和S341实读、S342仅摘要，A/B原印与Russell1945实体仍blocked） | 下轮优先R07真实第三位早期书评全文或R03另一新卡；若需重开R03-C03仅在取得Allison1978完整论证、A/B原印校记、Russell1945/46实页之后；Draft未合并/禁CI |
| R04 | P0 | R04-F：原R04-C06引文真实来源链，Russell p763–764→WzM§943（1906扩编）→Ludovici1913英译→Nietzsche1885 Nachlass35[76]；后一引独立JGB1886§232；Zittel2021原论 | `in-progress`（8卡全部provisional/0verified；来源373→377） | C06停止同义重复；除非取得1885笔记亲笔、1901/1906初印、Russell1945初印或独审，否则转R05逻辑史/R06伊斯兰哲学原著；PR Draft、禁CI |
| R05 | P1 | R05-E：Abelard《Dialectica》未来命题、神预知下的模态附着（原拉丁实读）；Buridan I.10 可见拉丁引文与Miquelanti现代时态语义比较（全文专家论文实读） | `in-progress`（A8+B6+C8+D1+E2＝**25张provisional/0verified**；来源定位382→384） | R05-F原完整Buridan van der Lecq1983 QSPH I.10仍未取得合法正文，已按交接转R06-D；待新权限再回测。Russell1945/46/古稿与独审仍blocked。Draft/禁CI |
| R06 | P1 | R06-T：奥卡姆 *Reportatio III* q1（OTh VI1982 pp18–21）作者拉丁直读；*Quodlibeta* I.1 两种causa totalis含义（Klocker1960 p109**原典转引而非原书直读**）；第四卷自然双总因否定的编辑引文和Brower-Toland2017全文反论 | `in-progress`（R06 **42张provisional/0verified**；source_cards **418**；新增T-C01/C02两条分离问题、S416–S418三条证据等级不同的新源） | R06-U优先实际读OTh VII(1984) *Reportatio IV* q12 pp249–250 与 OTh V(1981) *Reportatio II* qq12–13 pp288–289，再实读1491印页/1980 Wey Quodlibeta I1辨color/calor；有可读原文才推进判定，否则切回Russell具体章节论证，杜绝再刷近似卡；原印/独立终审blocked，PR Draft/禁Actions/CI |
| R07 | P1 | R07-H：从孔德《实证政治体系》1852卷II后世选编中直接读作者原语、成功图核选本编辑p51–54/58–59，和密尔1865直接对读精神/世俗权力、普遍教育及科研自由；原R07G-C03/R07D-C03已修 | `in-progress`（总来源356→357；R07仍29卡全provisional/0verified；不把教士精神权力误读为亲任政府，同时保留教育/舆论控制的风险；Comte某具体科研禁令仍待原印出处） | R07此题有闭环，下一批优先切换R04尼采或R05逻辑谱系一手争论；只在取得Comte科研禁令原段或Russell1946 UK初印/独立专家审读后重开此题；Draft、禁Actions/CI |
| T01 | P1 | OCR、文本版本/页标双向索引和引用管理 | `planned` | 有权使用的底本文件、单次抽样人工验证 |
| T02 | P2 | 章际论证网与可编辑源图 | `planned` | 累积 ≥3 个审定 dossier，非凭假设生成因果边 |
| T03 | P2 | 中文现代译本术语对读 | `blocked` | 合法拥有的中文版本元数据、译者和版次 |

不要将 R00 `merged` 等同 R01–R07 完成。开启新的阶段须先新任务、依赖、验收，再动正文。
