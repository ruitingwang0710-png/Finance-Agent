# CP056 Optro (formerly AuditBoard)

**公司：** Optro (formerly AuditBoard; Hg-owned) · **类别：** GRC & Internal Controls / Audit/SOX/GRC · **运营状态：** Active（Renamed AuditBoard -> Optro on 2026-03-09; acquired FairNow (AI governance); Oct-2026 agents incl. Autonomous Testing）
**目标客户：** Mid-market;Enterprise · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

SOX compliance, internal audit, risk, controls testing workflows; AI capabilities announced 2025.

**AI/Agent 定位：** Optro agents (Autonomous Testing, Agentic Compliance, Agentic AI Governance)

## 定价与获取

- 定价：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 试用/Sandbox：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** SOX 和内审领域的在位者（2026-03-09 更名为 Optro）；2026-10 发布 Autonomous Testing，宣称对所有控制类型做全量测试，并有客户案例。

**不足/限制：** 自动证据收集仍是“未来版本”；Agent 日志只有“fully logged”的营销表述，没有说明防篡改或独立验证。

**对本项目的意义：** OP04 的在位者，已经进入 Agent 化控制测试，OP04 的未满足程度应下调；但它面向 GRC 工作流，不验证财务 Agent 的执行效果（推断）。

## 功能证据（6 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00050 | F11.03.002 Automated control testing | Unknown | Unknown | E0 | Not described in this source | AuditBoard core product supports SOX testing workflows (to verify in docs); AI testing not evidenced here | S0103 |
| EV00186 | F11.03.002 Automated control testing | Native | A3 | E1 | Autonomous Testing extends testing engine beyond SOX to all control types with full-population coverage; Reddit automated 175 controls in 3 months (vendor case) | Company renamed AuditBoard -> Optro on 2026-03-09 | S0234 |
| EV00049 | F11.03.003 Auto-generated workpapers | Partial | A3 | E1 | AI Scoping Memos generate audit scope documents considering 'relevant risks' | Scoping memo ≠ full workpaper; control testing/evidence AI not described in this source | S0103 |
| EV00187 | F11.03.004 Audit evidence collection | Partial | A3 | E1 | Automated evidence collection 'planned for a future release' | Company renamed AuditBoard -> Optro on 2026-03-09 | S0234 |
| EV00048 | F11.04.001 Audit findings management | Partial | A3 | E1 | AI Cross-Audit Summaries combine 'audit context, findings, and trends into a single' executive report | None | S0103 |
| EV00188 | F12.01.001 Agent action logging | Native | A3 | E1 | Every agent action, decision and evidence trail 'fully logged, cited, and audit-ready' | Company renamed AuditBoard -> Optro on 2026-03-09 | S0234 |

## 来源

- S0102: [AuditBoard — official website](https://auditboard.com/) — AuditBoard (Hg), Unknown
- S0103: [AuditBoard unveils AI-powered audit capabilities](https://www.helpnetsecurity.com/2025/03/11/auditboard-ai-powered-audit-capabilities/) — Help Net Security, 2025-03-11
- S0234: [Optro Launches Domain-Trained Agents for Audit, Compliance, Third-Party Risk, and AI Governance](https://technode.global/?p=995269) — TechNode Global (vendor release), 2026-10-14

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP056 的行。
