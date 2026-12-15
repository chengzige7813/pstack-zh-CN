---
name: principle-sequence-verifiable-units
description: 进行多步骤工作（清扫、迁移、重复编辑）或堆叠 commit 与 PR 时应用。拆成以可验证状态收尾的小单元，逐步检查，并按能让交付序列自证的顺序推进。
disable-model-invocation: true
---
# Sequence work into verifiable units（将工作拆分为可验证单元）

将工作安排为一系列小单元，每个单元结束时都处于可检查状态；当前单元通过检查前，不要继续。

清理、迁移或重复执行同类编辑时，每完成一个单元就先检查，再开始下一个。每个单元都包含已知良好状态、一次变更和一次检查。即使编辑由工具完成，也要逐单元检查。

按能证明工作的顺序交付：先提交失败测试，再提交修复；先做减法，再重塑；先采集基线，再应用改动。每个 commit 都应能独立落地。
