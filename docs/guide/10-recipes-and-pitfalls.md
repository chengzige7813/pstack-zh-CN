# 配方与常见问题

值得照抄的 prompt，然后是每个人都会犯一次的错误。把其中的路径与完成判据换成你自己的。配方刻意写得随意——实际使用时人们就是这么敲的，技能读得懂意图。

![她尝了一道成品菜，机器人按配方盒做菜，台面上方钉着写着 /how、/tdd、/loop 的卡片。](./images/recipes.jpg)

## 理解一个陌生子系统（Understand an unfamiliar subsystem）

```text
use /how first to understand how this initialization works. then use /why to figure out why it broke recently.
```

先弄机制，再问历史。每个技能的报告都会告诉你它搜了哪些来源，所以你知道答案建立在什么之上。

## 动代码前先复述一份吵闹的报告（Restate a noisy report before touching code）

```text
/poteto-mode read this thread. restate the underlying issue in your own words, in plain english. don't change any code yet.
```

误读会在复述里现形，纠正它只花一条消息。在 agent 说出自己的理论之前，别把你的猜想说出口。只要复述、不要剧本，用 `/in-your-own-words`。

## 发送前磨尖一个 prompt（Sharpen a prompt before you send it）

```text
/sharpen write the onboarding doc for the new billing service.
```

agent 会点名专家会做但你没要求的事、他们会从什么最原始的材料出发、他们的方法与工具、以及一个证明结果正确的外部检查。它把你的 prompt 重写为索要这些内容，而不执行任务。重写稿读着对了就发。

## 先原型再挑选（Prototype before you pick）

```text
/poteto-mode prototype a few options for the settings layout. put them behind a switcher and send me screenshots of each.
```

根据实际运行的原型选择，不根据描述选择。agent 也会顺带回答自己遇到的布局与时机问题。

## 把定稿的设计变成计划（Turn a settled design into a plan）

```text
/poteto-mode turn this design into a plan. small verifiable PRs, each with its own proof.
```

设计定稿之后再要。计划的交付物就是这个计划本身，它会点名将来执行它的剧本。

## 给设计找第二意见（Get a second opinion on a design）

```text
ask /arena for a second opinion on this thread and our approach
```

你当前的设计成为若干候选之一，综合结论会告诉你评审面板是找到了更好的、还是确认了你原有的。相对一个难以回退的设计，这点成本不值一提。

## 并行检查相互独立的切片（Check independent slices in parallel）

```text
/swarm check every package under packages/ against its check.sh. one worker per package. one report.
```

每个 worker 负责一个包。父级等所有切片完成后，返回一份 `PASS`、`ISSUES` 或 `BLOCKED` 的汇总报告，而不是把 worker 的原始输出倒给你。

## 带着怀疑评审一个分支（Review a branch skeptically）

```text
/interrogate the whole branch, but skeptically. don't change anything yet. no nitpicks unless it's an actual bug or regression in behavior.
```

限定词都在干真活。"don't change anything yet" 保持只读，"no nitpicks" 这条规则预先滤掉噪声，让验证过的发现值得你花时间。

## 通过一个失败的测试修 bug（Fix a bug through a failing test）

```text
/poteto-mode repro the duplicate write first. if there's a cheap test path, /tdd it. then fix and rerun.
```

"if there's a cheap test path" 这半句有用。逼着测试穿过脆弱的 mock，证明力不如执行真实命令，剧本有权这么说。

## 带证据复现并修复一份报告（Repro and fix a report with proof）

```text
/poteto-mode repro this with /verify-<app>. if it repros on main, fix it and show me a video as proof.
```

"if it repros on main" 让运行在 bug 已经消失时提前收工。视频让你在读 diff 之前先检查修复效果。

## 证明测试很少触及的性质（Prove a property tests rarely reach）

```text
/create-formal-verification-skill the retry queue. a message must never be delivered twice.
```

你得到：在声明范围内的每一种情况下都检查一个性质；如果代码已经违反它，得到一个用你代码术语写出的反例；外加一个项目技能，之后任何 agent 改这段代码都会运行该检查。

## 发出去之前审一个数字（Vet a number before you post it）

```text
/benchmark-checklist vet this 40% speedup before it goes in the pr description
```

你得到：更快、更慢、无可测量差异或不可判定，外加运行次数、数值区间、以及是什么在限制这个数字。

## 停止重复纠正同一个错误（Stop correcting the same mistake）

```text
/correct agents keep adding new config flags without registering them in the schema
```

