# CP063 AppZen

**公司：** AppZen · **类别：** Continuous Audit & Anomaly / AI spend audit · **运营状态：** Active（AP agent service center (Apr 2026); ZenLM Plus models）
**目标客户：** Enterprise · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Pre-payment AI audit of expenses, invoices and cards against policy; AP agents; VAT reclaim agents.

**AI/Agent 定位：** Finance-specialized AI agents

## 定价与获取

- 定价：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 试用/Sandbox：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** 提供 8 个 AP 邮件 Agent 模板，包括银行变更风险分级、重复发票和供应商对账；有草稿复核模式；每个决策都留有审计日志。

**不足/限制：** 违规是阻止付款还是只标记，没有说明。

**对本项目的意义：** OP03/OP04 在 AP 场景的强竞品。

## 功能证据（8 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00036 | F01.04.002 Duplicate invoice detection | Native | A3 | E1 | 'duplicate invoice detection' agent template | Method not described | S0113 |
| EV00035 | F03.01.002 Vendor bank account change verification | Native | A3 | E1 | Bank-change template: agent 'escalates every request to vendor management with a risk classification based on domain mismatches' | Whether payment is held pending verification is not stated | S0113 |
| EV00037 | F03.01.004 Vendor statement reconciliation | Native | A3 | E1 | 'vendor statement reconciliation' agent template | None | S0113 |
| EV00041 | F10.04.002 Natural language to control rule | Native | Unknown | E1 | AI Agent Studio 'converts plain-language process descriptions into workflows' | Workflow generation, not necessarily control rules | S0113 |
| EV00038 | F10.05.002 Preventive blocking before execution | Unknown | Unknown | E1 | Agents check requests 'against company policy' incl. 'purchase order policy enforcement' | Article does not say whether violations block payment or only flag — preventive vs detective undetermined | S0113 |
| EV00039 | F12.01.001 Agent action logging | Native | Unknown | E1 | 'Every decision is logged for audit, showing what the agent evaluated and why it acted' | V1/V2 claim | S0113 |
| EV00040 | F13.04.006 High-risk action confirmation | Native | A3 | E1 | Draft-for-review mode: finance team approves responses before sending; agents defer when not confident | None | S0113 |
| EV00042 | F14.03.001 Prompt injection protection | Partial | Unknown | E1 | Verifies sender identity before sharing financial data; masks sensitive data in outbound messages | Anti-social-engineering safeguards; not prompt-injection specific | S0113 |

## 来源

- S0112: [AppZen — official website](https://www.appzen.com/) — AppZen, Unknown
- S0113: [AppZen targets AP bottleneck with AI agent service center](https://siliconangle.com/2026/04/21/appzen-targets-accounts-payable-bottleneck-new-ai-agent-service-center/) — SiliconANGLE, 2026-04-21

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP063 的行。
