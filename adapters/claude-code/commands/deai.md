---
description: 中文书稿去 AI 味 · 全流程精修（砍→改→调→验→读）
argument-hint: "[文件或目录，默认当前目录 *.md]"
allowed-tools: Read, Edit, Grep, Glob, Bash
---

按 `renwei` skill 对 $ARGUMENTS（未指定则当前目录下 `*.md`）执行完整去 AI 味流程。

1. 读 `SKILL.md` 拿到编排、五步流程与输出契约。
2. 按阶段加载 `core/` 模块（scan → micro → macro → polish），不要一次全读。
3. 输出遵守三段式契约：诊断表 → before/after → 终稿。
4. 收尾用 `metrics.json` 做量化自检。

保留作者第一人称自述、真实口语与案例细节，不过度修改；不虚构出处。
