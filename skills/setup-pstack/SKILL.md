---
name: setup-pstack
description: 按角色配置 pstack 使用的模型和推理预算。探测可用模型，并写入覆盖技能默认值的常驻规则。用于 `/setup-pstack`、配置 pstack 模型或预算，或更改 pstack 的模型选择。
---

# Setup pstack

为 pstack 的每个角色写入一个模型设置：

- **Cursor：** `~/.cursor/rules/pstack-models.mdc`，一条始终生效的规则。
- **Claude Code：** `~/.claude/rules/pstack-models.md`。Claude Code 会在每个新会话中加载 `~/.claude/rules/` 下的所有文件。
- **其他所有宿主环境**（Codex、Pi、OpenCode 等）：`~/.agents/pstack-models.md`。这些宿主不会自行加载该文件，因此 pstack 技能选模型时会读取它。

下文中的“配置文件”指当前宿主环境对应的文件。在 Claude Code 中，如果该文件不存在，则读取 `~/.agents/pstack-models.md`，因为本技能旧版曾将配置写入该路径。

## 步骤

### 1. 探测可用模型

列出本次会话中可传给子智能体的模型 slug（Cursor 的 `Task`、Claude Code 的 `Agent`、OpenCode 的 `task`、Codex 的 `spawn_agent`）。这是可靠来源。如果宿主环境还提供列出用户模型的命令，优先使用该命令以确保完整，例如 `opencode models` 或 `pi --list-models`。如果无法探测到任何模型，请用户提供其可用的 slug。绝不要写入未经确认可用的真实 slug。`inherit-parent` 和 `auto` 是始终有效的别名，即使它们不是已探测到的模型 slug。

### 2. 读取当前配置

默认的角色与模型映射见第 5 步的规则示例。配置文件已存在时，读取并采用其中的 `# budget` 行和角色值；否则从默认值开始。配置中存在不属于第 5 步角色的行（例如 `hardest tasks`、`architect runners`、`reflect tooling` 或 `why investigators`）时，它属于已退役角色，应删除。

旧默认值曾使用另一个 Gemini 模型，之后改为评审席位中的 `gemini-4-neon-high`。因此，配置文件的评审角色（`arena runners`、`arena cross-judge pool`、`interrogate reviewers`）中出现 `gemini-4-neon-high`，或任何不属于 `gemini-4-neon-*` 的 `gemini-4-*` 值时，都属于旧默认值。将其替换为 `gemini-4-neon-xhigh`，并告诉用户替换了哪些项。其他档位的 Gemini 4 Neon 值是用户的选择，应予以保留。

配置文件没有 `# defaults: 3` 行时，说明它来自旧版 setup。旧版会为每个角色都写一行，因此其中一些值是旧默认值，不是用户选择。进入第 3 步前，先进行以下替换：

- 如果 `arena cross-judge pool` 的列表恰好包含一个 `claude-fable-*`、一个 `claude-opus-*` 和一个 `gemini-*` 值（顺序不限），将其替换为第 5 步的列表。Fable 和 Opus 属于同一供应商，因此 Fable 只能在 Opus 也能担任评审的情况下担任评审。
- 将 `# budget: unlimited` 改为 `large`，因为没有角色使用高于 `xhigh` 的推理档位。
- 如果配置文件也没有 `# defaults: 2` 行，旧 slug 指匹配 `grok-*` 的值。对于 `feature, refactoring`、`bug-fix`、`perf-issue`、`hillclimb` 或 `swarm workers` 角色中的旧 slug，使用第 5 步对应的默认值。对于评审角色（`arena runners`、`arena cross-judge pool`、`interrogate reviewers`），如果列表恰好包含一个 `claude-opus-*` 和一个旧 slug（顺序不限），使用第 5 步对应的列表。其他列表中的每个旧 slug 都替换为 `claude-opus-5-5-high-fast`。

其他所有值均为用户选择，应予以保留，包括其他角色中的旧 slug，以及任何 `inherit-parent` 或 `auto` 值。告诉用户替换了哪些值。

### 3. 选择预算、映射模型并确认

**（a）询问预算。** 优先使用结构化提问工具（Cursor 中为 `AskQuestion`，Claude Code 中为 `AskUserQuestion`，OpenCode 中为 `question`），而不是自由文本。提供以下三个选项，标签必须完全一致。若配置文件中记录了当前预算，也要一并告知。没有配置文件时，说明 `large` 与技能默认值一致。

- `large — xhigh reasoning`
- `medium — high reasoning`
- `small — medium reasoning`

**（b）应用预算。** 从技能默认值建立工作表。重新运行时，保留用户按模型家族、列表或别名（`inherit-parent`、`auto`）更改过的角色。模型家族按 **arena** 技能 Phase A 的定义；Fable 是独立家族。每个角色都有目标推理档位，其值为该角色默认模型的推理档位按所选预算调整后的结果。`large` 保持默认档位，`medium` 降低一档，`small` 降低两档。档位顺序为 `xhigh` > `high` > `medium` > `low`。角色档位不高于 `xhigh`；降到最低档后保持在 `low`。大多数默认模型为 `xhigh`；每个预算选项的标签会标明调整后的档位。

模型 slug 中的推理档位是最后一个片段；如果 slug 以 `fast` 结尾，档位是倒数第二个片段。

