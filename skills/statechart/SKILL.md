---
name: statechart
description: 检查 TLA+ 模型或 Lean 4 证明，并将其绘制成 Mermaid 图。TLA+ 报告包含最短 bug 路径；Lean 4 报告包含通俗的引理图、证明树、缺口、失败步骤、原生代码和自定义公理。用于 `/statechart`。
disable-model-invocation: true
---

# Statechart

用操作者理解的语言，绘制 TLA+ 系统的状态迁移，或说明 Lean 4 证明的工作方式。

## 运行

`scripts/statechart` 使用 Node 22.18 至 22.x、Node 23.6 或更高版本、Bun 1.1.5 或更高版本，或 Deno 2.0 或更高版本运行 `scripts/statechart.ts`。在原生 Windows 上，使用 Node 22.18 至 22.x 或 Node 23.6 或更高版本运行 `node --disable-warning=ExperimentalWarning <skill dir>/scripts/statechart.ts`。第一个位置参数用于选择 TLA+ 或 Lean 4 模式。两种模式的 `--out DIR` 都必须指向一个新建或空目录。

### TLA+ 模型

在仓库外的临时目录中编写 TLA+ 规格及其配置，然后运行：

```sh
<skill dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
```

首次运行 TLA+ 模式时会通过 mise 安装 TLC 和 Java，需要网络连接。`--tactics` 仅用于 `.lean` 文件；用于 `.tla` 输入时以状态码 2 退出。

### Lean 4 证明

针对固定使用 Lean `v4.34.1` 的 `.lean` 文件运行；也可以针对没有 `lean-toolchain` 文件的独立 `.lean` 文件运行：

```sh
<skill dir>/scripts/statechart FILE.lean THEOREM [--view FILE] [--tactics] [--out DIR]
```

- `THEOREM` 接受完整声明名，或 `FILE.lean` 中唯一的点分后缀。不安全声明和非定理定义会以状态码 2 退出。
- 将 `--out` 指向仓库外的临时目录，避免图表留在工作树中。不指定 `--out` 时，输出写入 `FILE.lean` 旁的 `<short-theorem>-proof` 目录。
- `--view FILE` 将通俗语言视图模块应用于 `lemmas.mmd` 和 `proof.mmd`。
- `--tactics` 会在 `proof.mmd` 的方框中显示原始 Lean tactic 行。
- `--config` 仅用于 TLA+ 规格；用于 `.lean` 输入时以状态码 2 退出。
- 工具链查找顺序为：`LEAN_SYSROOT`；从包根目录的 `PATH` 查找 `lean` 和 `lake`；最后通过 mise 固定安装 `v4.34.1` 的 `http:lean`。每个解析到的二进制都必须报告 `v4.34.1`。其他固定版本或实际版本都会导致状态码 2。
- 对 Lake 包运行时会就地调用 `lake setup-file`。该命令会写入被 git 忽略的 `.lake/` 目录；若包没有 `lake-manifest.json`，还可能创建该文件。先将 Lake 包复制到临时目录，避免 `.lake/` 留在工作树中。

## TLA+ 工作流程

### 编写规格

- 将操作者认可的每条规则写为一个 `INVARIANT`。规则可以检查屏幕、结果、存储值或消息。为规则添加所需变量，不要为了让规则成立而削弱它。
- 将 `Next` 写成多个 action 的析取，例如 `YouPressPlay \/ YouPressStop`。否则 TLC 会把每一步都命名为 `Next`。
- 没有出步的状态会违反 `NoDeadlock`，即使它是有效的终态。如果某个 `INVARIANT` 或 `PROPERTY` 已使用 `NoDeadlock` 这个名字，规则就命名为 `CHECK_DEADLOCK`。在 `Next` 中添加一个只在终态成立且不改变任何内容的 action，例如 `Done == phase \in {"paid", "failed"} /\ UNCHANGED vars`，并在 `step()` 中为它添加标签。

### 选择 TLA+ 图表

在 `--view FILE` 模块中指定操作者看到的状态标签、箭头标签、阶段、颜色和标题。模块导出的 `state(vars)` 决定图表形式：

- 返回字符串时绘制扁平图表：`export const state = (v) => (v.paid ? "Paid" : "Paying");`
- 返回数组时绘制父子状态：`export const state = (v) => v.main.split(".");`
- 返回对象时，每个键对应一个并行区域：`export const state = (v) => ({ Playback: v.playback, Volume: v.volume });`

状态标签应描述操作者看到或关心的内容，例如 “Paying” 或 “Lease held, write pending”，不要使用变量名。在 `vars` 中，TLA+ 序列是一个从 1 开始编号键的对象，因此 `v.pc[1]` 对应 `pc[1]`。集合是数组。

导出 `step(action, from, to)`，根据 TLC action 名和前后 `vars` 为箭头添加标签。标签应描述操作者看到的变化，例如 “you press play” 或 “the connect fails”，不要使用代码或 TLA+ action 名。两个 action 产生相同图表迁移时，使用相同标签，让它们共用一条箭头。