修复以架构、类型、lint 或测试的形式落进仓库，下一个 agent 就犯不了这个错。

## 只问怎么走、不启动工作（Ask how without starting the work）

```text
/poteto-help how do i get poteto-mode to stay on every turn?
```

你得到一个答案、一条可发送的 prompt，以及指向答案来源的链接。不发送这条 prompt，就不会开始工作。

## 你不在时让运行保持诚实（Keep a run honest while you're away）

```text
im going to bed, keep going autonomously until every fixture passes. do not stop. keep a decision log i can audit in the morning.
```

完整契约见[睡觉时运行工作](./07-overnight.md)。任务与完成判据已经在对话里时，短版就够用。

## 拉回一次漂移的运行（Redirect a drifting run）

转向 prompt 只有一行：

```text
i said the goal is to repro. i did not ask for a fix yet.
```

```text
apply prove it works. show me the real output, not the build log.
```

```text
/unslop that, no emdashes
```

你很少需要更多字。你需要的是对的名字，[原则页](./08-principles.md)就是那份词汇表。

## 让回复说人话（Get the reply in plain words）

```text
/bro
```

整条 prompt 就是这两个词。[`/bro`](../../skills/bro/SKILL.md) 把最后一条消息复述得像一个人对另一个人说话，没有术语，更短。当一条回复技术上很详尽、你却还是不知道它说了什么时，用它。

## 了解你离开时仍在运行的 chat（Catch up on a chat you left running）

```text
/ketchup
```

[`/ketchup`](../../skills/ketchup/SKILL.md) 用平实的话告诉你，自你上一条消息以来发生了什么，然后逐项列出待你决策的事项、推荐、证据与风险。报告期间它什么都不改。

想"看"这份小结，运行 [`/ketchup-video`](../../skills/ketchup-video/SKILL.md)。它用一组带字幕的幻灯片短视频展示发生了什么，并把待你决策的事项以文字列在视频下面。

## 那些坑（The pitfalls）

- **在 prompt 里枚举技能。**"use /how then /architect then /arena" 会重排剧本本已排好顺序的步骤。说目标与约束。只在要覆盖某个默认时才点名技能。
- **含糊的完成判据。**"make it better" 让 `/loop` 没东西可查。给一条能通过或失败的命令或制品。
- **上来就抛你的成因理论。**agent 会去你指的地方搜。先让它复述问题，再分享你的猜想。
- **接受第一个设计。**一次尝试就锁死模型最先想到的形状。制作原型或运行 `/architect`，再根据证据选择。
- **打磨一份抽象计划。**对没有代码支撑的计划做对抗性评审，会编造永远不会发生的风险。用原型解决悬而未决的问题，再评审建出来的东西。
- **多个并行 agent 挤一个 worktree。**它们互相覆盖，没人说清哪个 agent 改了什么。让它们作为云子智能体运行，或明说 "own worktree per attempt"。
- **还没信任循环就启动循环。**不能验证自身工作的循环，只会更快地产出没人检查过的工作。先确认验证技能能正常工作。
- **相信没审过的数字。**热缓存或被跳过的代码路径能伪造加速。数字交给别人之前，先运行 `/benchmark-checklist`。
- **手工纠正同一个错误。**chat 里的一次纠正只帮一次运行。`/correct` 修的是仓库，之后的运行不会再犯。
- **拿 `/arena` 做覆盖。**`/arena` 重复的是同一个设计或代码任务简报，然后挑一个基底、嫁接最好的部分。`/swarm` 划分切片或声明的竞速臂，聚合出一份报告。
- **接受每一条评审意见。**bot 与人类都会把真发现和噪声混进同一份清单。`/interrogate` 只保留重新执行命令能够证明的发现，并列出它丢弃了什么、为什么；无论保留还是丢弃，你都可以推翻。
- **把 `auto` 当模型 slug。** `auto` 与 `inherit-parent` 的意思是"省略 model 字段，让子智能体继承父级 chat 的模型"。[安装篇](./01-setup.md)介绍各个角色。
- **拿绿灯构建报告成功。**构建只证明能编译。要真实命令、真实流程、存储的值或性能画像，并要求证据出现在回复里。
- **徒手写 `SKILL.md`。**走[创作或修改技能剧本](../../skills/poteto-mode/playbooks/authoring-a-skill.md)，让验证与评审都真正发生。

这就是指南的全部。如果你是跳着翻到这里的，回到[安装篇](./01-setup.md)执行一个真实任务。这些习惯靠使用养成，不靠阅读。

回到[指南总目录](./README.md)。
