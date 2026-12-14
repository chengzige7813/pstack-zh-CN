# 安装 pstack

本页介绍上游 pstack 插件的安装、模型配置和第一个任务。本地化仓库只包含标准 Agent Skills，不包含 Cursor 插件清单；仓库尚未发布，因此本页的上游安装命令不会安装本中文版本。中文版本的安装地址待远端仓库创建后补充。

### 装插件

Cursor 聊天里运行：

```text
/add-plugin pstack
```

Cursor 确认插件装好。

Claude Code 里运行 `/plugin marketplace add cursor/plugins`，然后 `/plugin install pstack@cursor-plugins`。Claude Code 给插件命令加前缀，所以本指南的每条命令在那边带 `pstack:` 前缀，例如 `/pstack:setup-pstack`，它把模型规则写到 `~/.claude/rules/pstack-models.md`。其余差异见 Claude Code adapter。

其他宿主（OpenCode、Codex、Pi 等）用 `npx skills add backnotprop/pstack` 安装上游英文版本，模型规则写到 `~/.agents/pstack-models.md`，由各技能在选模型时主动读取（不自动加载）。

### 选模型

运行：

```text
/setup-pstack
```

[`/setup-pstack`](../../skills/setup-pstack/SKILL.md) 探测你有权访问的模型，问推理预算，展示每个角色（代码委派、判断、评审面板），问你要什么。回答问题。它写 `~/.cursor/rules/pstack-models.mdc`，一条所有 pstack 技能都读的小规则。

默认以 `xhigh` 推理运行，等价于 `large` 预算。`unlimited` 把每个模型提到最高档，上限 `max`。Opus 到 `max`。Grok 封顶 `xhigh`，所以留在那里。`medium` 与 `small` 降低推理、少花 token。

你只覆盖在意的角色。规则里没有行的角色保持技能默认。恢复默认：删掉那个角色的行。重跑 `/setup-pstack` 会保留任何模型与默认不同的角色。默认发生变化时，变更前写的规则仍钉着旧默认，所以删掉那些角色行、或删掉整个文件，再重跑 `/setup-pstack`。

你可能想知道用 Auto 会怎样。把角色设为 `inherit-parent` 或 `auto`，pstack 省略子智能体的 `model` 字段，子智能体继承你父级 chat 的模型。两个值同义，都不是模型 slug。面板角色的值是列表，每个条目跑一个子智能体，列表长度即面板大小。安装还配置 `swarm workers`——每个 `/swarm` worker 的默认模型，除非竞速为每臂点名模型。

### 接受或拒绝验证技能的提议

安装末尾，`/setup-pstack` 会找你项目里证明应用行为的手段——`verify-*` 技能或现成 harness。两者都没有时，它会提议一次用 [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) 生成一个。

答应，它写 `.cursor/skills/verify-<app>/`，一个项目本地技能，教 agent 以用户的方式驱动你的应用。交付前它会实跑证明技能本身有效。拒绝，安装继续。你随时可以自己跑 `/create-verification-skill`。详见"验证与交付"篇。

如果你是 pstack 新手，答应。能自检的 agent 会一直跑到检查通过；不能自检的 agent 把每个结果都交回给你手工查。本指南所有内容里，验证技能回报最高。

然后安装会提议一次用 [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) 生成形式化验证技能，除非项目已有。测试检查有人想到要写的用例；形式化验证技能检查代码的一个关键性质——例如"一个任务绝不同时跑两次"——在声明范围内的每一种情况下成立。你的代码有并发、重试、状态机或解析器时答应，那里缺陷代价高、测试很难碰到会坏的那个用例。否则拒绝，情况变了再跑。

安装后，开新 chat。模型规则只对新会话生效。

### 控制成本

pstack 在子智能体与评审面板上多花 token。这是严谨性的价格。少花的办法：

- 重跑 `/setup-pstack` 选更小的推理预算或更便宜的模型。主 chat 用强模型、代码角色用便宜快模型，是个好分法。
- 把角色设为 `auto` 或 `inherit-parent`，跑在 chat 自己的模型上。
- 缩短面板列表。每个条目跑一个子智能体。
- `/poteto-mode` 留给需要严谨的工作。小而显然的编辑不需要。

### 跑第一个任务

挑一件真实但小的活，像跟同事描述那样描述它：

```text
/poteto-mode add a --json flag to this command. text output stays byte-identical. verify both.
```

盯着待办清单。它最前面的条目是匹配剧本的步骤原样抄入——本 prompt 对应 Feature 剧本。`/poteto-mode` 跳过某步时，该步留在清单里标 `skip: <reason>`，你能看见它选择不做什么。

从这里开始你可以正常输入后续。想让 `/poteto-mode` 整个 chat 常驻：从 `/` 菜单选它并按 Option+Enter（Mac）或 Alt+Enter（Windows）而不是 Enter，使它成为 Custom Mode——每一回合都在上下文里，直到你退出。Custom Mode 在 Agents Window 与 CLI 可用。普通 Enter 只把技能附到一条消息上，聊着聊着就淡出。

---
