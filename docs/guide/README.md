# pstack 中文指南

pstack 在你停止微观管理 agent 时效果最好。你描述要什么、以及怎么知道它完成了。`/poteto-mode` 挑剧本、按步骤需要时调用其他技能、把证据摆给你。这份指南用真实的 prompt 教这个习惯。

学习路线：

1. [安装 pstack](./01-setup.md)。装插件，选模型。
2. [经 `/poteto-mode` 路由工作](./02-poteto-mode.md)。给目标，看它挑剧本。
3. [理解代码](./03-understand.md)。只读调查：`/how`、`/why`、`/teach`、`/recall`，然后才动手改。
4. [设计变更](./04-design.md)。`/architect`、`/arena`、`/swarm`、`/interrogate`、原型与计划，赶在代码锁定形状之前。
5. [构建与清理](./05-build-and-clean.md)。构建类剧本、`/tdd`、`/unslop`、`/no-comments`。
6. [验证与交付](./06-verify-and-ship.md)。在真实应用上证明行为、形式化验证测试很少覆盖的性质、用 `/benchmark-checklist` 审数字，然后开聚焦的 PR 并推进到合并。
7. [睡觉时运行工作](./07-overnight.md)。先建立信任再启动循环、通宵契约、可审计的决策日志，以及扩展到多个 agent 的 Projects 与自动化。
8. [用原则名称引导工作](./08-principles.md)。24 个能在任务中途引导 agent 的名称。
9. [定制 pstack](./09-make-it-yours.md)。创建个人 mode、用 `/correct` 修复重复错误，以及测试技能变更。
10. [配方与常见问题](./10-recipes-and-pitfalls.md)。可直接复用的 prompt 与应避免的错误。

第一次按顺序读。之后每页独立成立。

卡住或分不清哪个技能合适时，输入 [`/poteto-help`](../../skills/poteto-help/SKILL.md) 并附上问题：

```text
/poteto-help which skill should i use to review this branch?
```

它回答、递给你一个可发送的 prompt、并链接答案来源的技能或指南页。它不开工——pstack 一次运行花真金白银的 token，所以 prompt 由你在准备好时自己发。只在你输入它时运行。

## 如果只记住一件事

用你自己的话给 agent 一个目标和一个检查方式：

```text
/poteto-mode the export writes duplicate rows when a retry lands mid-run. repro first, then fix and verify.
```

不需要点名剧本、不需要列技能。"repro first" 加一个可检查的完成态，就是 `/poteto-mode` 需要的全部路由信号。它匹配 Bug fix 剧本、把步骤抄进待办清单、在每个步骤触发时调用对的技能。

下一篇：[安装 pstack](./01-setup.md)。
