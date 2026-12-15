### Autopilot-stack（自动驾驶但不合并）`autopilot-stack.md`

运行 Autopilot-full 剧本，但不合并。

1. **用"停在已验证"替换第 5 步。** 每个 PR 在其当前 head 上已验证且变绿即停，把 PR 交给操作者。交接之后，没有操作者的放行任何人不得 push。每个循环 tick 提示词都要点名本文件，让每个 tick 都看见"不合并"规则。
2. **只有 PR 构建在另一个 PR 之上时才堆叠。** 这是第 3 步的唯一例外。该 PR 以另一个 PR 的分支（而非 trunk）为 base，按 `playbooks/opening-a-pr.md` 的 **Size and stacks**。替换第 2 步的"rebase 到 trunk"：每个 PR rebase 到其父 PR 的分支，堆叠根 rebase 到 trunk。下方 PR 的新 head 会重堆叠其上方 PR；重堆叠后 `git patch-id` 不变的 PR 保留其裁决。

**回应：** 列出每个 PR 及其裁决，替代"合并了什么"。

---
