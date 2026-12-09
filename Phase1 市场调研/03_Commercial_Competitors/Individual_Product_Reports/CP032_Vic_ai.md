# CP032 Vic.ai

**公司：** Vic.ai · **类别：** AP Automation / Autonomous AP · **运营状态：** Active（No status change found in 2026-12 search）
**目标客户：** Mid-market;Enterprise;Accounting firms · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Autonomous invoice processing/coding, approvals, payments (VicPay), VicAgents.

**AI/Agent 定位：** Autonomous AP, VicAgents

## 定价与获取

- 定价：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 试用/Sandbox：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** Autopilot 自主处理发票的范围在扩大；PO 维度自动带出；有 Pending Receipt 状态；付款状态从 ERP 回写，降低重复付款风险。

**不足/限制：** 没有公开 ERP 列表、置信度或供应商银行变更控制。

**对本项目的意义：** F01/F03 的成熟基准，适合作为集成或参考对象，不建议正面竞争。

## 功能证据（7 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00096 | F02.01.001 Automatic account classification | Native | A4 | E2 | Generates 'accounting-ready lines aligned to downstream workflows'; predicts fields from vendor history | None | S0061 |
| EV00097 | F03.02.003 Two-way matching | Native | A2 | E2 | Matched invoice lines automatically get PO dimensions; 'Pending Receipt' status awaits receipt confirmation | None | S0061 |
| EV00098 | F03.02.004 Three-way matching | Partial | A2 | E2 | 'Pending Receipt' status flags invoices awaiting receipt confirmation | Implies receipt check; tolerance handling not described | S0061 |
| EV00099 | F03.02.007 Duplicate payment detection | Partial | Unknown | E2 | Payment status syncs back from ERP 'reducing double-payment risk' | None | S0061 |
| EV00100 | F08.01.007 Automated reminders / escalation | Native | A2 | E2 | 'Timed reminders and escalations notify managers when approvals stall' | AP approvals, not close | S0061 |
| EV00101 | F12.01.001 Agent action logging | Partial | Unknown | E2 | 'Expanded audit visibility across matching and approvals' | None | S0061 |
| EV00102 | F13.04.005 Autonomy boundary configuration | Native | A4 | E2 | 'Autopilot' scope of invoices 'eligible for autonomous processing' expanded | None | S0061 |

## 来源

- S0060: [Vic.ai — official website](https://www.vic.ai/) — Vic.ai, Unknown
- S0061: [Q1 2026 product release: Expanding AP autonomy](https://www.vic.ai/blog/q1-2026-product-release-expanding-autonomy-across-the-ap-lifecycle) — Vic.ai, 2026

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP032 的行。
