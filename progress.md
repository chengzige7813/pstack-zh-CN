# PStack 中文本地化进度

## 当前状态

记录时间：2026-12-15

- 审校起点是本地初始提交 `5966546`（`建立 pstack 中文技能仓库`）。待审范围是此提交之后的全部本地化改动；用 `git diff 5966546..HEAD --name-only` 和当前工作区差异确认实际文件清单。
- 上游来源为 `upstream/main`，记录基线是 `dc4938dcef15a2b1417cc5457a2e3a5b1bdade37`。最近一次 `scripts/check_upstream.py` 检查未发现基线后的变化。
- 维护者已授权使用公开仓库 `https://github.com/chengzige7813/pstack-zh-CN` 作为 `origin`；`upstream` 是唯一只读远端。
- 本轮已逐文件审校基线之后的译文与相关技能、指南；`skills/` 和 `docs/` 中 105 个差异路径均有审校记录，无未登记路径。新增的 `AGENTS.md` 和 `.skills/translate-pstack/SKILL.md` 属于本地化维护文档，不是上游译文。
- 本轮 `scripts/check_localization.py`、`scripts/check_upstream.py` 和 `git diff --check` 均通过。逐文件记录与机器校验结果分别列于下文。

## 当前任务

本轮逐文件对照审校已完成。下一轮从当前 Git 状态和 upstream 基线重新盘点，只审校审校起点之后新增或变化的文件；不要把本轮记录当作未来上游更新的审校结果。

## 逐文件审校记录

