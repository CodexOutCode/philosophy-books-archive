# R00–R03 搬迁到共享分书仓库：恢复说明

**目标**：`Urizums/edit-Philosophy-book-adaptation` 的 `books/russell-history-of-western-philosophy/`。不创建新 GitHub 仓库；不要向 main 直接推送。

- 原独立工作区本地 Git 历史仅作为溯源；迁入共享仓库时是**一份新目录快照**，与旧库历史不混接。
- 已迁入 R00–R03 全部论证卡、源卡、结构化索引、审计与测试；材料仍为 `provisional`，并无实证或独立学术验收升级。
- 其他分书的内容、元数据、issue 与 PR 不得改动。
- 当前 PR #37 正在新增 `books/README.md`，本批不编辑其文件，防止同时编辑冲突；待其正常合并，另一个有界任务再将罗素加入总索引。
- 发布步骤见 [REMOTE-PUBLISH.md](REMOTE-PUBLISH.md)。
- 从本书目录运行：`python3 tools/validate_repo.py` 和 `python3 -m unittest discover -s tools -p 'test_*.py' -v`。
