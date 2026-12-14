# Bugbot 分诊

当 Babysit 剧本（`../playbooks/babysit.md`）处理 Bugbot 或自动化评审评论时，使用本参考。目标不是默认忽略 Bugbot，而是避免把每条评论都当成必须修改代码的要求。

## 判断标准

采取行动前，为每条 Bugbot 线程分类：

- `fix`：评论指出了合理的正确性、安全、隐私、数据丢失、鉴权、计费、迁移、幂等、竞态或已发布行为问题。在拥有该代码的最低 PR 中修复，然后回复 commit SHA 并解决该线程。
- `dismiss`：评论符合已记录的低风险噪音模式，且当前代码或上下文能证明无需改代码。回复简短理由并解决该线程。
- `ask`：评论涉及新问题、高严重性、安全、隐私、数据，或存在歧义。不要猜测，询问用户。

拿不准时就询问。跳过嘈杂的代码质量评论代价很低；漏掉真实的数据或安全缺陷代价很高。

## 已知模式格式

以后用以下格式添加模式：

```markdown
### <short pattern name>

- Confidence: candidate | recurring | strong
- Skip when: <conditions that must be true>
- Do not skip when: <risk boundaries>
- Example signal: <phrases or code context that identify the pattern>
- Source: <PR/comment URL or short historical note>
```

一个或两个实例使用 `candidate`。多次真实驳回后使用 `recurring`。只有模式范围明确、反复验证且风险低时才使用 `strong`。

## 可重复出现的候选跳过模式

### 有意的 UI 或设计系统视觉变化

- Confidence: candidate
- Skip when: PR 描述、截图、设计评审或附近代码已明确说明视觉变化，而 Bugbot 评论只是在重复说明共享视觉默认值发生变化。
- Do not skip when: 评论涉及可访问性、焦点可见性、键盘导航、颜色对比度或组件 API 契约，而 PR 并未有意修改这些内容。
- Example signal: 关于焦点轮廓、按钮尺寸、间距或共享组件视觉默认值的评论，负责人回复“有意如此”或“预期如此”。

### Bugbot 看不到的上层 PR 或堆叠内用法

- Confidence: candidate
- Skip when: Bugbot 指出导出项、组件、辅助函数或文件未使用，而当前代码托管平台的 PR 列表与 diff、上层堆叠 diff 或 PR 上下文能证明后续 PR 会使用它。
- Do not skip when: 当前 PR 不属于堆叠、符号是公共 API，或无法核实所谓的上层用法。
- Example signal: 评论称“导出的组件从未使用”，负责人回复“上层 PR 会用”。

### 并行实现期间的临时重复

- Confidence: candidate
- Skip when: PR 有意重复少量代码，让新旧路径并行运行，以便删除、替换或验证旧路径。
- Do not skip when: 重复代码影响安全、计费、数据访问或 API 行为；或明显可以通过长期共享抽象降低风险。
- Example signal: 评论称“明显重复”或“验证逻辑重复”，负责人说明旧路径即将删除，或重复逻辑有意局限于本地。

### 现有框架或组件不变量已覆盖警告

- Confidence: candidate
- Skip when: 当前 diff 或附近代码中可见的共享组件、框架契约、类型不变量或单一事实来源，已经保证了评论关注的条件。
- Do not skip when: 不变量只是被假设而未执行、依赖时序，或跨越可能产生值分歧的异步/状态边界。
- Example signal: 内层弹出层缺少最大高度，但共享弹出层已保证不超出视口；或局部值与传入值来自同一个已检查的数据源。

### 负责人声明的后续事项或延后清理

- Confidence: candidate
- Skip when: PR 负责人明确表示这是已知后续事项，当前 PR 没有加重该问题，且评论不涉及高风险领域。
- Do not skip when: agent 没有负责人输入、问题影响中高风险产品行为，或延后会合入新回归。
- Example signal: “之后再处理”或“以后会删掉”。

### 评论已撤回或明确判定为误报

- Confidence: recurring
- Skip when: 评论正文或后续 Bugbot 回复明确表示发现已撤回、符合规则或属于误报，且 agent 能在本地核实相关规则。
- Do not skip when: 高风险问题只有人工回复“误报”而没有解释。
- Example signal: 文件命名规则的评论正文指出文件已经符合要求。

## 默认询问

