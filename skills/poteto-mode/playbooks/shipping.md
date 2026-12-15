### Shipping（交付）

**你拥有落地的东西。独立验证每个 PR，只落地从根部起经过验证的连续段，然后对堆叠放手。**

1. **裁定 forge，然后独立验证每个 PR。** GitHub CLI（`gh`）是默认。若 `command -v origin` 成功且 Origin 能解析本仓库，所有 PR 操作用 `origin pr`。否则留在 `gh` 并记录回退。绝不要求 Graphite（`gt`）。每个 PR 一个验证器（各自是 Cursor 云 agent），用匹配的 control 技能（如 `cursor-team-kit` 的 `control-ui` 或 `control-cli`）以用户的方式运行该变更，比较该 PR 的 parent 与 head，并在该 PR 上发布 `PASS`、`PASS+NOTES` 或 `FAIL`。**只有来自没写过该代码的 agent 的裁决才算数**，因为作者检查的是"它想建成什么"。绿 CI 和通过性的 bot 评审不是裁决，因为它们都没有以用户的方式运行该变更。
2. **只落地从底部起连续的已验证段。** 从最低的未合并 PR 向上走，停在第一个没有 `PASS` 或 `PASS+NOTES` 的地方。它下面的 PR 构成这次交付，最高的已验证 PR 是天花板。在未验证 PR 之上的已验证 PR 要等，因为下面的 PR 未合并前无法落地。其分支既不包含也不需要那段代码的 PR，可以移到 trunk 独立落地，但要先取得新裁决，因为它的旧裁决是在包含那段代码的分支上产生的，而 trunk 上没有那段代码。
3. **复查裁决是否仍然描述当前代码。** 裁决覆盖一个补丁，而链式 rebase 会把其上每个 PR 移到新 SHA，且不打破任何检查。信任旧裁决之前，对比裁决 SHA 处的 `git patch-id` 与当前 head。补丁只在测试、文档、lint 配置上有差异时，若其泳道运行的内容在两个 SHA 上构建等价（除噪音外），结果仍有效。噪音指：在裁决 SHA 的两次构建之间也会出现的差异，或内嵌的 commit SHA。每类噪音连同其文件一起报告，让读者能复核这个判断。变更本身仍要重新检查与评审，因为旧裁决没见过它。没有构建输出的泳道（如 dev server）无法这样证明，重新运行该泳道，并重新检查其他漂移的内容。
4. **自底向上落地，一次一个 PR。** 总是合并该 run 最低的未合并 PR，用 `origin pr merge <pr>` 或 `gh pr merge <pr> --squash`。Origin 上裸命令还会合并你所指 PR 之下的每个 PR；GitHub 上 base 仍是父分支的 PR 合进父分支而不是 trunk。读回 PR 确认结果（`origin pr view <pr>` 或 `gh pr view <pr> --json state,mergedAt,baseRefName`），因为合并命令可能报成功而合并队列只是排了队，且被请求的 auto-merge 不是合并。已落地的 PR 读回应为 merged 且 base 是 trunk 而非父分支。`--auto`（Origin 的 merge-when-ready 或 GitHub 的 auto-merge）只在裁决覆盖当前 head 的 PR 上启用，因为它会合并届时达到 ready 状态的 head。合并落地后，把 base 原为该分支的 PR 改目标到 trunk（`origin pr edit <pr> --base <trunk>` 或 `gh pr edit <pr> --base <trunk>`），把补丁移到合并结果上，用 `--force-with-lease` push。裁决覆盖补丁而不是 commit，所以第 3 步的 patch-id 规则决定裁决是否存活。检查通过且裁决存活后合并它。
5. **落地期间对堆叠放手。** 第 4 步对下一个 PR 的移动是对分支或 base 的唯一变更，因为合并落地的是其分支与 base 当时持有的一切，无论裁决如何。GitHub 上，在 `/loop` 下用 `scripts/watch-pr/watch-pr --queued-stack` 监视该批 PR，直到天花板报告 `COMPLETE`。按自底向上的顺序，将该批 PR 编号传给 `--stack-prs`；每次重启 watcher 时都传入同一组编号。Origin 上，每次 `origin pr checks <pr> --watch` 返回就用 `origin pr view <pr> --checks` 重读当前 PR，直到天花板读出 merged。父合并后 base 移到 trunk 是预期行为，不是要修复的损伤。合并停滞时先弄清原因再动任何东西。
6. **停在天花板。** 扩展 run 需要新裁决，所以那是第 1 步的新一轮。

**回应：** 已验证 run 及其天花板、每个 PR 的裁决及产出者、落地了什么以及如何确认、下一个缺口需要什么。