| 文件 | 对照版本 | 状态 | 发现与处理 |
|---|---|---|---|
| `skills/statechart/SKILL.md` | `dc4938d` | 已审校 | 明确首次联网安装发生在首次运行 TLA+ 模式时；补足实线边“仅”跨越编译器辅助节点的限制。 |
| `skills/poteto-mode/playbooks/autopilot-full.md` | `dc4938d` | 已审校 | 明确 live 泳道与审核报告凭据都是 clean 裁决的必要条件；明确须报告被禁用或软失败的检查；移除上游没有的文件名后缀和末尾分隔线。 |
| `skills/poteto-mode/playbooks/shipping.md` | `dc4938d` | 已审校 | 澄清 parent/head 比较关系和 `--auto` 的触发对象；移除错误地加进示例命令的 `--stack-prs <自底向上>`，改用文字说明参数传递；移除上游没有的文件名后缀和末尾分隔线。 |
| `skills/poteto-mode/SKILL.md` | `dc4938d` | 已审校 | 移除原文没有的触发条件和剧本说明；将验证模型要求修正为“始终使用”配置模型；校正剧本适用条件。 |
| `skills/setup-pstack/SKILL.md` | `dc4938d` | 已审校 | 补足预算档位说明；收窄旧配置清理与确认列表的描述；将 `harness` 按应用验证设施而非宿主环境处理。 |
| `skills/poteto-mode/playbooks/autopilot-stack.md` | `dc4938d` | 已审校 | 移除标题中上游没有的文件名后缀和末尾分隔线。 |
| `skills/poteto-mode/playbooks/bug-fix.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线；删除原文未要求的模型速度选择。 |
| `skills/poteto-mode/playbooks/feature.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线。 |
| `skills/poteto-mode/playbooks/investigation.md` | `dc4938d` | 已审校 | 修复漏掉“追踪相关代码”并误加 how 路由的问题；移除标题文件名后缀和末尾分隔线。 |
| `skills/poteto-mode/playbooks/refactoring.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线。 |
| `skills/poteto-mode/playbooks/eval.md` | `dc4938d` | 已审校 | 核对盲测条件、随机试验数量、污染检查和意向治疗报告要求；未发现需修改的语义偏差。 |
| `skills/poteto-mode/playbooks/babysit.md` | `dc4938d` | 已审校 | 补回首行声明模式和 flaky 检查只重跑一次的要求；补足仅提交当前 diff 引起失败的限制。 |
| `skills/poteto-mode/playbooks/pause-safely.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线。 |
| `skills/poteto-mode/playbooks/multi-phase-plan.md` | `dc4938d` | 已审校 | 补足每个 PR 章节使用复选框的格式要求。 |
| `skills/poteto-mode/playbooks/opening-a-pr.md` | `dc4938d` | 已审校 | 核对标题、PR 正文结构、创建状态和工具回退规则；未发现需修改的语义偏差。 |
| `skills/poteto-mode/playbooks/worktree-cleanup.md` | `dc4938d` | 已审校 | 移除上游没有的仓库说明、标题文件名后缀和末尾分隔线；将模型设置要求收窄为推理档位。 |
| `skills/poteto-mode/playbooks/autonomous-run.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线；将模型设置要求收窄为推理档位。 |
| `skills/poteto-mode/playbooks/hillclimb.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线；核对停止谓词、测量门禁和每轮提交规则。 |
| `skills/poteto-mode/playbooks/perf-issue.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线；核对性能箴言次序、停止条件和测量要求。 |
| `skills/poteto-mode/playbooks/runtime-forensics.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线；改正模型配置只涉及推理档位的表述。 |
| `skills/poteto-mode/playbooks/trace-forensics.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线；改正模型配置和改前/改后制品对比的表述。 |
| `skills/poteto-mode/playbooks/authoring-a-skill.md` | `dc4938d` | 已审校 | 核对技能校验、工具回退和正文删减规则；未发现需修改的语义偏差。 |
| `skills/poteto-mode/playbooks/prototype.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线；将 prior art 译为“先例”。 |
| `skills/poteto-mode/playbooks/session-pickup.md` | `dc4938d` | 已审校 | 修正长会话记录由子智能体解析的表达及路由裁决措辞；移除标题文件名后缀和末尾分隔线。 |
| `skills/poteto-mode/playbooks/visual-parity.md` | `dc4938d` | 已审校 | 移除标题文件名后缀和末尾分隔线；核对基线不可变、非零差异失败等门禁。 |
| `skills/principle-attack-the-premise/SKILL.md` | `dc4938d` | 已审校 | 核对失败门禁触发条件、检验前提的顺序和观察方式；未发现需修改的语义偏差。 |
| `skills/principle-boundary-discipline/SKILL.md` | `dc4938d` | 已审校 | 核对边界校验、内部类型信任与纯函数要求；未发现需修改的语义偏差。 |
| `skills/principle-type-system-discipline/SKILL.md` | `dc4938d` | 已审校 | 核对品牌类型、边界解析、穷尽变体与权威 schema 派生要求；未发现需修改的语义偏差。 |
| `skills/principle-separate-before-serializing-shared-state/SKILL.md` | `dc4938d` | 已审校 | 核对默认分离、读取时合并及真实不变式下才串行化的限制；未发现需修改的语义偏差。 |
| `skills/principle-make-operations-idempotent/SKILL.md` | `dc4938d` | 已审校 | 核对崩溃重试后的收敛条件和对账要求；未发现需修改的语义偏差。 |
| `skills/principle-build-the-lever/SKILL.md` | `dc4938d` | 已审校 | 修正将“工作跨会话继续”误译为“需要继续审计”的提交条件。 |
| `skills/principle-fix-root-causes/SKILL.md` | `dc4938d` | 已审校 | 核对根因定义、合法状态判断和反掩盖要求；未发现需修改的语义偏差。 |
| `skills/principle-guard-the-context-window/SKILL.md` | `dc4938d` | 已审校 | 核对上下文超限后对阶段、范围和批量工作的约束；未发现需修改的语义偏差。 |
| `skills/principle-laziness-protocol/SKILL.md` | `dc4938d` | 已审校 | 核对决策单一来源与最小 diff 要求；未发现需修改的语义偏差。 |
| `skills/principle-minimize-reader-load/SKILL.md` | `dc4938d` | 已审校 | 核对读者负荷两个维度、状态作用域顺序及 30 秒检验阈值；未发现需修改的语义偏差。 |
| `skills/principle-outcome-oriented-execution/SKILL.md` | `dc4938d` | 已审校 | 核对终态优先、过渡破坏条件及验证护栏；未发现需修改的语义偏差。 |
| `skills/principle-exhaust-the-design-space/SKILL.md` | `dc4938d` | 已审校 | 核对代码库无先例、2 到 3 个竞争原型及体验决策的适用范围；未发现需修改的语义偏差。 |
| `skills/principle-experience-first/SKILL.md` | `dc4938d` | 已审校 | 将 `user delight` 从“惊喜”修正为“愉悦”，以免把用户体验原则收窄为惊喜效果。 |
| `skills/principle-subtract-before-you-add/SKILL.md` | `dc4938d` | 已审校 | 核对先删后建、观测用法和不添加推测性守卫等规则；未发现需修改的语义偏差。 |
| `skills/principle-redesign-from-first-principles/SKILL.md` | `dc4938d` | 已审校 | 核对从新需求反推整体设计、传播至所有引用及增量交付要求；未发现需修改的语义偏差。 |
| `skills/principle-prove-it-works/SKILL.md` | `dc4938d` | 已审校 | 核对真实制品验证、代理信号排除及脚本化复核条件；未发现需修改的语义偏差。 |
| `skills/principle-test-behavior-not-implementation/SKILL.md` | `dc4938d` | 已审校 | 核对行为与实现的区分、双向变更测试及错误断言边界；未发现需修改的语义偏差。 |
| `skills/principle-explain-the-number/SKILL.md` | `dc4938d` | 已审校 | 核对预先决策、噪声底、限制因素和测量对象排除项；未发现需修改的语义偏差。 |
| `skills/principle-sequence-verifiable-units/SKILL.md` | `dc4938d` | 已审校 | 移除原文没有的“先搭脚手架，再开发功能”；其余单元检查和提交顺序保持。 |
| `skills/principle-foundational-thinking/SKILL.md` | `dc4938d` | 已审校 | 补回 commit 保持小且单一目的的要求；核对数据形态、并发共享与脚手架先行规则。 |
| `skills/principle-model-the-domain/SKILL.md` | `dc4938d` | 已审校 | 核对领域数据结构、非法状态、分支及拒绝过度建模的条件；未发现需修改的语义偏差。 |
| `skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md` | `dc4938d` | 已审校 | 核对协调破坏性变更的适用前提和新契约测试要求；未发现需修改的语义偏差。 |
| `skills/principle-never-block-on-the-human/SKILL.md` | `dc4938d` | 已审校 | 核对可逆/不可逆操作边界和异步监督规则；未发现需修改的语义偏差。 |
| `skills/principle-encode-lessons-in-structure/SKILL.md` | `dc4938d` | 已审校 | 核对无法结构化编码时的后备指令和推论；未发现需修改的语义偏差。 |
| `docs/harness/claude-code.md` | `dc4938d` | 已审校 | 补足“打开待办清单或复制步骤到待办工具”的映射；移除末尾上游没有的分隔线。 |
| `skills/arena/SKILL.md` | `dc4938d` | 已审校 | 核对候选派发、供应商隔离、盲评、基底选择、嫁接与验证流程；未发现需修改的实质偏差。 |
| `skills/swarm/SKILL.md` | `dc4938d` | 已审校 | 核对切片覆盖、模型竞速、worker 证据、缺席处理及汇总门槛；未发现需修改的语义偏差。 |
| `skills/interrogate/SKILL.md` | `dc4938d` | 已审校 | 核对范围、对抗简报、运行验证和 findings 保留规则；未发现需修改的语义偏差。 |
| `skills/figure-it-out/SKILL.md` | `dc4938d` | 已审校 | 移除原文未要求的模型速度选择；将验证装置纠正为 harness 的语境含义。 |
| `skills/create-verification-skill/SKILL.md` | `dc4938d` | 已审校 | 将测试 harness 按验证装置解释；恢复上游示例目录链接的原始 href。 |
| `skills/maintain-verification-skill/SKILL.md` | `dc4938d` | 已审校 | 将测试 harness 相关用语改为验证装置，避免与运行宿主环境混淆。 |
| `skills/tdd/SKILL.md` | `dc4938d` | 已审校 | 移除上游没有的末尾分隔线；核对 TDD 触发边界、先失败后修复顺序、替代方案和报告证据。 |
| `skills/correct/SKILL.md` | `dc4938d` | 已审校 | 核对错误类别重复门槛、分层修复、真实旧错验证和例外批准要求；未发现需修改的语义偏差。 |
| `skills/create-formal-verification-skill/SKILL.md` | `dc4938d` | 已审校 | 核对目标、工具选择、性质失败验证和交接边界；未发现需修改的语义偏差。 |
| `skills/maintain-formal-verification-skill/SKILL.md` | `dc4938d` | 已审校 | 将形式化验证语境中的 `harness` 译为验证装置，避免与宿主环境混淆；核对状态分类和报告流程，并修正“无影响”项中残留的宿主误译。 |
| `skills/benchmark-checklist/SKILL.md` | `dc4938d` | 已审校 | 将 Hillclimb `harness` 明确为测量装置；核对次数、交替运行、上限算术和结论门槛。 |
| `skills/blast-radius/SKILL.md` | `dc4938d` | 已审校 | 移除原文没有的 `why` 技能路由；修正证据阶梯第一项，准确表达“仅凭口头主张无证据”。 |
| `skills/automate-me/SKILL.md` | `dc4938d` | 已审校 | 移除原文没有的模型速度选择；核对历史切片、用户澄清、撰写和发布边界。 |
| `skills/bro/SKILL.md` | `dc4938d` | 已审校 | 移除原文没有的末尾分隔线；核对重述、禁用行话和简洁要求。 |
| `skills/how/SKILL.md` | `dc4938d` | 已审校 | 核对只读架构说明、子智能体宿主映射与输出不得大幅改写的要求；未发现需修改的语义偏差。 |
| `skills/in-your-own-words/SKILL.md` | `dc4938d` | 已审校 | 移除原文没有的末尾分隔线；核对复述用户目标与问题的要求。 |
| `skills/poteto-help/SKILL.md` | `dc4938d` | 已审校 | 删除原文没有的清单跳过规则和编排剧本说明；修正 `statechart` 功能描述；更新中文仓库安装命令。按 `poteto-mode` 中更具体的平台说明统一 `/loop` 描述；上游 `poteto-help` 对其平台支持存在矛盾。 |
| `skills/recall/SKILL.md` | `dc4938d` | 已审校 | 删除原文没有的 `why` 技能路由及模型速度选择；恢复按来源派发调查子智能体的步骤。 |
| `skills/show-me-your-work/SKILL.md` | `dc4938d` | 已审校 | 将评审模型条件从“不同家族”修正为“不同供应商”；删除原文没有的速度选择、末尾分隔线及其后多余空行。 |
| `skills/ketchup/SKILL.md` | `dc4938d` | 已审校 | 补回“无变化且无待决事项时说明并停止”的完成条件。 |
| `skills/ketchup-video/SKILL.md` | `dc4938d` | 已审校 | 将渲染失败后的 `calls` 明确为待用户处理的行动项。 |
| `skills/make-bot-ui/SKILL.md` | `dc4938d` | 已审校 | 核对 webhook 密钥处理、HTTP 请求、重试边界、Tailscale 配置与验证步骤；未发现需修改的语义偏差。 |
| `skills/no-comments/SKILL.md` | `dc4938d` | 已审校 | 删除原文没有的模型速度选择与末尾分隔线；核对审查拒绝条件、根因修复范围、批准门槛和报告项。 |
| `skills/teach/SKILL.md` | `dc4938d` | 已审校 | 删除原文没有的 `why` 默认收窄规则；修正教学过程说明及“dense paragraph”的误译。 |
| `skills/technical-writing/SKILL.md` | `dc4938d` | 已审校 | 澄清规则会让句子变差时应保留原句，而非误译为“不应用规则”；核对句式、阈值及文档模式要求。 |
| `skills/typescript-best-practices/SKILL.md` | `dc4938d` | 已审校 | 移除原文没有的类型示例；修正 `as` 风险、全定义类型和对象参数措辞；删除多余末尾分隔线。 |
| `skills/unslop/SKILL.md` | `dc4938d` | 已审校 | 移除未在上游规则中出现的类别、示例与中文规则扩展，保留稳定规则编号并恢复直接对应原文的规则范围。 |
| `docs/guide/README.md` | `dc4938d` | 已审校 | 恢复目录中被改动的相对链接路径；核对 10 篇指南的导航顺序与描述。 |
| `docs/guide/01-setup.md` | `dc4938d` | 已审校 | 修正“中文版尚未发布”的过时说明，并给出中文 Agent Skills 的安装命令；核对模型预算、角色继承和验证技能提议。 |
| `docs/guide/02-poteto-mode.md` | `dc4938d` | 已审校 | 将 Opening a PR 剧本描述修正为“可在 worktree 中工作”，避免误写成每次都会使用 worktree；核对 prompt、路由和并行隔离说明。 |
| `docs/guide/03-understand.md` | `dc4938d` | 已审校 | 核对只读调查、`/how`、`/why`、`/teach`、`/recall` 与 Session pickup 的职责和顺序；未发现需修改的语义偏差。 |
| `docs/guide/04-design.md` | `dc4938d` | 已审校 | 恢复图片嵌入；将 `/arena` 的模型隔离从“不同家族”修正为“不同供应商”；统一 race arms 译法。 |
| `docs/guide/05-build-and-clean.md` | `dc4938d` | 已审校 | 将测量与测试语境中的 `harness` 分别译为测量装置和测试设施，避免误译为宿主环境；核对性能、TDD 与清理说明。 |
| `docs/guide/06-verify-and-ship.md` | `dc4938d` | 已审校 | 恢复图片和相对链接；删除上游没有的“一次合并所有修复”行为；澄清 Shipping 的启动条件与评审模型供应商要求。 |
| `docs/guide/07-overnight.md` | `dc4938d` | 已审校 | 恢复图片；明确“im going to bed”是会话级覆盖；将评审模型条件与待决事项表述修正为不同供应商及用户可读用语。 |
| `docs/guide/08-principles.md` | `dc4938d` | 已审校 | 将 `dead weight` 改为清晰的“冗余部分”；核对 24 条原则的分类、行为说明和链接。 |
| `docs/guide/09-make-it-yours.md` | `dc4938d` | 已审校 | 恢复相对链接前缀；移除技能链接文字前的多余空格；核对 `/automate-me`、`/reflect`、`/correct` 和技能评测边界。 |
| `docs/guide/10-recipes-and-pitfalls.md` | `dc4938d` | 已审校 | 恢复图片嵌入；将 ketchup 的待决事项改为面向读者的表述；核对配方示例、触发条件和常见误用。 |
| `skills/architect/SKILL.md` | `dc4938d` | 已审校 | 将 description 收窄到上游的草拟类型、签名和模块结构并跟进实现，删除原译文额外加入的设计评判条件。 |
| `skills/create-verification-skill/references/feature-map-example/README.md` | `dc4938d` | 已审校 | 核对运行前置条件、操作方式、证据要求及功能文件章节契约；保留机器解析的英文章节名和命令。 |
| `skills/create-verification-skill/references/feature-map-example/create-note.md` | `dc4938d` | 已审校 | 核对浏览器和 CLI 创建流程、取消路径、保存验证、命令参数与清理要求；保留 UI 文案和命令字面值。 |
| `skills/create-verification-skill/references/feature-map-example/search.md` | `dc4938d` | 已审校 | 核对工具栏、键盘与 CLI 搜索路径、空状态、归档行为、等待条件和证明制品。 |
| `skills/no-comments/references/comment-sicko.md` | `dc4938d` | 已审校 | 保留派生后的固定首条输出、豁免范围、`MUST KILL`/`REVIEW` 标记和只报告不改代码的边界；将 `commented-out corpses` 改为清晰中文。 |
| `skills/no-prose/SKILL.md` | `dc4938d` | 已审校 | 核对范围盘点、先编码再删文、盲测条件、预注册门槛及报告要求；未发现需要改变行为的偏差。 |
| `skills/poteto-help/references/prompting.md` | `dc4938d` | 已审校 | 核对提示词要素、上下文准备、设计与计划顺序、离开前要求及简短跟进示例。 |
| `skills/poteto-help/references/recipes.md` | `dc4938d` | 已审校 | 核对缺陷、构建、设计、评审、交付与离开/返回示例；命令、技能名和提示词字面值保持不变。 |
| `skills/poteto-mode/references/bugbot-triage.md` | `dc4938d` | 已审校 | 核对 fix/dismiss/ask 分类、风险边界、候选模式置信度、例子和来源；保留需人工判断的高风险类别。 |
| `skills/poteto-mode/worker.md` | `dc4938d` | 已审校 | 核对启动指令、验收门槛、阻塞条件、提问边界、PR 格式与证据链接要求；收紧“bar”和暂停条件的译法。 |
| `skills/principles.md` | 中文仓库新增索引 | 已核对 | 此文件不是上游逐字翻译；核对了 24 条原则的编号、分组、技能链接及说明与目录结构的一致性。 |
| `skills/reflect/SKILL.md` | `dc4938d` | 已审校 | 核对会话范围、长期有效条件、事实与一次性信息的筛选、技能修改批准和禁止推送的限制。 |
| `skills/reframe/SKILL.md` | `dc4938d` | 已审校 | 核对问题歧义处理、术语数量和排序、相邻领域类比、来源核实及重写步骤；保留原文无标题结构。 |
| `skills/sharpen/SKILL.md` | `dc4938d` | 已审校 | 核对四项深挖要求、原型实验和产品偏好决策的边界；保留原文无标题结构。 |
| `skills/statechart/references/render.md` | `dc4938d` | 已审校 | 核对渲染工具、资源限制、类名、图表约定、CSS 优先级和 SVG 插入位置；保留代码与配置字面值。 |
| `skills/typescript-best-practices/references/patterns.md` | `dc4938d` | 已审校 | 核对各类型模式、判别联合、收窄顺序、边界校验和示例约束；代码块及 API 名称保持不变。 |
| `skills/why/SKILL.md` | `dc4938d` | 已审校 | 移除 description 中上游未要求的 MCP 探索、强制并行查询及新增证据来源清单；恢复按记录作答的原触发范围。 |

