# OS042 Temporal

**仓库：** https://github.com/temporalio/temporal · **分类：** Infrastructure · **研究状态：** Hands-on Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 持久化执行（Durable Execution）引擎 |
| 语言 | Go 99%, SQL 0% |
| HEAD commit | `06c567eeb09f` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 2296 / 133 |
| 代码规模（检查） | ~1222 kLOC，1353 个测试文件，6 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：MIT（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：MIT
- 组件检查：Server MIT; CLI binary v1.10.4 MIT (LICENSE in tarball, checksum verified); Python SDK MIT
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** MIT；TC015 中自动重试、事件历史（35 个事件）可作为执行记录；补偿与幂等可在其上实现

**不足/风险：** 补偿与幂等键需要自己写；需要运维 Temporal 服务端（或付费 Cloud）

**对本项目的意义：** 跨系统财务流程编排的强候选基础设施（OP02），执行历史可作为验证输入

## 实测结果（合成数据）

| Run | Test | 状态 | 实际结果 | 证据 |
|---|---|---|---|---|
| TR0018 | TC015 | Pass | FX step retried 3x then posted; permanent IC failure -> accrual and FX reversed; net 0; re-run ignored as duplicate; 35 history events | `06_Product_Testing/Execution_Logs/OS042_Temporal/tc015_run2.log` |

## 功能证据（4 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00166 | F08.04.001 Close failure recovery | Integration | E5 | Durable workflow recovered from transient + permanent failures |
| EV00167 | F09.04.004 Partial failure handling | Native | E5 | Retries with policy; failure surfaced to workflow |
| EV00168 | F09.04.005 Rollback / compensating transactions | Custom Development | E5 | Saga compensation coded in workflow; net 0 |
| EV00169 | F09.04.002 Idempotency | Custom Development | E5 | Idempotency key in activity; re-run ignored |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~1222 kLOC, 1353 test files, 6 licence files_
