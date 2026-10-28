# 研究断点与当前发布状态（迁移更新）

**项目路径**：`Urizums/edit-Philosophy-book-adaptation/books/russell-history-of-western-philosophy/`；不是新仓库。旧本地独立工作区 R00–R03 的分支与 commit 仅作资料来源，不应照旧版指令推送。

## 已有工作
- R00：底本政策、研究 Flow、PR 审计、图谱结构、版本表。
- R01：罗素史学方法七卡及前言异文记录。
- R02：柏拉图七卡、双原典锚点及独立审计缺口。
- R03：康德十卡、A/B/AA 对照、R03 证据层级账及自审。
- 所有卡均为 `provisional`，不是已完成第一版逐页校勘或独立学术审核；不要反推 R00–R03 整本完成。

## 下一批可执行事项
1. 核 R01 1945 美版/1946 英版序言实体版本差异。
2. 核 R02 柏拉图原典希腊文与罗素源文对应处的翻译、语气和上下文。
3. 核 R03 康德 A/B、AA 版的对应段落及书目日期，并安排独立学术审读。
4. R04 尼采保持草案，待前三批已有争点收束再开。
5. 迁移稿仅新建分书目录；PR #37 正在新增共享 `books/README.md`，当前不得编辑冲突文件。

## 发布纪律
先在既有仓库 `main` 最新 SHA 上新建 `research/russell-r00-r03-migration` 分支；一次迁入目录快照，测试后开 Draft PR，验收远端实际 file list/head/tree。失败停止，禁止强推与重复 PR；待独立内容核查及原典对校，再考虑 Ready/merge。参见 [迁移日志](../05-audit/MIGRATION-LOG.md)。
