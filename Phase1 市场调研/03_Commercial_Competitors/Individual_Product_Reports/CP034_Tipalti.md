# CP034 Tipalti

**公司：** Tipalti · **类别：** AP Automation / Global payables · **运营状态：** Active（AP Agent + MCP capabilities (Oct 2026)）
**目标客户：** Mid-market;Enterprise · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Global payables (supplier onboarding, tax compliance, mass payments, PO matching); AP Agent; MCP server.

**AI/Agent 定位：** AP Agent, MCP

## 定价与获取

- 定价：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 试用/Sandbox：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** 自主范围可以按活动配置；提供字段级推理说明；提供 MCP，并继承用户权限和角色护栏。

**不足/限制：** AP Agent 处于 Announced 状态，GA 时间未知。

**对本项目的意义：** 说明 MCP 正在成为财务系统对外暴露给 Agent 的标准接口（OP02 的集成模式）。

## 功能证据（6 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00064 | F01.05.002 Source-to-field traceability | Native | Unknown | E1 | 'field-level reasoning for AI-generated values' | None | S0065 |
| EV00062 | F03.02.001 Invoice entry | Native | A4 | E1 | AP Agent links 'invoice capture, coding, approvals, payments, and reconciliation' | None | S0065 |
| EV00065 | F12.01.001 Agent action logging | Native | Unknown | E1 | Keeps 'a full audit trail of its actions' | V1 claim | S0065 |
| EV00066 | F13.02.003 MCP server / client support | Native | Unknown | E1 | MCP connects live Tipalti data to enterprise AI tools 'such as Claude Enterprise'; 'exact user permissions and role-based guardrails' | None | S0065 |
| EV00063 | F13.04.005 Autonomy boundary configuration | Native | A4 | E1 | 'Teams decide which activities the agent handles independently and which need human approval'; autonomy widened as confidence grows | None | S0065 |
| EV00067 | F14.01.004 User permission inheritance by agent | Native | Unknown | E1 | MCP enforces 'exact user permissions and role-based guardrails' | None | S0065 |

## 来源

- S0064: [Tipalti — official website](https://tipalti.com/) — Tipalti, Unknown
- S0065: [Tipalti unveils new AP Agent, MCP capabilities](https://www.cpapracticeadvisor.com/2026/10/22/tipalti-unveils-new-ap-agent-mcp-capabilities/192262/) — CPA Practice Advisor, 2026-10-22

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP034 的行。
