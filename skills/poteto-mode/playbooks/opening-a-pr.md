### 创建 PR

在其他每个剧本结束时调用。

从 trunk 派生 Git 工作树，并将无关工作排除在外。通过 rebase 整理成小型、可独立落地的 commit。提交前对 diff 运行 `cursor-team-kit` 提供的 `/deslop`。

标题格式为 `type(scope): subject`；若某个真实符号承载了变更，就在标题中点名它。正文是少于 40 行的一分钟简报，按顺序包含以下 `##` 标题；空章节省略：`## Why`、`## What changed`、`## Scope`、`## Tradeoffs`（仅列出评审者可能会追问的被否决方案）、`## Blast Radius`、`## Verification`。

堆叠 PR 时使用父分支作为 base。PR 以 ready 状态创建，并通过本次运行使用的 PR 工具操作，显式设置 `draft: false`。没有内置 PR 工具时，使用 `gh pr create`（不加 `--draft`）；若 Origin CLI 能解析仓库，则使用 `origin pr create --status open`。创建 PR 不会启动看护。
