# 哲学书与哲学叙事研究项目合集（Philosophy Books Archive）

本仓库汇总归档以下两个涉及哲学原典批注与哲学叙事研究的完整项目（包含 `main` 主干文件、全部未合并分支历史、Issues/PRs/评论 JSON 元数据及 `.bundle` 单文件离线备份）。

## 收录项目

| 目录 | 说明 | 原始分支数 | 总提交数（全引用） | Issues / PRs | 历史分支前缀 |
| :--- | :--- | :---: | :---: | :---: | :--- |
| [`edit-Philosophy-book-adaptation/`](edit-Philosophy-book-adaptation/) | 哲学书籍原典批注与论证审查（《乌合之众》、康德《纯粹理性批判》、海德格尔《存在与时间》、罗素、福柯等） | 68 | 3,427 | 11 / 64 | `archive/edit-Philosophy-book-adaptation/*` |
| [`Philosophy-and-Storytelling/`](Philosophy-and-Storytelling/) | 哲学、游戏与叙事跨学科研究（史丹利的寓言、星穹铁道/博识尊、庄子、波伏娃、阿伦特、尼采、福柯等） | 7 | 231 | 31 / 6 | `archive/Philosophy-and-Storytelling/*` |

## 目录结构

- `edit-Philosophy-book-adaptation/` — `main` 分支完整工作树
- `Philosophy-and-Storytelling/` — `main` 分支完整工作树
- `github_metadata/edit-Philosophy-book-adaptation/` — 分支、标签、Issues、PRs（REST + GraphQL 含评论与文件列表）及 `git_show_ref.txt`
- `github_metadata/Philosophy-and-Storytelling/` — 同上
- `BACKUP_RESULTS.json` — 归档统计与 SHA-256 校验值

## 完整历史与离线备份

- 所有 **75 条原始分支**（含未合并 Draft PR 分支）已原样推送至本仓库 `archive/<repo>/<branch>` 分支下，可在 GitHub 分支切换器中直接浏览。
- **Releases `v1.0`** 附带两份完整打包归档（含 `.git` 与 `.bundle` 单文件完整历史备份）：
  - `edit-Philosophy-book-adaptation_full_20261224.zip`（37.75 MB）
  - `Philosophy-and-Storytelling_full_20261224.zip`（1.43 MB）
  - `BACKUP_RESULTS.json`

## 从 `.bundle` 独立还原单个项目

```bash
git clone edit-Philosophy-book-adaptation.bundle edit-Philosophy-book-adaptation
git clone Philosophy-and-Storytelling.bundle Philosophy-and-Storytelling
```
