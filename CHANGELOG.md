# Changelog

## Unreleased（v3.0.1 待办）

由 v3.0.0 eval 实测（见 `eval/RESULTS.md`）暴露的两项：

- **破折号预算自查**：实测发现模型在润色阶段会自行引入破折号滥用（每千字 6 个，规则 44 要求 ≤1）。拟在 `core/rules-polish.md` 增加润色后自查提示。
- **eval 案例分型**：`health-01` / `tech-02` 的金标准含原文不存在的外部事实，模型正确地标注缺口而非编造（规则 39），却因相似度低被误判为表现差。拟把案例分为「A 类·可自足修复」与「B 类·需外部知识」，分别用相似度与「是否拒绝幻觉」评分。
- **baseline 对照**：欢迎贡献未加载本 skill 的独立模型运行结果。

## v3.0.0 — 工程化与多平台架构

结构性重构（规则内容不变，仍为 51 条）：

- **修复**：SKILL.md 中 59 处编码乱码（26 个丢失汉字按上下文逐字补回）。
- **新增** `metrics.json`：把规则 44-51 等散落散文中的量化阈值抽成机器可读字典。
- **重构**：单体 SKILL.md（1316 行）拆为「编排器 + 四核心模块」——`core/rules-scan|micro|macro|polish.md`，支持按需/分轮加载。
- **新增输出契约**：诊断表 → before/after → 终稿。
- **新增** `AGENTS.md`（仓库根）：通用适配器入口。AGENTS.md 已是 agent 工具事实标准，Claude Code / Codex / Cursor / Grok CLI / Hermes / Copilot / Gemini CLI / Windsurf / Zed / Aider 等均可直接读取。
- **新增** `adapters/`：平台专属入口——Cursor(.mdc)、Claude Code(commands)、通用 skills 变体（OpenClaw/Hermes）、Workbuddy(skill.yaml)、纯 system prompt 压缩版；并附「已实测 vs 理论兼容」兼容性表，避免虚假宣称。
- **新增** `domains/`：健康 / 科技商业 / 通用非虚构 三个可插拔领域示例包。
- **新增** `cli/renwei_lint.py`：不依赖大模型的确定性检测器。
- **新增** `eval/`：10 案 3 领域测试集（含负例陷阱）+ 评分维度。
- **新增** 仓库骨架：README、LICENSE(MIT)、.gitignore。
- **收拢** `references/` 参考指南进包内，修复引用断裂。

## v2.2.0 及以前

见 SKILL.md 内的规则演进说明与 `.workbuddy/memory/`。规则从 v1.0（19 条）→ v2.2（51 条 / 8 PART）。
