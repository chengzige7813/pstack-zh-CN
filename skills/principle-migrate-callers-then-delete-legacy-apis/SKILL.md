---
name: principle-migrate-callers-then-delete-legacy-apis
description: 引入新内部 API、旧调用方仍存在时应用。在同一轮中迁移调用方并删除旧 API，不保留兼容层。
disable-model-invocation: true
---
**适用时机**：引入新内部 API 而旧调用方仍存在时。同一波之内迁移调用方并删除旧 API，而不是保留兼容层。

- 更新测试以断言新契约，删除只保护重构前实现细节的测试

**适用条件：**
- 没有外部用户依赖向后兼容
- 项目能吸收协调好的破坏性变更
- 新 API 是某次简化或重构行动的一部分
