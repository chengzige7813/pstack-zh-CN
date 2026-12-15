# 通过 `/poteto-mode` 路由任务

`/poteto-mode` 是入口。你给出目标，它会匹配 22 个剧本之一，将剧本步骤复制到待办清单，并在各步骤需要时调用其他技能。本页介绍怎样写好 prompt，以及实际需要的内容可以有多精简。

![调度员扳动道岔，引导轨道车上的机器人驶向亮起的闸门；/poteto-mode 出发信息板列出 BUG FIX、FEATURE 和 INVESTIGATION。](./images/router.jpg)

## prompt 会经历什么

```mermaid
flowchart TD
    A[你的 prompt] --> B[poteto-mode]
    B --> C[阅读 Principles 章节]
    C --> D{匹配任务}
    D -->|只读问题| E[Investigation]
    D -->|缺陷| F[Bug fix]
    D -->|新增行为| G[Feature]
    D -->|仅调整结构| H[Refactoring]
    D -->|已测量的性能问题| I[Perf issue]
    D -->|大型工作或无匹配| J[figure-it-out]
    E --> K[验证并报告]
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
```

图中展示了常见路由。其他剧本还包括：优化指标、诊断运行时症状与已捕获的轨迹、制作原型、保持视觉一致、编写与评测技能、自主运行、打开 PR、看护 PR 或堆叠直至可合并、交付已验证的堆叠、自动运行 PR 队列或堆叠、接手会话、安全暂停、制定多阶段计划，以及清理 worktree。完整清单见[剧本目录](../../skills/poteto-mode/playbooks/)。

## 说目标，不必写规格

你不需要写规格。说明问题或目标，再补充任何能节省 Agent 时间的已知信息：

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

这是一个 Bug fix prompt。“repro first”是实际约束，不是客套话，剧本会遵守它。你会看到待办清单填入 Bug fix 的步骤。

## prompt 应包含什么

有效的 prompt 最多包含五项，每项一句话：

- **目标。** 说明问题或你想要的结果。
- **完成检查。** 必须有明确的通过或失败标准。“做得更好”和“工作一小时”都不是检查标准。
- **希望看到的证据。** 要求提供实际命令输出、流程视频、存储值或前后对比数字。
- **已知信息。** 症状、复现步骤、日志行或链接，都能省去一次搜索。
- **实际约束。** “repro first”“先不要修改代码”“行为零变化”和“继续前让我先审阅”都会改变 Agent 的行为。

下面的 prompt 包含全部五项：

```text
/poteto-mode the csv export drops its last row since yesterday's deploy. failing job id is 4812. repro first, then fix. done means the 60k-row fixture exports every row. show me the row counts before and after.
```

有两项最好省略：

- **具体做法。** 说明目标，给 Agent 留出寻找更好方案的空间。技能清单也一样，见下方注意事项。
- **对原因的猜测，至少在一开始不要说。** 先入为主的猜测会把搜索范围限制在你指出的位置。先让 Agent 重述问题，再分享你的判断。

面对冗长或含糊的问题报告时，先要求 Agent 重述问题：

```text
/poteto-mode read this thread. restate the underlying issue in your own words, in plain english. don't change any code yet.
```

误读会在重述中暴露，此时尚未修改代码。先纠正理解，只需多发一条消息，不必撤销错误修复。如果只需要重述、不需要剧本，运行 [`/in-your-own-words`](../../skills/in-your-own-words/SKILL.md)。它会重述 Agent 对你的目标和待解决问题的理解。

不确定 prompt 是否切中目标时，发送前先对它运行 [`/sharpen`](../../skills/sharpen/SKILL.md)：

```text
/sharpen write a migration guide for the v2 config format.
```

Agent 会说明顶级专家会做哪些你未要求的工作、会从哪些最原始的材料入手、会使用哪些方法和工具，以及有什么外部证据能证明结果正确。然后它会重写 prompt，准确提出这些要求，让任务更深入而不扩大范围。重写后的 prompt 会要求 Agent 对能通过实验确定的选择制作原型，并根据观察到的结果推荐方案；无法通过实验确定的产品决策或偏好选择则留给你决定。`/sharpen` 不会执行任务。先阅读重写稿，再发送，例如交给 `/poteto-mode`。

