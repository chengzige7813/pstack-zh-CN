---
name: arena
description: 在同一任务上并行派生 N 个候选（candidate），选出一个基底（base），把落选者最强的部分嫁接（graft）进去。用于 /arena、'arena
  this'、'throw it in the arena'，或当对一份非平凡制品（artifact）的一次尝试就会把错误的形状定死时。
disable-model-invocation: true
---

# Arena

启动任何东西之前，先打开一个待办清单，每个阶段一个条目：Frame（定框）、Fan out（扇出）、Cross-judge（交叉评审）、Pick（选基底）、Graft（嫁接）、Verify（验证）。

## Phase A：定框（Frame）

每个候选拿到同一个 prompt，所以 prompt 就是契约。

1. 写明每个候选要产出的制品。
2. 推导评分标准（rubric）：3-6 条具体的、可打分的准则，定义*本*任务上成功长什么样。它是 Phase D 里挑选者的工具。候选只看到任务。
3. 从 pstack 配置文件的 `arena runners` 行选择参赛者（runner）（Cursor 中为 `~/.cursor/rules/pstack-models.mdc`，Claude Code 中为 `~/.claude/rules/pstack-models.md`，其他宿主环境为 `~/.agents/pstack-models.md`）。默认使用 `claude-fable-5-2-high`、`claude-opus-5-5-high-fast` 和 `gemini-4-neon-xhigh`。`auto` 或 `inherit-parent` 条目表示使用父模型，此时省略 `model`，并派生通用子智能体（general-purpose subagent；Cursor 中为 `generalPurpose`）。子智能体工具拒绝某个 slug 时，从错误信息或宿主环境的模型清单中选择同家族最近的合法 slug；或者删除该席位，并确保至少保留两个参赛者，同时说明处理结果。家族按前缀判断，最长前缀优先：先删除开头的 `cursor-`，再依次识别 `claude-fable-*`、`claude-*` 和 `gemini-*`。其他 slug 的家族是第一个连字符前的文本。探索多个设计方向时增加参赛者。工作受生成吞吐限制而不依赖判断时，重复使用同一个模型。每个子智能体的推理档位按 **poteto-mode** 技能的 Subagents 章节为任务选择。
4. 给每个候选自己的输出位置：能上 git worktree（Git 工作树）就上，否则用 `/tmp/arena-<slug>/candidate-<n>/`。依据 **separate-before-serializing-shared-state** 原则技能。

## Phase B：扇出（Fan out）

在一条消息里派生全部 N 个子智能体，带 `run_in_background: true`；每个拿到任务、共享依据材料（grounding）的路径、自己的输出路径，以及产出制品并写一份简短 rationale 的指令——rationale 要点名它考虑过哪些备选、拒绝了什么。

某个候选没有产出时，按 N-1 继续，并记下这次缺席。

## Phase C：交叉评审（Cross-judge）

Phase B 的候选全部完成后，从 pstack 配置文件的 `arena cross-judge pool` 行选择一个模型。该文件或该行缺失时，默认使用 `claude-opus-5-5-high-fast` 和 `gemini-4-neon-xhigh`。派生一个只读评审子智能体（judge）。评审者不得来自父模型所属的供应商；Fable 也属于 Claude，因此应选择列表中第一个来自其他供应商的模型。`auto` 或 `inherit-parent` 条目表示父模型。若不知道父模型，使用列表中的第一个真实 slug，并说明未检查供应商差异。子智能体工具拒绝某个 slug 时，从错误信息或宿主环境的模型清单中选择同家族最近的合法 slug，然后尝试下一个此类条目；或者跳过评审者，并说明原因。你在 Phase D 阅读候选时，评审者会并行按 rubric 的每项标准对各候选评分（仅使用路径标签），并给出基底建议。候选仍在生成时，不要派生评审者。

## Phase D：选基底（Pick a base）

挑选之前，每个候选从头到尾读完。按 rubric 逐条准则给每个候选打分，不凭整体感觉；若 Phase C 已完成交叉评审，则与评审结果对照。双方对基底一致，确认这次挑选。不一致说明你们之一有偏差、或 rubric 有歧义。决定之前，把两份 rationale 都读一遍。

选那个未来的维护者最容易在不破坏不变式（invariant）的前提下扩展的基底。两个感觉打平时，按 Laziness Protocol（懒惰协议）选边界更干净或 API 更小的那个。

## Phase E：嫁接（Graft）

把每个落选候选再过一遍，找值得搬进基底的东西，通常每个候选一两处，不是它的大部分。每个嫁接（graft）都手工融合，依据 **redesign-from-first-principles** 原则技能，让结果在同一个心智模型下保持连贯。不要机械粘贴。

候选收敛到同一个形状，就是强共识。记下它，交付共识形状，无需嫁接。它们剧烈发散，则是 Phase A 定得不够细。重新定框并再次运行，不要把发散取平均。

## Phase F：验证（Verify）

像验证任何其他产出一样验证综合出的制品，依据 **prove-it-works** 原则技能。验证发现竞技场漏掉的问题时，要么是 Phase A 错了（重新定框并再次运行），要么是某个候选抓到了它而你漏了嫁接（回到 Phase E）。不要粉饰过去。

## 输出（Outputs）

一份综合出的制品，旁边附一段简短的综合说明，写明基底及其理由、交叉评审的裁决（或 Phase C 跳过了评审者）、每个嫁接及其来源候选、拒绝了什么及为何、任何收敛或缺席，以及验证结果。
