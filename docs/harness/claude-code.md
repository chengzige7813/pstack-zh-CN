# Claude Code 宿主适配

pstack 技能使用 Cursor 的名称。在 Claude Code 里，每个会话先读一遍本文件，然后用下面的表，把技能里出现的每个 Cursor 名称映射过去。`<pstack>` 指存放 `skills/` 与 `docs/` 的那个文件夹。某个 Cursor 字段在表里没有对应行时，丢弃它并说明。绝不传工具 schema 会拒绝的字段或值。

## 工具（Tools）

| Cursor | Claude Code |
| --- | --- |
| `Task` | `Agent` |
| `AskQuestion` | `AskUserQuestion`。`-p` 模式下它不存在，所以用纯文本提问。 |
| 打开待办清单，或把步骤复制到待办工具 | 会话提供 `TodoWrite` 就用它。否则把清单留在你的回复里，每个阶段更新一次。 |
| 运行另一个 pstack 技能（`/name` 或 "the **name** skill"） | `Read` `<pstack>/skills/<name>/SKILL.md` 并照它做。`Skill` 工具会拒绝大多数 pstack 技能。要用户自己输入时，写 `/pstack:<name>`。 |
| `Grep`、`Glob` | 会话没有 `Grep` 或 `Glob` 时，用带 `rg` 的 `Bash`。 |

## 子智能体字段（Subagent fields）

| Cursor | Claude Code |
| --- | --- |
| `subagent_type: generalPurpose` | `subagent_type: "general-purpose"` |
| `poteto-agent`、`comment-sicko` | `pstack:poteto-agent`、`pstack:comment-sicko` |
| `poteto-agent` 文件中的 `model:` 行 | 其中保存的是 Cursor slug。每次派生 `pstack:poteto-agent` 的 `Agent` 调用都要按“模型”表映射并传入 `model` 和 `effort`，避免把该 slug 原样传给 API。 |
| `readonly: true` | `subagent_type: "Explore"`。它保留 `Bash`，所以任务简报（brief）里还要写明"do not edit files"，并且你事后查一遍 `git status`。 |
| `readonly: false` | `general-purpose`。它保留会话的 MCP 服务器。 |
| `environment: "cloud"` | `isolation: "worktree"`。点名 worker 要检出的分支或提交。 |
| `environment: "local"` | 省略。 |
| `cloud_base_branch: <b>` | 告诉 worker 先检出 `<b>`。 |
| `run_in_background: true` | 省略。子智能体默认就在后台运行，完成时会通知你。 |
| `resume` | 生成一个新 agent，把之前的结果贴进它的任务简报。 |
| `file_attachments` | 在任务简报里列出这些路径。 |

## 模型（Models）

| Cursor | Claude Code |
| --- | --- |
| `claude-<family>-<version>-<effort>[-fast]`，如 `claude-opus-5-5-xhigh` | `model: "opus"` 与 `effort: "xhigh"`。`model` 只接受 `opus`、`sonnet`、`haiku`、`fable`。去掉 `-fast`。 |
| `gemini-*` 或其他非 Claude slug | 省略 `model`，让 agent 使用会话模型，并说明这一点。 |
| `auto` 或 `inherit-parent` | 省略 `model`。 |
| `pstack-models.mdc` 规则，`~/.cursor/rules/pstack-models.mdc` | `~/.claude/rules/pstack-models.md`。Claude Code 把它加载进每个新会话，所以它的角色行已经在上下文里。如果不在，读那个文件。文件或该角色的行缺失时，用技能默认的 slug。 |
| 角色值 `<model> <effort>`，如 `opus high` | `model: "opus"` 与 `effort: "high"`。 |

## setup-pstack

Claude Code 把 `~/.claude/rules/` 里的每个 `.md` 文件都加载进每个新会话，所以 `setup-pstack` 把它的规则写在那里。按它的步骤走，改动如下：

- 探测。探测到的模型就是 `Agent` 工具 schema 列出的那些 `model` 值，各配其 `effort` 取值中的一个档位。真实模型写成 `<model> <effort>`，如 `opus xhigh`。档位是最后一个 token，所以推理预算那一步照原样工作。
- 默认。把每个默认 slug 按上表映射：`claude-opus-5-5-xhigh-fast` 对应 `opus xhigh`，`claude-opus-5-5-high-fast` 对应 `opus high`，`claude-fable-5-2-high` 对应 `fable high`，`gemini-4-neon-xhigh` 对应 `inherit-parent`。
- 写。写 `~/.claude/rules/pstack-models.md`：不带 frontmatter，然后是注释行、`# budget` 行、以及第 5 步每个角色一行。整文件覆盖。绝不把角色行放进 `CLAUDE.md` 或 `AGENTS.md`。

## 路径（Paths）

| Cursor | Claude Code |
| --- | --- |
| `.cursor/skills/`、`~/.cursor/skills/` | `.claude/skills/`、`~/.claude/skills/` |
| `~/.cursor/plugins/`、`.cursor-plugin/plugin.json` | `~/.claude/plugins/`、`.claude-plugin/plugin.json` |
| `.cursor/rules/*.mdc`，总是生效的规则 | `CLAUDE.md`，没有 `CLAUDE.md` 时用 `AGENTS.md`。Claude Code 从不读 `.mdc` 文件。模型规则是例外，见"模型"。 |
| `https://github.com/cursor/plugins/blob/main/pstack/<path>` | 该文件存在时用 `<pstack>/<path>`。插件自带技能、`docs/guide/` 与 `README.md`。读本地副本，永远不要去网上抓。用户需要链接时把 URL 给他。 |
| 会话记录（transcript）在 `~/.cursor/projects/<slug>/agent-transcripts/` | `~/.claude/projects/<slug>/<session>.jsonl`。slug 是工作区路径把每个 `/` 与 `.` 换成 `-`，所以 `/Users/you/proj` 变成 `-Users-you-proj`。该文件夹最上层最新的 `.jsonl` 就是当前会话。它的 `<session>/subagents/` 文件夹存放子智能体的会话记录。只读这个工作区自己的文件夹。 |

## 仅 Cursor 有的功能（Cursor-only features）

Claude Code 没有 Cursor Automations、Bugbot、Cursor 云子智能体或内置 PR 工具。某一步需要它们时，在你的回复里放一行 `Skipped in Claude Code: <step>. <reason>.`，然后继续下一步。不停下、不询问、不重试。后面的步骤需要被跳过那一步的产出（例如一个 URL 或一个 key）时，留一个占位符，并在那一行里点名它。

| Cursor | Claude Code |
| --- | --- |
| Cursor Automations：例程、`update_state` 例程调用、`api2.cursor.sh/automations` webhook、例程唤醒，以及 `SendToUser` 密钥请求 | 用那一行跳过。 |
| Bugbot | Bugbot 在 GitHub PR 上的评论就是普通评审线程，用该步给出的 forge（代码托管平台）命令去分诊即可。PR 没有 Bugbot 检查或评论时，跳过启动、等待或配置 Bugbot 的步骤。 |
| Cursor 云子智能体 | `environment: "cloud"` 映射为 worktree，同"子智能体字段"。需要云子智能体本身的步骤（如它的面板状态或它自己的机器）跳过。 |
| 内置 PR 工具 | 用该步给出的 forge 命令，如 `gh pr create`。这不算跳过，所以不写那一行。 |
