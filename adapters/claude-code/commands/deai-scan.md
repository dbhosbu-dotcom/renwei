---
description: 中文书稿去 AI 味 · 只体检不改（生成诊断报告）
argument-hint: "[文件或目录，默认当前目录 *.md]"
allowed-tools: Read, Grep, Glob, Bash
---

只做扫描、不改稿。对 $ARGUMENTS（未指定则当前目录 `*.md`）：

1. 读 `core/rules-scan.md`，运行其中的 grep 命令定位 AI 模式。
2. 对照 `metrics.json` 统计破折号 / 冒号 / 三项排比 / 「不是X而是Y」/ 拟人化等指标，标出 normal / warn / fail。
3. 只输出**诊断表**：规则号、命中位置、片段、超标指标。不修改任何文件。
