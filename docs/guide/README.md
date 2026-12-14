# pstack 中文指南

pstack 在你停止微观管理 agent 时效果最好。你描述要什么、以及怎么知道它完成了。`/poteto-mode` 挑剧本、按步骤需要跑其他技能、把证据摆给你。这份指南用真实的 prompt 教这个习惯。

学习路线：

1. [安装 pstack](01-setup.md)。装插件，选模型。
2. [经 `/poteto-mode` 路由工作](02-poteto-mode.md)。给目标，看它挑剧本。
3. [理解代码](03-understand.md)。只读调查：`/how`、`/why`、`/teach`、`/recall`，然后才动手改。
4. [设计变更](04-design.md)（见第 2 篇）。`/architect`、`/arena`、`/swarm`、`/interrogate`、原型与计划，赶在代码锁定形状之前。
5. [构建与清理](05-build-and-clean.md)（见第 2 篇）。构建类剧本、`/tdd`、`/unslop`、`/no-comments`。
6. [验证与交付](06-verify-and-ship.md)（见第 3 篇）。在真应用上证明行为、形式化验证测试碰不到的部分、用 `/benchmark-checklist` 审数字，然后开聚焦的 PR 推到合并。
7. [睡觉时干活](07-overnight.md)（见第 3 篇）。先信任再循环、通宵契约、可审计的决策日志、跨 agent 扩展的 Projects 与 automations。
8. [用原则名转向](08-principles.md)（见第 4 篇）。24 个能在任务中途给 agent 转向的名字。
9. [把它变成你的](09-make-it-yours.md)（见第 4 篇）。你自己的 mode、`/correct` 治重复犯错、怎么测一次技能变更。
10. [配方与坑](10-recipes-and-pitfalls.md)（见第 4 篇）。可直接抄的 prompt 与要跳过的错误。

第一次按顺序读。之后每页独立成立。

卡住、或分不清哪个技能合适时，输入 [`/poteto-help`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/SKILL.md) 带上你的问题：

```text
/poteto-help which skill should i use to review this branch?
```

它回答、递给你一个可发送的 prompt、并链接答案来源的技能或指南页。它不开工——pstack 一次运行花真金白银的 token，所以 prompt 由你在准备好时自己发。只在你输入它时运行。

### 如果只记住一件事

用你自己的话给 agent 一个目标和一个检查方式：

```text
/poteto-mode the export writes duplicate rows when a retry lands mid-run. repro first, then fix and verify.
```

不需要点名剧本、不需要列技能。"repro first" 加一个可检查的完成态，就是 `/poteto-mode` 需要的全部路由信号。它匹配 Bug fix 剧本、把步骤抄进待办清单、在每个步骤触发时调用对的技能。

---
