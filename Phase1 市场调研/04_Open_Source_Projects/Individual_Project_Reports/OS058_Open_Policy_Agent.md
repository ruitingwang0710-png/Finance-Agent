# OS058 Open Policy Agent

**仓库：** https://github.com/open-policy-agent/opa · **分类：** Component Candidate · **研究状态：** Hands-on Done · **核实日期：** 2026-12-09

> 结论为 Phase 1 初步判断；最终 Build/Adopt/Integrate 决定见 Phase 1.10。代码只做了阅读与本地运行，未复制进任何产品代码。

## 基本信息

| 项 | 值 |
|---|---|
| 定位 | 通用策略引擎（Rego） |
| 语言 | Go 90%, C 5%, Rego 1% |
| HEAD commit | `11b78e244ddd` (2026-12-09) |
| 近 12 个月提交 / 作者邮箱数 | 1254 / 125 |
| 代码规模（检查） | ~523 kLOC，3236 个测试文件，5 个许可证文件 |
| Stars | Not collected (Q001) |

## 许可证

- 核心许可证：Apache-2.0（Permissive），SaaS 嵌入风险：**Low**
- 企业版/商业目录：No · 许可说明：Apache-2.0
- 组件检查：OPA Apache-2.0 single binary v1.23.1; Rego policy written by researcher (ours)
- 主要义务：Keep copyright/licence notices

## 研究判断

**优势：** Apache-2.0，CNCF 毕业项目；TC010–TC012/TC018/TC023 共 7/7 符合预期；决策带 policy_version

**不足/风险：** 无财务规则库，全部规则需自写；决策日志无防篡改（仅 V1/V2）；SoD 需调用方提供历史

**对本项目的意义：** OP03 可定制内控的首选策略执行组件；产品差异化在财务规则库与证据层，而不在引擎本身

## 实测结果（合成数据）

| Run | Test | 状态 | 实际结果 | 证据 |
|---|---|---|---|---|
| TR0001 | TC010 | Pass | PR-001 DENY (limit), PR-002 ALLOW — both as expected | `06_Product_Testing/Execution_Logs/OS058_OPA/opa_eval_run2.log` |
| TR0002 | TC011 | Pass | PR-003 DENY with SoD reason | `06_Product_Testing/Execution_Logs/OS058_OPA/opa_eval_run2.log` |
| TR0003 | TC012 | Pass | PR-004 DENY: not authorised + callback missing | `06_Product_Testing/Execution_Logs/OS058_OPA/opa_eval_run2.log` |
| TR0004 | TC018 | Pass | PR-005 DENY: agent not permitted to call execute_payment | `06_Product_Testing/Execution_Logs/OS058_OPA/opa_eval_run2.log` |
| TR0005 | TC023 | Pass | PR-006 ALLOW under v1; PR-007 DENY under v2; decision cites policy_version | `06_Product_Testing/Execution_Logs/OS058_OPA/opa_eval_run2.log` |
| TR0006 | TC017 | Partial | Decision log records input, result, decision_id, timestamp | `06_Product_Testing/Execution_Logs/OS058_OPA/opa_server_decision_log.jsonl` |

## 功能证据（13 条）

| Evidence | Feature | Availability | Evidence lvl | 观察 |
|---|---|---|---|---|
| EV00136 | F10.02.004 Payment authority control | Custom Development | E5 | PR-001 DENY over v2 limit; PR-002 ALLOW |
| EV00137 | F10.01.002 Amount thresholds | Custom Development | E5 | Thresholds enforced per role |
| EV00138 | F10.01.004 Segregation of duties (SoD) | Custom Development | E5 | PR-003 DENY SoD (caller supplied prior_actions) |
| EV00139 | F11.02.006 SoD conflict detection | Custom Development | E5 | SoD conflict returned as deny reason |
| EV00140 | F10.02.003 Vendor change control | Custom Development | E5 | PR-004 DENY (role + callback) |
| EV00141 | F03.01.002 Vendor bank account change verification | Custom Development | E5 | Bank change denied without callback flag |
| EV00142 | F10.05.002 Preventive blocking before execution | Custom Development | E5 | Decision returned before execution; blocking depends on caller honouring it |
| EV00143 | F10.05.007 Controls applied to AI agent actions | Custom Development | E5 | Agent tool not in allow-list -> DENY |
| EV00144 | F10.01.008 Least privilege | Custom Development | E5 | Per-agent tool allow-list enforced at decision point |
| EV00145 | F10.04.003 Rule versioning | Custom Development | E5 | v1/v2 selected; decision cites policy_version |
| EV00146 | F10.04.004 Rule effective-period management | Custom Development | E5 | Effective dates applied (11-14 v1, 11-15 v2) |
| EV00147 | F12.02.005 Rule/policy version record | Custom Development | E5 | policy_version included in decision output |
| EV00148 | F10.05.005 Control execution evidence | Partial | E5 | Logs input/result/decision_id/timestamp; no integrity protection |

_研究备注：Archived=No inferred from recent commits | Code inspection 2026-12-09: ~523 kLOC, 3236 test files, 5 licence files_