README 已简要说明仓库功能、目录、上游关系、安装与同步方式；安装命令为 `npx skills add chengzige7813/pstack-zh-CN`。这属于仓库说明，不是上游译文。

### 本批次检查

- `scripts/check_localization.py`：通过，60 个技能及本地链接有效。
- `scripts/check_upstream.py`：通过，上游仍处于记录基线 `dc4938dcef15a2b1417cc5457a2e3a5b1bdade37`。
- `git diff --check`：通过；审校中发现并清除了 `skills/show-me-your-work/SKILL.md` 末尾多余空行后复查通过。
- 审校覆盖核对：基线之后 `skills/` 和 `docs/` 的 105 个差异路径均可在本表找到，未登记路径为 0。

### 下一轮接手

1. 检查 Git 状态、当前 HEAD、`upstream` 和记录基线。
2. 计算审校起点以来的提交差异及当前工作区差异，排除已记录文件，确定新增待审范围。
3. 逐文件对照当前固定上游版本，记录偏差、修正和未决事项；不要用已通过的机器检查代替语义审校。
4. 完成后重新运行本地化、上游基线和 diff 检查，并更新本文件。本轮未提交或推送。

逐文件核对责任主体、动作、前置条件、例外、否定范围、步骤顺序、权限、数值、停止条件和完成标准；同时核对标题结构、重复或遗漏内容、术语及本地链接。发现的语义不确定项列在交接或审校记录中，不要在译文里猜写。

