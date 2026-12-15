# 安装 pstack

本页介绍上游 pstack 插件的安装、模型配置和第一个任务。

> **本地化说明：** 本仓库不包含 Cursor 插件清单。本页的 Cursor 插件命令安装上游英文版；要安装中文 Agent Skills，请运行 `npx skills add chengzige7813/pstack-zh-CN`。

## 装插件

Cursor 聊天里运行：

```text
/add-plugin pstack
```

Cursor 确认插件装好。

Claude Code 中运行 `/plugin marketplace add cursor/plugins`，然后运行 `/plugin install pstack@cursor-plugins`。Claude Code 会给插件命令加前缀，因此本指南中的每条命令都要加上 `pstack:`，例如 `/pstack:setup-pstack`。该命令会把模型规则写入 `~/.claude/rules/pstack-models.md`。其他差异见 [Claude Code 适配说明](../harness/claude-code.md)。

其他宿主（OpenCode、Codex、Pi 等）用 `npx skills add backnotprop/pstack` 安装上游英文版本，模型规则写到 `~/.agents/pstack-models.md`，由各技能在选模型时主动读取（不自动加载）。

## 选模型

运行：

```text
/setup-pstack
```

[`/setup-pstack`](../../skills/setup-pstack/SKILL.md) 会探测你能使用的模型，询问推理预算，展示各个角色（代码委派、判断和评审面板），然后询问你的选择。按提示回答。它会写入 `~/.cursor/rules/pstack-models.mdc`，这是一条所有 pstack 技能都会读取的小型规则。

默认值与 `large` 预算相同。代码、散文和判断角色使用推理档位为 `xhigh` 的 Opus 5.5；评审面板和 swarm workers 使用 `high`。没有角色使用高于 `xhigh` 的档位。评审面板之外，只有在你为当前任务指定 Fable 5.2，或同一 brief 的两次 Opus 5.5 执行都未通过检查后，才会使用 Fable 5.2。`medium` 会将每个角色降低一档，`small` 会降低两档，两者都会减少 token 消耗。

只覆盖你在意的角色。规则中没有对应行的角色沿用技能默认值。删除某个角色的行即可恢复其默认值。重新运行 `/setup-pstack` 时，模型不同于默认值的角色会保留原设置。默认值变化后，旧规则仍会固定旧值，直到你再次运行 `/setup-pstack`。这次运行会替换它识别出的旧默认值、告知你替换了哪些值，并保留其他选择。要移除它无法识别的固定值，先删除相应角色行或整个配置文件。

如果将角色设为 `inherit-parent` 或 `auto`，pstack 会省略子智能体的 `model` 字段，让子智能体继承父级聊天模型。两个值含义相同，也都不是模型 slug。面板角色的值是列表，每个条目启动一个子智能体，因此列表长度决定面板大小。setup 还会配置 `swarm workers`，作为每个 `/swarm` worker 的默认模型，除非竞速为每个 arm 指定了模型。

## 接受或拒绝验证技能的提议

安装末尾，`/setup-pstack` 会找你项目里证明应用行为的手段——`verify-*` 技能或现成 harness。两者都没有时，它会提议一次用 [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) 生成一个。

答应后，它会写入 `.cursor/skills/verify-<app>/`，创建一个项目本地技能，指导 Agent 像用户一样操作你的应用。交付前，它会实际运行该技能并证明其有效。拒绝后，setup 会继续。你随时可以自行运行 `/create-verification-skill`。详见[验证与交付](./06-verify-and-ship.md#创建项目验证技能)。

如果你是 pstack 新手，答应。能自检的 agent 会持续工作，直到检查通过；不能自检的 agent 把每个结果都交回给你手动检查。本指南所有内容里，验证技能回报最高。

然后，除非项目已有形式化验证技能，setup 会提议使用 [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) 生成一个。测试检查有人想到要写的用例；形式化验证技能则检查某项关键代码性质（例如“一个任务不会同时运行两次”）在声明范围内的所有情形中都成立。代码涉及并发、重试、状态机或解析器，且缺陷代价高、测试难以覆盖故障情形时，接受提议。否则拒绝，等情况变化后再运行。详见[用形式化验证技能证明性质](./06-verify-and-ship.md#用形式化验证技能证明一个性质)。

安装后，开新 chat。模型规则只对新会话生效。

## 控制成本

pstack 在子智能体与评审面板上多花 token。这是严谨性的价格。少花的办法：

- 重新运行 `/setup-pstack`，选择更小的推理预算或更便宜的模型。主 chat 用强模型、代码角色用便宜快模型，是个好分法。
- 把角色设为 `auto` 或 `inherit-parent`，让它使用 chat 自己的模型。
- 缩短面板列表。每个条目启动一个子智能体。
- `/poteto-mode` 留给需要严谨的工作。小而显然的编辑不需要。

## 运行第一个任务

挑一件真实但小的活，像跟同事描述那样描述它：

```text
/poteto-mode add a --json flag to this command. text output stays byte-identical. verify both.
```

观察待办清单。最前面的条目是匹配剧本的步骤；对于这个 prompt，匹配的是 Feature 剧本。

从这里开始你可以正常输入后续。想让 `/poteto-mode` 整个 chat 常驻：从 `/` 菜单选它并按 Option+Enter（Mac）或 Alt+Enter（Windows）而不是 Enter，使它成为 Custom Mode——每一回合都在上下文里，直到你退出。Custom Mode 可在 Agents Window 与 CLI 中使用，详见 [Cursor 文档](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode)。普通 Enter 只把技能附到一条消息上，聊着聊着就淡出。

下一篇：[通过 `/poteto-mode` 路由任务](./02-poteto-mode.md)。
