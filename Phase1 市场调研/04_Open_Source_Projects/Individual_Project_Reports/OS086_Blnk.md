# OS086 Blnk

**仓库：** https://github.com/blnkfinance/blnk · **分类：** Component Candidate · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 账本 + 对账引擎 |
| 语言 | Go 95%, SQL 2%, JavaScript 2% |
| HEAD commit | `238eaa3d8574` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 388 / 38 |
| 代码规模（检查） | ~122 kLOC，228 个测试文件，1 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0
- 组件检查：Core repository licence file only
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0；对账匹配规则、余额监控

**不足/风险：** 需 Postgres/Redis/Typesense 等多服务；本轮未部署，TC007/TC008 Not Tested

**对本项目的意义：** 银行对账组件候选，需在下一轮实测

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（2 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00202 | F05.02.001 Auto-matching (rules) | Native | E3 | Code inspected; not executed |
| EV00203 | F05.02.003 One-to-many / many-to-one matching | Native | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~122 kLOC, 228 test files, 1 licence files_
