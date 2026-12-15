# PStack 中文本地化

本仓库将 PStack 的 Agent Skills、使用指南和工程原则本地化为简体中文，供 Agent 直接读取，也供中文开发者学习和使用。技能名称、目录、命令、参数、工具名和引用路径保留上游标识，以维持运行时兼容。

## 仓库内容

- [`skills/`](skills/)：中文 skills、playbooks、principles 和按需读取的 references。
- [中文指南](docs/guide/README.md)：介绍安装、使用流程和常见任务。
- [24 条工程原则索引](skills/principles.md)：原则说明、适用时机及对应技能。
- [翻译术语表](TRANSLATION-GLOSSARY.md)：记录固定译法和保留的运行时标识。

## 上游关系

本地化基于 [`backnotprop/pstack`](https://github.com/backnotprop/pstack)。PStack 最初由 poteto 发布在 [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack)。本仓库独立维护中文译文；上游新增或变更不会自动覆盖译文。

本仓库保留原作者署名和 MIT 许可，不代表上游认可或维护。来源与许可详情见 [NOTICE.md](NOTICE.md) 和 [LICENSE](LICENSE)。

## 安装

支持 Agent Skills 的工具可通过以下命令安装：

```bash
npx skills add chengzige7813/pstack-zh-CN
```

按提示选择要安装的技能和目标 Agent。

## 同步上游

`upstream` 用于读取上游更新，`origin` 指向本中文仓库。检查上游变化：

```bash
git fetch upstream
python scripts/check_upstream.py
```

检查器只报告基线之后的变化，不会覆盖译文。审阅和更新步骤见 [SYNC.md](SYNC.md)。
