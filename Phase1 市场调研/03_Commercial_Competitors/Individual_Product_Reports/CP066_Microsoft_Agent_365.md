# CP066 Microsoft Agent 365

**公司：** Microsoft · **类别：** Agent Governance / Agent control plane · **运营状态：** Active（GA May 2026）
**目标客户：** Enterprise · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Registry, identity (Entra Agent ID), access control, visibility and security for enterprise AI agents.

**AI/Agent 定位：** Agent control plane

## 定价与获取

- 定价：USD 15 per user/month standalone or in Microsoft 365 E7
- 试用/Sandbox：Not verified (requires M365 tenant)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** 提供 Agent 注册表、身份、委派或自有权限、策略控制；价格公开（USD 15/用户/月）。

**不足/限制：** 没有说明如何核实 Agent 的实际行为；最小权限依赖合作伙伴实现。

**对本项目的意义：** OP05 相邻的平台在位者，解决的是“有哪些 Agent、能做什么”，不是“做了什么、是否合规”。

## 功能证据（10 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00069 | F10.01.008 Least privilege | Partial | Unknown | E1 | Delegated vs own-scope access; least-privilege enforcement 'described as a service partners offer' | Least privilege not built-in per this source | S0118 |
| EV00070 | F10.05.002 Preventive blocking before execution | Partial | Unknown | E1 | 'apply policy-based controls' to set guardrails on agent actions; Defender runtime blocking for coding agents (preview Jun 2026) | Security-oriented blocking (network, malicious behaviour); not finance authorisation rules | S0118 |
| EV00172 | F10.05.002 Preventive blocking before execution | Partial | Unknown | E2 | Defender 'blocks unsafe or harmful activity'; admins can block a risky agent | Security/data-loss blocking, not business-rule (payment authority) blocking | S0230 |
| EV00171 | F12.01.001 Agent action logging | Native | Unknown | E2 | 'Microsoft Purview keeps a record of agent activity, so you're ready for audits' | Log content/retention/export not described on overview page | S0230 |
| EV00068 | F12.02.001 Agent identity | Native | Unknown | E1 | Agents 'operate with their own credentials and permissions'; registry inventory in Defender/Intune; registry sync with AWS Bedrock/Google Cloud (preview) | None | S0118 |
| EV00170 | F12.02.001 Agent identity | Native | Unknown | E2 | Agent registry lists Microsoft, partner and internal agents with owner, usage, risk; Entra controls agent access | Registry/identity is platform-level, not finance-specific | S0230 |
| EV00071 | F12.04.003 Actual-effect verification (record vs real system state) | Unknown | Unknown | E1 | Post does not address verifying what agents actually did against logs | No V5 claim | S0118 |
| EV00072 | F12.04.014 Verification capability ladder level (V1–V7) | Partial | Unknown | E1 | 'observe, govern, and secure agents and their interactions' | Identity/registry/monitoring (V1–V2 + identity). No integrity proofs or independent verification described | S0118 |
| EV00173 | F13.04.002 Human-in-the-loop | Partial | Unknown | E2 | Admins review and approve agents before publishing | Approval of agent publication, not of individual financial actions | S0230 |
| EV00073 | F15.03.006 Per-agent / usage-based AI pricing | Native | Unknown | E1 | USD 15 per user per month standalone; licence per person managing/sponsoring/using agents | None | S0118 |

## 来源

- S0117: [Microsoft Agent 365 — official website](https://learn.microsoft.com/en-ca/microsoft-agent-365/overview) — Microsoft, Unknown
- S0118: [Microsoft Agent 365 now generally available](https://microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations) — Microsoft, 2026-05-01
- S0230: [Microsoft Agent 365 overview (Microsoft Learn)](https://learn.microsoft.com/microsoft-agent-365/overview) — Microsoft, Unknown

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP066 的行。
