# Codex / 通用 CLI 适配

**不再单独维护 AGENTS.md**——通用适配器已提升到仓库根目录：[`../../AGENTS.md`](../../AGENTS.md)。

Codex CLI、Grok CLI、Hermes Agent、Aider、Gemini CLI、Windsurf 等都读取根目录的 `AGENTS.md`，无需额外配置。

若你的工具只接受单条 system prompt（无文件读取能力），用本目录下的 [`system_prompt.txt`](system_prompt.txt)——它是自包含的压缩版，不依赖 `core/` 文件。
