"""Phase 1.7 evidence refresh: E2 docs / newer vendor announcements for F10/F11/F12 claims (addresses Q004 partially).
Also records the AuditBoard -> Optro rename (2026-03-09)."""
import csv, os
from evlib import Evidence
e = Evidence(); V = "2026-12-09"
# Microsoft Agent 365 (CP066) - Learn docs (E2)
s = e.src("https://learn.microsoft.com/microsoft-agent-365/overview", "Microsoft Agent 365 overview (Microsoft Learn)", "Microsoft", "Product Docs", "Unknown", related="CP066")
for fid, av, claim, notes in [
 ("F12.02.001", "Native", "Agent registry lists Microsoft, partner and internal agents with owner, usage, risk; Entra controls agent access", "Registry/identity is platform-level, not finance-specific"),
 ("F12.01.001", "Native", "'Microsoft Purview keeps a record of agent activity, so you're ready for audits'", "Log content/retention/export not described on overview page"),
 ("F10.05.002", "Partial", "Defender 'blocks unsafe or harmful activity'; admins can block a risky agent", "Security/data-loss blocking, not business-rule (payment authority) blocking"),
 ("F13.04.002", "Partial", "Admins review and approve agents before publishing", "Approval of agent publication, not of individual financial actions")]:
    e.add("CP066", fid, av, s, claim, elevel="E2", mat="GA", impl="Hybrid", auto="Unknown", ai="Not Applicable", notes=notes,
          price="Per-user licence; E5 'works best'", verified=V, version="GA (2026)")
# Drata Agent Governance (CP060) - product page (E1, LA)
s = e.src("https://drata.com/products/agent-governance", "Drata Agent Governance product page", "Drata", "Official Website", "Unknown", related="CP060")
for fid, av, claim in [
 ("F12.02.001", "Native", "Drata Sensor 'registers every agent at inception', mapping owner, identity, permissions, scope"),
 ("F10.05.007", "Native", "Mission Control 'blocks violations inline, before they execute any action'; Trust Ladder Training->Recommendation->Active"),
 ("F10.04.006", "Native", "Trust Ladder lets policies run against real traffic before enforcement (simulation stage)"),
 ("F12.03.004", "Native", "Chain of Custody: decisions logged in a 'tamper-evident record, mapped to existing frameworks'"),
 ("F13.04.002", "Unknown", "Product page does not mention human approval of agent actions")]:
    e.add("CP060", fid, av, s, claim, elevel="E1", mat="Preview", impl="Hybrid", auto="Unknown", ai="Unknown", verified=V,
          version="Limited Availability", notes="'Shipping first for Anthropic'; Early Access Program; no financial-transaction semantics described",
          lim="Limited availability; no GA date")
# BlackLine (CP041) blog Apr 2026
s = e.src("https://www.blackline.com/blog/building-a-foundation-for-auditable-explainable-ai/", "Building a Foundation for Auditable, Explainable AI", "BlackLine", "Official Website", "2026-04-21", related="CP041")
for fid, av, claim in [
 ("F12.01.001", "Native", "'Every AI-driven action is logged and traceable back to its source data'"),
 ("F10.05.007", "Native", "'AI agents operate within the same controls framework as any other user'; deterministic rules layer checks proposals before execution"),
 ("F13.04.002", "Native", "Human-in-the-loop 'at critical control points' based on user-defined guardrails (materiality, risk)")]:
    e.add("CP041", fid, av, s, claim, elevel="E1", mat="Unknown", impl="Hybrid", auto="A3", ai="Recommendation", verified=V,
          notes="Conceptual blog; no detail on log storage, retention, approval configuration", lim="Conceptual description only")
# MindBridge (CP061) JE testing memo (vendor doc, 2022)
s = e.src("https://www.mindbridge.ai/docs/library/MindBridge_for_Journal_Entry_Testing_Memo.pdf", "MindBridge for Journal Entry Testing (memo)", "MindBridge", "Product Docs", "2022", related="CP061")
for fid, av, claim in [
 ("F11.01.001", "Native", "Every ledger row scored; 32 control points run simultaneously"),
 ("F11.01.003", "Native", "Risk score = weighted average of control points (rules + statistics + ML 'Ensemble AI'); custom ensembles vendor-enabled"),
 ("F11.03.001", "Native", "Intelligent Sampler: random or risk-stratified samples (all high-risk + 60/40 medium/low)"),
 ("F11.04.006", "Partial", "Vendor states it 'cannot identify only those entries that are fraudulent'; auditor judgment required; false positives need recalibration")]:
    e.add("CP061", fid, av, s, claim, elevel="E2", mat="GA", impl="Hybrid", auto="A2", ai="Classification", verified=V, version="Doc dated 2022 (may be outdated)",
          notes="Vendor document, illustrative; not peer-reviewed methodology")
