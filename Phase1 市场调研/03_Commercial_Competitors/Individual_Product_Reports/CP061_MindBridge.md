# CP061 MindBridge

**公司：** MindBridge · **类别：** Continuous Audit & Anomaly / Financial risk discovery · **运营状态：** Active（New 'agentic era' oversight capabilities (Sep 2026)）
**目标客户：** Mid-market;Enterprise;Audit firms · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

AI-based analysis of full GL/transaction populations for risk scoring and anomaly detection; continuous monitoring; developer portal/API.

**AI/Agent 定位：** Oversight for the agentic era

## 定价与获取

- 定价：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 试用/Sandbox：Not located in Phase 1.5 desk pass (see Open_Questions Q004)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** 对全量交易做风险评分；Close/Spend Oversight 模块处于预览；提供 MCP 服务器。

**不足/限制：** 没有声称监督第三方 AI Agent；控制测试也没有描述。

**对本项目的意义：** OP04 核心竞品，也是“异常检测 ≠ 完整审计”的典型例子。

## 功能证据（10 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00051 | F11.01.001 Full-population transaction monitoring | Native | A1 | E1 | Platform 'analyzes 100% of transactions at scale across financial systems of record' | None | S0110 |
| EV00182 | F11.01.001 Full-population transaction monitoring | Native | A2 | E2 | Every ledger row scored; 32 control points run simultaneously | Vendor document, illustrative; not peer-reviewed methodology | S0233 |
| EV00053 | F11.01.003 Risk scoring | Native | Unknown | E1 | 'explainable risk detection'; Analysis Designer Agent 'recommends appropriate scoring methods' | None | S0110 |
| EV00183 | F11.01.003 Risk scoring | Native | A2 | E2 | Risk score = weighted average of control points (rules + statistics + ML 'Ensemble AI'); custom ensembles vendor-enabled | Vendor document, illustrative; not peer-reviewed methodology | S0233 |
| EV00052 | F11.01.004 Continuous control monitoring | Native | A1 | E1 | Financial Close Oversight and Spend Integrity Oversight provide 'continuous financial oversight' | 'MindBridge is previewing' these modules | S0110 |
| EV00184 | F11.03.001 Automated sampling | Native | A2 | E2 | Intelligent Sampler: random or risk-stratified samples (all high-risk + 60/40 medium/low) | Vendor document, illustrative; not peer-reviewed methodology | S0233 |
| EV00054 | F11.04.006 Anomaly detection vs full audit capability distinction | Partial | Unknown | E1 | Risk/anomaly analytics; Agentic Risk Assessment integrates with 'third-party workpaper solutions' | Classified as anomaly/risk analytics feeding audit tools, not full audit procedure (control testing not described) | S0110 |
| EV00185 | F11.04.006 Anomaly detection vs full audit capability distinction | Partial | A2 | E2 | Vendor states it 'cannot identify only those entries that are fraudulent'; auditor judgment required; false positives need recalibration | Vendor document, illustrative; not peer-reviewed methodology | S0233 |
| EV00055 | F12.04.014 Verification capability ladder level (V1–V7) | Unknown | Unknown | E1 | 'Oversight for the agentic era' | Release does NOT claim oversight of third-party AI agents; agentic features are MindBridge's own. Not an F12 verifier on this evidence | S0110 |
| EV00056 | F13.02.003 MCP server / client support | Native | Unknown | E1 | MCP server connects MindBridge to 'compatible AI assistants'; access 'governed by users' MindBridge permissions' | None | S0110 |

## 来源

- S0109: [MindBridge — official website](https://www.mindbridge.ai/) — MindBridge, Unknown
- S0110: [MindBridge advances financial oversight for the agentic era](https://www.bnnbloomberg.ca/press-releases/2026/09/22/mindbridge-advances-financial-oversight-for-the-agentic-era-with-new-platform-capabilities/) — MindBridge via BNN Bloomberg, 2026-09-22
- S0233: [MindBridge for Journal Entry Testing (memo)](https://www.mindbridge.ai/docs/library/MindBridge_for_Journal_Entry_Testing_Memo.pdf) — MindBridge, 2022

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP061 的行。
