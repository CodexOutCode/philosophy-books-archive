# R00–R03 研究仓库迁移审计

迁移目标：`Urizums/edit-Philosophy-book-adaptation/books/russell-history-of-western-philosophy/`。用户要求书籍在既有哲学研究仓库内各自分类，撤销此前误设独立新仓的发布方案。

来源：本地 `/mnt/data/russell-western-philosophy-research`，历史提交 R00 `d0c0d9a`、R01 `0b04015`、R02 `d9fd1c0`、R03 `1b8fe82`。本次迁移**保留研究正文与 JSON 数据**，重组目录、重写书籍入口和远端发布说明；原独立分支保留为历史备份。

目录调整：`02-argument-dossiers→02-annotations`，`03-comparative-philosophy→03-comparisons`，`04-critical-appreciation→03-comparisons/critical-appreciation`，`05-reception→03-comparisons/reception`，`06-visuals→04-visuals`，`07-audit→05-audit`，`scripts→tools`。模板仅在分书内部保存，不放顶层 `.github`，避免影响其他项目。

源卡结论、正文论证尚未独立复审；文本引用需要继续核对原典。原大仓 PR #37 修改共享索引，本批禁止越界写 `books/README.md`。

交付门槛：迁移结构/链接/测试通过后才可开 Draft PR；远端提交、独立学术审计、正常合并三者分别记录，不预填成功。
