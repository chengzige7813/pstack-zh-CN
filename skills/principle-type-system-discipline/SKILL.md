---
name: principle-type-system-discipline
description: 设计类型、评审函数签名，或在静态类型语言中编写代码时应用。让非法状态不可表示，为语义原始类型创建品牌，在边界解析外部数据，穷尽处理变体，并从权威
  schema 派生。
disable-model-invocation: true
---
# Type System Discipline（遵循类型系统纪律）

让编译器拒绝不可能的状态、类型不匹配的原始值，以及未处理的变体。

- **为语义不同的原始类型创建品牌。** 如果两个参数的原始类型相同、含义不同，就为它们定义不同类型，并在创建时验证一次。
- **外部数据在解析前没有类型。** JSON、RPC 载荷、CLI 参数、配置、环境变量和数据库行都应在边界处通过解析函数转换为带类型的模型。
- **从权威 schema 派生类型。** schema 文件拥有某种数据形状时，从它派生类型，不要手工创建平行类型。

TypeScript 语法见 `typescript-best-practices` 技能。
