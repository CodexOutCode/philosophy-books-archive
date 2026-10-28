# 现有仓库 / 分书目录的 GitHub 发布协议

**目标**：`Urizums/edit-Philosophy-book-adaptation`（已存在，Private）。**基准**：远端最新 `main`。分支建议 `research/russell-r00-r03-migration`；本批仅修改 `books/russell-history-of-western-philosophy/**`。

1. 从现有仓库 main 最新 SHA 建立分支。先确认 PR #37 仍可能占用 `books/README.md` 和根 README，本轮**不编辑**这些共享文件。
2. 把本目录加入分支。禁止把原独立工程的 `.git` 目录嵌入，禁止把原典 PDF/EPUB、现代译本、密钥加入仓库。
3. 本地运行 `python3 books/russell-history-of-western-philosophy/tools/validate_repo.py`，`python3 -m unittest discover -s books/russell-history-of-western-philosophy/tools -p 'test_*.py' -v`，`git diff --check`；校验文件数、未改其他分书。
4. 每次先检查目标分支、是否已有同 head/base 的 PR，创建 **Draft PR** 目标为 main。PR 差异必须只含本书目录，不能把 PR #37 的其他书混入。
5. 开 PR 后独立核对远端 head SHA、变更清单与本书所有文件。完成内容审读和版本定位才可 Ready；正常合并后独立回读 main 全部迁入文件。
6. **失败处理**：422 检查已有 PR 与 head/base 是否确有差异；409 或 ref 移动先重新读 main，不强推；403/404 停止并保留提交；不得因 CI 不存在而冒称 CI 通过。

此迁移不把 R01–R03 的 `provisional` 强行标为 `verified`。历史本地原分支和 Bundle 是恢复证据，不是此次 GitHub 的远端提交记录。
