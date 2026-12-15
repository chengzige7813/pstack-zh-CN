# 在睡眠时运行工作

这一篇是前面所有内容积累下来的回报。一个你能信任它去验证自身工作的 agent，就是一个你可以放手让它独自去面对困难任务的 agent。让这件事变得安全的不是希望，而是三样东西：一个可检查的完成判据、一个隔离的 worktree（Git 工作树）或一个云子智能体（subagent），以及一份你在第二天早上审计的决策日志。

![她在门口挥手道晚安，机器人继续运行工厂；其中一个在“BUILD LOOP ACTIVE”标语下更新“DECISION LOG”墙板。](./images/overnight.jpg)

## 先赚得信任，再开循环

一个你不信任的循环，只会以更快的速度产出没人检查过的工作，而这份混乱会随每一次迭代复利式累积。在你留下一个循环、放手让它自主运行之前，先逐条确认它已经挣得这份信任：

- 你亲手做过一次这个任务，或者看着一个 agent 完整地做过一次，所以你知道"做得好"长什么样。
- agent 手里有你自己也会用的那几样工具与信号：验证技能、性能分析器、日志。
- 每一个阶段都证明自己的工作，并且当工作达不到标准时，能让整条产线停下来。
- 你读过若干份会话记录，并且已经把反复出现的失败变成了工具、技能或检查。

要等到这四条全部成立之后，才让这个循环自主运行。在那之前，你就一边看着它、一边运行它。

## 通宵契约

一份好的交接包含四样东西：目标、完成判据、权限、以及一个逃生口。它不需要写得很长：

```text
/poteto-mode im going to bed. migrate every caller to the new parser in a fresh worktree off <base>.
done means zero old callers, all parser fixtures pass, old api deleted.
keep a decision log. don't ask me before committing.
/loop until done. if you're truly stuck after a few hours, stop and write up why.
```

逐行走一遍这个清单，看每一行给你换来什么：

- "im going to bed" 是本次会话的覆盖指令。Agent 不再询问，并继续工作。
- "done means..." 这半句把目标变成每一轮迭代都能实际运行一遍的检查。
- "fresh worktree off `<base>`" 让这次运行不会与你手上开着的任何其他工作相撞。
- "don't ask me before committing" 预先回答了那个 agent 本来会卡在上面不放的权限问题。
- `/loop` 是 Cursor 内置的唤醒机制，不是 pstack 技能。[Autonomous run 剧本](../../skills/poteto-mode/playbooks/autonomous-run.md)用它按事件或心跳重新检查完成判据。
- 逃生口让它停在真正的死路上，并写清楚为什么停，这胜过八小时富有创造力的目标重新解释。

因为这份工作你会在离开之后才回来审阅，`/poteto-mode` 会把它经 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md) 路由。这个技能在任何代码写下之前，先把这次运行的各个阶段设计好，并把决策日志接进运行里。

想有意地停下一次运行时，就直接告诉 agent 暂停，或者告诉它你即将离线、或你即将重启 Cursor。[Pause safely 剧本](../../skills/poteto-mode/playbooks/pause-safely.md)会完成当前步骤或从中退出，提交一个工作进行中的检查点（checkpoint），并写下一份恢复说明。一个新开的 chat 通过 Session pickup 剧本从那份说明把工作接起来。只说"keep going"永远不会触发暂停。

## 循环整晚在做什么

```mermaid
flowchart TD
    A[检查完成判据是否达成] --> B[做最小的、有正当理由的变更]
    B --> C[对照真实制品做验证]
    C --> D{有进展吗？}
    D -->|有| E[提交]
    D -->|没有| F[丢弃]
    E --> G[在决策日志里记一行]
    F --> G
    G --> A
```

每一轮迭代都是：一个变更、一次检查、一行日志。没帮上忙的变更会被丢弃，而不是任它继续挂在代码库里。出现停滞意味着转向，而不是停下；而完成判据绝不会在夜里被悄悄放宽，好让你早点宣布胜利。

## 早上的审计

