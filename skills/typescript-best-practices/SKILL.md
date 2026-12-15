---
name: typescript-best-practices
description: 阅读或编辑任何 `.ts` 或 `.tsx` 文件时使用 TypeScript 最佳实践。
paths: ["**/*.ts", "**/*.tsx"]
disable-model-invocation: true
---
# TypeScript 最佳实践

先应用 **type-system-discipline** 原则技能。

| 规则 | 摘要 |
|------|---------|
| 可判别联合 | 用 `kind` 字面量作为判别字段建模变体，让不可能状态无法表示。不要用一组全可选字段表示变体。 |
| 品牌类型 | 用 `& { readonly __brand: "X" }` 给原始类型加品牌，防止混用。边界处验证一次。品牌来自验证型类型守卫（`input is AgentId`），绝不来自 `as`。 |
| 构造性建模 | 设计类型形状，让非法值无法构造。这不是运行时守卫，也不是寄希望于 refinement type。 |
| 最简单的全定义类型 | 只要对 `T[]` 的每种操作都有定义，就保持 `T[]`。只有当宽松类型迫使你使用 `!`、类型断言或抛出“不应发生”的异常时，才强化为 `NonEmpty<T>`。 |
| `unknown` 优于 `any` | 外部数据是 `unknown`。 |
| Schema 先于守卫 | 手写逐属性类型守卫之前，用仓库的运行时 schema 库并从 schema 推导类型，如 `z.infer`。 |
| 无 `as` 强转 | 每个 `as` 都潜藏着运行时崩溃风险。只在验证后使用类型断言。 |
| 收窄层级 | 判别 switch > `in` 运算符 > `typeof`/`instanceof` > 用户定义类型守卫 > `as`。 |
| 类型守卫 | 必须真验证。说谎的守卫比 `as` 更糟，因为缺陷藏在声称安全的名字后面。命名为 `isX` 或 `hasX`。 |
| 穷尽性 | 在 default 分支内联 `const _exhaustive: never = x;`，新增变体时编译器报错。 |
| `satisfies` 优于 `as` | 验证值而不拓宽字面量类型。 |
| 边界验证 | 在数据流入处解析为命名的领域类型。`Record<string, unknown>`（无论怎么拼写）止于该次解析。内部信任类型。见 **boundary-discipline** 原则技能。 |
| Schema 派生类型 | 声明新 interface 之前先用 `Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof`。 |
| 对象参数 | 使用对象参数而非位置参数，使参数含义不依赖顺序。热路径（逐帧渲染、tokenizer、parser）例外。 |
| 真实测试 | 可直接运行的部分不要 mock。优先使用框架的真实测试原语并带泄漏/释放检查，在运行中的构建里验证 UI。只 mock 本地无法运行的部分。 |
| 结构化遥测 | 优先结构化日志诊断，带足以凭一个 id 调试的上下文。交付代码里无 `console.log`。 |

示例见 `references/patterns.md`。
