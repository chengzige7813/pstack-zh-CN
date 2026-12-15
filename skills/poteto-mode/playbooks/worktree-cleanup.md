### Worktree and simulator cleanup（worktree 与模拟器清理）`worktree-cleanup.md`

1. 快照并审计。记录 `df -h /`，然后运行 `scripts/worktree-audit.sh [-b <pr-base-ref>] [repo-path]`（principle-build-the-lever）。不带 `-b` 时按 `origin/HEAD` 检查 `MERGED`，所以 PR 以别的分支为 base 时传 `-b origin/<branch>`。它从 `git worktree list` 读取路径，绝不手动填写——手动填写的 `myrepo-worktrees/x` 会漏掉位于 `.cursor/worktrees/myrepo/x` 的那个（principle-encode-lessons-in-structure）。它按大小、年龄、合并状态、未提交工作、PR 状态、最近触碰它的会话给每个 worktree 分类，然后建议一个桶。会话记录扫描很慢，放后台。
2. 桶是建议，不是许可。被钉住与活跃的会话才是真制品（principle-prove-it-works）。从用户或侧栏拿那个集合，交叉核对每个候选。杠杆（审计脚本）曾把用户钉住的 worktree 标成 `safe`，所以钉住集合获胜。
3. 删除前验证用途。对每个 `verify-recent-chat` 行、或任何你存疑的东西，扇出子智能体读会话记录，报告该会话是否被钉住或进行中、触碰了哪些 worktree（principle-guard-the-context-window，会话记录是重活）。被钉住的会话会通过后台子智能体把 arena 和 repro 树派生到兄弟 worktree，那些即使名字从未出现在侧栏也属于在用。按"子智能体"一节选档位与速度。
4. 不可逆损失前暂停。`wip:N` 是 N 个已跟踪未提交的编辑。先展示 diff 拿决策——删干净的 worktree 能从分支恢复，未提交的工作没了就是没了。`scratch:N` 是未跟踪的一次性产物，可安全丢弃，但要报出文件名。按自主权：干净、已合并、不在用的直接进行。`wip` 与在用的暂停。
5. 修剪已确认集合。逐路径 `git worktree remove --force <path>`。目录因被忽略的构建产物存活时 `rm -rf` 之，然后 `git worktree prune`。分支引用存活，无 commit 丢失。用 `df -h /` 确认并重列。
6. 模拟器与其他回收源。模拟器通常是第二大的收益。`xcrun simctl --set testing delete all`（XCTestDevices 克隆）、`xcrun simctl delete unavailable`、`xcrun simctl runtime list` 后对旧运行时 `runtime delete <id>`。按需更多：Xcode `DerivedData` 与 `iOS DeviceSupport`、`~/Library/Application Support/Cursor`（`state.vscdb.backup`，以及 `snapshots/roots/<root>`——`<root>` 以你打开为 workspace 的文件夹命名时会膨胀）、包缓存（pnpm、uv、brew、yarn）。只清用户没说保留的缓存。

这是唯一一个在删除用户状态且没有代码评审兜底的剧本，所以上面的门禁就是评审。

**回应：** 前后 `df -h /` 与回收空间、已修剪的 worktree、每个被扣住的一行理由（被哪个会话在用，或有未提交工作）。

---

> 本文是 22 个剧本之一。所有剧本的路由规则见 [`poteto-mode`](../SKILL.md)。