以下类别不得因为过去曾驳回过类似评论就自动跳过：

- 安全、隐私、鉴权、计费、数据保留、训练数据和权限边界问题。
- 高严重性问题。
- 迁移、schema、幂等、并发和跨系统行为问题。
- 建议的修复改动很小、且能明确降低风险又不改变产品意图。

历史数据表明，人类有时会驳回安全或数据流评论。这些属于负责人决策，不是团队通用的跳过规则。

## 最近 Babysit 运行中的候选经验

在 Babysit 期间或结束后，若发现对团队有帮助但尚未成熟的模式，可追加在此。多个 PR 验证后，将其晋升到上面的重复模式。

### 手动重做浏览器原生行为

- Confidence: candidate
- Skip when: 几乎从不跳过。diff 将浏览器原生行为换成手动实现（例如用 JS 定位克隆替代原生 sticky、转发 wheel/touch 事件替代原生滚动定位、用 mask/clip-path 替代绘制顺序遮挡）时，Bugbot 对这类代码提出的逻辑缺陷发现一直可靠。
- Do not skip when: 发现涉及事件转发缺口（wheel `deltaMode`、触控平移、边缘滚动链、点击偏移）、mask/clip 命中测试差异，或此类代码中的 observer 与 React 状态时序竞态。默认修复。
- Example signal: “mask 不影响命中测试”“overlay 阻止 wheel 滚动”“忽略 deltaMode”“在 React 应用状态前于 IntersectionObserver 回调中运行”。
- Source: 一次 sticky 遮挡 PR：六轮 Bugbot 检查、约十八条发现，全部修复，没有驳回。

### 契约测试漂移很容易核实，先运行测试

- Confidence: candidate
- Skip when: 不要跳过验证本身，它只需运行一条命令。PR 增加了固定协议或文档文字的契约测试（例如对 `SKILL.md` 做正则检查、对文档措辞做快照），而 Bugbot 声称“测试与文档不一致”（或相反）时，先在 PR 最新提交上运行该测试，再分类。测试失败就用实证确认主张；通过则可在驳回复中给出具体反证。
- Do not skip when: 不适用。这是验证捷径，不是驳回模式。注意，重复轮次中的倾向性驳回会在此失效：固定文案的测试会因前几轮修复改写文案而漂移。
- Example signal: 某 PR 的早期修复提交改写了被固定的段落；第七轮 Bugbot 评论称“契约测试漏掉修复前的等待”，而最新提交上的测试恰好在所述断言处失败。
- Source: 一次固定文案的 PR 经历八轮 Bugbot 检查；第七轮的主张属实，尽管此前每轮都已修复并解决评论。

### 同一 PR 后续提交已修复的过期安全评审发现

- Confidence: candidate
- Skip when: agent 安全评审（或类似工具）声称缺少鉴权/校验调用，而当前 PR 最新提交显然已包含完全相同的守卫和测试，通常是后续加固提交晚于该评审。
- Do not skip when: 涉及的辅助函数对当前主体不起作用、检查晚于受保护的副作用，或缺少覆盖该主体的测试。
- Example signal: 一条 HIGH 级“缺少授权检查”发现，但最新提交已在副作用发生前调用了完全相同的守卫。
- Source: 一次 webhook endpoint PR 的加固提交晚于安全评审运行。

### 扩大过窄的错误条件会掩盖真实错误

- Confidence: candidate
- Skip when: 发现要求把精确错误条件（特定 `errno`、错误码或状态类别）扩大成兜底条件，而当前精确条件表达了真实区别。典型情形是仅在 `ENOENT` 时回退依赖： “未安装二进制”与“命令已运行但失败”是不同情况。任何非零退出都重试，会让真实失败（找不到文件、认证过期、网络错误）再次走回退路径，随后报告回退错误并掩盖原始错误。
- Do not skip when: 精确条件漏掉同一类别中的情况（例如另一个代表“二进制不可用”的 `EACCES`），未处理路径会丢失数据或留下部分状态，或重试虽幂等但没有呈现原始错误。
- Example signal: “仅在 X 因 `ENOENT` 失败时才回退……即使存在可用的 Y 也不尝试”，而该回退的设计用途是处理依赖缺失，不是处理操作失败。
- Source: 一次 CLI 改名 PR 的回退只适用于二进制缺失，不适用于命令执行失败。
