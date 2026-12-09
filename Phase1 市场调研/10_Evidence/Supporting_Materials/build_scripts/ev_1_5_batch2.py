"""Phase 1.5 evidence batch 2: controls & audit (AppZen, Ramp, AuditBoard, MindBridge, Safebooks, Tipalti). Desk research 2026-12-09."""
from evlib import Evidence
e = Evidence()
PR, NA = "Press Release", "News Article"

# AppZen CP063
s = e.src("https://siliconangle.com/2026/04/21/appzen-targets-accounts-payable-bottleneck-new-ai-agent-service-center/", "AppZen targets AP bottleneck with AI agent service center", "SiliconANGLE", NA, "2026-04-21", "CP063")
e.add("CP063", "F03.01.002", "Native", s, "Bank-change template: agent 'escalates every request to vendor management with a risk classification based on domain mismatches'", impl="LLM Agent", auto="A3", ai="Classification", mat="GA", elevel="E1",
      strength="Agent routes (does not auto-approve) bank changes — matches TC012 expectation", notes="Whether payment is held pending verification is not stated")
e.add("CP063", "F01.04.002", "Native", s, "'duplicate invoice detection' agent template", impl="LLM Agent", auto="A3", mat="GA", elevel="E1", notes="Method not described")
e.add("CP063", "F03.01.004", "Native", s, "'vendor statement reconciliation' agent template", impl="LLM Agent", auto="A3", mat="GA", elevel="E1")
e.add("CP063", "F10.05.002", "Unknown", s, "Agents check requests 'against company policy' incl. 'purchase order policy enforcement'", elevel="E1",
      notes="Article does not say whether violations block payment or only flag — preventive vs detective undetermined")
e.add("CP063", "F12.01.001", "Native", s, "'Every decision is logged for audit, showing what the agent evaluated and why it acted'", impl="Unknown", mat="GA", elevel="E1", notes="V1/V2 claim")
e.add("CP063", "F13.04.006", "Native", s, "Draft-for-review mode: finance team approves responses before sending; agents defer when not confident", impl="Hybrid", auto="A3", mat="GA", elevel="E1")
e.add("CP063", "F10.04.002", "Native", s, "AI Agent Studio 'converts plain-language process descriptions into workflows'", impl="LLM", ai="Generation", mat="GA", elevel="E1", notes="Workflow generation, not necessarily control rules")
e.add("CP063", "F14.03.001", "Partial", s, "Verifies sender identity before sharing financial data; masks sensitive data in outbound messages", elevel="E1", notes="Anti-social-engineering safeguards; not prompt-injection specific")

# Ramp CP026
s = e.src("https://www.cpapracticeadvisor.com/2025/07/10/ramp-introduces-ai-agents-suited-for-controllers/164684/", "Ramp introduces AI agents suited for controllers", "CPA Practice Advisor", NA, "2025-07-10", "CP026")
e.add("CP026", "F03.03.004", "Native", s, "Agents 'enforce company expense policies, eliminate unauthorized spending, and prevent fraud'; work 'independently to enforce spend policies at scale'",
      impl="LLM Agent", auto="A4", ai="Autonomous Action", mat="GA", elevel="E1")
e.add("CP026", "F10.05.002", "Partial", s, "Agents can 'immediately prevent violations'", impl="LLM Agent", auto="A4", mat="GA", elevel="E1",
      notes="Timing (pre- vs post-transaction) not stated. Card platforms can decline at authorisation, but this article does not tie agents to that")
e.add("CP026", "F10.01.001", "Native", s, "Agents approve low-risk expenses or give approver a recommendation with rationale", impl="LLM Agent", auto="A4", ai="Recommendation", mat="GA", elevel="E1",
      notes="Vendor-reported '99% accuracy in expense approvals' (no methodology)")
e.add("CP026", "F12.01.001", "Native", s, "'a clear audit trail for every decision'", elevel="E1", notes="V1 claim; contents not specified")
e.add("CP026", "F10.04.006", "Partial", s, "Agents 'suggest policy edits' and 'continuously improve company spending guidelines'", impl="LLM", ai="Recommendation", elevel="E1")

# AuditBoard CP056
s = e.src("https://www.helpnetsecurity.com/2025/03/11/auditboard-ai-powered-audit-capabilities/", "AuditBoard unveils AI-powered audit capabilities", "Help Net Security", NA, "2025-03-11", "CP056")
e.add("CP056", "F11.04.001", "Partial", s, "AI Cross-Audit Summaries combine 'audit context, findings, and trends into a single' executive report", impl="LLM", auto="A3", ai="Generation", mat="Unknown", elevel="E1")
e.add("CP056", "F11.03.003", "Partial", s, "AI Scoping Memos generate audit scope documents considering 'relevant risks'", impl="LLM", auto="A3", ai="Generation", mat="Unknown", elevel="E1",
      notes="Scoping memo ≠ full workpaper; control testing/evidence AI not described in this source")
