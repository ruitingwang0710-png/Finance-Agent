# OS001 ERPNext

**仓库：** https://github.com/frappe/erpnext · **分类：** Partial Competitor · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 完整开源 ERP（总账、应付、应收、采购、库存） |
| 语言 | Python 82%, JavaScript 13%, TypeScript 2% |
| HEAD commit | `b3ad779cf7e6` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 16109 / 208 |
| 代码规模（检查） | ~733 kLOC，620 个测试文件，1 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：GPL-3.0（Strong copyleft），SaaS 嵌入风险：**High**
- 企业版/商业目录：No · 许可说明：GPL-3.0 copyleft; distribution of modified code triggers source disclosure; SaaS use not covered by GPL network clause
- 组件检查：Core repository licence file only
- 主要义务：Distribution of derived works must be GPL; pure SaaS use generally not 'distribution' but on-prem delivery is

## 研究判断

**优势：** 功能面广，GPL 生态成熟，Frappe 框架可扩展；可作为测试用的“被操作系统”

**不足/风险：** GPL-3.0：交付本地部署的衍生作品须开源；AI/Agent 能力弱；内控仅为角色权限+审批流

**对本项目的意义：** 更适合作为集成对象和测试靶场，不适合作为产品内核

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（3 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00199 | F05.02.002 One-to-one matching | Native | E3 | Code inspected; not executed |
| EV00200 | F08.01.001 Close checklist | Partial | E3 | Code inspected; not executed |
| EV00201 | F10.02.002 Procurement authorization control | Configurable | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~733 kLOC, 620 test files, 1 licence files_
