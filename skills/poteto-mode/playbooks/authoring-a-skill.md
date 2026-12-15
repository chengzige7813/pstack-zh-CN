### 创建或修改技能

**你决定技能的表达方式。**

1. 使用你所在环境的技能创作工具：Cursor 内置的 `create-skill`，或其他环境中的 Anthropic `skill-creator`。两者都不可用时，遵循 [Agent Skills 格式](https://agentskills.io)。
2. 校验技能：frontmatter 包含 `name` 和 `description`；引用的文件都存在；跨技能链接都能解析。
3. 结构性行为添加测试用例；主观内容跳过测试。
4. 执行 **Opening a PR** 剧本。

拿不准时，优先删除。只保留会改变决策的正文。直接说明要做什么，省略理由。只有规则本身不易理解时才解释。语气与任务范围相称。按 **encode-lessons-in-structure** 原则技能指向类型、README、配置等结构性事实来源。通过路径委派给其他技能，不要重复它们的规则。反复出现但尚未被技能覆盖的工作流，提议新增技能。

**回应：** 技能摘要、关键设计决策、校验说明。
