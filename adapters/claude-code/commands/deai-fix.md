---
description: 中文书稿去 AI 味 · 按诊断报告执行修改
argument-hint: "[文件或目录，默认当前目录 *.md]"
allowed-tools: Read, Edit, Grep, Glob, Bash
---

在 `/deai-scan` 的诊断基础上执行修改。对 $ARGUMENTS：

1. 按阶段加载 `core/rules-micro.md`（改）→ `core/rules-macro.md`（调/验）→ `core/rules-polish.md`（润色）。
2. 逐处用 Edit 修改，给出 before/after，写回终稿。
3. 保留作者第一人称自述、真实口语与案例细节，不过度修改；不虚构出处；保留真实医疗急症信号与药物相互作用提示。
4. 改完对照 `metrics.json` 复核阈值是否达标。