某个步骤只有满足条件才能发生时，在标签末尾用方括号补充操作者能理解的条件，例如 `you press play [while the file loads]`。并行区域图表中，不要为其他区域添加方括号条件。命令会自动添加其他区域的条件，例如 `[when Offline]`；自定义方括号会覆盖这些条件。若某个未显示的值决定了目标状态，在标签中写明结果，例如 “the roster read fails”。

视图还可以导出以下三个可选属性：

- `group(vars)` 返回阶段名。模型状态分属不同 group 的图表状态不会着色。
- `colors` 将每个 group 名映射为 `blue`、`orange`、`purple`、`yellow`、`teal`、`tan` 或 `pink`。
- `title` 设置图表标题。

让 `state()`、`group()` 和 `step()` 只依赖各自参数。命令对每个模型状态最多调用一次 `state()` 和 `group()`，对每个步骤最多调用一次 `step()`，并在图表和 `report.md` 中复用结果。

图表会省略停留在同一状态标签内的步骤。操作者必须看到这类步骤时，应拆分状态标签。

尽量将箭头控制在 20 条以内。先合并 `state()` 中行为相似的标签，并删除操作者不需要的细节，例如返回值不会改变任何内容的进行中调用。保留 bug 路径上的每个状态和每个标记。不要把 `breaks` 状态改成 `mayBreak`，也不要合并违反不同规则的状态。如果图表仍然过于复杂，可让 `step()` 对不需要的步骤返回 `null`，例如通用重置或重复箭头。隐藏步骤时遵守以下四条规则：

- 从起始状态出发，仍须能通过箭头到达每个图表状态。
- 模型中存在出步的每个图表状态，至少保留一条出箭头。
- 同一条箭头上的步骤必须全部隐藏或全部保留，否则会缩小该箭头的适用条件。
- 在交接内容中列出隐藏的步骤。

### 阅读 TLA+ 报告

- 当某个图表状态背后的所有模型状态都违反规则时，该状态标记为 `breaks`；只有部分模型状态违反规则时，标记为 `mayBreak`。图例会列出每个标记对应的违规规则；多个规则可共用一个标记，因此要在交接内容中说明每个状态违反的规则。在并行区域图表中，当某个状态参与的每种区域状态组合都可能违反规则时，该状态会得到标记。若某种组合可能违反规则，但其中没有任何状态单独带标记，则该组合里的每个状态都会得到标记。
- TLC 会继续探索已违反规则的状态，因此图表也会包含 bug 发生后的状态；没有上界的模型可能无限运行。使用较小的常量，或添加 `CONSTRAINT`。
- 使用 `VIEW` 或 `SYMMETRY` 时，TLC 会把等价状态折叠为一个代表状态。箭头可能指向该代表状态，而不是步骤实际到达的状态；`report.md` 会说明这种情况。
- TLC 会检查越过 `CONSTRAINT` 或 `ACTION_CONSTRAINT` 的状态是否违反规则，但不会继续探索这些状态，也不会检查它们是否死锁。只有当最短 bug 路径在此类越界状态结束时，图表才会绘制该状态，`report.md` 会给出路径。TLC 也会检查被 `ACTION_CONSTRAINT` 排除的步骤之后的规则，即使后续状态能通过另一条路径到达。只有当最短 bug 路径以这类步骤结束时，图表才会绘制该步骤。
- 命令按原配置使用一个 worker 运行 TLC。某条规则被违反时，命令会移除该规则并重新运行 TLC，直到没有规则被违反。第一次违反后，后续运行最多检查 100,000 个不同状态。若再次运行达到此上限或因错误停止，`report.md` 会在 “Rules not checked” 下列出跳过的规则，图表不会为它们标记。这些规则可能成立，也可能被违反。若要检查它们，从配置中移除已违反的规则，或缩小模型。由于上限模块会改变 TLC 的变量顺序，重新运行 `PROPERTY` 时可能得到不同的反例。
- `tlc.out` 保存 TLC 按原配置运行时的输出。若图表省略了某条被违反规则的 bug 路径，`tlc-RULE.out` 保存找到该路径那次运行的输出。当 Java 使用 `-XX:+UseParallelGC` 且 TLC 重复输出第一条警告时，`tlc.out` 只记录一次，因为 TLC 会从 `-tool` 输出中省略重复警告。

## Lean 4 工作流程

单次运行会对 `FILE.lean` 进行一次 elaboration，并在 `--out` 中最多写入四个文件：

