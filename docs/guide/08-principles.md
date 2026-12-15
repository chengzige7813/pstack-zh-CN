# 用原则名称引导工作

pstack 自带 24 条原则，每条原则都是一个独立的技能。`/poteto-mode` 在每一个多步骤任务开始时读取它们的索引，应用这轮任务触发的那些原则，并在回复里逐条点名被应用的原则，连同它所改变了的那个决策。

你不"调用"原则。你用它们的名字来给工作转向。每个名字都指向一条 agent 已经读过的完整规则，所以短短一个短语就能让工作改道，比一整段指令更精确。

## 实战中的转向

设想 agent 正要往三个已有的适配器旁边再拴上第四个：

```text
use subtract before you add. delete the obsolete adapters first, then design what's left.
```

再设想它因为构建通过就宣称任务成功：

```text
apply prove it works. run the real import flow and show me the written records.
```

还设想两个并行进行的尝试正要往同一个分支上写：

```text
separate before serializing shared state. give each attempt its own worktree, no locks.
```

每个短语都能奏效，因为它背后的规则是具体的。agent 仍然必须在回复里说明，这条规则改变了哪个具体的决策。一条背后没有任何决策的原则引用，意味着 agent 只是点了规则的名，却没有真正应用它。

## 24 条，简版

核心组原则决定要建多少、以及什么时候该回头重新思考设计：

- [Laziness Protocol（懒惰协议）](../../skills/principle-laziness-protocol/SKILL.md)偏向删除，以及能解决问题的那个最小变更。
- [Foundational Thinking（根基思考）](../../skills/principle-foundational-thinking/SKILL.md)在写逻辑之前，先选定核心的数据结构。
- [Redesign from First Principles（第一性重设计）](../../skills/principle-redesign-from-first-principles/SKILL.md)接入一个新需求时，把它当作从项目第一天起就已经存在那里。
- [Attack the Premise（攻击前提）](../../skills/principle-attack-the-premise/SKILL.md)把两个以上失败修复所共享的那个前提写下来，在下一次修复之前直接检验它。
- [Subtract Before You Add（先减后加）](../../skills/principle-subtract-before-you-add/SKILL.md)在它上面开始构建之前，先移除死重（dead weight）。
- [Minimize Reader Load（最小化读者负荷）](../../skills/principle-minimize-reader-load/SKILL.md)收掉读者必须记在脑子里的那些间接层与隐藏状态。
- [Outcome-Oriented Execution（结果导向执行）](../../skills/principle-outcome-oriented-execution/SKILL.md)让重写向目标架构收敛，而不是保住一次性的兼容状态。
- [Experience First（体验优先）](../../skills/principle-experience-first/SKILL.md)当用户的结果与实现便利发生冲突时，选用户的结果。
- [Exhaust the Design Space（穷尽设计空间）](../../skills/principle-exhaust-the-design-space/SKILL.md)没有先例可循时，造两三个相互竞争的原型。
- [Build the Lever（造杠杆）](../../skills/principle-build-the-lever/SKILL.md)造那个能完成这项工作或证明结果的脚本，让评审者可以重新运行。agent 反复手工做同一件事时，让它写下自己希望已有的工具或技能。如果脚本能以相同方式完成某个步骤，就用脚本完成，把 agent 留给需要判断的工作。

架构组原则决定状态、校验与兼容各自住在哪里：

- [Model the Domain（为领域建模）](../../skills/principle-model-the-domain/SKILL.md)把重复出现的规则编码进一个结构，而不是散落各处的条件判断。
- [Boundary Discipline（边界纪律）](../../skills/principle-boundary-discipline/SKILL.md)在边界校验，信任内部类型。
- [Type System Discipline（类型系统纪律）](../../skills/principle-type-system-discipline/SKILL.md)让非法状态不可表示。
- [Make Operations Idempotent（让操作幂等）](../../skills/principle-make-operations-idempotent/SKILL.md)无论运行多少次，都让重试收敛到同一个终态。
- [Migrate Callers Then Delete Legacy APIs（先迁移调用方再删旧 API）](../../skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)迁移调用方与删除旧 API 在同一波里完成。
- [Separate Before Serializing Shared State（先分离再串行化共享状态）](../../skills/principle-separate-before-serializing-shared-state/SKILL.md)先消除共享本身，然后再添加协调机制。

验证组原则定义什么东西算作证明：

- [Prove It Works（证明它有效）](../../skills/principle-prove-it-works/SKILL.md)验证的是真实制品本身，而不是代理指标。
- [Fix Root Causes（修根因）](../../skills/principle-fix-root-causes/SKILL.md)在改任何代码之前先复现，并一路追到原因。
- [Sequence Work into Verifiable Units（串成可验证单元）](../../skills/principle-sequence-verifiable-units/SKILL.md)每个小单元以一次检查收尾，然后才开始下一个。
- [Test Behavior, Not Implementation（测行为不测实现）](../../skills/principle-test-behavior-not-implementation/SKILL.md)断言代码的使用者能观测到的东西，于是行为坏了测试就失败，只改内部实现测试仍然通过。
- [Explain the Number（解释那个数字）](../../skills/principle-explain-the-number/SKILL.md)在任何人信任或汇报一个测出来的数字之前，点名是什么在限制它，并排除它测的其实是别的东西。[`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) 把它变成七个要用真实运行来回答的问题。

委派组原则让并行的多人工作保持理智：

- [Guard the Context Window（守住上下文窗口）](../../skills/principle-guard-the-context-window/SKILL.md)把批量阅读路由给子智能体，把发现（findings）留在主 chat。
- [Never Block on the Human（绝不停下来等人类）](../../skills/principle-never-block-on-the-human/SKILL.md)可逆的工作直接推进，做完之后再呈现结果。

最后还有一条元原则：

- [Encode Lessons in Structure（把教训编码进结构）](../../skills/principle-encode-lessons-in-structure/SKILL.md)把你已经重复说过两次的建议变成一个 lint、检查或脚本。[`/correct`](../../skills/correct/SKILL.md) 对整个仓库应用它，见《定制 pstack》中的[“用 `/correct` 修环境”](./09-make-it-yours.md#用-correct-修环境)。

不要去背这份清单。现在扫一眼就行，之后当你抓到 agent 正在做这里某个名字本可以阻止的事时，再回来查。这套词汇就是这样一点点记住的。

下一篇：[把它变成你的](./09-make-it-yours.md)。
