# 修改代码前先理解代码

不了解代码就动手修改，容易引入隐蔽回归；对 Agent 和你来说都是如此。Agent 通常会在两方面出错：误解你的需求，或缺少正确完成工作的上下文。[prompt 应包含什么](./02-poteto-mode.md#prompt-应包含什么)讨论前者，本页讨论后者。

pstack 提供四种理解代码的入口。`/how` 解释代码当前的工作方式；`/why` 挖掘代码采用当前设计的原因；`/teach` 将两者结合成一份讲解；`/recall` 根据你最近围绕某个主题的工作重建上下文。每种方式都会要求 Agent 用你能够核对的文字解释。这能帮助你监督一个可能比你更熟悉代码的 Agent。

![一名侦探用放大镜研究机器蓝图，机器人取来案件档案；背景中的证据板把线索与 /how 和 /why 联系起来。](./images/understanding.jpg)

## 先做只读调查

原因尚不明确时，先要求 Agent 调查并报告发现，不要让它直接修复：

```text
/poteto-mode investigate why background jobs time out every few hours. give me what we know, what data you used, and your best hypotheses. don't change any code yet.
```

“don't change any code yet”会将任务路由到[调查剧本](../../skills/poteto-mode/playbooks/investigation.md)。它会追踪代码；涉及动机的问题会调用 `/why`；最后返回带引用的解释。如果需要在多个方案中选择，结果会包含建议和权衡表。询问“what data you used”会促使 Agent 区分证据与猜测。调查结果指向修复方案后，把修复作为一项新任务启动。

## 用 `/how` 追踪行为

```text
/how do we dedupe notifications? is there an n+1 when we look up subscribers?
```

直接提出你真正想知道的问题。[`/how`](../../skills/how/SKILL.md)会阅读代码，并以资深工程师带新人了解子系统的方式回答，说明运行时流程、关键类型和不明显的实现细节。它会启动一个只读子智能体，负责探索代码并撰写解释。

## 用 `/why` 挖掘历史

```text
/why was the retry limit set to five? does the reason still hold?
```

[`/why`](../../skills/why/SKILL.md)依据记录而不是代码作答。它会查阅引入相关代码的提交与 PR 讨论，以及之后每次修改的记录；如果这条线索不足，还会查看其他来源。答案会引用作者写下的内容，将 Agent 自己的推断标为推断，并说明记录没有回答什么。“没人写下原因”本身也是一种答案。

这两种方式可以自然组合。如果你怀疑历史能够解释当前实现的问题，可以提示：“do why first then how”。

## 用 `/teach` 真正理解

```text
/teach me how this PR changes retries. convince me it fixes the cause and not the symptom.
```

当摘要不足以让你理解时，使用 [`/teach`](../../skills/teach/SKILL.md)。它会运行 `/how` 和 `/why`；对于小改动，可能只运行其中一个，再将发现组织成通俗解释，并逐步构建图示。“convince me”的提法值得复用：它会让解释成为可检验的论证，而不是一场代码导览。

它也可以解释 Agent 自己做出的选择：

```text
/teach me why you implemented it this way and not with a queue. what did you trade off, and why?
```

讲解也会促使 Agent 自己更认真地理解代码：它必须阅读代码，并用证据支撑每项主张，而不能只自信地下结论。

## 用 `/recall` 重建自己的上下文

```text
/recall catch me up on the export work from last week
```

[`/recall`](../../skills/recall/SKILL.md)会查阅你近期的对话和共享记录（问题、以往的修复、仍在出现的错误），整理当前状态及后续事项。旧对话包含新 Agent 没有的上下文，因此开始处理旧主题时，先加载这些上下文，再提供新的输入：

```text
/recall my work on the virtualized list from yesterday, then read this bug report.
```

如果要继续某个特定对话，应使用下方的 Session pickup 剧本，而不是 `/recall`。

## 接手已有工作：Session pickup

当另一个 Agent（或上周的你）留下尚未完成的分支时：

```text
/poteto-mode take over this branch. read the decision log, figure out what's done, and continue from there. don't redo finished work.
```

[Session pickup 剧本](../../skills/poteto-mode/playbooks/session-pickup.md)将已有记录视为权威来源。它会重建分支状态和决策，明确指出恢复工作的起点，并根据原始目标核实继承下来的结论，而不是从头重新推导。

**注意：**不要因为“Agent 反正会读代码”就跳过本页介绍的技能。Agent 若没先追踪代码模型就开始修改，往往会在第一个看似合理的位置修复症状；先用 `/how` 的成本，比再修第二个 bug 低。

下一步：[设计变更](./04-design.md)。
