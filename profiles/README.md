# profiles/ — 规则覆写档

`domains/` 只换示例；**profile 改规则本身**——禁用、放宽阈值、新增专属规则。文体差异大到某些规则会「治病变致病」时，就需要 profile。

| profile | 适用 | 状态 |
|---|---|---|
| （默认，不加 `--profile`） | 非虚构：科普 / 健康营养 / 商业科技 / 通用 | ✅ 完整，已实测 |
| [`fiction`](fiction.md) | 小说 / 剧本 | 🚧 MVP，尚无 eval |

## 用法

```bash
python cli/renwei_lint.py 小说.md --profile fiction
```

大模型侧：读完 `core/` 后再读 `profiles/fiction.md` 覆盖冲突项。

## 每个 profile 两个文件

- `<name>.md` — 给大模型读：禁用哪些、放宽哪些、映射哪些、新增哪些
- `<name>.json` — 给 CLI 读：`disable` / `override` / `add` / `manual_only`

## 想加新 profile？

先问：**是否有基础规则在这个文体里会把好文字改坏？** 是 → 建 profile；否 → 建 `domains/` 示例包就够了。
