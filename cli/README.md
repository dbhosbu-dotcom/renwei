# cli/ — renwei_lint 确定性检测器

纯 Python、零依赖（标准库）。读取 `../metrics.json` 的量化阈值，对书稿做正则/统计检测，输出「违规报告」。**不调用大模型、不烧 token**——适合本地跑、CI 卡关、或作为付费工具的免费引流层。

## 用法

```bash
python renwei_lint.py 书稿.md            # 单文件
python renwei_lint.py chapters/          # 整个目录（递归 *.md / *.txt）
python renwei_lint.py 书稿.md --json     # JSON 输出，便于集成
python renwei_lint.py 书稿.md --metrics /path/to/metrics.json
```

退出码：`0` 全部正常；`1` 有 WARN/FAIL（可用于 CI 阻断）。

## 检测哪些指标

可**确定性检测**（自动）：破折号、「不是X而是Y」密度、「下一章我们…」过渡、冒号密度、三项排比、欧化「的」字长定语链、过度拟人化。

阈值按全书字数相对 `metrics.json` 的 `basis_chars`（13 万字）**线性缩放**；拟人化为绝对阈值，不缩放。

需**人工/模型判断**（工具会列出但不打分）：30秒读懂框模板分布、人味密度、句式长短节奏、结构权重配比、比喻意象域一致性、白描渲染配比。这些交给 `SKILL.md` 流程里的大模型环节。

## 路线（可作为付费项）

- 定位到行号 + 片段的详细报告、HTML/Markdown 导出
- 打包为 PyPI/npm（`pip install renwei-lint`）
- 对接「一键 AI 重构」（接用户自己的 API Key）
