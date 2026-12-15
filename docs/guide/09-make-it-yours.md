# 定制 pstack

poteto-mode 只是一个人自己的风格。它底下的剧本、路由和模型角色同样适用于你的风格。本页介绍六件事：生成个人 mode、沉淀一次会话中的教训、修复仓库以防止 Agent 重复犯错、修剪面向 Agent 的说明文字、编写聚焦的技能，以及在信任技能变更前测试它。

起步的规模可以比你以为的更小。第一天你不需要很多技能，甚至不需要这整个插件。平实地写 prompt，观察 agent 在哪里失败，等同一个失败出现第二次时，就加一个技能或一个检查。

## 用 `/automate-me` 生成你自己的 mode

```text
/automate-me
```

你不用费劲描述自己的风格，因为 [`/automate-me`](../../skills/automate-me/SKILL.md) 会直接从你的历史里把它读出来。它在当前工作区的近期会话记录里挖掘重复出现的偏好——你喜欢什么样的回复、怎么委派、怎么验证、怎么写代码、怎么写文字、怎么走流程——然后回过头来问你，哪些模式真的是你。它经 Cursor 内置的 `create-skill` 流程起草 `.cursor/skills/<your-name>-mode/SKILL.md`，用 [`/unslop`](../../skills/unslop/SKILL.md) 打磨草稿，再从 worktree 开出一个 PR，让你像评审任何其他变更一样去评审它。

每当你的习惯漂移（drift）了，就重新运行一次：

```text
/automate-me update my mode skill with everything since its last edit
```

更新模式只挖掘该技能上次变更之后的那段历史。它保留你没有反驳过的规则，修订那些有了新证据的规则，并且只为新出现的模式添加小节。

## 用 `/reflect` 沉淀一次会话的教训

在一个教会了你一些东西的任务刚结束之后，马上运行：

```text
/reflect that took way too long. capture what we learned so the next run doesn't repeat it.
```

[`/reflect`](../../skills/reflect/SKILL.md) 会读取会话记录，只保留能改变未来 Agent 工作方式的教训，并将提案分为 `Accepted`、`Rejected` 和 `Backlog`。任何技能变更前，它都会等待你的批准。只有会改变未来决策的提案才值得批准。一次罕见的会话只是轶事，不是规则。

## 用 `/correct` 修环境

当你一遍又一遍地为同一个错误去纠正 agent，这个修复就应该落进仓库里，而不是写进你的下一条 prompt。按稳固程度从高到低给各个选项排序：

1. 用架构或更好的数据结构，让这个错误不可能发生。
2. 用类型、或用一个错误信息直接写出修法的 lint 或 CI 检查，把它拦住。
3. 用一个测试抓住它。
4. 把它写成文档或 agent 规则。agent 跳过一条规则时什么都不会失败，所以它只能排在最后。

人工评审不在这份清单上。一个必须在每个 PR 上都抓住同一个错误的评审者，正是本技能要修掉的那个问题。[`/correct`](../../skills/correct/SKILL.md) 来干这个活：

```text
/correct agents keep calling the database client directly instead of going through the repository layer
```

它读近期的提交、回滚、评审评论，以及那些解释变通办法的评论，然后把错误归成一个个类。一个类发生两次就算数。它按每个类一个提交的节奏修掉出现得最频繁的那些类，取能奏效的最高层级，并证明每一个新检查在真实的既有错误上确实会失败。它还在 agent 指令文件里维护一张表，把每条规则与执行它的那个东西配成对，于是没有任何东西执行的规则就会作为重复项再次现身。回复逐类列出它的证据、所选的层级、以及更高的层级为什么行不通。

