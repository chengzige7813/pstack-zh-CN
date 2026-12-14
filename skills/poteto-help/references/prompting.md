# 编写提示词

提示词说明意图和完成检查。步骤由剧本提供，因此几句直白的话胜过一份规格书。

## 写入内容

- **目标。** 说明哪里有问题，或用户想要什么。
- **完成检查。** 检查必须能通过或失败。「做得更好」和时长都不是检查。
- **要展示的证明。** 要求提供真实命令输出、操作流程视频、存储值或前后对比数字。
- **用户已掌握的信息。** 症状、复现步骤、日志或链接都能减少 agent 的搜索。
- **真实约束。** `repro first`、`don't change any code yet`、`zero behavior change` 和 `let me review before proceeding` 都会改变 agent 的执行方式。

## 省略内容

- **具体做法。** 说明目标，让 agent 自行寻找更好的方法。
- **技能或步骤清单。** 手写顺序会漏掉或重排剧本保留的步骤。只有要覆盖某个选择时才点名技能。
- **用户对原因的猜测。** 等 agent 复述问题后再给出，否则猜测会缩小搜索范围。

## 先补充上下文

- 报告含糊时，先要求 agent 用自己的话、用平实语言重述问题，再开展其他工作。误读会在编写代码前显现。
- 新聊天中，先用 `/recall` 查找该主题的既往工作。旧聊天包含新 agent 缺少的上下文。
- 修改不熟悉的代码前，先用 `/how` 了解机制，再用 `/why` 查明原因。没有追踪模型的 agent 往往会在第一个看似合理的位置修症状。
- 用 `/teach` 要求 agent 论证一个选择，例如 `convince me it fixes the cause and not the symptom`。论证比摘要更容易核对。

## 先定设计，再写计划

- 不要直接采用第一个设计。要求给出若干方案的原型；UI 方案配截图或视频，再根据证据选择。
- 让原型回答开放问题。不要对抽象计划做对抗审查，因为评审者可能会发明实际不会发生的风险。
- 对共享包或 API，先要求编写 README 或教程，再回到代码实现。该文档也成为 agent 自我核对的目标。
- 设计确定后再要求计划。计划中的每一步都以一次检查收尾。

## 后续提示保持简短

- 聊天已有任务上下文时，`do it`、`continue` 和 `keep going until done` 就是完整提示词。
- 主题变化时以 `new task` 开头；否则模式会把消息视为上一步的延续。

## 离开前

- 说明 `im going to bed` 或 `im stepping away`，让 agent 停止提问。
- 把完成条件写成每轮都能运行的检查，并将该判据交给 `/loop`。
- 要求从指定 base 创建新 worktree。
- 预先回答 agent 可能会停下来询问的事项，例如 `don't ask me before committing`。
- 要求记录决策日志，便于之后审计。
- 给出退出条件：`if you're truly stuck after a few hours, stop and write up why`。

## 用一句话调整方向

- 重述目标：`i said the goal is to repro. i did not ask for a fix yet.`
- 点名原则：`apply prove it works. show me the real output, not the build log.`
- 原则名有效，是因为 agent 已读过规则。回应应说明该规则改变了哪项具体决策。
