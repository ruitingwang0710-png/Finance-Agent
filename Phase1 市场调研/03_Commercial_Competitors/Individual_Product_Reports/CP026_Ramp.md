# CP026 Ramp

**公司：** Ramp · **类别：** Spend & Expense / Corporate card + spend · **运营状态：** Active（No status change found in 2026-12 search）
**目标客户：** SMB;Mid-market · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Corporate cards, expenses, bill pay, procurement; Ramp Intelligence agents for controllers (policy enforcement, approvals).

**AI/Agent 定位：** Agents for controllers (policy agent)

## 定价与获取

- 定价：Free core; Ramp Plus paid tier incl. AI agents
- 试用/Sandbox：Free plan (requires US business account sign-up)
- 定价页：https://support.ramp.com/hc/en-us/articles/360043056073-How-much-does-Ramp-cost-

## 研究判断

**优势：** 控制员 Agent 能自动审批低风险费用并给出理由；宣称能“立即阻止违规”；免费版可以注册。

**不足/限制：** “阻止”发生在交易前还是交易后没有说明；AI Agent 需要付费的 Ramp Plus。

**对本项目的意义：** OP03 在支出场景的强竞品，但控制范围只限于 Ramp 自己的支出数据。

## 功能证据（7 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00043 | F03.03.004 Expense policy enforcement | Native | A4 | E1 | Agents 'enforce company expense policies, eliminate unauthorized spending, and prevent fraud'; work 'independently to enforce spend policies at scale' | None | S0051 |
| EV00045 | F10.01.001 Custom approval rules | Native | A4 | E1 | Agents approve low-risk expenses or give approver a recommendation with rationale | Vendor-reported '99% accuracy in expense approvals' (no methodology) | S0051 |
| EV00047 | F10.04.006 Rule testing & simulation | Partial | Unknown | E1 | Agents 'suggest policy edits' and 'continuously improve company spending guidelines' | None | S0051 |
| EV00044 | F10.05.002 Preventive blocking before execution | Partial | A4 | E1 | Agents can 'immediately prevent violations' | Timing (pre- vs post-transaction) not stated. Card platforms can decline at authorisation, but this article does not tie agents to that | S0051 |
| EV00046 | F12.01.001 Agent action logging | Native | Unknown | E1 | 'a clear audit trail for every decision' | V1 claim; contents not specified | S0051 |
| EV00129 | F15.03.002 Free tier | Native | Unknown | E2 | 'Our core Ramp card and expense management software is free to use' | None | S0218 |
| EV00130 | F15.03.006 Per-agent / usage-based AI pricing | Partial | Unknown | E2 | 'AI agents and review automation' listed as Ramp Plus capability (paid) | None | S0218 |

## 来源

- S0050: [Ramp — official website](https://ramp.com/) — Ramp, Unknown
- S0051: [Ramp introduces AI agents suited for controllers](https://www.cpapracticeadvisor.com/2025/07/10/ramp-introduces-ai-agents-suited-for-controllers/164684/) — CPA Practice Advisor, 2025-07-10
- S0052: [Ramp Intelligence](https://ramp.com/ai) — Ramp, Unknown
- S0218: [How much does Ramp cost?](https://support.ramp.com/hc/en-us/articles/360043056073-How-much-does-Ramp-cost-) — Ramp, Unknown

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP026 的行。
