---
name: principle-separate-before-serializing-shared-state
description: 并发参与者可能写入同一文件、分支、键或状态对象时应用。先消除共享；只有一个共享写入者确实是不变式时才做结构化串行化。
disable-model-invocation: true
---
# Separate Before Serializing Shared State（先隔离，再串行化共享状态）

并发参与者可能写入同一文件、分支、键或对象时，先判断它们是否需要共享同一个对象，还是在发布彼此独立的事实。默认给每个参与者分配自己的文件、键、分支或状态目录，只在读取状态时合并。两个 worker 各自向同一个 `state.json` 写入一个字段，仍然属于共享变更。

只有当一个共享写入目标确实是不变式时，才用结构化方式串行化访问（锁文件、单一写入者、顺序阶段或 compare-and-swap）。指令不是并发控制；“我们需要一把锁”应先作为需要核查的设计信号，而不是默认答案。