不知道如何描述目标时，先对自己的描述和文件运行 [`/reframe`](../../skills/reframe/SKILL.md)：

```text
/reframe the settings page saves some fields right away and others only on submit, and people lose edits.
```

Agent 会列出 8 到 12 个专家术语，并按它们对最终方案的影响程度排序。每个术语都会说明它对应你描述中的哪一部分、哪个真实项目使用了该术语（并核验链接），以及它能帮助你向 Agent 提出什么要求。Agent 还会从 2 到 3 个相邻领域中找出以其他名称解决相同问题的术语，说明每种类比的适用边界，最后用新术语重写你的描述。发送重写稿，或再对它运行 `/sharpen`。

## 后续消息要简短

对话中已有所需上下文时，prompt 可以缩短到几乎没有。以下内容都足够：

```text
/poteto-mode do it
```

```text
continue
```

```text
keep going until done
```

简短指令之所以有效，是因为剧本已承载工作结构，而且 Custom Mode 会让 `/poteto-mode` 在每轮对话中都保留于上下文。[安装 pstack](./01-setup.md#运行第一个任务)介绍如何启动 Custom Mode。你的话表达意图，技能负责保持严谨。

## 用 "new task" 切换任务

长对话会累积上一个任务的上下文。切换主题时，要明确说明：

```text
/poteto-mode new task. figure out why the cache entry survives logout. don't change any code yet.
```

“new task”会让 `/poteto-mode` 重新匹配任务，而不是继续之前的剧本。“don't change any code yet”会将任务限定为 Investigation。缺少这两句话时，处于 Feature 中途的 mode 往往会把你的问题当成下一个功能步骤。

## 为并行工作提供独立环境

多个 Agent 在同一台电脑上操作同一个仓库时，会争用工作树、端口和构建产物。隔离效果最好的方式是使用[云子智能体](https://cursor.com/docs/subagents#cloud-subagents)。每个子智能体都有自己的虚拟机和分支，可以安装依赖、运行应用、录制结果视频，而不影响你的电脑。在任务前输入 `/in-cloud`，或让父会话将工作交给云子智能体。

工作必须留在本地时，提前要求使用 worktree：

```text
/poteto-mode new task. branch off <base> in a fresh worktree, then port the parser change there.
```

每个任务使用单独的分支和 worktree，Agent 就不会覆盖其他 Agent 的文件。worktree 会占用磁盘和机器资源，因此笔记本通常只能同时运行少量任务。代码变更的 [Opening a PR 剧本](../../skills/poteto-mode/playbooks/opening-a-pr.md)本身就能在 worktree 中处理，所以通常只有在特定基线或位置很重要时才需要明确要求。

worktree 会不断累积。磁盘空间紧张时，可以要求：

```text
/poteto-mode what's eating my disk? prune the worktrees that are safe to prune.
```

[Worktree cleanup 剧本](../../skills/poteto-mode/playbooks/worktree-cleanup.md)会根据合并状态、未提交工作，以及仍在使用该 worktree 的会话，对每个 worktree 分类。只删除证据确认安全的 worktree；任何包含未提交工作的 worktree 都会暂停并等待你决定。

## 离开时让任务继续运行

准备离开时，说明完成标准，然后让它继续工作：

```text
/poteto-mode im stepping away. keep going until the migration check reports zero old callers. log your decisions.
```

需要稍后审阅的任务会路由到 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)，由它规划运行阶段，并维护 [`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md) 决策日志。[睡觉时运行工作](./07-overnight.md)介绍完整的通宵运行约定。

**注意：**不要在 prompt 中枚举技能（“先用 `/architect`，再用 `/arena`，然后用 `/interrogate`……”）。剧本已经安排技能的顺序，手写序列通常会打乱顺序或遗漏剧本原本保留的步骤。只有想覆盖某个具体选择时，才点名技能。

完整路由规则见 [`poteto-mode`](../../skills/poteto-mode/SKILL.md)。

下一步：[理解代码](./03-understand.md)。
