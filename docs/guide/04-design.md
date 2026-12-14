# 先设计再写代码

> 源文件 8.7 KB。核心内容：设计先行——`/architect` 在实现前定类型与边界（可要求 checkpoint 先看设计），`/arena` 并行多方案加跨家族裁判、选基底并嫁接最优部分，`/swarm` 覆盖切片与竞速、`/interrogate` 对抗验证每条 finding；原型回答开放问题、共享代码先写教程、设计定型后再出多 PR 计划；结尾给出"一个任务配得上多少设计"的阶梯。

对一份困难的设计只尝试一次，会把模型最先想到的那个形状锁定下来。`/architect` 在实现之前把类型与边界定下来。`/arena` 对同一份任务简报（brief，任务简报）并行跑多次尝试，合并其中最好的部分。`/interrogate` 让其他模型设法击破结果。当你要的是覆盖面而不是设计综合时，`/swarm` 把切片扇出（fan-out，一对多并发派发）或开竞速，再把各自的结果汇总起来。

两个最常见的设计错误是：直接采纳 agent 的第一个设计；以及打磨一份没有任何代码检验过的计划。本页把这两个错误都修掉。你用代码做规划。原型回答开放问题，一份 README 或教程立起目标，成文的计划放在最后。

图示：三个机器人各在自己的桌前起草相互竞争的桥梁模型，头顶分别是 /architect、/arena、/interrogate 的面板，一个持写字板的裁判机器人满脸怀疑地巡视。

### 用 `/architect` 定形状

```text
/architect design the import pipeline before writing any code. i care most about how callers use it.
```

[`/architect`](../../skills/architect/SKILL.md) 先给自己找依据（grounded，有依据的）：对设计所触及的代码跑 `/how`，在设计移动所有权或层次时跑 `/why`。然后它跑 `/arena` 产出相互竞争的设计草图，每个草图都把调用方的用法写在最前面，随后是类型、签名和一张模块地图。

默认情况下，它会从综合出的设计直接推进到实现。想先看设计，就说清楚：

```text
/architect with checkpoint. stop and show me before implementing.
```

代码一旦开写，设计就不再神圣。如果实现显示同一个变通方案出现在互不相关的地方，或者类型只有靠 `any` 或强制转换才编译得过，`/architect` 就把这当作设计错了的证据。它会废弃草图、从头重来，而不是绕着它打补丁。

### 用 `/arena` 扇出尝试

```text
/arena take my prompt to the arena verbatim. i want to compare their proposals with yours.
```

[`/arena`](../../skills/arena/SKILL.md) 是底下那个通用工具。N 个 subagent（子智能体）并行尝试同一份设计或代码任务简报，各自写在自己的 worktree（Git 工作树）或目录里。一个来自不同模型家族的只读裁判（judge），对照评分基准（rubric）给每个候选打分。当没有其他家族的模型可跑时，协调者跳过裁判，自己挑选基底。协调者把每个候选从头到尾读完，选定基底（base），把落选者最好的想法嫁接（graft）进来，然后验证结果。

```mermaid
flowchart LR
    A[一个任务] --> B[配置的面板]
    B --> C[候选 1]
    B --> D[候选 2]
    B --> E[候选 N]
    C --> F[交叉裁判]
    D --> F
    E --> F
    F --> G[选定基底]
    G --> H[嫁接最优部分]
    H --> I[验证]
```

面板（panel）来自你的 [`/setup-pstack`](../../skills/setup-pstack/SKILL.md) 配置，而且可以按任务调整。决策代价高时多要几个候选，不值当时少要几个：

```text
/arena this, 5 candidates. the cache key format is expensive to change later.
```

### 用 `/swarm` 覆盖切片与竞速

```text
/swarm check every package under packages/ against its check.sh. one worker per package. one report.
```

[`/swarm`](../../skills/swarm/SKILL.md) 把 N 个 worker 扇出到相互独立的切片、覆盖矩阵、连环考验（gauntlet）泳道、探索分区、或事先声明好的竞速臂（race arm）上。每个 worker 拿到自己的范围与检查，然后报告 `PASS`、`ISSUES` 或 `BLOCKED`。父级等所有 worker 回来，返回一份紧凑的汇总报告，附上任何缺口或掉队者。

当并行能买到覆盖面、或能让相互独立的检查去竞速时，用它。`/arena` 给每个 worker 同一份设计或代码任务简报，然后选定基底并嫁接最好的部分；`/swarm` 则覆盖切片或跑一场竞速，选择规则在开跑之前就声明好，它不走选基底加嫁接的那套仪式。

