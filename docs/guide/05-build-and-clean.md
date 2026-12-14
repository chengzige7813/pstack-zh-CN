# 构建变更并清理 diff

> 源文件 5.7 KB。核心内容：四类构建 prompt 的模板（bug 说症状要 repro、feature 说行为与不许变的、refactor 先钉行为、perf 说测量不说印象），配 Hillclimb 持续爬坡、Runtime/Trace forensics 只要诊断；`/tdd` 失败测试先行、typescript-best-practices 按名加载；`/deslop` 清代码、`/unslop` 清文字、`/no-comments` 派 Comment Sicko 剥注释，以及"清理不是可选抛光"的坑。

构建类剧本共享同一条纪律。说你观察到了什么，让剧本去向证据索要。本页先讲每个常见构建任务的 prompt 该放什么，再讲让 diff 保持可评审的清理习惯。

### 把你知道的喂给每个构建剧本

缺陷（bug）prompt 陈述症状，并要求先复现（repro，复现）：

```text
/poteto-mode this command emits two records after a retry. repro first, then fix and verify.
```

新功能（feature）prompt 陈述行为，以及什么不许变：

```text
/poteto-mode add a --json flag. text output stays byte-identical. verify both forms.
```

重构（refactoring）prompt 在结构移动之前先钉住行为：

```text
/poteto-mode move parsing into one module, zero behavior change. record the current output first and prove it's unchanged after.
```

性能（perf）prompt 陈述测量，而不是陈述印象：

```text
/poteto-mode startup takes 1.8s on this fixture. trace it, fix the measured cause, show me before and after.
```

每一条都会路由到各自的剧本（[Bug fix](../../skills/poteto-mode/playbooks/bug-fix.md)、[Feature](../../skills/poteto-mode/playbooks/feature.md)、[Refactoring](../../skills/poteto-mode/playbooks/refactoring.md)、[Perf issue](../../skills/poteto-mode/playbooks/perf-issue.md)），而剧本会补上你没有打出来的那些步骤：先复现再修复、先给数据形态命名再实现、先钉住行为再动结构、先剖析再优化。

要对一个数字做持续改进，有 [Hillclimb 剧本](../../skills/poteto-mode/playbooks/hillclimb.md)（爬坡）。给它指标、目标和一个尝试次数下限，它以一套冻结的测量装置（harness，宿主环境）一次循环一条假设。它保留有效的胜利，回退其余一切。

两个 perf 剧本都会对各自的数字跑 [`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md)。Perf issue 审查基线及其后的每一个数字；Hillclimb 在冻结装置之前先审查装置。什么时候需要你自己输入这条命令，见[验证与交付](06-verify-and-ship.md)中"用 `/benchmark-checklist` 审查一个测量出的数字"一节。

有时候你要的是原因，先于任何修复。对一个活体症状——泄漏、空闲 CPU 空转、视觉毛刺——[Runtime forensics 剧本](../../skills/poteto-mode/playbooks/runtime-forensics.md)给运行中的进程装仪表。对一份你已经捕获的 profile，[Trace forensics 剧本](../../skills/poteto-mode/playbooks/trace-forensics.md)读制品、把热帧映射回源码。两者都返回诊断，不返回修复：

```text
/poteto-mode here's a cpuprofile from the slow startup. tell me where the time goes and which source lines own it. no fix yet.
```

### 用 `/tdd` 先写失败的测试

当一个缺陷有廉价的本地测试路径时，整条 prompt 可以只有两个词：

```text
/tdd implement
```

在上下文里，这就够了。tdd 技能先写出以预期理由失败的最小测试，然后写修复，然后重跑那个测试。如果一个测试需要大范围的宿主环境（harness）搭建或脆弱的 mock（模拟对象），该技能会直说，并改用最接近的可执行检查来代替。真实命令是更强的证据时，不要硬塞一个测试。

### 按名字加载 TypeScript 规则

typescript-best-practices 技能把类型系统原则变成具体规则：可辨识联合（discriminated unions）、边界处用 `unknown`、变体穷尽、由 schema 派生类型。它不会自己加载，所以任务触及 `.ts` 或 `.tsx` 文件时，输入 `/typescript-best-practices`。

### 提交之前先清理

[Opening a PR 剧本](../../skills/poteto-mode/playbooks/opening-a-pr.md)在每次 commit 之前对 diff 跑 `/deslop`，并对 PR 描述与 commit 正文应用 `/unslop` 技能。`/deslop` 随 `cursor-team-kit` 插件发布，不在 pstack 里。你没有它时，就用平实的话要同样的结果：删掉叙述性注释、没有依据的守卫（guard）、死掉的兼容路径、和不相关的改动。

对文字（prose），`/unslop` 收一个目标和你的任何附加规则：

```text
/unslop the readme changes, no emdashes
```

你会发展出自己的简写。像 `unslop that, tighten it` 这种短 prompt，该技能读起意图来毫无压力。

### 用 `/no-comments` 剥掉注释

注释需要单独一轮清理，而且不能由写下它们的那个 agent 来做。作者维护自己注释的方式，就像你维护你自己的一样。所以评审之前，把它们交给一双新眼睛：

```text
/no-comments the diff
```

`/no-comments` 技能派出 Comment Sicko（保留不译），一个只读评审者，持有一份很短的保留清单：许可证头、公共 API 上的文档注释、解释代码解释不了之事的链接、由你无法重塑的外部依赖所强制的行为。其余全走。为你自己代码里的意外做解释，换不来这种宽免：那条注释会以重构标记的形式回来，而 `/no-comments` 在根因处修掉它接受的标记。当一条注释主张一个约束——"do not remove"——该技能会提议把这个主张编码成一个类型、一个测试或一条 lint。无论走哪条路，注释都会被移出来。

分工值得记清楚：`/deslop` 把 slop（AI 生成的低质冗余内容）从代码里清出去，`/unslop` 把它从文字里清出去，`/no-comments` 把注释交给一个没写过它们的评审者。

**坑**：清理不是可选的抛光。一份带叙述性注释和防御性死代码的 diff，在评审者眼里就是没写完，而多余的代码正是下一个 bug 藏身的地方。diff 摸起来发虚，就在 commit 之前说 `deslop it`，别等评审来点名。

下一篇：[验证与交付](06-verify-and-ship.md)。

---
