# CP057 Workiva

**公司：** Workiva · **类别：** GRC & Internal Controls / Reporting + GRC · **运营状态：** Active（No status change found in 2026-12 search）
**目标客户：** Enterprise · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Financial/ESG reporting, SOX and internal controls management, connected data with audit trails.

**AI/Agent 定位：** Workiva AI

## 定价与获取

- 定价：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 试用/Sandbox：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** 在报表和 SOX 领域有数据血缘基础；Agent Studio 把 Agent 绑定到具体的人并限定能力范围。

**不足/限制：** 没有说明 Agent 审计轨迹；Agent Studio 的发布时间未知。

**对本项目的意义：** OP03/OP04 在位者，强调“受治理的 Agent”。

## 功能证据（5 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00120 | F07.04.003 Report data lineage | Native | Unknown | E1 | 'controls, data lineage and human sign-off at the center of its product roadmap' | Workiva known for linked data lineage in reporting; agent-specific lineage not detailed | S0215 |
| EV00194 | F07.04.003 Report data lineage | Native | A2 | E1 | Tie-Out Agent checks reports against source figures and ends with 'a fully documented audit trail' | No SOX/controls agent in this release | S0236 |
| EV00121 | F12.01.001 Agent action logging | Unknown | Unknown | E1 | Article does not mention audit trail features for agents | None | S0215 |
| EV00195 | F13.02.003 MCP server / client support | Partial | A2 | E1 | MCP gateway 'newly announced', keeps Workiva permissions, governance and data lineage | No SOX/controls agent in this release | S0236 |
| EV00119 | F13.04.005 Autonomy boundary configuration | Native | A3 | E1 | Agents run unsupervised on repeatable rules-based tasks; judgement/sign-off tasks require people; agents tied to 'a defined set of capabilities and tied back to a person' | None | S0215 |

## 来源

- S0104: [Workiva — official website](https://www.workiva.com/) — Workiva, Unknown
- S0215: [Workiva bets on trust as AI agents enter financial reporting](https://siliconangle.com/2026/09/15/workiva-bets-trust-ai-agents-enter-financial-reporting-amplify/) — SiliconANGLE, 2026-09-15
- S0236: [Workiva Launches Specialized AI Agents and Intelligence Layer](https://workiva.gcs-web.com/news-releases/news-release-details/workiva-launches-specialized-ai-agents-and-intelligence-layer) — Workiva, 2026-07-29

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP057 的行。
