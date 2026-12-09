# CP071 Agent Receipts

**公司：** Unknown · **类别：** Agent Governance / Cryptographic agent receipts · **运营状态：** Unknown（Early-stage; ownership to verify）
**目标客户：** Unknown · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Claims cryptographic audit trails for AI agents.

**AI/Agent 定位：** Verifiable agent execution

## 定价与获取

- 定价：Not stated
- 试用/Sandbox：Open-source repo github.com/agent-receipts/obsigna (licence to verify)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** 签名密钥和凭证存储放在 Agent 进程之外；使用 W3C VC 格式；提供 MCP 代理；三种 SDK 能互相验证。

**不足/限制：** 作者和公司不明；没有 Merkle 或外部锚定（可选 TSA）；没有财务语义。

**对本项目的意义：** OP05 的开源协议型竞品或可复用组件，1.6 检查其许可证。

## 功能证据（7 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00089 | F12.01.002 Tool-call logging | Native | Unknown | E1 | 'A separate daemon records a tamper-evident receipt for every tool call your agent makes'; MCP proxy in front of any MCP server | None | S0125 |
| EV00090 | F12.02.003 User authorization record | Native | Unknown | E1 | Each receipt records 'who acted and who authorized it', action type, risk level, timestamps, outcome, chain position | None | S0125 |
| EV00091 | F12.03.006 Digital signatures | Native | Unknown | E1 | Receipts 'signed with Ed25519'; W3C Verifiable Credentials format | None | S0125 |
| EV00093 | F12.03.007 External evidence anchoring (timestamp/transparency log) | Partial | Unknown | E1 | Timestamps 'optionally backed by a trusted third-party timestamp authority' (RFC 3161); Merkle not mentioned | None | S0125 |
| EV00092 | F12.03.008 Signing key trust boundary | Native | Unknown | E1 | 'signing keys and the receipt store live outside the agent process, so the audit trail holds up even if the agent is compromised' | None | S0125 |
| EV00094 | F12.04.001 Log integrity verification | Native | Unknown | E1 | 'obsigna receipt verify' command; three SDKs verify each other's receipts on every push | None | S0125 |
| EV00095 | F12.04.014 Verification capability ladder level (V1–V7) | Partial | Unknown | E1 | Signed, hash-chained receipts recorded out-of-process | Claims cover V1–V4; V5/V6 (actual effect, authorisation semantics) not claimed; open-source repo github.com/agent-receipts/obsigna — licence to verify in 1.6 | S0125 |

## 来源

- S0125: [Agent Receipts — official website](https://agentreceipts.ai/) — Unknown, Unknown

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP071 的行。
