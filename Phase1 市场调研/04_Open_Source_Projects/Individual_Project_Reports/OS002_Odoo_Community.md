# OS002 Odoo Community

**仓库：** https://github.com/odoo/odoo · **分类：** Partial Competitor · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 开源 ERP（社区版）+ 企业版 |
| 语言 | JavaScript 49%, Python 49%, TypeScript 0% |
| HEAD commit | `36ade4b2b4e7` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 17203 / 1075 |
| 代码规模（检查） | ~2859 kLOC，6061 个测试文件，17 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：LGPL-3.0（Weak copyleft），SaaS 嵌入风险：**Medium**
- 企业版/商业目录：Yes · 许可说明：Community LGPL-3.0; Enterprise modules under Odoo Enterprise (proprietary) licence
- 组件检查：Core repository licence file only
- 主要义务：Modifications to the library itself must be shared; linking allowed

## 研究判断

**优势：** 会计模块成熟，模块化；社区版 LGPL

**不足/风险：** 会计高级功能和 AI 多在企业版（专有许可）；社区版与企业版边界需逐模块核查

**对本项目的意义：** 作为集成对象；不建议在其代码上构建

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（3 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00196 | F12.03.005 Cryptographic hashing / hash chaining | Configurable | E3 | Code inspected; not executed |
| EV00197 | F12.03.004 Tamper-evident log | Configurable | E3 | Code inspected; not executed |
| EV00198 | F05.02.001 Auto-matching (rules) | Native | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~2859 kLOC, 6061 test files, 17 licence files_