# Optro (formerly AuditBoard, CP056)
s = e.src("https://technode.global/?p=995269", "Optro Launches Domain-Trained Agents for Audit, Compliance, Third-Party Risk, and AI Governance", "TechNode Global (vendor release)", "Press Release", "2026-10-14", related="CP056")
for fid, av, claim, mat in [
 ("F11.03.002", "Native", "Autonomous Testing extends testing engine beyond SOX to all control types with full-population coverage; Reddit automated 175 controls in 3 months (vendor case)", "GA"),
 ("F11.03.004", "Partial", "Automated evidence collection 'planned for a future release'", "Announced"),
 ("F12.01.001", "Native", "Every agent action, decision and evidence trail 'fully logged, cited, and audit-ready'", "Unknown")]:
    e.add("CP056", fid, av, s, claim, elevel="E1", mat=mat, impl="LLM Agent", auto="A3", ai="Autonomous Action", verified=V,
          notes="Company renamed AuditBoard -> Optro on 2026-03-09")
# Trintech (CP044)
s = e.src("https://www.cpapracticeadvisor.com/2026/09/29/trintech-launches-three-new-ai-agents-to-advance-governed-autonomous-finance/190762/", "Trintech Launches Three New AI Agents", "CPA Practice Advisor", "News Article", "2026-09-29", related="CP044")
for fid, av, claim in [
 ("F08.02.001", "Native", "Accruals Intelligence Agent recommends accruals from history, flags out-of-trend estimates; evidence, methodology, approvals attached"),
 ("F08.01.009", "Native", "Exception Management Agent classifies, prioritises, suggests root cause with confidence score, groups related exceptions"),
 ("F09.04.006", "Partial", "Data Access Agent builds a governed pipeline from hard-to-integrate sources with visibility of data changes")]:
    e.add("CP044", fid, av, s, claim, elevel="E1", mat="Announced", impl="LLM Agent", auto="A2", ai="Recommendation", verified=V,
          notes="No GA date in source; vendor claims only")
# Safebooks (CP020)
s = e.src("https://www.cpapracticeadvisor.com/2026/11/10/safebooks-unveils-enterprise-finance-automation-suite/193596/", "Safebooks Unveils Enterprise Finance Automation Suite", "CPA Practice Advisor", "News Article", "2026-11-10", related="CP020")
for fid, av, claim in [
 ("F08.01.001", "Native", "Close Automation: tasks, owners, deadlines; agents prepare reconciliations and workpapers"),
 ("F11.03.002", "Native", "Audit & SOX Compliance automates control checks over 'the complete transaction population in scope'"),
 ("F12.03.002", "Partial", "Findings linked to source records and testing rules via Financial Data Graph")]:
    e.add("CP020", fid, av, s, claim, elevel="E1", mat="Announced", impl="LLM Agent", auto="A3", ai="Autonomous Action", verified=V,
          notes="No named ERP integrations or GA date in source")
# Workiva (CP057)
s = e.src("https://workiva.gcs-web.com/news-releases/news-release-details/workiva-launches-specialized-ai-agents-and-intelligence-layer", "Workiva Launches Specialized AI Agents and Intelligence Layer", "Workiva", "Press Release", "2026-07-29", related="CP057")
for fid, av, claim in [
 ("F07.04.003", "Native", "Tie-Out Agent checks reports against source figures and ends with 'a fully documented audit trail'"),
 ("F13.02.003", "Partial", "MCP gateway 'newly announced', keeps Workiva permissions, governance and data lineage")]:
    e.add("CP057", fid, av, s, claim, elevel="E1", mat="Announced", impl="LLM Agent", auto="A2", ai="Generation", verified=V,
          price="Advanced solution tiers", notes="No SOX/controls agent in this release")
print(e.save())
# status update: AuditBoard -> Optro
p = os.path.join(os.path.dirname(__file__), "..", "source_data", "commercial_products.csv")
rows = list(csv.DictReader(open(p, encoding="utf-8"))); cols = list(rows[0].keys())
for r in rows:
    if r["Product_ID"] == "CP056" and "Optro" not in r["Product_Name"]:
        r["Product_Name"] = "Optro (formerly AuditBoard)"; r["Company"] = "Optro (formerly AuditBoard; Hg-owned)"
        r["Status_Note"] = "Renamed AuditBoard -> Optro on 2026-03-09; acquired FairNow (AI governance); Oct-2026 agents incl. Autonomous Testing"
        r["AI_Agent_Positioning"] = "Optro agents (Autonomous Testing, Agentic Compliance, Agentic AI Governance)"
        r["Last_Verified"] = "2026-12-09"
with open(p, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
