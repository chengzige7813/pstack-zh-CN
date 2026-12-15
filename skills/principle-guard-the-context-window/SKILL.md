---
name: principle-guard-the-context-window
description: 上下文逐渐填满时应用，包括大输出、长文件、重复读取和 fan-out 规划。把批量工作交给子智能体，在主线程保留摘要而非原始载荷。
disable-model-invocation: true
---
# Guard the Context Window（保护上下文窗口）

**为什么**：上下文溢出劣化推理质量，制造压缩伪影，让进展停摆。

**模式：**
- **给阶段定尺寸并封顶范围。** 限制每阶段文件数、设回合预算、计入机制成本。
