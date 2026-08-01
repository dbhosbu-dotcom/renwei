# domains/ — 可插拔领域示例包

`core/` 里的规则是**通用元规则**；本目录提供**领域专属的 before/after 示例**，用来在特定文体里给模型更贴切的锚点，避免健康/营养领域的比喻惯性迁移到别处。

用法：处理某领域书稿时，连同 `core/` 一起加载对应领域包。默认领域为 health-nutrition。

| 领域包 | 适用 |
|--------|------|
| `health-nutrition.md` | 大健康 / 营养 / 抗衰 / 科普 |
| `tech-business.md` | 科技 / 商业 / SaaS / 管理 |
| `general-nonfiction.md` | 个人成长 / 人文 / 通用非虚构 |

扩展新领域：复制任一文件，替换其中示例的领域词与比喻意象域即可；同时在 `eval/cases.jsonl` 补该领域的测试案例。
