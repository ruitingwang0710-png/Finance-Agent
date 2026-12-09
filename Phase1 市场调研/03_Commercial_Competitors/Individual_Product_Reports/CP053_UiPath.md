# CP053 UiPath (Agentic Automation / Maestro)

**公司：** UiPath · **类别：** Automation & RPA / RPA + agentic orchestration · **运营状态：** Active（No status change found in 2026-12 search）
**目标客户：** Enterprise · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

RPA, document understanding, agent builder and Maestro orchestration; finance process templates.

**AI/Agent 定位：** Agentic automation, Maestro

## 定价与获取

- 定价：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 试用/Sandbox：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** Maestro 编排可以运行数周的长流程；执行者按最小权限运行并保留审计日志；Decision Ledger 已在路线图上。

**不足/限制：** Maestro 的 GA 状态在本来源中没有说明；财务领域的细节较少。

**对本项目的意义：** OP02 平台级竞品；它的 Decision Ledger 值得作为 OP05 的相邻信号持续跟踪。

## 功能证据（5 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00118 | F09.01.011 RPA / UI automation | Native | Unknown | E1 | UiPath platform (RPA heritage) for UI automation | General knowledge of platform; cite product docs in 1.7 refresh | S0214 |
| EV00114 | F09.03.003 Long-running task management | Native | A4 | E2 | Maestro Orchestrate 'runs the long-running processes that cross teams, systems, and actors'; processes 'hold their state for weeks' | Availability of Maestro Orchestrate not stated in this source | S0214 |
| EV00115 | F10.01.008 Least privilege | Native | Unknown | E2 | Each actor gets 'enough permission to do the job and no more, with audit logs' | None | S0214 |
| EV00116 | F10.04.001 Policy as code | Partial | Unknown | E2 | Map of Work holds 'Rules and policies, written so a machine can check them' | None | S0214 |
| EV00117 | F12.01.001 Agent action logging | Native | Unknown | E2 | Delegate works 'under the same identity, permissions, and audit controls'; 'Decision Ledger' previewed (roadmap) | Decision Ledger is roadmap — potential OP05-adjacent feature to monitor | S0214 |

## 来源

- S0099: [UiPath (Agentic Automation / Maestro) — official website](https://www.uipath.com/) — UiPath, Unknown
- S0214: [The biggest product announcements from UiPath FUSION 2026](https://www.uipath.com/blog/product-and-updates/biggest-product-announcements-fusion-2026) — UiPath, 2026

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP053 的行。