将每个角色使用的所有真实 slug（包括评审列表中的条目）调整到该角色的目标档位。如果目标档位对应的 slug 未在探测结果中出现，则选择同一模型家族中不高于目标档位的最高可用 slug；如果没有可用值，将该角色标记为需要用户选择。`inherit-parent` 和 `auto` 不变。因此，`medium` 会将 `claude-opus-5-5-xhigh-fast` 改为 `claude-opus-5-5-high-fast`，并将 `claude-opus-5-5-high-fast` 改为 `claude-opus-5-5-medium-fast`；`small` 会分别改为 `claude-opus-5-5-medium-fast` 和 `claude-opus-5-5-low-fast`。Opus 5.5 始终使用带 `-fast` 的 slug，因此所有 Opus 5.5 值都以 `-fast` 结尾。Fable 5.2 和 Gemini 没有 fast slug，不要为它们添加该后缀。Gemini 4 Neon 的 slug 档位从 `low` 到 `xhigh`，没有 `max` 或 `fast`；其席位使用顶档 `gemini-4-neon-xhigh`。评审角色中的 Gemini 4 Neon 条目也要按角色目标档位调整：`large` 使用 `gemini-4-neon-xhigh`，`medium` 使用 `gemini-4-neon-high`，`small` 使用 `gemini-4-neon-medium`。

**（c）展示角色并确认。** 展示每个角色及其模型，将不在探测结果中的真实 slug 标记为需要用户选择。同时列出第 2 步删除的每一行。询问用户是接受当前配置，还是要更改具体角色；选项包括推理档位为 `xhigh` 或更低的已探测模型，以及 `inherit-parent` 和 `auto`（两者都表示该角色使用父级聊天模型，因此使用 Auto 的用户可继续使用 Auto）。优先使用结构化提问工具，而不是自由文本。

评审角色（`arena runners`、`interrogate reviewers`）的值是列表，每个条目启动一个子智能体，包括别名条目，因此列表长度决定子智能体数量。`arena cross-judge pool` 也是列表，但 Arena 只启动一个评审者。它按列表顺序尝试与父级模型不同供应商的模型；按偏好排列列表。Fable 与其他 Claude 模型属于同一供应商。`inherit-parent` 或 `auto` 不会担任评审者。`swarm workers` 是每个 worker 的默认模型，除非竞速或对比为每个 arm 指定了其他模型。

### 4. 校验

写入的每个真实 slug 都必须在探测结果中，且推理档位不高于 `xhigh`。`inherit-parent` 和 `auto` 始终通过校验。如果选择的真实 slug 不可用，停止并重新询问用户。

### 5. 写入规则

写入配置文件，包含 `# defaults: 3` 行、注明所选预算及对应推理档位的 `# budget` 行，以及每个角色各自的一行。角色标签须与 poteto-mode 中使用的一致。在 Cursor 中，附上以下 `alwaysApply: true` frontmatter。在其他宿主环境中，不写 frontmatter，从首个 `#` 行开始。覆盖整个文件，确保重新运行时保持幂等。格式如下：

```
---
description: pstack per-role model choices (overrides skill defaults)
alwaysApply: true
---
# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit the subagent `model` and spawn a general-purpose subagent). Alias entries in a panel list still count toward its fan-out.
# defaults: 3
# budget: large (xhigh)
feature, refactoring: claude-opus-5-5-xhigh-fast
bug-fix: claude-opus-5-5-xhigh-fast
perf-issue: claude-opus-5-5-xhigh-fast
hillclimb: claude-opus-5-5-xhigh-fast
judgment and prose: claude-opus-5-5-xhigh-fast
arena runners: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
arena cross-judge pool: claude-opus-5-5-high-fast, gemini-4-neon-xhigh
swarm workers: claude-opus-5-5-high-fast
interrogate reviewers: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
```

### 6. 确认

告诉用户写入了哪个文件。在 Cursor 和 Claude Code 中，配置会应用于新会话。在其他宿主环境中，pstack 技能会在选择模型时读取 `~/.agents/pstack-models.md`。再次运行本技能会更新配置。

### 7. 可选：提供验证技能

检查项目是否有驱动真实应用并验证行为的方式（`verify-*` 技能或现有的应用测试驱动设施）。如果没有，只询问一次：“要不要创建一个项目本地验证技能，让 Agent 能像用户一样驱动应用并证明改动有效？我可以用 `/create-verification-skill` 生成。”用户同意时，调用 `/create-verification-skill`（无论 pstack 安装在工作区、用户级还是插件中，都能解析到该技能）。用户拒绝时，继续执行，不要 push。

### 8. 可选：提供形式化验证技能

检查项目是否已有形式化验证技能（对代码运行模型检验器、证明器或其他验证器的项目技能）。如果没有，只询问一次：“要不要创建一个形式化验证技能，让 Agent 能证明代码的关键性质在适用范围内的每种情形都成立，而不只是在测试覆盖的情形中成立？我可以用 `/create-formal-verification-skill` 生成。”用户同意时，调用 `/create-formal-verification-skill`（无论 pstack 安装在工作区、用户级还是插件中，都能解析到该技能）。用户拒绝时，继续执行，不要 push。
