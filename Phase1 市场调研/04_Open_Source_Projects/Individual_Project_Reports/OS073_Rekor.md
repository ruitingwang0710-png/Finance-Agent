# OS073 Rekor

**仓库：** https://github.com/sigstore/rekor · **分类：** Component Candidate · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 透明日志（Sigstore Rekor） |
| 语言 | Go 100% |
| HEAD commit | `74ade1158c7d` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 345 / 26 |
| 代码规模（检查） | ~80 kLOC，223 个测试文件，3 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0
- 组件检查：Core repository licence file only
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0，Merkle 树透明日志，可外部锚定

**不足/风险：** 面向软件供应链；本轮未实测

**对本项目的意义：** OP05 中“外部锚定/防截断”的候选组件（弥补 obsigna 尾部截断问题）

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（2 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00205 | F12.03.007 External evidence anchoring (timestamp/transparency log) | Native | E3 | Code inspected; not executed |
| EV00206 | F12.04.001 Log integrity verification | Native | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~80 kLOC, 223 test files, 3 licence files_
