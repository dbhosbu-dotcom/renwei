<h1 align="center">人味 Renwei</h1>

<p align="center"><b>书稿级中文去 AI 味 · Book-length Chinese de-AI editor</b></p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-blue.svg"></a>
  <img alt="rules" src="https://img.shields.io/badge/rules-51-brightgreen">
  <img alt="platforms" src="https://img.shields.io/badge/AGENTS.md-compatible-orange">
</p>

> **AI 味减法，人味加法。**

大多数 humanizer 处理的是**段落**。人味处理的是**一整本书**。

一本 13 万字的书稿，真正让读者出戏的往往不是某个句子——是第 2 章说辅酶 Q10 一天 100mg、第 7 章又说 30mg 起步；是开篇承诺"不讲生化通路"、第 4 章讲了 20 页；是基因一会儿是"蓝图"、一会儿是"开关"、一会儿是"交响乐队"。**这些错，单句级的工具看不见。**

**51 条规则、9 大维度**：AI 腔调识别、英文 Humanizer 中文适配、欧化中文修复、语法硬伤修补、篇章技法、场景规则、长上下文一致性、正面写作技法、量化指标阈值。

---

## 为什么用它

- **管得住整本书**：论点漂移、前后矛盾、承诺对账、比喻意象域冲突、知识幻觉——长上下文专项规则，别处没有。
- **规则来自实战**：多本中文健康科普书稿的真实编辑经验 + 出版级编校标准，不是拍脑袋列的关键词表。
- **不只做减法**：砍掉 AI 味之后，用推动感、顶真、信息节奏、白描渲染让文字长出血肉。
- **确定性 + 大模型双通道**：能量化的（破折号、冒号、三项排比、拟人化…）用**不烧 token** 的 CLI 检测；需要判断的才交给模型。
- **一核多平台**：规则只维护一份，AGENTS.md 让绝大多数 agent 工具开箱即用。
- **可证明**：自带 eval 测试集与[实测结果](eval/RESULTS.md)——检测召回 100%，且**不会把本来就是人写的文字改坏**。

> 这是一个**编辑工具**，不是"绕过 AI 检测"的工具。目标是让书更好读，不是让机器认不出来。

## 目录结构

```
renwei/
├── AGENTS.md             # 通用适配器（事实标准入口，多数工具读它即可）
├── SKILL.md              # 编排器：角色 / 五步流程 / 模块地图 / 输出契约 / 自检清单
├── metrics.json          # 13 条可量化阈值（供确定性 CLI 消费）
├── core/                 # 规则本体（按需加载）
│   ├── rules-scan.md     #   扫描层：grep 命令 + 量化规则 44-51
│   ├── rules-micro.md    #   单句层：规则 1-30（AI腔调/欧化/语法）
│   ├── rules-macro.md    #   篇章+长上下文：规则 31-39 + 场景
│   └── rules-polish.md   #   正面润色：规则 40-43 + before/after 示例
├── adapters/             # 平台专属入口 + 兼容性表（Cursor / Claude Code / skills / Workbuddy）
├── profiles/             # 规则覆写档（fiction = 小说/剧本，禁用+放宽+新增）
├── domains/              # 可插拔领域示例包（健康 / 科技商业 / 通用非虚构）
├── docs/                 # 宣传页（GitHub Pages）
├── cli/                  # renwei_lint —— 确定性检测器（纯 Python，无依赖）
├── eval/                 # 测试集：AI原文→人写金标准 + 评分维度
└── references/           # 规则原始出处指南
```

## 在线试用（不用装）

