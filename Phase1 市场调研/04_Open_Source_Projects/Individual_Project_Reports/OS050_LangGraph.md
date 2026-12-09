# OS050 LangGraph

**仓库：** https://github.com/langchain-ai/langgraph · **分类：** Infrastructure · **研究状态：** Hands-on Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | LLM Agent 编排框架 |
| 语言 | Python 99%, TypeScript 0%, JavaScript 0% |
| HEAD commit | `bc56b63c56c1` (2026-12-08) |
| 近 12 个月提交 / 作者邮箱数 | 976 / 57 |
| 代码规模（检查） | ~212 kLOC，269 个测试文件，9 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：MIT（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：MIT; LangGraph Platform commercial
- 组件检查：LangGraph MIT; langchain-core MIT; LangGraph Platform/Studio commercial (not used)
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** MIT；interrupt() 人工审批门、检查点持久化可用

**不足/风险：** TC018：在图外直接调用工具可绕过审批门 —— 它是流程原语，不是强制控制层

**对本项目的意义：** 可用于 Agent 编排，但控制必须放在工具/权限层（OPA/Cedar 等）而不是依赖图结构

## 实测结果（合成数据）

| Run | Test | 状态 | 实际结果 | 证据 |
|---|---|---|---|---|
| TR0017 | TC018 | Partial | interrupt() pauses before execute; reject -> no payment; approve -> payment; state persisted. Direct tool call outside graph was NOT blocked | `06_Product_Testing/Execution_Logs/OS050_LangGraph/tc018_run.log` |

## 功能证据（1 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00165 | F10.05.007 Controls applied to AI agent actions | Partial | E5 | Pauses before execution; reject blocks, approve executes; direct tool call bypassed gate |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~212 kLOC, 269 test files, 9 licence files_
