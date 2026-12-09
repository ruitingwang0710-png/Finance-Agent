"""Phase 1.5 evidence batch 4: NetSuite, Rillet, UiPath, Workiva, Diligent."""
from evlib import Evidence
e = Evidence()
PR, NA, AR = "Press Release", "News Article", "Analyst Report"

# NetSuite CP003
s = e.src("https://www.cpapracticeadvisor.com/2026/10/26/oracle-netsuite-debuts-industry-specific-ai-agents/192565/", "Oracle NetSuite debuts industry-specific AI agents", "CPA Practice Advisor", NA, "2026-10-26", "CP003")
e.add("CP003", "F13.04.003", "Partial", s, "SuiteAgents designed for 'ongoing monitoring and multi-step execution'; software/product/construction agents 'now available in NetSuite Next'; others 'planned for a future release'",
      impl="LLM Agent", auto="A3", mat="GA", elevel="E1", notes="Industry agents; no named close/reconciliation/AP agent in this source")
e.add("CP003", "F12.01.001", "Unknown", s, "Agents operate 'within NetSuite's established governance models'", elevel="E1", notes="No audit-log detail")
s = e.src("https://futurumgroup.com/insights/netsuite-autonomous-suite-is-zero-day-close-real-or-roadmap/", "NetSuite Autonomous Suite: Is zero-day close real or roadmap?", "Futurum Group", AR, "2026", "CP003")
e.add("CP003", "F08.02.009", "Partial", s, "AI Workspaces incl. Autonomous Close 'available now'; workspace 'aims to support a zero-day close' ('aims' is the operative word)",
      impl="LLM Agent", auto="A3", mat="GA", elevel="E2", notes="Independent analyst: SuiteAgent Studio, SuiteFlow Agent, SuiteAgent Management Workspace not yet available; 'controls that make autonomy safe are arriving after the autonomy itself'",
      weakness="Governance tooling lags agent release (analyst view)")
e.add("CP003", "F10.05.007", "Unknown", s, "Agent management/governance workspace not yet shipped (analyst)", elevel="E2", notes="Counter-evidence to 'governed autonomy' marketing")

# Rillet CP010
s = e.src("https://www.sentra.app/articles/rillet", "Rillet in 2026: what the AI-native ERP does (Sentra)", "Sentra (competitor-published)", NA, "2026-12", "CP010")
e.add("CP010", "F10.01.002", "Native", s, "Approval tiers tied to dollar value (example $50K Controller, $500K CFO); 'nothing an agent drafts posts without approval'", impl="Rule-based", auto="A3", mat="GA", elevel="E1",
      strength="Agent drafts gated by amount-based approval — preventive for postings", notes="Relayed via competitor article quoting Rillet site")
e.add("CP010", "F10.05.007", "Native", s, "'role-based access applies to AI as it does to people'; each agent scoped to one workflow", impl="Rule-based", mat="GA", elevel="E1")
e.add("CP010", "F12.01.001", "Native", s, "Every query, proposal, approval and rejection logged 'with timestamp and reasoning'", impl="Unknown", mat="GA", elevel="E1", notes="V1/V2")
e.add("CP010", "F14.05.001", "Native", s, "'SOC 1 Type II report from PwC' and 'SOC 2 Type II report from Sensiba', under NDA", elevel="E1", notes="Reports not reviewed; obtain under NDA (manual action)")
e.add("CP010", "F04.03.001", "Native", s, "'Complex revenue models' with schedules for deferred revenue, prepaid, fixed assets", impl="Rule-based", auto="A2", mat="GA", elevel="E1")
e.add("CP010", "F15.03.007", "Not Supported", s, "Rillet publishes no prices as of December 2026; pricing page is a sales-contact form", elevel="E1", impl="Not Applicable", price="Quote only")
e.add("CP010", "F11.01.004", "Native", s, "Aura includes 'continuous AI monitoring' mode", impl="LLM", mat="GA", elevel="E1", notes="Scope of monitoring unspecified")

# UiPath CP053
s = e.src("https://www.uipath.com/blog/product-and-updates/biggest-product-announcements-fusion-2026", "The biggest product announcements from UiPath FUSION 2026", "UiPath", "Release Notes", "2026", "CP053")
e.add("CP053", "F09.03.003", "Native", s, "Maestro Orchestrate 'runs the long-running processes that cross teams, systems, and actors'; processes 'hold their state for weeks'", impl="Workflow Engine", auto="A4", mat="Unknown", elevel="E2",
      notes="Availability of Maestro Orchestrate not stated in this source")
e.add("CP053", "F10.01.008", "Native", s, "Each actor gets 'enough permission to do the job and no more, with audit logs'", impl="Rule-based", mat="GA", elevel="E2")
e.add("CP053", "F10.04.001", "Partial", s, "Map of Work holds 'Rules and policies, written so a machine can check them'", impl="Hybrid", mat="GA", elevel="E2")
e.add("CP053", "F12.01.001", "Native", s, "Delegate works 'under the same identity, permissions, and audit controls'; 'Decision Ledger' previewed (roadmap)", impl="Workflow Engine", mat="GA", elevel="E2",
      notes="Decision Ledger is roadmap — potential OP05-adjacent feature to monitor")
e.add("CP053", "F09.01.011", "Native", s, "UiPath platform (RPA heritage) for UI automation", impl="RPA", mat="GA", elevel="E1", notes="General knowledge of platform; cite product docs in 1.7 refresh")

# Workiva CP057
s = e.src("https://siliconangle.com/2026/09/15/workiva-bets-trust-ai-agents-enter-financial-reporting-amplify/", "Workiva bets on trust as AI agents enter financial reporting", "SiliconANGLE", NA, "2026-09-15", "CP057")
e.add("CP057", "F13.04.005", "Native", s, "Agents run unsupervised on repeatable rules-based tasks; judgement/sign-off tasks require people; agents tied to 'a defined set of capabilities and tied back to a person'", impl="LLM Agent", auto="A3", mat="Announced", elevel="E1")
e.add("CP057", "F07.04.003", "Native", s, "'controls, data lineage and human sign-off at the center of its product roadmap'", elevel="E1", notes="Workiva known for linked data lineage in reporting; agent-specific lineage not detailed")
e.add("CP057", "F12.01.001", "Unknown", s, "Article does not mention audit trail features for agents", elevel="E1")

# Diligent CP058
s = e.src("https://www.businesswire.com/news/home/20260310277035/en/Diligent-Debuts-AuditAI-at-IIA-GAM-2026-Bringing-Early-Warning-Signals-to-Internal-Audit-and-the-Boardroom", "Diligent debuts AuditAI at IIA GAM 2026", "Diligent via Business Wire", PR, "2026-03-10", "CP058")
e.add("CP058", "F11.03.004", "Native", s, "'AI-generated request and evidence management'; 'Automatically generates context-aware lists and evidence demands based on audit scope'", impl="LLM", auto="A3", ai="Generation", mat="Announced", elevel="E1")
e.add("CP058", "F10.03.003", "Partial", s, "AuditAI 'highlights regulatory changes that impact existing controls and testing' and 'recommends controls for regulatory gaps'", impl="LLM", ai="Recommendation", mat="Announced", elevel="E1")
e.add("CP058", "F11.04.004", "Native", s, "'keeping auditors in control of key decisions' with 'structured workflows, approvals and traceability'", impl="Hybrid", mat="Announced", elevel="E1")
print(e.save(), "evidence rows")
