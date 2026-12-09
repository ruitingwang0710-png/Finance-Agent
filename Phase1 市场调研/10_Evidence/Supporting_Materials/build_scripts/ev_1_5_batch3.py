"""Phase 1.5 evidence batch 3: agent governance / verification (Agent 365, Drata, Traceseal, Agent Receipts) + Vic.ai."""
from evlib import Evidence
e = Evidence()
PR, W = "Press Release", "Official Website"

# Microsoft Agent 365 CP066
s = e.src("https://microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations", "Microsoft Agent 365 now generally available", "Microsoft", PR, "2026-05-01", "CP066")
e.add("CP066", "F12.02.001", "Native", s, "Agents 'operate with their own credentials and permissions'; registry inventory in Defender/Intune; registry sync with AWS Bedrock/Google Cloud (preview)",
      impl="External Service", mat="GA", elevel="E1", price="Included in Microsoft 365 E7 or USD 15 per user/month standalone", plan="M365 E7 / Agent 365 standalone")
e.add("CP066", "F10.01.008", "Partial", s, "Delegated vs own-scope access; least-privilege enforcement 'described as a service partners offer'", elevel="E1", notes="Least privilege not built-in per this source")
e.add("CP066", "F10.05.002", "Partial", s, "'apply policy-based controls' to set guardrails on agent actions; Defender runtime blocking for coding agents (preview Jun 2026)", impl="Rule-based", mat="Preview", elevel="E1",
      notes="Security-oriented blocking (network, malicious behaviour); not finance authorisation rules")
e.add("CP066", "F12.04.003", "Unknown", s, "Post does not address verifying what agents actually did against logs", elevel="E1", notes="No V5 claim")
e.add("CP066", "F12.04.014", "Partial", s, "'observe, govern, and secure agents and their interactions'", elevel="E1",
      notes="Identity/registry/monitoring (V1–V2 + identity). No integrity proofs or independent verification described")
e.add("CP066", "F15.03.006", "Native", s, "USD 15 per user per month standalone; licence per person managing/sponsoring/using agents", elevel="E1", impl="Not Applicable")

# Drata CP060
s = e.src("https://drata.com/about/news/drata-extends-trust-management-platform-to-continuously-monitor-and-govern-ai-agents", "Drata extends trust management platform to govern AI agents", "Drata", PR, "2026-08-04", "CP060")
e.add("CP060", "F10.05.002", "Native", s, "Policies 'enforced inline so a violating action is stopped before it executes'; MCP Proxy 'evaluates each request against policy'",
      impl="Rule-based", auto="A2", mat="Preview", elevel="E1", plan="Limited Availability (Anthropic-based agents)", strength="Preventive enforcement at tool-call layer",
      notes="Generic agent policies (data, access); not finance-domain controls such as SoD or payment limits — to verify")
e.add("CP060", "F10.04.002", "Native", s, "Policies 'written in plain English and compiled into rules'", impl="LLM", ai="Generation", mat="Preview", elevel="E1")
e.add("CP060", "F10.04.006", "Native", s, "Policy can be simulated 'against a year of historical traffic before enforcement'", impl="Rule-based", mat="Preview", elevel="E1")
e.add("CP060", "F12.03.004", "Native", s, "Telemetry feeds a 'durable, tamper-evident evidence feed'", impl="Unknown", mat="Preview", elevel="E1", notes="Mechanism of tamper evidence not described (V3 claim, unverified)")
e.add("CP060", "F10.03.001", "Partial", s, "'maps to the same controls and evidence logic that already power compliance programs' (EU AI Act, AIUC-1, ISO 42001)", elevel="E1", notes="AI frameworks, not SOX")
e.add("CP060", "F12.04.014", "Partial", s, "Logs actions, trust scores, inline blocking, tamper-evident feed", elevel="E1",
      notes="Claims reach V3 (tamper evidence) + preventive control; no claim of V5 actual-effect verification or V7 third-party verification")

# Traceseal CP070
s = e.src("https://traceseal.io/", "Traceseal — Cryptographic proof of what your AI agent did", "Traceseal", W, "Unknown", "CP070")
e.add("CP070", "F12.03.006", "Native", s, "ed25519 signatures for publisher (skill bundle) and operator (execution record); canonical JSON signing", impl="Rule-based", mat="Unknown", elevel="E1")
e.add("CP070", "F12.03.005", "Native", s, "SHA-256 content hashes; each receipt carries signed sequence number and hash of previous receipt", impl="Rule-based", mat="Unknown", elevel="E1")
e.add("CP070", "F12.03.007", "Native", s, "'RFC 6962 Merkle checkpoints' with inclusion/consistency proofs; witness cosignatures; RFC 3161 timestamps; public log at log.traceseal.io", impl="External Service", mat="Unknown", elevel="E1",
      strength="Uses Certificate-Transparency-grade primitives")
