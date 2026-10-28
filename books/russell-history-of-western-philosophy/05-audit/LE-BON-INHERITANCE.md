# 真实继承与适当改造：Le Bon → Russell

源仓库：`Urizums/edit-Philosophy-book-adaptation/books/le-bon-1895/`。核读文件：`00-control/CHARTER.md`、`00-control/TODO.md`、`00-control/HANDOFF.md`、`01-sources/SOURCES.md`、`01-sources/CHAPTERS.md`、`03-comparisons/METHODS-AND-CONTRIBUTIONS.md`、`05-audit/REVIEW-INTEGRATION.md`、`05-audit/REVIEW-N01.md`、`READING-ROUTE.md`。这份方法继承并不声称对原项目所有文件进行完整源代码审计。

**保留**：从原典而非判错进入；最强可成立解释、量词/上下文检查、逻辑/史实/价值分栏；主论点+结构化数据+可编辑图；原典/译本/版本的独立来源；本地与远端验收分离；审计历史不可覆写；主状态表唯一；PR 失败不盲目重复重试。

**根据新对象改造**：勒庞主要需要作者思想与社会科学证据对照，而 Russell 是哲学家在重述其他哲学家，新增“被代表者原典”一层，另列哲学史学科传统、版本学、政治社会背景、体裁/幽默、选择/偏移、跨语言/跨时代解读的辨析。

**避免遗留技术债**：历史审计不可被 Python 验证脚本默认覆写；数据主文件与可读投影一致；Canvas/第三方工具只宣实际检查过的兼容等级；多 agent 不得同时推同一分支；对远端 PR 验收结果回读而非先填满 100。

源项目 N32 文档声称的规模只能说明其**特定精选研究覆盖**：458 单位、35 组、30 观点。不能将其当全书逐句完成或简单迁移成 Russell 目标的数字。