让这次运行变得可评审的，是 [`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md) 技能。决策日志的每一行记录时间、阶段、决策、理由、一个证据指针与结果，存放在 `decisions.tsv` 这个 TSV 文件里（当多个运行共享同一个目录时，则改用 `.audit/<task-slug>.tsv`）。默认情况下它只留在本地，不进仓库。当这份工作足够重大、评审者需要这条完整轨迹才能相信结果时，才把它提交入库。

你回来之后，用评审的形式向它索要这次运行的汇报：

```text
/show-me-your-work catch me up on what you did last night
```

在这个技能把汇总交回给你之前，它会先派一个使用不同供应商模型的评审者，去读这条轨迹与整份会话记录，回复的末尾是一节 Attention（注意事项），列出值得你细看的内容。先读那一节，再顺着它去读它指向的那些日志行。你审计的是一个个具体的决策，不是把整个夜晚从头到尾重读一遍。

要的是快速了解状态、而不是做完整审计时，在执行这项工作的 chat 里运行 [`/ketchup`](../../skills/ketchup/SKILL.md)。它只读不写，用平实的话告诉你自你上一条消息以来都变化了什么，并附上这份工作产出的截图与小图。然后它逐项列出待你决策的事项——比如一次合并、一个批准、或在若干选项之间做选择——每项附上推荐、证据和风险，让你只凭这一份回复就能做出决定。

## 当夜晚装着的是一个队列，而不是一个任务

上面的契约把一个任务一路驱动到一个完成判据。有些夜晚装着不止一个任务：一整队列相互独立的变更，或者一个跨多个仓库的工程。两个 Autopilot 剧本和 `/figure-it-out` 会把这份信任向上扩展。

[Autopilot-full 剧本](../../skills/poteto-mode/playbooks/autopilot-full.md)把一队列相互独立的 PR 持续推进至合并。每个 PR 分到一个专属的 owner agent，由它从构建阶段推进到合并，而且没有任何一个 owner 会凭自己的裁决去执行合并。一群全新的验证者负责检查 owner 报告"代码就绪"的那个头部提交。之后的 rebase 或小修只需要一个全新的验证者，只有出现了新行为、或一份很大的新 diff，才再次召集全部的验证群。只有对将要合并的那一个补丁给出干净的裁决，这次合并才被授权：

```text
/poteto-mode full autopilot on this queue. each item is independent. i want them merged by morning.
```

[Autopilot-stack 剧本](../../skills/poteto-mode/playbooks/autopilot-stack.md)就是去掉了合并步骤的 Autopilot-full。你早上醒来看到的是一批已经验证过的 PR，每一个都带着自己的裁决，评审与落地由你亲手完成。一个 PR 只会堆叠在它所依赖的 PR 之上。当你想在任何东西被合并之前先亲眼把工作过一遍时，选它而不是 Autopilot-full：

```text
/poteto-mode autopilot these five changes, but don't merge. i'll land them in the morning.
```

跨仓库的大型工程没有专属剧本。`/poteto-mode` 会把大型或跨领域工作交给 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)，由它设计一轮严谨的运行：

```text
/poteto-mode migrate every package to the new store. own it until each one is converted and merged. i'll check in twice a day.
```

## 并行运行多个项目

一个 [Cursor Project](https://cursor.com/blog/projects) 给一个协调者 agent 一条持久的线程。协调者自己不写代码。它负责指挥子智能体，而子智能体默认在云端运行，所以即使你合上了笔记本，工作也在继续。你发给协调者的 prompt 以 `/poteto-mode` 开头，它派生出来的子智能体会遵循剧本。每个子智能体都会先读取 [`worker.md`](../../skills/poteto-mode/worker.md)，遵守 kickoff 标准，对可逆事项自行决策而不询问，并创建可供评审的 PR。

以下几个习惯会有帮助：

- 给每一摊工作各自的 Project，比如一个功能、一次迁移、一轮性能冲刺、或一次技术债清理。几个 Project 可以并行运行。
- 把相关的 chat 都拖进 Project，已经结束的那些也算在内。它们会成为其中每一个 agent 的上下文。
- 在每个 PR 合并之前给它配一个验证群，然后让 Autopilot-stack 或 Autopilot-full 扛着队列往前走。
- 向协调者要一个有数据支撑的计划，并让它先用原型回答悬而未决的问题，然后才来问你。

一条 prompt 可以扛起一整个 Project，从研究一路到执行：

```text
/poteto-mode refactor this repo so its architecture is more agent friendly. use /correct and /architect on past commits and review comments to find the mistakes agents make most here. use /recall for context from past chats. answer open questions with prototypes instead of asking me. come back with a plan backed by real data. once i approve it, run it with autopilot-stack or autopilot-full, and ask me which.
```

## 让循环自己启动

上面提到的每一个循环，仍然在等你亲手去启动它。一个定时或事件驱动的 automation（自动化）把这一步也拿掉了。软件维护天然可以拆成几个很适合这种模式的阶段：分诊一份报告、复现（repro）它、修复它、验证修复。有两条规则让这样一条流水线保持可信：

- 每个阶段都能让产线停下。分诊可以判定这份报告属于预期行为；复现可以复现不出来；修复者可以判定这个变更风险太大。这些结果中的每一种都有用，因为它们拦住了坏工作进入下一个阶段——在那里，撤销的代价更高。
- 每个阶段都向下移交证据。复现阶段附上坏状态的截图与视频，修复阶段附上前后的对照证明。人类由此在读任何一行代码之前，就能检查 agent 修的是不是对的东西。

pstack 将这条流水线作为一个默认休眠的[自动化包](https://github.com/backnotprop/pstack/blob/main/automations/benny/README.md)随附发布，面向 Slack issue 报告。其中一个自动化负责分诊报告；另一个复现已确认的 bug，并可准备小型修复草稿。配置时让 agent 阅读[自动化包的 FOR_AGENTS.md](https://github.com/backnotprop/pstack/blob/main/automations/benny/FOR_AGENTS.md)，并指定目标仓库。

**坑**：一段时长不是完成判据。"work on this for 4 hours" 没有给 agent 任何可以检查的东西，你醒来面对的将是四个小时的动作，而不是一个结果。给 `/loop` 一个能通过或能失败的谓词。

下一篇：[用原则名称引导工作](./08-principles.md)。
