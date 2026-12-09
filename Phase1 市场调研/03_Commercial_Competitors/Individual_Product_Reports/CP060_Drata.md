# CP060 Drata (incl. Agent Governance)

**公司：** Drata · **类别：** GRC & Internal Controls / Trust/compliance automation · **运营状态：** Active（AI agent governance product (Aug 2026)）
**目标客户：** SMB;Mid-market;Enterprise · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Continuous compliance (SOC 2, ISO) with automated evidence; 2026 extension to monitor and govern AI agents.

**AI/Agent 定位：** Agent governance

## 定价与获取

- 定价：Not disclosed
- 试用/Sandbox：Limited Availability by application (Anthropic-based agents)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** 通过 MCP 代理做事前拦截；自然语言策略会被编译成规则；可以用一年的历史流量模拟策略；提供防篡改证据流。

**不足/限制：** 处于有限可用阶段，只支持 Anthropic；策略是通用 AI 治理策略，不是财务控制。

**对本项目的意义：** OP03 + OP05 方向最接近的竞品之一（GRC 背景），但没有财务语义。

## 功能证据（11 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00078 | F10.03.001 SOX control mapping | Partial | Unknown | E1 | 'maps to the same controls and evidence logic that already power compliance programs' (EU AI Act, AIUC-1, ISO 42001) | AI frameworks, not SOX | S0108 |
| EV00075 | F10.04.002 Natural language to control rule | Native | Unknown | E1 | Policies 'written in plain English and compiled into rules' | None | S0108 |
| EV00076 | F10.04.006 Rule testing & simulation | Native | Unknown | E1 | Policy can be simulated 'against a year of historical traffic before enforcement' | None | S0108 |
| EV00176 | F10.04.006 Rule testing & simulation | Native | Unknown | E1 | Trust Ladder lets policies run against real traffic before enforcement (simulation stage) | 'Shipping first for Anthropic'; Early Access Program; no financial-transaction semantics described | S0231 |
| EV00074 | F10.05.002 Preventive blocking before execution | Native | A2 | E1 | Policies 'enforced inline so a violating action is stopped before it executes'; MCP Proxy 'evaluates each request against policy' | Generic agent policies (data, access); not finance-domain controls such as SoD or payment limits — to verify | S0108 |
| EV00175 | F10.05.007 Controls applied to AI agent actions | Native | Unknown | E1 | Mission Control 'blocks violations inline, before they execute any action'; Trust Ladder Training->Recommendation->Active | 'Shipping first for Anthropic'; Early Access Program; no financial-transaction semantics described | S0231 |
| EV00174 | F12.02.001 Agent identity | Native | Unknown | E1 | Drata Sensor 'registers every agent at inception', mapping owner, identity, permissions, scope | 'Shipping first for Anthropic'; Early Access Program; no financial-transaction semantics described | S0231 |
| EV00077 | F12.03.004 Tamper-evident log | Native | Unknown | E1 | Telemetry feeds a 'durable, tamper-evident evidence feed' | Mechanism of tamper evidence not described (V3 claim, unverified) | S0108 |
| EV00177 | F12.03.004 Tamper-evident log | Native | Unknown | E1 | Chain of Custody: decisions logged in a 'tamper-evident record, mapped to existing frameworks' | 'Shipping first for Anthropic'; Early Access Program; no financial-transaction semantics described | S0231 |
| EV00079 | F12.04.014 Verification capability ladder level (V1–V7) | Partial | Unknown | E1 | Logs actions, trust scores, inline blocking, tamper-evident feed | Claims reach V3 (tamper evidence) + preventive control; no claim of V5 actual-effect verification or V7 third-party verification | S0108 |
| EV00178 | F13.04.002 Human-in-the-loop | Unknown | Unknown | E1 | Product page does not mention human approval of agent actions | 'Shipping first for Anthropic'; Early Access Program; no financial-transaction semantics described | S0231 |

## 来源

- S0107: [Drata (incl. Agent Governance) — official website](https://drata.com/) — Drata, Unknown
- S0108: [Drata extends trust management platform to govern AI agents](https://drata.com/about/news/drata-extends-trust-management-platform-to-continuously-monitor-and-govern-ai-agents) — Drata, 2026-08-04
- S0231: [Drata Agent Governance product page](https://drata.com/products/agent-governance) — Drata, Unknown

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP060 的行。
