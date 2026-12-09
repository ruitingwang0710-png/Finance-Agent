# OS066 Langfuse

**仓库：** https://github.com/langfuse/langfuse · **分类：** Component Candidate · **研究状态：** Desk Research Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | LLM 可观测性平台 |
| 语言 | TypeScript 94%, Rust 4%, SQL 0% |
| HEAD commit | `87e38182e8ea` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 6268 / 166 |
| 代码规模（检查） | ~1670 kLOC，596 个测试文件，7 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：MIT (core) + ee（Permissive），SaaS 嵌入风险：**Medium**
- 企业版/商业目录：Yes · 许可说明：MIT core; ee/ directory under separate commercial licence (inspected 2026-12-09)
- 组件检查：MIT except ee/ (commercial); web/ee and worker/ee paths must be excluded or licensed
- 主要义务：Keep notices (Apache-2.0: NOTICE file + patent grant). Check model weights / ee folders separately

## 研究判断

**优势：** 核心 MIT；Trace、评估、提示管理；已被 ClickHouse 收购

**不足/风险：** ee/ 目录为商业许可；侧重调试和质量，不提供防篡改或财务效果验证

**对本项目的意义：** 可作为 Agent 调试/观测组件；不能替代独立验证（OP05）

## 实测结果（合成数据）

本轮未实测（代码阅读与文档研究）。

## 功能证据（2 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00207 | F12.01.002 Tool-call logging | Native | E3 | Code inspected; not executed |
| EV00208 | F12.01.008 Log viewing / search | Native | E3 | Code inspected; not executed |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~1670 kLOC, 596 test files, 7 licence files_
