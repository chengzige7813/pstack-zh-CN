---
name: how
description: 用于回答“X 是如何工作的”、修改前的代码走读，以及代码应放在哪里、由哪个模块负责、应属于哪一层等问题。解释子系统架构、运行时流程和上手所需的心智模型。询问设计动机时使用 why。
disable-model-invocation: true
---

# How

探索代码库，回答“X 是如何工作的”。

如果问题范围有歧义，先说明你的理解，再开始探索。用户可以纠正方向。

## 1. 解释

派生一个只读的通用子智能体，让它一次完成探索和讲解：在 Cursor 中使用 `Task`，参数为 `subagent_type: generalPurpose` 和 `readonly: true`；在 Claude Code 中使用 `Agent`（`subagent_type: general-purpose`）；在 OpenCode 中使用 `task`（`subagent_type: general`）；在 Codex 中使用 `spawn_agent`。如果宿主环境没有子智能体工具（例如未安装扩展的 Pi），你自己探索并撰写讲解。向子智能体提供用户的问题和以下要求：

> 你要为资深工程师撰写架构说明。探索代码库，并写出一份解释，让一位不熟悉该领域的资深工程师读完后能建立扎实的心智模型，足以有信心开始处理相关工作。你对代码库只有只读权限。

## 2. 呈现

呈现子智能体的输出。可以为了清晰或补充对话上下文而做轻微编辑，不要大幅改写。
