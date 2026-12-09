# OS085 Formance Ledger

**仓库：** https://github.com/formancehq/ledger · **分类：** Component Candidate · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 可编程复式记账账本 |
| 语言 | Go 99%, TypeScript 0%, Python 0% |
| HEAD commit | `6c70caa2f437` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 2481 / 17 |
| 代码规模（检查） | ~917 kLOC，1867 个测试文件，1 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：MIT（Permissive），SaaS 嵌入风险：**Medium**
- 企业版/商业目录：Yes · 许可说明：MIT; Formance platform/enterprise modules separate
- 组件检查：Core repository licence file only
- 主要义务：Keep notices (Apache-2.0: NOTICE file + patent grant). Check model weights / ee folders separately

## 研究判断

**优势：** MIT；Numscript 交易语言，不可变日志

**不足/风险：** 是账本基础设施，不是会计/ERP；本轮未实测

**对本项目的意义：** 可作为内部影子账本或测试环境候选

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（1 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00204 | F12.03.004 Tamper-evident log | Partial | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~917 kLOC, 1867 test files, 1 licence files_