### 用 `/interrogate` 击破它

```text
/interrogate the whole branch, but skeptically. no nitpicks unless it's an actual bug or regression.
```

[`/interrogate`](../../skills/interrogate/SKILL.md) 把变更连同它的意图，交给配置好的模型上的对抗者（adversarial，对抗性的），每个对抗者都通过对真实代码实际跑一次来设法击破它。不同的对抗者会找到不同的失败。一条审查发现（finding）只有在重跑它的命令能显示出一个破坏意图的失败时才算成立。报告列出每条已验证的发现及发现它的对抗者，随后列出每个对抗者丢掉了什么、为什么丢，并且什么都不动手改。

Dropped（已丢弃）清单也要读。裁决可以由你推翻。

### 用原型代替争论

永远不要拿第一个设计。要几个，然后从你看得见的证据里挑：

```text
/poteto-mode prototype a few options for the new dropdown menu. take screenshots or videos for me to compare.
```

[Prototype 剧本](../../skills/poteto-mode/playbooks/prototype.md)在临时目录里搭一次性草样，把各个变体放到同一个切换器后面，逐个驱动，并捕获截图或计时。它同样适用于行为与算法，不只是 UI。原型就是用代码做的规划。它们让 agent 用"跑点什么"来回答自己的开放问题，而不是来问你，并且给一个你原本想不到的选项留出空间。

同一个思路可以放大到真正的设计。把 `/architect` 与原型配对使用，并保留一道评审门禁（gate）：

```text
/poteto-mode we need rate limiting for external webhooks. /architect it first, and answer open questions with prototypes. let me review before proceeding.
```

不要把对抗者花在一份抽象计划上。`/interrogate` 会丢掉每一条运行证明不了的发现，所以一份背后没有代码的计划，能留给它们击破的东西很少。让原型把问题裁决掉，然后评审构建出来的东西。

### 共享代码先写 README

对一个将被其他代码使用的包或 API，从用户会读的那份文档起步：

```text
/poteto-mode write a tutorial for how i would use the new config package first. then /teach me why it beats the current one.
```

先写教程，强迫你站到调用方的视角。你向一个假想用户描述这个 API，再倒推回实现。这份文档同时变成 agent 核对自身工作的具体目标。当文档本身就重要时，点名 technical-writing 技能，让教程保持为教程，而不是漂移成参考与解释混成一体。

### 设计定型之后再做计划

pstack 故意不提供规划技能。当你确实想要一份成文计划时，等设计定型之后再要：

```text
/poteto-mode turn this design into a plan. small verifiable PRs, each with its own verification steps.
```

[Multi-phase plan 剧本](../../skills/poteto-mode/playbooks/multi-phase-plan.md)先用原型把剩余的开放问题裁决掉，然后每个 PR 写一节，每一节都以"证明该变更有效"收尾。光有一个通过的测试套件，不算那种证明。计划就是交付物。该剧本不实现它，并点名下一个应该执行它的剧本。

做迁移时，把标准写进 prompt：

```text
/poteto-mode plan the migration of our ui library to the new styling system. small verifiable PRs, each with visual regression checks. the result must match the original exactly, bugs included.
```

"bugs included"（连 bug 一起保持一致）防止迁移在半路上悄悄顺手修东西——那样新旧输出就再也无法对比。对一个跨越多天的项目，可以把计划在仓库里提交一阵子，让其他 agent 看见进行中的工作。工作落地之后删掉它。

### 一个任务配得上多少设计工作？

你可能在想：是不是每个变更都需要这一套。不需要。多数变更一样都用不上。一个粗略的阶梯：

- 一个小而完整、但你心里没底的变更，只配 `/interrogate`。
- 一个跨越函数边界或移动所有权的变更，配得上 `/architect`，它自带 `/arena`。
- 一个独立的决策——命名、格式、算法之类，独立尝试有帮助——直接上 `/arena`。
- 一个覆盖矩阵、一组并行检查、或声明了泳道（lane）的竞速，是 `/swarm`。
- 一个跑点什么就能回答的开放问题——一个布局、一段时序、一条技术路线——配原型，不配争论。
- 一个翻转代价高的争议设计（即"单向门"one-way door），先得到 `/architect`，交付之前再过一道 `/interrogate`。
- 跨越多个 PR 的工作，得到一份计划，写在设计定型之后。

`/poteto-mode` 本来就在套用这个阶梯。跨边界的工作会自行触发 `/architect`，所以你直接点名这些技能，主要是想要比默认更多或更少的审查强度时。

下一篇：[构建变更并清理 diff](05-build-and-clean.md)。

---