e.add("CP070", "F12.04.006", "Native", s, "Open-source traceseal-verify takes only receipt.json, 'needs no operator connection', exits 0/1", impl="Rule-based", mat="Unknown", elevel="E1",
      notes="Verifier is open source per page; licence not stated — verify in 1.6")
e.add("CP070", "F12.04.010", "Native", s, "'replayable governance'; commands re-execute inside a sandbox; forbidden actions enforced by sandbox", impl="Hybrid", mat="Unknown", elevel="E1",
      notes="Replay applies to command/skill execution; applicability to ERP/payment side effects unclear")
e.add("CP070", "F12.03.008", "Partial", s, "Page notes receipts are 'as trustworthy as the operator's key'; mentions key rotation & compromise handling without detail", elevel="E1",
      strength="Explicit trust assumption stated", weakness="Operator-held key: executor and signer may be same party")
e.add("CP070", "F12.04.003", "Partial", s, "'ground-truth verification' claim", elevel="E1", notes="Not clear how real-world side effects in external systems (e.g. ERP posting, bank payment) are verified — V5 for finance unproven")
e.add("CP070", "F12.04.005", "Not Applicable", s, "No finance-rule content", elevel="E1", notes="Generic agent accountability; no SoD/approval/payment rule semantics")
e.add("CP070", "F12.04.014", "Partial", s, "Signed receipts, hash chain, Merkle log, witnesses, open verifier", elevel="E1",
      notes="Claims cover V1–V4 and parts of V7 (third-party offline verification under operator-key trust). V5/V6 for financial systems not evidenced. No customers/company info — maturity Unknown")

# Agent Receipts CP071
s = e.src("https://agentreceipts.ai/", "Agent Receipts — cryptographic audit trails for AI agents", "Agent Receipts (obsigna)", W, "Unknown", "CP071")
e.add("CP071", "F12.01.002", "Native", s, "'A separate daemon records a tamper-evident receipt for every tool call your agent makes'; MCP proxy in front of any MCP server", impl="External Service", mat="Unknown", elevel="E1")
e.add("CP071", "F12.02.003", "Native", s, "Each receipt records 'who acted and who authorized it', action type, risk level, timestamps, outcome, chain position", impl="Rule-based", mat="Unknown", elevel="E1")
e.add("CP071", "F12.03.006", "Native", s, "Receipts 'signed with Ed25519'; W3C Verifiable Credentials format", impl="Rule-based", mat="Unknown", elevel="E1")
e.add("CP071", "F12.03.008", "Native", s, "'signing keys and the receipt store live outside the agent process, so the audit trail holds up even if the agent is compromised'", elevel="E1",
      strength="Executor/signing-key separation is explicit")
e.add("CP071", "F12.03.007", "Partial", s, "Timestamps 'optionally backed by a trusted third-party timestamp authority' (RFC 3161); Merkle not mentioned", elevel="E1")
e.add("CP071", "F12.04.001", "Native", s, "'obsigna receipt verify' command; three SDKs verify each other's receipts on every push", impl="Rule-based", mat="Unknown", elevel="E1")
e.add("CP071", "F12.04.014", "Partial", s, "Signed, hash-chained receipts recorded out-of-process", elevel="E1",
      notes="Claims cover V1–V4; V5/V6 (actual effect, authorisation semantics) not claimed; open-source repo github.com/agent-receipts/obsigna — licence to verify in 1.6")

# Vic.ai CP032
s = e.src("https://www.vic.ai/blog/q1-2026-product-release-expanding-autonomy-across-the-ap-lifecycle", "Vic.ai Q1 2026 product release", "Vic.ai", "Release Notes", "2026", "CP032")
e.add("CP032", "F02.01.001", "Native", s, "Generates 'accounting-ready lines aligned to downstream workflows'; predicts fields from vendor history", impl="ML Model", auto="A4", ai="Classification", mat="GA", elevel="E2")
e.add("CP032", "F03.02.003", "Native", s, "Matched invoice lines automatically get PO dimensions; 'Pending Receipt' status awaits receipt confirmation", impl="Hybrid", auto="A2", mat="GA", elevel="E2")
e.add("CP032", "F03.02.004", "Partial", s, "'Pending Receipt' status flags invoices awaiting receipt confirmation", impl="Rule-based", auto="A2", mat="GA", elevel="E2", notes="Implies receipt check; tolerance handling not described")
e.add("CP032", "F03.02.007", "Partial", s, "Payment status syncs back from ERP 'reducing double-payment risk'", impl="Rule-based", mat="GA", elevel="E2")
e.add("CP032", "F08.01.007", "Native", s, "'Timed reminders and escalations notify managers when approvals stall'", impl="Rule-based", auto="A2", mat="GA", elevel="E2", notes="AP approvals, not close")
e.add("CP032", "F12.01.001", "Partial", s, "'Expanded audit visibility across matching and approvals'", elevel="E2")
e.add("CP032", "F13.04.005", "Native", s, "'Autopilot' scope of invoices 'eligible for autonomous processing' expanded", impl="ML Model", auto="A4", mat="GA", elevel="E2")
print(e.save(), "evidence rows")
