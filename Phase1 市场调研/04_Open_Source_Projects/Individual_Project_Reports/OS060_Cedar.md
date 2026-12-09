# OS060 Cedar

**仓库：** https://github.com/cedar-policy/cedar · **分类：** Component Candidate · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 授权策略语言（Cedar） |
| 语言 | Rust 99%, Python 0% |
| HEAD commit | `86da988b6ba8` (2026-12-08) |
| 近 12 个月提交 / 作者邮箱数 | 493 / 37 |
| 代码规模（检查） | ~245 kLOC，261 个测试文件，2 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0
- 组件检查：Core repository licence file only
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0，可形式化分析，性能好

**不足/风险：** 生态比 OPA 小；本轮未实测

**对本项目的意义：** OPA 的替代候选，适合需要策略可分析性的场景

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（1 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00212 | F10.01.001 Custom approval rules | Custom Development | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~245 kLOC, 261 test files, 2 licence files_
