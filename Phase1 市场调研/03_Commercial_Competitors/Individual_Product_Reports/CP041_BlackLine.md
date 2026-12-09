# CP041 BlackLine (incl. Verity AI)

**公司：** BlackLine · **类别：** Financial Close / Close & reconciliation · **运营状态：** Active（Verity Prepare GA Jul 2026）
**目标客户：** Enterprise · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Account reconciliation, close task management, transaction matching, intercompany, journal entry; Verity multi-agent AI.

**AI/Agent 定位：** 'Governed AI', Verity multi-agent system

## 定价与获取

- 定价：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 试用/Sandbox：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** Verity Prepare 由 Agent 完成对账准备工作（分析附件、匹配、识别调节项、撰写差异说明），然后交给人复核签批。这属于“Agent 实际执行月结任务”，而不只是任务管理。

**不足/限制：** “完整审计轨迹”的具体内容没有公开，按 F12 阶梯只能认定到 V1–V2；成本和定价不透明。

**对本项目的意义：** OP01 中最强的在位竞品之一；对 OP05 而言，它可能成为“需要被独立验证的执行者”。

## 功能证据（10 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00008 | F08.02.008 Balance sheet account reconciliation | Native | A3 | E1 | Verity Prepare will 'autonomously analyze supporting documentation, match transactions, identify reconciling items' for account reconciliations | None | S0075 |
| EV00009 | F08.02.009 Agent-executed close task (financial reasoning) | Native | A3 | E1 | Multiple specialized agents work across the whole reconciliation preparation workflow; package compiled 'for human sign-off' | None | S0075 |
| EV00010 | F08.03.002 Flux / variance explanation | Native | A3 | E1 | Agents 'write clear explanations for variances' | None | S0075 |
| EV00011 | F08.03.004 Review and sign-off | Native | A3 | E1 | 'Human judgment remains the final authority'; package for human sign-off | None | S0075 |
| EV00180 | F10.05.007 Controls applied to AI agent actions | Native | A3 | E1 | 'AI agents operate within the same controls framework as any other user'; deterministic rules layer checks proposals before execution | Conceptual blog; no detail on log storage, retention, approval configuration | S0232 |
| EV00179 | F12.01.001 Agent action logging | Native | A3 | E1 | 'Every AI-driven action is logged and traceable back to its source data' | Conceptual blog; no detail on log storage, retention, approval configuration | S0232 |
| EV00012 | F12.01.005 Execution trace | Native | Unknown | E1 | Each AI recommendation includes 'transparent reasoning, confidence scoring, and a complete audit trail' | Audit trail contents not specified; counts as V1/V2 claim only | S0075 |
| EV00013 | F12.04.014 Verification capability ladder level (V1–V7) | Partial | Unknown | E1 | 'transparent, explainable, traceable, and governed before it becomes part of the financial record' | Claim supports at most V1–V2 (generated and viewable trail). No evidence of integrity verification (V3+) or independent verification | S0075 |
| EV00014 | F13.04.001 Multi-agent collaboration | Native | Unknown | E1 | 'Multiple specialized agents work together' (multi-agent system) | None | S0075 |
| EV00181 | F13.04.002 Human-in-the-loop | Native | A3 | E1 | Human-in-the-loop 'at critical control points' based on user-defined guardrails (materiality, risk) | Conceptual blog; no detail on log storage, retention, approval configuration | S0232 |

## 来源

- S0074: [BlackLine (incl. Verity AI) — official website](https://www.blackline.com/) — BlackLine, Unknown
- S0075: [BlackLine advances governed AI with GA of Verity Prepare](https://www.globenewswire.com/news-release/2026/07/27/3333478/0/en/index.html) — BlackLine via GlobeNewswire, 2026-07-27
- S0232: [Building a Foundation for Auditable, Explainable AI](https://www.blackline.com/blog/building-a-foundation-for-auditable-explainable-ai/) — BlackLine, 2026-04-21

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP041 的行。
