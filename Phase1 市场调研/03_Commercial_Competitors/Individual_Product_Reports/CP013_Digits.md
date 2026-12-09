# CP013 Digits

**公司：** Digits Financial · **类别：** AI Finance Employee / Agentic GL for SMB · **运营状态：** Active（Agentic Close launched Jun 2026; SMB accounting agents Dec 2026）
**目标客户：** SMB;Accounting firms · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Autonomous/agentic general ledger for SMB and accounting firms; claims agents automate most bookkeeping; continuous close.

**AI/Agent 定位：** Agentic General Ledger, accounting agents

## 定价与获取

- 定价：Per client account (no seat limit); prices not public
- 试用/Sandbox：Free Firm Books for partner accounting firms; no general trial
- 定价页：https://digits.com/pricing

## 研究判断

**优势：** Agentic Close 持续运行；用自然语言写的“Agent Instructions”会被编译成确定性检查，作用于每一笔交易；报表可以下钻到原始交易。

**不足/限制：** 面向会计师事务所和 SMB；违规按检测后复核的方式处理，没有说明事前拦截；价格不公开。

**对本项目的意义：** “自然语言→确定性控制规则”已经在 SMB 市场出现，削弱了 OP03 在这一功能点上的新颖性，但它不覆盖企业级 SoD/SOX 场景（推断）。

## 功能证据（8 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00028 | F02.03.001 Accruals and deferrals | Native | A3 | E1 | Accrual schedules drafted by Digits, need approval in Checklist before monthly JEs maintained automatically | None | S0026 |
| EV00029 | F07.04.003 Report data lineage | Native | Unknown | E1 | Reports 'drillable to the source transaction' and commentable at line level | None | S0026 |
| EV00025 | F08.02.009 Agent-executed close task (financial reasoning) | Native | A4 | E1 | 'end-to-end close system that continuously collects, books, reconciles, schedules, reviews, and reports' | Targets accounting firms serving SMB clients | S0026 |
| EV00026 | F10.04.002 Natural language to control rule | Native | A2 | E1 | Firms write checks in plain English as 'Agent Instructions', which Digits converts into 'deterministic checks' applied to every new transaction | Important: competitor already compiles natural-language controls into deterministic checks (SMB/firm segment) | S0026 |
| EV00027 | F10.05.003 Detective violation logging | Native | A4 | E1 | Clear-cut issues 'resolved automatically'; judgment issues routed to Checklist for accountant review | Detective-then-review pattern; preventive blocking not described | S0026 |
| EV00030 | F12.04.014 Verification capability ladder level (V1–V7) | Partial | Unknown | E1 | Checks are 'deterministic, auditable, always on'; escalations come 'with context and a recommended action' | At most V1/V2 claimed; no integrity or independent verification described | S0026 |
| EV00135 | F15.03.002 Free tier | Partial | Unknown | E2 | 'Free Firm Books' runs a partner firm's own books free on most advanced plan | Possible hands-on route for researcher via accounting-firm signup — requires firm identity (manual action) | S0220 |
| EV00134 | F15.03.007 Public price transparency | Not Supported | Unknown | E2 | Plans Free Firm Books / Essentials / Core; no dollar amounts listed | None | S0220 |

## 来源

- S0025: [Digits — official website](https://digits.com/) — Digits Financial, Unknown
- S0026: [Digits launches Agentic Close](https://www.globenewswire.com/news-release/2026/06/08/3308040/0/en/digits-launches-agentic-close-turning-the-ledger-into-a-continuous-close-system.html) — Digits via GlobeNewswire, 2026-06-08
- S0027: [Digits introduces SMB accounting agents](https://www.cpapracticeadvisor.com/2026/12/07/digits-introduces-smb-accounting-agents-built-into-its-agentic-general-ledger/195403/) — CPA Practice Advisor, 2026-12-07
- S0220: [Digits pricing](https://digits.com/pricing) — Digits, Unknown

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP013 的行。
