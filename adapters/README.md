# adapters/ — 多平台适配层

**一核多适配器**：规则本体只维护一份（`core/` + `metrics.json`），各平台用薄壳 loader 指向它。改规则只改 `core/`，所有平台自动跟随。

## 设计原则：收敛，而非堆砌

`AGENTS.md` 已是 AI agent 工具的事实标准（由 Agentic AI Foundation / Linux Foundation 托管，6 万+ 仓库采用）。因此本项目**不为每个工具单独写一份适配器**——绝大多数工具读仓库根的 [`../AGENTS.md`](../AGENTS.md) 即可开箱可用。

只保留四类入口：

| 入口 | 文件 | 服务对象 |
|------|------|----------|
| **通用（首选）** | 仓库根 [`../AGENTS.md`](../AGENTS.md) | 读 AGENTS.md 的所有工具 |
| **Cursor 规则** | `cursor/.cursor/rules/deai.mdc` | 需要 `globs` 自动拦截 `*.md` 时 |
| **Claude Code 命令** | `claude-code/commands/*.md` | 需要 `/deai`、`/deai-scan`、`/deai-fix` 斜杠命令时 |
| **通用 skills** | `portable-skill/SKILL.md` | OpenClaw、Hermes 等 skills 约定的框架 |
| **Workbuddy** | `workbuddy/skill.yaml` | 多 Agent 流水线（Scan → Rewrite → Polish） |
| **纯 system prompt** | `codex/system_prompt.txt` | 只能塞一段提示词、无法读文件的场景（自包含压缩版） |

## 兼容性表

> ⚠️ **诚实声明**：下表「机制」栏是根据各工具公开的加载约定推断的；**只有标注「已实测」的才是本项目实际验证过的**。其余为「理论兼容」——欢迎实测后提 PR 更新本表。各平台约定会随版本变化，安装前请对照该平台最新文档。

| 工具 | 读取机制 | 装法 | 状态 |
|------|----------|------|------|
| **Claude Code** | `AGENTS.md` / `.claude/` skills / commands | 仓库根 `AGENTS.md`，或复制 `claude-code/commands/*` 到 `.claude/commands/` | ✅ 已实测（v3.0.0，[eval 报告](../eval/RESULTS.md)：检测召回 100%） |
| **Cursor** | `.cursor/rules/*.mdc`（`globs` 自动触发）+ `AGENTS.md` | 把 `cursor/.cursor/` 放到项目根 | ⚪ 理论兼容 |
| **Codex CLI** | `AGENTS.md`（层级合并） | 仓库根 `AGENTS.md` | ⚪ 理论兼容 |
| **Grok CLI** | `AGENTS.md` 家族 + `CLAUDE.md` / `.claude/`（skills、rules） | 仓库根 `AGENTS.md`，两种格式都能吃 | ⚪ 理论兼容 |
| **Hermes Agent** | `AGENTS.md` + skills 体系 | 仓库根 `AGENTS.md`，或 `portable-skill/` | ⚪ 理论兼容 |
| **OpenClaw** | skills 体系（模型无关） | `portable-skill/SKILL.md` + `core/` 放入 skill 目录 | ⚪ 理论兼容 |
| **Copilot / Gemini CLI / Windsurf / Zed / Aider / Roo Code / Junie** | `AGENTS.md` | 仓库根 `AGENTS.md` | ⚪ 理论兼容 |
| **Workbuddy** | Agent Node + I/O schema | `workbuddy/skill.yaml`（字段名对照你所用版本微调） | ⚪ 理论兼容 |

图例：✅ 已实测 · ⚪ 理论兼容（按公开约定推断，未验证）

## 共同约定

所有入口都遵循同一套：

- **分轮加载** `core/` 四模块（scan / micro / macro / polish），不一次全读——上下文有限的工具尤其重要。
- **输出契约**：诊断表 → before/after → 终稿。
- **红线**：不过度修改人写文本、不虚构出处、保留真实医疗提示。
- **数值判断**交给 `cli/renwei_lint.py`（不烧 token），不靠模型目测。

## 想加新平台？

先问一句：**它读 `AGENTS.md` 吗？** 读的话什么都不用做，直接在上表加一行即可。只有当某平台有**独特的加载机制**（如 Cursor 的 `globs`、Workbuddy 的多 Agent schema）时，才值得新增一个薄壳文件。
