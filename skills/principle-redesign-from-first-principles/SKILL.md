---
name: principle-redesign-from-first-principles
description: 把新需求接入现有设计时应用。
disable-model-invocation: true
---
# Redesign From First Principles（从第一性原理重新设计）

接入变更时，不要把它拴在现有设计上。假想这个需求从第一天起就是根基假设，照此重设计。

- 读所有受影响文件，理解当前设计
- 问："如果我们带着这个新需求从零写，我们会建什么？"
- 把变更传播到每一处引用：类型、文档、示例、rationale 段落
- 想清楚整个重设计，然后增量交付

这是把变更接进已有设计时保住期权价值的方法。
