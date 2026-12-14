---
name: principle-laziness-protocol
description: 重构、评估 diff 大小，或想增加抽象、分层、信号传递时应用。优先删除，并采用能解决问题的最小改动。
disable-model-invocation: true
---
**适用时机**：重构、评估 diff 尺寸、或想加抽象、分层、信号传递时。偏向删除与解决问题的最小变更。

- **合并决策。** 不要在多个地方重复同一个选择。把它放进唯一的事实来源，把结果作为简单 flag 传递。
- **最小化 diff。** 做能解决问题的最小变更。更少的行胜过"优雅"的样板。
