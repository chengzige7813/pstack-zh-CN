# 验证结果并创建 PR

> 源文件 13.2 KB，本篇最长。核心内容分两大块：其一，验证——第一条 prompt 就写明完成判据、`/benchmark-checklist` 七问审数字、用 `/create-verification-skill` 生成项目验证技能（Launch/Doctor/Drive/Evidence/Cleanup 五节 + 功能地图）并用 `/maintain-verification-skill` 每日保持诚实；其二，形式化验证——用 `/create-formal-verification-skill` 挑最强性质、选模型检验器或代码验证器、展示反例、交接界限与漂移维护（TLA+ 为默认），`/statechart` 把反例画成产品与设计看得懂的状态图；最后开 PR、Babysit 推到 merge-ready、Shipping 逐 PR 验证后落地整条堆叠。

"能编译"不是证据。prove-it-works 原则（principle-prove-it-works，证明它有效）要求 agent 在报告成功之前检查真实的制品（artifact，制品），而你的工作是让"真实的制品"变得可检查。本页覆盖：陈述完成判据、审查一个测量出的数字、为你的应用生成验证技能、对测试很少够得着的性质做形式化验证（formal verification）、开 PR，以及把它一路推进到合并。

验证是多数 agent 工作里最慢的一步，因为它通常是那个要等人类（the human）的一步。让 agent 自己能做验证，你就不再是瓶颈。跳过它，跑再多 agent 也只是堆出更多没人检查、等你评审的活。

图示：一架原型飞机飞一条真实的测试航线，她手持秒表计时，机器人负责拍摄并逐项核对检查清单；终端读出 verify: pass, evidence: captured。

### 开头就说清完成判据

把"做完"是什么意思放进第一条 prompt，用什么措辞都行：

```text
/poteto-mode add json output to this command. text output stays byte-identical, the json parses, both run against the sample project. show me the evidence.
```

现在 agent 手上有三个可以运行的检查，而不是一种要伺候的情绪。回复回来时，它应该带着确切的命令和输出。某个检查跑不了时，好的回复会说"结果不确定（inconclusive）"。自信却没有证据的回复，是一个危险信号。

让检查去匹配变更：

- CLI 变更，就跑真实命令。
- UI 变更，就在跑起来的应用里走一遍被改的流程。必须与参考图逐像素一致时，[Visual parity 剧本](../../skills/poteto-mode/playbooks/visual-parity.md)把截图和冻结的基线做图像 diff，而不是用眼睛评。
- 解析器或迁移，就回放一份存好的输入。
- perf 变更，就对比前后的 profile。
- 存储变更，就把写进去的值读回来。

要那种你自己能翻看检查的证明制品：先失败后通过的测试、一段前后对比的视频、trace、截图。修复已经合并进主干的，就在 main 上把同一个检查再要一遍。制品胜过一段头头是道的解释，因为你可以拿它去质问，而不必重放整场运行。

对一个小 diff 你又信不过时，[`/blast-radius`](../../skills/blast-radius/SKILL.md) 会找出它可能在别处弄坏什么。它找到那个让变更变得安全的唯一事实，并用运行代码来证明那个事实，而不是靠论证。

### 用 `/benchmark-checklist` 审查一个测量出的数字

前后对比的数字，是最容易在无意间搞错的证据。一侧热了缓存、一侧是 debug 构建、或者被测的工作根本没跑进计时区间——任何一条都能造出一个像模像样的加速。在报告一个数字或依据它行动之前，输入：

```text
/benchmark-checklist vet the export speedup before it goes in the pr
```

[`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) 问七个问题，每个都要一次运行的证据：

1. 限制这个数字的是什么，为什么不是双倍？
2. 每一侧是否都按生产环境的调优状态跑的？
3. 结果有没有突破物理上限，比如磁盘带宽或核数？
4. 有没有出错或输出错误结果？
5. 换着跑能不能复现，有中位数和区间吗？
6. 端到端有没有影响，在用户等待的那条路径上？
7. 被测的工作真的发生在计时区间里吗？

结论以更快、更慢、无可测量差异、或不确定（inconclusive）返回，附运行次数、区间和限制因素。它说不出限制因素、或有一侧没按调优状态跑时，结论就是不确定。`/poteto-mode` 已经在 Perf issue 与 Hillclimb 剧本内部跑这份清单，所以清单之外的测量归你自己输入这条命令，别人的数字好得不像话时也一样。它是 explain-the-number 原则的工作形态。

### 创建项目验证技能

上面 UI 那条背后藏着一个真实前提：agent 需要一套脚本化的方式来驱动你的应用。项目里已经有，很好。没有，就运行：

```text
/create-verification-skill
```

[`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) 访谈的是仓库，不是你。它自己弄清楚：用户会碰什么、应用在本地怎么启动、什么东西能驱动（drive，操作被测应用）它（有现成的 harness 优先，否则是浏览器加 CDP、PTY、或纯 HTTP）、什么证据能证明行为、以及两个实例能不能并排跑。只有代码答不上的问题，才会拿来问你。

