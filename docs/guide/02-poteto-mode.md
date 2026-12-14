# /poteto-mode 路由工作原理

`/poteto-mode` 是前门。你给目标，它匹配 23 个剧本之一，把剧本步骤抄进待办清单，按步骤需要调用其他技能。本页教你好的 prompt 长什么样，以及其实你只需要多少。

### 你的 prompt 会经历什么

```mermaid
flowchart TD
    A[你的 prompt] --> B[poteto-mode]
    B --> C[读 Principles 章节]
    C --> D{匹配任务}
    D -->|只读问题| E[Investigation]
    D -->|缺陷| F[Bug fix]
    D -->|新行为| G[Feature]
    D -->|只动结构| H[Refactoring]
    D -->|已量化的慢| I[Perf issue]
    D -->|大型工作或无匹配| J[figure-it-out]
    E --> K[验证并报告]
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
```

图里是常见路由。还有剧本负责：爬坡指标、诊断运行时症状与已捕获 trace、原型、视觉一致、撰写与评测技能、自主长跑、开 PR、看护 PR 或堆叠到可合并、交付已验证堆叠、自动驾驶 PR 队列或堆叠、编排项目级工程、会话接手、安全暂停、多阶段计划、worktree 清理。完整清单见剧本目录。

### 说目标，不说仪式

你不写规格。你说什么坏了或你要什么，加上你已知的、能省 agent 时间的任何东西：

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

这是一条 Bug fix prompt。"repro first"是真约束，不是客套，剧本会遵守它。看着待办清单填上 Bug fix 的步骤。被跳过的步骤带着 `skip: <reason>` 留在可见处。

### prompt 里放什么

有用的 prompt 最多带五样东西，每样一句话：

- **目标。** 什么坏了，或你要什么。
- **完成检查。** 必须能通过或失败。"做得更好些"和"干一小时"都不是检查。
- **你想看的证明。** 要真实的命令输出、流程视频、存储的值、或前后对比数字。
- **你已知的。** 一个症状、一步复现、一行日志、或一个链接，省 agent 一次搜索。
- **真约束。** "repro first"、"先别改任何代码"、"零行为变更"、"继续前让我审"，每条都改变 agent 的行为。

五样俱全的例子：

```text
/poteto-mode the csv export drops its last row since yesterday's deploy. failing job id is 4812. repro first, then fix. done means the 60k-row fixture exports every row. show me the row counts before and after.
```

两样东西值得省略：

- **怎么做。** 说要达成什么，给 agent 留出找到比你选的更好的路径的空间。技能清单同理，见下面的坑。
- **你的原因猜想，至少一开始。** 说出口的猜想会把搜索收窄到你指的地方。先让 agent 复述问题，再分享你的直觉。

报告很吵（长帖、含糊的缺陷）时，把复述设为第一步：

```text
/poteto-mode read this thread. restate the underlying issue in your own words, in plain english. don't change any code yet.
```

误读会在复述里现形，早于任何代码存在。在那里纠正，成本是一条消息而不是一次错误修复。只要复述、不进剧本，跑 [`/in-your-own-words`](../../skills/in-your-own-words/SKILL.md)：它复述 agent 认为你的目标是什么、你想解决什么问题。

拿不准 prompt 是否瞄准了，发送前跑 [`/sharpen`](../../skills/sharpen/SKILL.md)：

```text
/sharpen write a migration guide for the v2 config format.
```

agent 会说：顶级专家会做但你没要求的事、他们会从什么最原始的材料出发、他们会用的方法与工具、除了你与 agent 之外什么能证明结果正确。然后重写你的 prompt，精确要这些——更深而不是更大——并把你的选择保持开放。它不做任务。读重写稿，然后发送，例如配 `/poteto-mode`。

### 后续消息要短

上下文已在对话里时，prompt 缩到几乎没有。这些都够：

```text
/poteto-mode do it
```

```text
continue
```

```text
keep going until done
```

短句有效，因为剧本持有结构，Custom Mode 让 `/poteto-mode` 每回合都在上下文里。你的话携带意图，技能携带严谨。

### 换话题用 "new task"

长 chat 积累上个任务的上下文。换主题时说明：

```text
/poteto-mode new task. figure out why the cache entry survives logout. don't change any code yet.
```

"new task" 告诉 `/poteto-mode` 重新匹配而不是继续上个剧本。"don't change any code yet" 把这条钉在 Investigation。少了这两句，处于 Feature 中段的 mode 会把你的问题当成下一个功能步骤。

### 给并行工作各自的机器

在同一台电脑上让多个 agent 打同一个仓库，它们会抢工作树、端口、构建产物。最干净的隔离是云子智能体：各自有自己的 VM 与分支，能装依赖、跑你的应用、录结果视频，不碰你的机器。任务前输入 `/in-cloud`，或让父 chat 把工作交给云子智能体。

工作必须留在本地时，提前要 worktree：

```text
/poteto-mode new task. branch off <base> in a fresh worktree, then port the parser change there.
```

每个任务自己的分支与 worktree，就没有 agent 踩另一个的文件。worktree 吃磁盘与机器资源，笔记本同时只跑得动几个。Opening a PR 剧本本来就在 worktree 里做代码变更，所以多数时候只在特定 base 或位置重要时才说。

worktree 会积累。磁盘紧了就问：

```text
/poteto-mode what's eating my disk? prune the worktrees that are safe to prune.
```

Worktree cleanup 剧本按合并状态、未提交工作、哪些会话还在触碰给每个 worktree 分类。只删证据放行的，有未提交工作的停下等你裁决。

### 离开时让它跑

要走开，说清"完成"是什么意思然后走：

```text
/poteto-mode im stepping away. keep going until the migration check reports zero old callers. log your decisions.
```

你之后才审阅的工作经 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md) 路由，它设计运行阶段并保留 [`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md) 决策日志。"睡觉时干活"篇讲完整的通宵契约。

**坑**：不要在 prompt 里枚举技能（"use /how, then /architect, then /arena..."）。剧本本来就给它们排序，手写序列常常重排或丢掉剧本本会保留的步骤。只在你想覆盖某个具体选择时才点名技能。

完整路由规则读 [`poteto-mode`](../../skills/poteto-mode/SKILL.md) 本体。

---
