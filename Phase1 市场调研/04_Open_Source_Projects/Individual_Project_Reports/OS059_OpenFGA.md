# OS059 OpenFGA

**仓库：** https://github.com/openfga/openfga · **分类：** Component Candidate · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 细粒度授权（ReBAC，Zanzibar 模型） |
| 语言 | Go 99%, SQL 0% |
| HEAD commit | `63c3b72396f9` (2026-12-08) |
| 近 12 个月提交 / 作者邮箱数 | 303 / 41 |
| 代码规模（检查） | ~188 kLOC，224 个测试文件，1 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0
- 组件检查：Core repository licence file only
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0，CNCF 项目，适合“谁对哪个实体有何关系”

**不足/风险：** 不擅长金额阈值、时间生效等属性规则；本轮未实测

**对本项目的意义：** 可与 OPA/Cedar 互补，用于组织/实体级授权

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（1 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00213 | F14.01.003 RBAC (platform) | Native | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~188 kLOC, 224 test files, 1 licence files_