它写出 `.cursor/skills/verify-<app>/`：一份面向 agent 的说明，带精确的 Launch、Doctor、Drive、Evidence、Cleanup 五节；一节 Helpers 装它附带的所有脚本；还有一个 `features/` 下的功能地图（feature map），索引这个应用做什么、以及什么结果证明每个功能有效。该技能自带一份可直接照抄的功能地图示例（feature-map-example），一个 README 索引加每个功能一个文件，使用规定的四个 H2。在交付之前，生成器会把技能端到端实跑证明一遍：启动、doctor 检查、驱动一个功能、捕获证据、清理，然后确认证据在清理之后还活着。那次证明失败，输出就不要用。

从那一刻起，"在应用里验证一遍"就是任何 agent 都能执行的步骤——在这个仓库里，不需要任何开场对齐。想要证明以特定形式交付时，在 prompt 里点名它：

```text
/poteto-mode build the bulk-archive action. use /verify-<app> to verify your changes and show me a video and screenshots as proof.
```

```text
/poteto-mode repro this with /verify-<app>. if it repros on main, fix it and show me a video as proof.
```

验证技能一旦可用，[`/swarm`](../../skills/swarm/SKILL.md) 就能按功能地图条目把一轮全量验证拆开、再汇总结果。一群验证者还能在大样本上确认一项 perf 收益，或在 PR 交付之前对应用做模糊测试找回归。

把验证技能当基础设施，不是一次性工具。提交它，让团队里每个人、每个 agent 都用同一种方式驱动应用。然后 build the lever（造杠杆，principle-build-the-lever 原则）。当 agent 们不断写一次性脚本去点应用时，要一个小型控制 CLI，让技能改为调用它。agent 少花 token，每次运行变得可重复。一个 agent 用得顺手的 CLI 有这些特征：

- 少数几条可组合的命令，每条都干真活，而不是一大堆薄命令。
- 任何破坏性操作都带 `--dry-run` 选项。
- 子命令把功能逐步揭示出来，而不是一次性全端上来。
- 错误信息说的是"接下来该怎么做"。
- 内容丰富的 `--help` 文本。
- 机器可读的输出，比如 JSON。

顺手把开发环境也做成可重复的：种子数据、测试用户、以及一条每次都能以同样方式把环境拉起来的命令。

### 让验证技能保持诚实

应用会变，功能地图会过时。下面这条至少每天跑一次，最好挂进定时 automation，免得要靠谁记着：

```text
/maintain-verification-skill
```

[`/maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md) 审计生成的技能：每个功能并行一个只读的源码读取器，然后一轮 live pass 把每个已映射的功能都驱动一遍。它的结局恰好是三种之一。`clean` 意味着覆盖完整、没有要交付的东西。`changed` 意味着一个 PR 的已证明修正，全部圈在验证技能自己的目录之内。`blocked` 会点名阻塞者。它从不编辑产品代码。live pass 抓到产品回归时，它报告这个回归，而不是用一次文档改动把它盖过去。

### 用形式化验证技能证明一个性质

验证技能证明的是你驱动的那些路径。有些 bug 住在没人驱动的路径上：两个重叠的重试、一把在写入中途过期的锁、一个乱序到达的状态变更。测试很少够得着这些用例。对这类 bug 代价高昂的代码，就运行：

```text
/create-formal-verification-skill
```

[`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) 从代码里挑目标：代码做出的一个承诺，破坏它会伤到用户、且测试很少够得着破坏它的那个用例。它挑最强的目标，不是最容易验证的目标。想从某个区域或某个 bug 起步，就点名：

```text
/create-formal-verification-skill the job lease and retry logic. a job must never run twice at once.
```

问题挑工具。"事件能不能以坏的顺序发生"适合模型检验器（model checker）跑在设计的一个小模型上，任何语言里 TLA+ 都是这项的默认选择。"代码对每个输入是否表现正确"适合跑在代码本身上的验证器。你的语言没有可用的验证器时，agent 会直说，并用生成的输入测试真实代码，而不是给函数造一个手写模型。一个必须在任意规模下都成立的性质，可能需要一条证明。agent 会告诉你它选了哪个工具、为什么。

