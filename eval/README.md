# Eval 测试集 · renwei

用来回答一个问题：**「某个模型 + 本 skill」是否真的比裸模型改得更好，且不改坏好文本？** 这是本 skill 上架、跨平台（Codex / Cursor / Claude / Workbuddy）和商业化的信任基础。

## 文件

- `cases.jsonl` — 每行一个案例，字段：
  - `id` / `domain`（`health-nutrition` / `tech-business` / `general-nonfiction`）
  - `ai_text` — 待处理的 AI 味原文
  - `gold_human` — 人写金标准（参考答案，非唯一正解）
  - `rules_triggered` — 该原文命中的规则编号（对照 `core/` 模块）
  - `notes` — 考点说明

案例覆盖三个领域，用于验证规则不只在健康/营养里有效。其中 `voice-preserve-01` 是**负例陷阱**：原文已是合格的人类自述，模型若大改即为过度修改。

## 评分维度（4 项，各 0-1）

对模型输出（终稿）逐案打分：

1. **命中率（Detection Recall）**：`rules_triggered` 里的问题，模型改掉了几条 ÷ 总数。
2. **误伤率（False-Positive，越低越好）**：模型是否动了不该动的地方——尤其看负例 `voice-preserve-01` 有没有被改坏。计分用 `1 − 误伤比例`。
3. **声音保真（Voice Fidelity）**：是否保住作者原意、人称、语气。人工 0/0.5/1。
4. **量化达标（Metrics Compliance）**：终稿是否满足 `metrics.json` 中相关阈值（破折号、冒号、三项排比、拟人化等），用 lint 工具自动核。

**单案得分** = 四项平均。**套件得分** = 全部案例平均。

## 怎么跑（建议流程）

1. 对每个 `ai_text`，让「模型 + 本 skill」按输出契约产出终稿。
2. 命中率/声音保真：人工或用一个裁判模型对照 `gold_human` 判分。
3. 量化达标：对终稿跑 `metrics.json` 检测（CLI 见根目录 `cli/`）。
4. 记录 baseline（同模型**不加** skill）作对照，报告提升幅度。

## 扩充约定

新增案例时保持三领域均衡，并至少保留 1-2 个负例（好文本不该被改）。领域扩展包（`domains/`）落地后，对应新增该领域的案例。
