# 上游同步

## 基线

| 项 | 值 |
|---|---|
| 同步源 | `https://github.com/backnotprop/pstack.git` |
| 上游分支 | `main` |
| 本地化所依据的上游 commit | 见 [`.upstream-baseline`](.upstream-baseline) |
| 比较范围 | 上游仓库的全部文件 |

`upstream` 是只读远端。本地化分支不会合并上游英文文件，否则会覆盖实际运行的中文指令。

## 检查变化

先更新上游引用，再运行差异检查：

```bash
git fetch upstream
python scripts/check_upstream.py
```

检查结果按 `A`（新增）、`M`（修改）、`D`（删除）和 `R`（重命名）列出上游文件变化。退出码 `0` 表示基线未变化，`1` 表示有待处理变化，其他非零值表示检查失败。

## 处理新增、修改与删除

1. 从变化文件中判断哪些内容进入 Agent 运行时，哪些只是人读文档或测试材料。
2. 新增的运行时文件按原路径创建中文版本。`SKILL.md` 的 frontmatter 结构和 `name` 保持兼容；只翻译自然语言值。
3. 修改文件时逐项核对条件、步骤、权限、停止条件、阈值、引用和完成标准。不要把上游改动整体覆盖到中文文件。
4. 删除或重命名前，搜索所有引用该路径的 skills、playbooks、docs 和 scripts。确认无有效引用后再同步删除或改名。
5. 更新 [.upstream-baseline](.upstream-baseline)，并在下方同步记录中写入上游 commit、变更文件和已处理范围。
6. 运行 `python scripts/check_localization.py`，检查 frontmatter、目录名和本地链接。未翻译或未审阅的文件要明确列出，不得把它们标记为完成。

## 翻译约束

- Agent 加载的 `skills/<name>/SKILL.md` 使用中文自然语言。
- 保持 `name` 值、技能目录名、slash command、工具和参数标识符、文件路径、URL、代码块中的命令及机器可解析字段名不变。
- 翻译说明性标题时，保持标题层级，并同步更新指向标题的锚点。
- 翻译子智能体 prompt 和自然语言示例。量化限制、步骤顺序、分支条件及停止条件不得弱化。
- 术语统一遵循 [TRANSLATION-GLOSSARY.md](TRANSLATION-GLOSSARY.md)。

## 同步记录

| 日期 | 上游 commit | 处理内容 | 维护 commit |
|---|---|---|---|
| 基线建立时 | `dc4938dcef15a2b1417cc5457a2e3a5b1bdade37` | 建立中文运行版；仍需逐文件核验与上游语义一致。 | 未提交 |
