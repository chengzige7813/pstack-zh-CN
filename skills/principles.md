# 二十四条工程原则（索引）

> 本文件是中文仓库新增的导航索引。原则正文逐条依据上游 `skills/principle-*/SKILL.md` 翻译，完整译文各自存放在对应目录中。**Agent 运行时读取对应的中文原则技能。** 术语见 [TRANSLATION-GLOSSARY.md](../TRANSLATION-GLOSSARY.md)。

每条原则是一个独立技能，`poteto-mode` 在任务开始时读它自己的内联索引，应用某条时才读该条的完整原文。这里同样按索引 + 独立文件组织，与上游的寻址结构保持一致。

技能名（`principle-<title>` 的 kebab case）是运行时寻址键，**绝不汉化**。

## Core 核心组

| # | 原则 | 适用时机 |
|---|---|---|
| 1 | [Laziness Protocol（懒惰协议）](principle-laziness-protocol/SKILL.md) | 重构、评估 diff 尺寸、想加抽象或分层时。偏向删除与最小变更 |
| 2 | [Foundational Thinking（基础性思考）](principle-foundational-thinking/SKILL.md) | 写逻辑之前：核心类型与数据结构、脚手架与功能的先后、并发共享什么 |
| 3 | [Redesign from First Principles（从第一性原理重新设计）](principle-redesign-from-first-principles/SKILL.md) | 把新需求接进已有设计时，假想它从第一天起就是根基假设 |
| 4 | [Attack the Premise（质疑前提）](principle-attack-the-premise/SKILL.md) | 两个以上共享同一前提的修复在同一门禁失败时 |
| 5 | [Subtract Before You Add（先减后加）](principle-subtract-before-you-add/SKILL.md) | 排序一个新增、重构或重写时，先删死代码、冗余校验器和占位引用 |
| 6 | [Minimize Reader Load（降低读者负担）](principle-minimize-reader-load/SKILL.md) | 审阅或塑造难以追踪的代码时 |
| 7 | [Outcome-Oriented Execution（以结果为导向执行）](principle-outcome-oriented-execution/SKILL.md) | 有明确阶段边界的计划性重写与迁移 |
| 8 | [Experience First（先体验）](principle-experience-first/SKILL.md) | 产品、UX 或功能范围的权衡 |
| 9 | [Exhaust the Design Space（穷尽设计空间）](principle-exhaust-the-design-space/SKILL.md) | 无先例的新交互或架构决策 |
| 10 | [Build the Lever（打造杠杆）](principle-build-the-lever/SKILL.md) | 任何非平凡工作：造工具而不是手工做 |

## Architecture 架构组

| # | 原则 | 适用时机 |
|---|---|---|
| 11 | [Model the Domain（为领域建模）](principle-model-the-domain/SKILL.md) | 写有状态逻辑，或分支很多、同一形状假设散落多文件时 |
| 12 | [Boundary Discipline（边界纪律）](principle-boundary-discipline/SKILL.md) | 接校验、错误处理或框架适配器时 |
| 13 | [Type System Discipline（类型系统纪律）](principle-type-system-discipline/SKILL.md) | 在任何静态类型语言里设计类型或签名 |
| 14 | [Make Operations Idempotent（使操作具备幂等性）](principle-make-operations-idempotent/SKILL.md) | 设计在崩溃、重启、重试中运行的命令与循环 |
| 15 | [Migrate Callers Then Delete Legacy APIs（先迁移调用方再删旧 API）](principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | 引入新内部 API 而旧调用方仍存在时 |
| 16 | [Separate Before Serializing Shared State（先隔离，再串行化共享状态）](principle-separate-before-serializing-shared-state/SKILL.md) | 并发参与者可能写同一文件、分支、键或对象时 |

## Verification 验证组

| # | 原则 | 适用时机 |
|---|---|---|
| 17 | [Prove It Works（证明它有效）](principle-prove-it-works/SKILL.md) | 任务之后、宣布完成之前，对着真实制品验证 |
| 18 | [Fix Root Causes（修复根因）](principle-fix-root-causes/SKILL.md) | 调试时，把症状回溯到系统最初出错的那一处 |
| 19 | [Sequence Work into Verifiable Units（将工作拆分为可验证单元）](principle-sequence-verifiable-units/SKILL.md) | 多步骤工作，以及 commit 与 PR 的堆叠方式 |
| 20 | [Test Behavior, Not Implementation（测试行为，而非实现）](principle-test-behavior-not-implementation/SKILL.md) | 写、改、保留测试时 |
| 21 | [Explain the Number（解释数字）](principle-explain-the-number/SKILL.md) | 测量之前，以及信任或汇报某个测出的数字之前 |

## Delegation 委派组

| # | 原则 | 适用时机 |
|---|---|---|
| 22 | [Guard the Context Window（保护上下文窗口）](principle-guard-the-context-window/SKILL.md) | 上下文被填满：大输出、长文件、重复读、fan-out 规划 |
| 23 | [Never Block on the Human（不要阻塞等待人类）](principle-never-block-on-the-human/SKILL.md) | 对可逆工作想说"要不要我做 X？"时 |

## Meta 元

| # | 原则 | 适用时机 |
|---|---|---|
| 24 | [Encode Lessons in Structure（将经验教训编码进结构）](principle-encode-lessons-in-structure/SKILL.md) | 发现自己第二次写同一条指令，或注意到反复出现的纠正 |
