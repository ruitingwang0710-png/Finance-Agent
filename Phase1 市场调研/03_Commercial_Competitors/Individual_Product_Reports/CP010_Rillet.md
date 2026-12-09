# CP010 Rillet

**公司：** Rillet Inc. · **类别：** AI-native ERP / AI-native GL/ERP · **运营状态：** Active（Series C $100M at $1B valuation (Aug 2026)）
**目标客户：** Mid-market · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

AI-native general ledger/ERP for SaaS and mid-market; revenue recognition, close automation, agents inside the GL.

**AI/Agent 定位：** AI agents inside the general ledger

## 定价与获取

- 定价：Not public; sales-contact form (per Sentra, Dec 2026)
- 试用/Sandbox：No public trial found
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** Agent 起草的内容按金额分级审批，未经审批不会过账；AI 与人使用同一套 RBAC；提供 PwC 出具的 SOC 1 Type II 报告。

**不足/限制：** 价格不公开；本条证据转引自竞争对手的文章。

**对本项目的意义：** AI-native ERP 已经把“Agent 受控”做进了总账，这是 OP03 的重要对照。

## 功能证据（7 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00111 | F04.03.001 Revenue recognition (ASC 606/IFRS 15) | Native | A2 | E1 | 'Complex revenue models' with schedules for deferred revenue, prepaid, fixed assets | None | S0213 |
| EV00107 | F10.01.002 Amount thresholds | Native | A3 | E1 | Approval tiers tied to dollar value (example $50K Controller, $500K CFO); 'nothing an agent drafts posts without approval' | Relayed via competitor article quoting Rillet site | S0213 |
| EV00108 | F10.05.007 Controls applied to AI agent actions | Native | Unknown | E1 | 'role-based access applies to AI as it does to people'; each agent scoped to one workflow | None | S0213 |
| EV00113 | F11.01.004 Continuous control monitoring | Native | Unknown | E1 | Aura includes 'continuous AI monitoring' mode | Scope of monitoring unspecified | S0213 |
| EV00109 | F12.01.001 Agent action logging | Native | Unknown | E1 | Every query, proposal, approval and rejection logged 'with timestamp and reasoning' | V1/V2 | S0213 |
| EV00110 | F14.05.001 SOC 1 report | Native | Unknown | E1 | 'SOC 1 Type II report from PwC' and 'SOC 2 Type II report from Sensiba', under NDA | Reports not reviewed; obtain under NDA (manual action) | S0213 |
| EV00112 | F15.03.007 Public price transparency | Not Supported | Unknown | E1 | Rillet publishes no prices as of December 2026; pricing page is a sales-contact form | None | S0213 |

## 来源

- S0019: [Rillet — official website](https://www.rillet.com/) — Rillet Inc., Unknown
- S0020: [Rillet unicorn: $1B valuation Series C](https://www.fortune.com/2026/08/18/rillet-unicorn-1-billion-valuation-series-c-nicolas-kopp-accounting-ai/) — Fortune, 2026-08-18
- S0213: [Rillet in 2026: what the AI-native ERP does (Sentra)](https://www.sentra.app/articles/rillet) — Sentra (competitor-published), 2026-12

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP010 的行。