## 完成当前审校的判据

- 审校起点之后的每个译文文件均已对照其上游文件审校，未审文件和待裁决内容明确列出。
- 语义与结构问题处理完毕后，重新运行 `scripts/check_localization.py`、`scripts/check_upstream.py` 和 `git diff --check`。
- 只有逐文件审校完成且相关检查通过后，才将这批译文标记为可提交；不要在本进度文件中将其描述为“完美”或无条件准确。

## 后续维护

- 每次上游更新后先运行 `git fetch upstream` 和 `scripts/check_upstream.py`，审阅变化并完成对应中文更新后，才推进 `.upstream-baseline`；不要用合并上游文件的方式覆盖中文版本。
- 每次翻译交付都运行本地化检查，并由维护者完成语义对照；把审校过的上游版本、检查结果和未决事项记入对应 PR 或维护记录。
- 术语仅在译法稳定且会重复使用时加入 `TRANSLATION-GLOSSARY.md`。
- `origin` 已配置为公开中文仓库，`upstream` 保持只读。公开或推送仍须由仓库维护者明确授权。

## 交接更新规则

每次接手时先核对 Git 状态、实际 HEAD、上游基线和当前差异。完成一批文件后更新本文件，记录完成的文件范围、对应上游版本、运行的检查及结果、剩余工作和需要维护者裁决的问题。旧检查结果不能替代本次修改后的重新验证。
