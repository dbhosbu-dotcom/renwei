# Changelog

## v3.1.1 — 虚构类实测 + 贡献基建 + 社交卡片

- **新增 `eval/fiction-cases.jsonl`**：10 案虚构类测试集（8 正例 + 2 负例），覆盖 F1–F6、F9、F10。
- **新增 `eval/RESULTS-fiction.md`**：实测报告。确定性检出 6/6、负例误报 0/2。
  关键验证：`fic-negative-01`（"风推开了门""夜色压下来"）确认 `--profile fiction` 下规则 38 被正确禁用，拟人化笔法未被误伤——profile 覆写机制按设计工作。
- **修复 F1 对话标签漏检**：原正则只匹配后置标签（`"…"，他说`），漏掉中文小说最常见的前置写法（`老张说："…"`）。由本轮 eval 发现。
- **记录已知限制**：book 级指标阈值有 `max(1,…)` 下限，短样本上单次出现不告警。不改——为短样本调低会让全书检测过敏。
- **新增 `CONTRIBUTING.md`** 与 4 个 issue 模板（baseline 实测 / 虚构案例 / 平台实测 / 新规则提议），明确项目最缺的两样东西。
- **新增社交分享卡片**：`cli/build_social_card.py` 生成 `docs/og.png`(1200×630) 与 `docs/social-preview.png`(1280×640)，两个页面接入 og:image / twitter:card。


## v3.1.0 — 虚构类 profile + 工业批处理 + 宣传页

- **新增 `profiles/` 规则覆写机制**：`domains/` 只能换示例，profile 能改规则本身（禁用/放宽/新增）。
- **新增 `profiles/fiction`（MVP）**：小说与剧本。禁用规则 38（去拟人化——「风推开了门」在小说里是笔法）、16、39；放宽 43/12/13/44/37 阈值；把规则 35/36 映射为主线漂移与设定矛盾；新增 F1–F10 虚构专属（对话同质化、情绪直述、万能场景开头、陈腐身体反应、设定漂移、伏笔未回收、节拍平均、角色 OOC、视角泄漏、副词过载）。
- **CLI 工业化**：`--profile` 规则覆写、`--per-file` 逐文件报告、`--csv` 导出、`--quiet` 只报问题；退出码可接 CI。
- **新增 `docs/index.html`** 完整宣传页：10 个板块——痛点、153→82 字完整 before/after、九大维度规则总览、长上下文五条护城河详解、双通道架构、实测数据（含 baseline 缺失的坦白）、虚构类 profile、平台兼容、分层定价、6 条 FAQ。单文件零依赖，可用 GitHub Pages 直接托管。
- 已知缺口：F1–F10 尚无 eval 案例，检测效果未经实测；类型细分（言情/悬疑/古风）与网文节奏未覆盖。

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