- `lemmas.mmd` 绘制定理依赖关系的 `flowchart TD`，最多 60 个节点。每个引理先显示 docstring 摘要（按单词或分句边界截断），再显示短名称；图例注明“箭头表示使用关系”。实线边仅跨越编译器辅助节点，点线 `via def` 边会跨越用户定义、opaque 或 inductive。粗边追踪最短的未证明路径。
- `proof.mmd` 在定理包含 tactic 步骤时绘制证明树 `flowchart TD`，最多 40 个方框。方框省略类型与绑定变量前缀，并从嵌套分支中删除重复的父级前缀（例如 `mp.`）。它会将标准 Lean case 标签 `mp`、`mpr`、`inl`、`inr`、`zero`、`succ`、`nil`、`cons`、`true` 和 `false` 翻译成通俗语言。不使用 `--tactics` 时，方框不显示原始 tactic 脚本，而是显示主张、新增局部假设、调用的引理及结果：`Proven`、`Unproven gap (sorry)`、`Failing step`、`Open goal` 或 `Depends on unproven gap`。
- `report.md` 列出审计结论、最短未证明路径、完整公理列表、未截断的假设、目标、每个方框的 tactic 脚本、引理声明，以及限定在目标定理范围内的 Lean 诊断。
- `facts.json` 保存由 `scripts/lean/Extract.lean` 生成的 `format: 1` JSON。

### 编写 Lean 4 视图

在 `--view FILE` 模块中编写通俗的标题、主张摘要、分组名和分支说明：

- `title` 是字符串，或 `{ lemmas?: string, proof?: string }`。
- `lemma(info)` 返回通俗字符串、`{ label, group?, hide? }`、用于隐藏干净的支持引理的 `null`，或 `undefined`。
- `group(info)` 返回用于替换原始模块名的通俗子图标题、`null` 或 `undefined`。
- `branch(info)` 为证明树节点返回通俗字符串或 `{ label, detail? }`。`info` 包含 `"root"`、`"root.0"` 等稳定的 `id`，以及 `goal`、`newHyps`、`tactics`、`lemmas`、`status`、`caseTag`、`rawCaseTag`、`depth`、`isRoot`、`isLeaf` 和 `times`。当 `times > 1` 折叠了目标不同的分支时，`info.goal` 为空字符串，`info.newHyps` 为空。
- `caseLabel(tag, info)` 为分支拆分返回通俗的边标签，或返回 `undefined`。

编译器强制执行以下三条可靠性规则：

- 视图不能隐藏目标定理、包含 `sorry` 或失败步骤的节点、自定义公理、原生计算节点，或依赖未证明缺口或公理的引理。视图试图隐藏这些内容时，命令以状态码 2 退出。
- 视图不能更改可信类别，也不能把未证明的分支改成绿色。状态类别、红色或琥珀色形状、粗边和可信标记始终来自 Lean 事实。
- 视图隐藏干净的支持引理时，编译器会跨越该引理连接传递依赖边，保留所有公理以确保 `checkAxioms` 仍与 `Lean.collectAxioms` 一致，并在图例和 `report.md` 中记录隐藏数量。

### 退出码与信任边界

- 退出码 `0` 表示证明已闭合，且最多使用 `propext`、`Classical.choice` 和 `Quot.sound`。
- 退出码 `1` 表示审计发现问题：`sorry`、目标定理中的失败步骤、开放目标、未检查的原生代码（如 `native_decide` 或 `Lean.ofReduceBool`），或自定义公理。
- 退出码 `2` 表示参数无效、`--view` 导出错误或违反可靠性规则、Lean 固定版本不受支持、文件含 `module` 头、定理缺失或不唯一，或 `checkAxioms` / `checkTree` 不变式失败。
- 退出码 `130` 或 `143` 表示运行被 `SIGINT` 或 `SIGTERM` 中止、工作进程组已终止，且没有写入任何内容。

Tactic 提取会 elaboration 包内代码。因此 Lean 图表用于解释证明，不能替代独立构建或公理验证门禁。

## 展示图表

TLA+ 使用 `chart.mmd`；Lean 4 先展示 `lemmas.mmd`，并可选提供 `proof.mmd` 作为深入查看。均以 `mermaid` 代码块展示。

TLA+ 图表预算为 500 个状态，按 TLC 对原配置的计数计算。超过 500 个状态时，图表只绘制 bug 路径；没有规则被违反时，不会写入 `chart.mmd`。命令仍会检查每条规则，`report.md` 会给出状态数和每条 bug 路径。要绘制完整图表，应缩小模型。

操作者要求图片，或图表太大、不适合以文本阅读时，使用 Pele 并遵循 [`references/render.md`](references/render.md) 渲染图表。除非操作者要求，不要使用其他渲染器。

## 交接

向操作者提供每张图表、对应的 Mermaid 文本，以及将文件重新生成到新 `--out` 目录的命令。

- TLA+：每个 bug 用一行说明规则、操作者对该规则的表述，以及 `report.md` 中编号的路径。说明模型未覆盖的内容和 `--view` 隐藏的步骤。
- Lean 4：先展示通俗的引理图 `lemmas.mmd`，再将 `proof.mmd` 作为可选的深入查看。列出每条未证明路径和 `report.md` 中的退出结论，并注明 `--view` 隐藏的支持引理。

TLA+ 模型描述代码时，将每条 bug 路径逐步在真实代码中重放，作为测试或现场复现，每个 action 执行一步。如果 bug 未出现，在证明模型没有问题之前，应先将模型视为错误。