e.add("CP056", "F11.03.002", "Unknown", s, "Not described in this source", elevel="E0", notes="AuditBoard core product supports SOX testing workflows (to verify in docs); AI testing not evidenced here")

# MindBridge CP061
s = e.src("https://www.bnnbloomberg.ca/press-releases/2026/09/22/mindbridge-advances-financial-oversight-for-the-agentic-era-with-new-platform-capabilities/", "MindBridge advances financial oversight for the agentic era", "MindBridge via Business Wire", PR, "2026-09-22", "CP061")
e.add("CP061", "F11.01.001", "Native", s, "Platform 'analyzes 100% of transactions at scale across financial systems of record'", impl="ML Model", auto="A1", ai="Classification", mat="GA", elevel="E1")
e.add("CP061", "F11.01.004", "Native", s, "Financial Close Oversight and Spend Integrity Oversight provide 'continuous financial oversight'", impl="ML Model", auto="A1", mat="Preview", elevel="E1", notes="'MindBridge is previewing' these modules")
e.add("CP061", "F11.01.003", "Native", s, "'explainable risk detection'; Analysis Designer Agent 'recommends appropriate scoring methods'", impl="Hybrid", ai="Classification", mat="Preview", elevel="E1")
e.add("CP061", "F11.04.006", "Partial", s, "Risk/anomaly analytics; Agentic Risk Assessment integrates with 'third-party workpaper solutions'", elevel="E1",
      notes="Classified as anomaly/risk analytics feeding audit tools, not full audit procedure (control testing not described)")
e.add("CP061", "F12.04.014", "Unknown", s, "'Oversight for the agentic era'", elevel="E1",
      notes="Release does NOT claim oversight of third-party AI agents; agentic features are MindBridge's own. Not an F12 verifier on this evidence")
e.add("CP061", "F13.02.003", "Native", s, "MCP server connects MindBridge to 'compatible AI assistants'; access 'governed by users' MindBridge permissions'", impl="External Service", mat="Unknown", elevel="E1")

# Safebooks CP020
s = e.src("https://www.cpapracticeadvisor.com/2026/11/10/safebooks-unveils-enterprise-finance-automation-suite/193596/", "Safebooks unveils enterprise finance automation suite", "CPA Practice Advisor", NA, "2026-11-10", "CP020")
e.add("CP020", "F09.02.003", "Native", s, "Financial Data Graph 'connects financial data, documents, policies, and controls across a company's technology stack'", impl="Hybrid", auto="A3", mat="GA", elevel="E1", notes="Systems not named")
e.add("CP020", "F08.02.009", "Native", s, "'AI agents prepare reconciliations, validations, and supporting workpapers'", impl="LLM Agent", auto="A3", ai="Generation", mat="GA", elevel="E1")
e.add("CP020", "F11.03.004", "Native", s, "Audit & SOX Compliance 'automates control checks and evidence preparation'; 'Findings remain linked to source records and testing rules'", impl="Hybrid", auto="A3", mat="GA", elevel="E1",
      strength="Evidence linkage to source records and rules — overlaps OP04/OP05")
e.add("CP020", "F11.03.002", "Native", s, "'Configured checks can cover the complete transaction population in scope'", impl="Rule-based", auto="A2", mat="GA", elevel="E1")
e.add("CP020", "F13.04.002", "Native", s, "'Control owners retain responsibility for review and conclusions'", impl="Hybrid", auto="A3", mat="GA", elevel="E1")

# Tipalti CP034
s = e.src("https://www.cpapracticeadvisor.com/2026/10/22/tipalti-unveils-new-ap-agent-mcp-capabilities/192262/", "Tipalti unveils new AP Agent, MCP capabilities", "CPA Practice Advisor", NA, "2026-10-22", "CP034")
e.add("CP034", "F03.02.001", "Native", s, "AP Agent links 'invoice capture, coding, approvals, payments, and reconciliation'", impl="LLM Agent", auto="A4", ai="Autonomous Action", mat="Announced", elevel="E1")
e.add("CP034", "F13.04.005", "Native", s, "'Teams decide which activities the agent handles independently and which need human approval'; autonomy widened as confidence grows", impl="Hybrid", auto="A4", mat="Announced", elevel="E1",
      strength="Configurable autonomy boundary per activity")
e.add("CP034", "F01.05.002", "Native", s, "'field-level reasoning for AI-generated values'", impl="LLM", ai="Extraction", mat="Announced", elevel="E1")
e.add("CP034", "F12.01.001", "Native", s, "Keeps 'a full audit trail of its actions'", elevel="E1", notes="V1 claim")
e.add("CP034", "F13.02.003", "Native", s, "MCP connects live Tipalti data to enterprise AI tools 'such as Claude Enterprise'; 'exact user permissions and role-based guardrails'", impl="External Service", mat="Announced", elevel="E1")
e.add("CP034", "F14.01.004", "Native", s, "MCP enforces 'exact user permissions and role-based guardrails'", elevel="E1")
print(e.save(), "evidence rows")
