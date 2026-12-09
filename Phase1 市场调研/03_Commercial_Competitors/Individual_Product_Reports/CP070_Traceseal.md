# CP070 Traceseal

**公司：** Traceseal · **类别：** Agent Governance / Cryptographic agent receipts · **运营状态：** Unknown（Early-stage; status to verify）
**目标客户：** Unknown · **研究方式：** Desk Research（未实际体验） · **最近核实：** 2026-12-09

> 以下全部为文档与公开资料研究（E1/E2），未经实际测试。厂商声明与独立来源分开标注。

## 产品概述

Claims cryptographic proof of what an AI agent did.

**AI/Agent 定位：** Verifiable agent execution

## 定价与获取

- 定价：Not stated ('Talk to us')
- 试用/Sandbox：Open-source verifier/observe packages (licence to verify)
- 定价页：Not located in Phase 1.5 desk pass (see Open_Questions Q004)

## 研究判断

**优势：** 使用 ed25519 签名、哈希链、RFC 6962 Merkle、见证者联署、RFC 3161 时间戳；验证器开源，可离线验证；支持沙箱重放。

**不足/限制：** 公司信息、客户和价格都不明；网站自己承认“可信度取决于运营方的密钥”；没有财务语义（V5/V6）。

**对本项目的意义：** OP05 的直接技术竞品，说明加密执行凭证已有可用实现；我们的差异化空间在财务授权语义和实际效果验证（V5/V6），而不是密码学本身。

## 功能证据（9 条，来自 Feature_Evidence_Database）

| Evidence | Feature | Availability | Auto | Evidence lvl | 声明摘要 | 备注 | Source |
|---|---|---|---|---|---|---|---|
| EV00081 | F12.03.005 Cryptographic hashing / hash chaining | Native | Unknown | E1 | SHA-256 content hashes; each receipt carries signed sequence number and hash of previous receipt | None | S0124 |
| EV00080 | F12.03.006 Digital signatures | Native | Unknown | E1 | ed25519 signatures for publisher (skill bundle) and operator (execution record); canonical JSON signing | None | S0124 |
| EV00082 | F12.03.007 External evidence anchoring (timestamp/transparency log) | Native | Unknown | E1 | 'RFC 6962 Merkle checkpoints' with inclusion/consistency proofs; witness cosignatures; RFC 3161 timestamps; public log at log.traceseal.io | None | S0124 |
| EV00085 | F12.03.008 Signing key trust boundary | Partial | Unknown | E1 | Page notes receipts are 'as trustworthy as the operator's key'; mentions key rotation & compromise handling without detail | None | S0124 |
| EV00086 | F12.04.003 Actual-effect verification (record vs real system state) | Partial | Unknown | E1 | 'ground-truth verification' claim | Not clear how real-world side effects in external systems (e.g. ERP posting, bank payment) are verified — V5 for finance unproven | S0124 |
| EV00087 | F12.04.005 Financial-rule compliance verification | Not Applicable | Unknown | E1 | No finance-rule content | Generic agent accountability; no SoD/approval/payment rule semantics | S0124 |
| EV00083 | F12.04.006 Independent verifier component | Native | Unknown | E1 | Open-source traceseal-verify takes only receipt.json, 'needs no operator connection', exits 0/1 | Verifier is open source per page; licence not stated — verify in 1.6 | S0124 |
| EV00084 | F12.04.010 Replayable verification | Native | Unknown | E1 | 'replayable governance'; commands re-execute inside a sandbox; forbidden actions enforced by sandbox | Replay applies to command/skill execution; applicability to ERP/payment side effects unclear | S0124 |
| EV00088 | F12.04.014 Verification capability ladder level (V1–V7) | Partial | Unknown | E1 | Signed receipts, hash chain, Merkle log, witnesses, open verifier | Claims cover V1–V4 and parts of V7 (third-party offline verification under operator-key trust). V5/V6 for financial systems not evidenced. No customers/company info — maturity Unknown | S0124 |

## 来源

- S0124: [Traceseal — official website](https://traceseal.io/) — Traceseal, Unknown

## 待人工协助

见 `11_Project_Management/Manual_Action_Required.xlsx` 中 Product_ID = CP070 的行。