它验证一个性质，并在代码的一个被弄坏的变体上展示这个性质失败——因为你从没见过它失败的检查，证明不了任何东西。当前代码本来就破坏该性质时，你拿到反例（counterexample）与反例路径（counterexample trace）：一串用你代码的术语写成的短步骤。性质保持原样陈述，所以发现就是发现（findings stay findings，不得弱化）。产品代码不变，除非你开口要。

它会写一个项目本地技能，告诉下一个 agent：一次变更是否触及被验证的代码、怎么用一条命令跑检查、怎么区分真实 bug 和建模错误。交付之前，生成器会照着这个技能，对一个故意破坏该性质的临时变更跑一遍，检查必须抓住它。交接说明（handoff）里写清：验证了什么、用什么工具与界限（bounds）、检查发现了什么、以及它不覆盖什么。一次通过覆盖的是模型或界限，不是整个系统。

该技能还记录每条检查覆盖哪段代码、以及检查最后一次与它匹配时的 commit。绕过该技能的合并与重构，会让检查继续在一段早已消失的代码的描述上通过。这类操作之后，跑 [`/maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md)。它从代码出发更新验证、重跑、展示每条更新后的检查仍然会失败，并告诉你每个失败究竟是验证的漂移（drift），还是代码里的 bug。

### 把行为画成状态图

模型术语里的反例能说服你。拥有这个行为的产品经理或设计师，需要用他们的术语看见它。运行：

```text
/statechart what the user sees when they edit a note offline
```

[`/statechart`](../../skills/statechart/SKILL.md) 从一个 TLA+ 模型生成一张"用户所见"的 Mermaid 状态图（statechart），所以图和被检验的模型不会漂移成两张皮。读者的规则（"你离线时永远不会看见 Synced"）变成不变式（invariant）。图上标出每个破坏规则的 State，报告用读者的话给出到达它的最短路径。交接之前，agent 会在真实代码里复现每条 bug 路径，所以建模错误不会伪装成 bug 到达读者。

### 开 PR

```text
/poteto-mode open the pr. small ordered commits, evidence in the description.
```

[Opening a PR 剧本](../../skills/poteto-mode/playbooks/opening-a-pr.md)在 worktree 里工作，把工作 rebase 成小的有序 commit，清理 diff，把文字做去 slop 处理，然后交回 PR 链接。五个窄 PR 胜过一个肥 PR，堆叠（stack）起来的后续项胜过一条越滚越长的分支。

### 用 Babysit 把 PR 推到可合并

一个开着的 PR 会立刻开始积攒阻塞：检查挂了、评审者留言了、trunk 又动了。把这摊搅动交给 [Babysit 剧本](../../skills/poteto-mode/playbooks/babysit.md)：

```text
/poteto-mode babysit this pr. get it green.
```

Babysit 盯着 PR，GitHub 或 Origin CLI 可用时用它自带的 watcher，并按顺序处理阻塞：先冲突，再评审线程，再 CI。所有已知修复批量成一次 push，让检查重启一次，而不是每修一个重启一次。评论分诊是怀疑式的，因为人类和 bot 会把真问题和噪音投进同一张列表。真实的发现配一个修复，噪音则带着反证在线程上驳回。你只想要个状态时，就问得小一点，Babysit 直接作答、不启动循环：

```text
/poteto-mode check on pr 123. anything outstanding?
```

Babysit 停在 merge-ready。它从不合并，哪怕全绿，因为合并是另一个决定。

### 用 Shipping 把堆叠落地

绿不等于安全。准备好落地时，明说：

```text
/poteto-mode land the stack.
```

[Shipping 剧本](../../skills/poteto-mode/playbooks/shipping.md)在武装任何东西之前，逐个独立验证每个 PR。每个 PR 一个全新的 agent 现场证明行为，而且裁决一个变更的 agent 绝不是写它的那个。然后 Shipping 只从底部落地连续已验证的那一段，默认走 GitHub、Origin CLI 可用时走 Origin，一次一个 PR，并报告第一个打破链条的 PR。一个已验证的 PR 压在未验证的 PR 之上时要等，因为现在合并它会把那段空档拽到脚底下。

下一篇：[睡觉时干活](07-overnight.md)（07-overnight.md，见第 3 篇译文）。

---

术语与译法基准见[翻译术语表](../../TRANSLATION-GLOSSARY.md)。