**[dbhosbu-dotcom.github.io/renwei/try.html](https://dbhosbu-dotcom.github.io/renwei/try.html)** —— 粘贴书稿，三秒出报告。完全在浏览器本地运行，不上传、不联网、不需注册。

## 快速开始

**跑一次体检（不改稿，无需大模型）：**

```bash
python cli/renwei_lint.py 你的书稿.md

# 工业模式：整本书逐章检测 + 导出 CSV 报告
python cli/renwei_lint.py chapters/ --per-file --quiet --csv report.csv

# 写小说/剧本？切换虚构类规则
python cli/renwei_lint.py 小说.md --profile fiction
```

退出码 `0`=通过、`1`=有超标项，可直接接进 CI 卡关。

**在你的工具里用规则：**

大多数情况下**什么都不用配**——仓库根的 [`AGENTS.md`](AGENTS.md) 是当前 agent 工具的事实标准（Agentic AI Foundation / Linux Foundation 托管，6 万+ 仓库采用），Claude Code、Codex CLI、Cursor、Grok CLI、Hermes、Copilot、Gemini CLI、Windsurf、Zed、Aider 等都会读它。

| 平台 | 怎么装 |
|------|--------|
| **通用（首选）** | 仓库根 `AGENTS.md` 即生效 |
| Claude Code | 同上；或复制 `adapters/claude-code/commands/*` 到 `.claude/commands/`，用 `/deai`、`/deai-scan`、`/deai-fix` |
| Cursor | 把 `adapters/cursor/.cursor/` 放到项目根，`globs` 自动拦截 `*.md` |
| OpenClaw / Hermes | 用 `adapters/portable-skill/SKILL.md` + `core/` |
| Workbuddy | 用 `adapters/workbuddy/skill.yaml` 注册多 Agent 流水线 |
| 只能塞提示词的场景 | `adapters/codex/system_prompt.txt`（自包含压缩版） |

完整**兼容性表**（含「已实测 vs 理论兼容」标注）见 [`adapters/README.md`](adapters/README.md)。

## 工作方式：五步

**砍**（删 AI 腔调）→ **改**（修欧化中文与语法）→ **调**（节奏/一致性/正面润色）→ **验**（长上下文校验：首尾、数据、承诺、比喻、事实）→ **读**（朗读顺一遍）。

输出遵守三段式契约：**诊断表 → before/after → 终稿**。

## 实测效果

v3.0.0 在 10 案 3 领域测试集上的结果（[完整报告](eval/RESULTS.md)｜[原始输出](eval/run-v3.0.0-outputs.jsonl)）：

| 指标 | 结果 |
|---|---|
| **检测召回率** | **24/24 = 100%**（可程序化判定的规则实例） |
| **负例保真**（人写文本不被改坏） | 与原文相似度 **96.7%**，与金标准 **100%** |
| 纯 AI 腔调文本压缩 | 最高 **缩 59%**，信息量不减 |
| 终稿 vs 金标准相似度 | 平均 **91.2%**（可自足修复类案例） |

两个诚实的发现，都已登记为 v3.0.1 待办：

- **确定性通道抓到了大模型的回归**：模型清掉了全部拟人化，却自己引入破折号滥用（每千字 6 个，超标 6 倍）。模型看不见自己的统计习惯——这正是本项目坚持双通道的理由。
- **尚无 baseline 对照**：严格的「加 skill vs 不加 skill」需要未加载本 skill 的独立模型跑同一组输入。强行填一列对照数据就是编造，与规则 39 自相矛盾。欢迎贡献独立 baseline。

## 适用与边界

| 文体 | 状态 |
|---|---|
| **非虚构**（科普 / 健康营养 / 商业科技 / 个人成长） | ✅ 完整支持，51 条规则全适用，配 3 个领域包 |
| **小说 / 剧本** | 🚧 MVP — [`profiles/fiction`](profiles/fiction.md)：关掉「去拟人化」等对文学有害的规则，加 F1–F10 虚构专属（对话同质化、情绪直述、设定漂移、伏笔未回收…）。[**实测报告**](eval/RESULTS-fiction.md)：确定性检出 6/6、负例误报 0/2 |
| 诗歌 / 实验性文本、医疗专业书、非中文 | ❌ 不在范围，请 fork 扩展 |

虚构类为什么要单独做覆写层：规则 38「去拟人化」在科普里是治病，在小说里是**毁笔法**——"风推开了门"必须留住。详见 [`profiles/fiction.md`](profiles/fiction.md)。

## 开源与进阶（open-core）

核心规则与 CLI 检测按 **MIT** 开源、永久免费。进阶能力（领域扩展包、AI 一键重构接你自己的 API Key、整本书批处理、配套教程）为可选付费项——欢迎在 issue 里提需求。

## 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。**目前最缺两样东西**：

1. **baseline 对照实测** —— 用未加载本 skill 的裸模型跑一遍测试集。我们自己跑不了（模型已加载 skill，无法自证），所以这一列一直空着。
2. **虚构类测试案例** —— F5–F9（设定漂移、伏笔未回收、节拍、OOC、视角泄漏）需要真实长篇样本。

仓库配了 issue 模板，点 New issue 直接选。

## 许可

代码与规则（`core/`、`metrics.json`、`cli/`）：MIT，见 [LICENSE](LICENSE)。
`references/` 中源自 Wikipedia "Signs of AI writing" 的部分为 CC BY-SA，商用前请核对署名与许可。
