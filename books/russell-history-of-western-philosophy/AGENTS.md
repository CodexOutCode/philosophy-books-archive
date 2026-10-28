# Agent 研究约束

项目固定对象是 Bertrand Russell 的《西方哲学史》，目标批判鉴赏与双原典对读，非大规模翻译。先读 README、00-control/CHARTER.md、TODO.md、FLOW.md、01-sources/EDITION-POLICY.md、05-audit/PR-SAFETY.md。

按 R-ID 工作，**只向 Urizums/edit-Philosophy-book-adaptation 的本书目录提交**，禁止自动吞并其他 agent 分支或触碰其他分书。各 agent 只修改其任务 dossier、对应 source-card（新增 ID），和自己的只读/带编号审计快照；`00-control/TODO.md`、README、源卡总索引由整合者串行更新。开写前必须确认手头研究对象文本的合法可用性，不能假设二手转述是原作。

不写无定位原句、虚构页码或未经核实的段落。不得默默改变历史审计、伪造 PDF 全页检查、虚报现代论文复算或盲目拉完全文。先独立检查再报 PR status。失败停机记录具体错误，不强推/重建/改权限。研究结果保留强反例与可修订条件。任何输出的 `verified` 必须有可读的 Russell 原典定位与被讨论哲学家原典证据；某些单纯史实问题可注明不适用的原典并独审。


仓库级约束：本项目仅修改 `books/russell-history-of-western-philosophy/`，不可在共享仓库根 `.github` 覆盖他书模板，也不可自行更改 `books/README.md`（当前 PR #37 管理）。