不带任何参数运行，它会自己从历史里找出这些错误类。`/reflect` 与 `/correct` 的分工是这样的：`/reflect` 从一次会话里改进技能；`/correct` 改动仓库本身，让一个错误类再也回不来。当修复涉及一个新边界时，配上 `/architect`。前文[「并行运行多个项目」](./07-overnight.md#并行运行多个项目)里的整仓库 prompt，就同时做了这两件事。

## 用 `/no-prose` 修剪面向 Agent 的说明文字

```text
/no-prose
```

[`/no-prose`](../../skills/no-prose/SKILL.md)会审计范围内缺少结构的面向 Agent 的 Markdown，包括 `AGENTS.md`、`CLAUDE.md`、`.cursor/rules/**`、`.cursor/skills/**` 和架构文档。它会将可由机制强制执行的主张编码为代码、类型、lint 或测试，并删除代码或现有检查已经强制执行的主张。如果仍有说明文字，它会依照 [Eval 剧本](../../skills/poteto-mode/playbooks/eval.md)进行三组盲测消融实验，并删除未达到预先登记精简门槛的文字。

`/correct` 与 `/no-prose` 分工不同：`/correct` 从反复出现的 Agent 错误出发，编码修复；`/no-prose` 自上而下审计现有文档、规则和技能，通过盲测消融删除不合格的说明文字。

## 创作一个聚焦的技能

当你已经想好要沉淀哪一个工作流时：

```text
/poteto-mode write a skill for verifying database migrations in this repo
```

写技能走[Authoring or modifying a skill 剧本](../../skills/poteto-mode/playbooks/authoring-a-skill.md)这条路：它经 Cursor 内置的 `create-skill` 路由，校验 frontmatter 与链接，并经 Opening a PR 剧本把成果交付出去。面向 agent 的文字比面向人的文字门槛更高，因为一句没用的句子，会变成某个未来 agent 会照着遵从的指令。让剧本替你把住这道门槛，而不是徒手写一个 `SKILL.md`。

两个特例各有自己的生成器。必须驱动你的应用并证明行为的技能是验证技能（verification skill），改用 [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) 与 [`/maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md)。用模型检验器（model checker）、证明或其他验证器检查代码某个性质的技能是形式化验证技能，改用 [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) 与 [`/maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md)。两类都见[「验证与交付」篇](./06-verify-and-ship.md#用形式化验证技能证明一个性质)。

## 用 `/technical-writing` 把文档写到标准

你发布的文字并不只有技能。文档、RFC、readme、PR 描述与提交信息，都算在内：

```text
/technical-writing review the readme changes
```

[`/technical-writing`](../../skills/technical-writing/SKILL.md) 应用的是一套分层标准。它的目标是让一个疲惫的工程师第一遍就能读懂的文字。它先选定这份文档的模式（是教程、操作指南、参考，还是解释），然后逐句工作：谁在做什么、每句只装一个想法、没有一句话能读出两种意思。用它来评审你或 agent 刚写完的东西，或者在你索要文档时预先点名它。

## 盲测一次技能变更

一次技能编辑会影响之后的每一个会话，所以要像对待一个实验一样去测试它。采用别人写好的技能也是同样的道理。在留下它之前，先确认它让你的 agent 在你自己的工作上变得更好。

```text
/poteto-mode run the eval playbook on this skill change. same task for both variants, candidates stay blind.
```

当一个技能反复落空、而你清楚它应该做什么时，就在同一个任务里改完就测：

```text
/poteto-mode update the review skill so it flags missing migrations, and eval the change.
```

预先要求 eval，能让这一次编辑保持诚实。从一次糟糕会话里写出的修复，很容易过拟合那一个会话；编辑积累多了，技能就会漂移。eval 赶在漂移交付出去之前把它抓住。

[Eval 剧本](../../skills/poteto-mode/playbooks/eval.md)围绕一种失败模式构建：观察者效应。一个知道自己正在被评估的 agent，行为会变得不一样。所以候选 agent 拿到的是一个看起来自然的任务、在净化过的目录里进行，文本里从不出现 "eval" 或 "candidate" 字样，候选之间也永远不知道彼此的存在。一个裁判以中性标签给所有输出打分；而链路追踪按每个候选实际读了哪些文件来评分，而不是按它自己的声称。

在接受裁决之前，自己把每一个输出都读一遍。当你与裁判意见相左时，先怀疑评分细则，再怀疑你自己的判断。

## 用 `/make-bot-ui` 搭一个 bot UI

有一个情境性的技能，面向 Grok Bot 的用户。[`/make-bot-ui`](../../skills/make-bot-ui/SKILL.md) 会造一个小页面，页面上的按钮经一个 webhook 例程唤醒 bot。比如你可以滑过一条评审队列，每一次滑动都让 bot 对那一项采取行动。你机器上的一个服务器持有 webhook 的 sender key，所以这个 key 永远到不了浏览器、也到不了 chat。该技能也覆盖把页面暴露在 Tailscale 上的做法。

**坑**：不要因为一个技能在任务进行中表现不佳，就在任务进行到一半时去编辑它。在它自己的 PR 里把它修好，让手头的任务继续往前走。缠在功能工作里一起交付出去的技能编辑，对评审不可见，事后也无法评估。

下一篇是[《配方与常见问题》](./10-recipes-and-pitfalls.md)。
