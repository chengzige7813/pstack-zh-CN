### Perf issue（性能问题）`perf-issue.md`

**你拥有测量这件事。规划、审查、验证数字。** 每个修复都要绑定一个测量，不要用读源码代替测量。

1. 通过对应的 control 技能抓取基线 trace。基线以及之后的每个数字，都要用 **benchmark-checklist** 技能审查。
2. 追踪代码，为假设提供依据。没有先运行，就不要声称性能上限。
   按顺序尝试性能箴言（performance mantras），从最便宜的开始：
   1. 不做它。停掉没有任何东西使用其结果的工作，而不是把它做便宜。
   2. 做，但不重复做。
   3. 少做。
   4. 晚点做。
   5. 在没人看的时候做。
   6. 并发地做。
   7. 做得更便宜。

   当某条箴言已达标，就停。
3. 从 trace 出发规划修复。若改动跨越函数边界，先运行 `architect`。把实现委派给子智能体，使用配置的 perf-issue 模型；默认值为 `claude-opus-5-5-xhigh-fast`。按 Subagents 章节选择推理档位。审查 diff，并采集修复后的 trace。
   应用 **sequence-verifiable-units** 原则技能，逐次尝试、逐次验证。
4. 解析并对比制品（JSON 转 sqlite，做 diff）。"结果不确定"或"用错了交互面"都不算通过，要标记出来。
5. 在 PR 里引用测量结果。
6. 运行 **Opening a PR** 剧本。

若要对某个指标做持续改进而不是一次性修复，用 Hillclimb 剧本（`playbooks/hillclimb.md`）。

**回应：** 基线数字、修复后数字、差值、制品路径。

---
