# pstack 中文版

这是 pstack 的简体中文本地化仓库。Agent 直接读取中文 `skills/<name>/SKILL.md`，用户也可以阅读同一套技能和中文指南。技能名、目录、命令、参数、工具名和引用路径保持上游原样。

本仓库以 [`backnotprop/pstack`](https://github.com/backnotprop/pstack) 为同步源。pstack 最初由 poteto 发布在 [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack)。本仓库保留原作者署名与 MIT 许可，译文在本仓库独立维护。

## 安装

本地仓库尚未发布到远端，因此暂不提供可执行的 Skills CLI 安装命令。创建远端仓库并确认 owner 后，再补全安装地址。

选择需要的技能和目标 Agent。标准 Agent Skills 目录结构适用于支持该格式的 Agent，例如 Claude Code、Codex、Cursor、OpenCode 和 Pi。

## 阅读

- [中文指南](docs/guide/README.md)：介绍安装、路由、设计、验证、交付和常见使用方式。
- [24 条工程原则](skills/principles.md)：原则索引及适用时机。
- [翻译术语表](TRANSLATION-GLOSSARY.md)：记录固定译法和不可翻译的功能标识符。
- [同步流程](SYNC.md)：处理上游新增、修改和删除。

## 目录

- `skills/`：Agent 实际加载的中文 skills、playbooks 和按需读取的 references。
- `docs/guide/`：供人阅读的中文指南。
- `scripts/`：上游差异与翻译结构检查。
- `.upstream-baseline`：当前已处理的上游 commit。

## 更新上游

```bash
git fetch upstream
python scripts/check_upstream.py
```

检查器只报告基线之后的上游文件变化，不自动覆盖译文。按 [SYNC.md](SYNC.md) 审阅变化、更新中文内容和基线。

## 许可与来源

上游 pstack 与本仓库遵循 MIT 许可。保留 [LICENSE](LICENSE) 和原作者归属。译文是本仓库的本地化内容，不代表上游认可或维护。
