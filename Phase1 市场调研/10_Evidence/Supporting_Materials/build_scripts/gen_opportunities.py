"""Phase 1.9: opportunity register + criterion scores (1-5 or Unknown) with rationale and evidence IDs.
Scores are researcher judgments on Phase 1 evidence (no interviews). Weights per brief."""
import csv, os
SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
REG = [
("OP01", "Intelligent Financial Close", "AI agents that prepare reconciliations, accruals, workpapers and run the close checklist",
 "Controller, accounting manager (mid/large)", "UN001;UN013;UN002", "CP041 BlackLine;CP042 FloQast;CP044 Trintech;CP043 Numeric;CP020 Safebooks;CP017 Hyphenate;CP010 Rillet;CP003 NetSuite",
 "Crowded; most incumbents launched close agents in 2026. Gap mainly in verifiable agent output and cross-ERP data access",
 "Incumbent distribution; ERP vendors bundling close agents; long sales cycles", "Mid-market teams still close in 5+ days and would switch for agent-run close",
 "Interview H1; compare 3 close tools hands-on (MA001-MA004)"),
("OP02", "Cross-system Workflow Orchestration", "Finance workflows spanning ERP, bank, billing, procurement, spreadsheets with durable execution and recovery",
 "Controller, finance systems/IT", "UN001;UN013", "CP053 UiPath;OS040 n8n;OS042 Temporal;OS050 LangGraph",
 "Horizontal automation players exist; finance-specific semantics (period, materiality, approvals) thin",
 "Connector breadth is costly; horizontal platforms move into finance", "Data waiting is solvable with software (not only organisational)",
 "Interview H1 (root cause of data waiting)"),
("OP03", "Customizable Internal Controls (for people and agents)", "Business-language control rules (limits, SoD, vendor master, policy versions) enforced before execution for both people and AI agents, with evidence",
 "SOX/internal control lead, controller, CFO", "UN003;UN004;UN005;UN009;UN010;UN012;UN020", "CP060 Drata;CP041 BlackLine;CP013 Digits;CP063 AppZen;CP066 Microsoft Agent 365;OS058 OPA;OS060 Cedar",
 "Policy engines mature (OPA 7/7 in tests) but no finance control library; agent controls are generic (Drata LA, Microsoft) or vendor-internal (BlackLine)",
 "Drata/Microsoft add finance templates; ERP vendors embed controls", "Control owners want one rule set across people and agents and will configure it themselves",
 "Interview H2/H3; prototype rule library review with 3 SOX leads (Phase 2)"),
("OP04", "Continuous Internal Auditing", "Always-on testing of controls and transactions with evidence collection and auditor-ready output",
 "Internal audit lead, SOX lead, external auditor", "UN009;UN011;UN017", "CP061 MindBridge;CP056 Optro;CP020 Safebooks;CP058 Diligent;CP057 Workiva;OS033 PyOD;OS082 CISO Assistant",
 "Incumbents strong; Optro autonomous testing (Oct 2026); anomaly detection alone insufficient (TC016)",
 "Auditor acceptance; incumbents' installed base", "Auditors will rely on continuous testing evidence",
 "Interview H4 with 4 external auditors"),
("OP05", "Independent Agent Execution Verification (finance-semantic, V5-V7)", "Independent verifier that checks an agent run against system-of-record effects (V5), authority and controls at the time (V6), and packages auditor-verifiable evidence (V7)",
 "Controller, SOX lead, external auditor, AI platform owner", "UN002;UN006;UN007;UN011;UN021;UN022", "CP070 Traceseal;CP071 Agent Receipts;CP060 Drata;CP066 Microsoft Agent 365;OS075 in-toto;OS088 obsigna;OS073 Rekor",
 "V1-V3 covered by several vendors/OSS; V5/V6 not evidenced in any product; feasible with in-toto-style layouts + ERP read-back (TC021/TC022)",
 "Need not yet felt (agents not in production at scale); standards (PCAOB) may define evidence differently; platform vendors may add it",
 "Auditors and CFOs will pay for independent verification once agents execute financial actions",
 "Interview H5/H6; 2 auditor walkthroughs of a paper prototype evidence pack"),
]
CRIT = ["Need", "Unmet", "WTP", "Feasibility", "OSS_Reuse", "Differentiation", "Founder_Fit"]
SC = {
"OP01": [(4, "Close duration 3-10+ days; agent adoption rising", "UN001;UN013", "Medium"),
         (2, "8+ incumbents shipped close agents in 2026", "EV (F08 rows);Feature_Benchmark_Summary §3", "Medium"),
         (4, "Established paid category; funded vendors (Rillet $1B, Basis $1.15B)", "Market_Landscape_Report", "Medium"),
         (3, "Needs ERP integrations and accounting depth; no hands-on with incumbents", "TR (TC013/TC014 not tested)", "Low"),
         (3, "Temporal/OCR reusable; no OSS close product", "OS042;OS024;OS023", "Medium"),
         (2, "Hard to differentiate vs incumbents' agents", "CP041;CP044;CP042", "Medium"),
         (3, "Audit background helps review/evidence, less close operations", "Founder profile (brief)", "Medium")],
"OP02": [(4, "~8 in 10 blame waiting for data from other systems", "UN001", "Medium"),
         (3, "Horizontal tools exist; finance semantics thin", "CP053;OS040", "Low"),
         ("Unknown", "No WTP evidence specific to finance orchestration", "None", "Low"),
         (2, "Connector breadth and maintenance heavy", "Researcher judgment", "Low"),
         (4, "Temporal (TC015 Pass), LangGraph tested", "TR0018;TR0017", "High"),
         (2, "Horizontal players (UiPath, n8n) well placed", "CP053;OS040", "Medium"),
         (2, "Limited link to audit/control expertise", "Founder profile (brief)", "Medium")],
"OP03": [(4, "Human approval and bounded autonomy demanded; BEC/vendor-change risk; SOX cost up", "UN003;UN004;UN005;UN009;UN012", "Medium"),
         (3, "NL-to-rule exists (Digits, Drata); agent controls generic or vendor-internal", "CP013;CP060;CP041;CP066", "Medium"),
         (3, "SOX/internal cost rising (52%); automation top priority (68%)", "UN009", "Low"),
         (4, "OPA 7/7 expected decisions incl. policy versions and agent allow-list", "TR0001-TR0005", "High"),
         (5, "OPA/Cedar Apache-2.0, mature", "OS058;OS060;License_Assessment", "High"),
         (3, "Finance control library + one rule set for people and agents not seen", "Feature_Benchmark_Summary", "Low"),
         (5, "SOX/ITGC audit experience directly relevant", "Founder profile (brief)", "High")],
"OP04": [(3, "SOX testing effort rising; anomaly review burden", "UN009;UN017", "Medium"),
         (2, "MindBridge, Optro autonomous testing, Safebooks, Diligent", "CP061;CP056;CP020;CP058", "Medium"),
         (3, "Audit analytics is a paid category; prices not public", "CP061;CP056", "Low"),
         (3, "Statistical layer easy (PyOD); auditor-grade conclusions hard", "TR0007", "Medium"),
         (3, "PyOD BSD; CISO Assistant AGPL (restricted)", "OS033;OS082", "Medium"),
         (2, "Incumbents strong", "CP061;CP056", "Medium"),
         (5, "PwC audit background", "Founder profile (brief)", "High")],
"OP05": [(3, "Trust/audit demands strong (UN002/UN006/UN007/UN011) but V5/V6 need itself unvalidated", "UN002;UN006;UN007;UN011;UN021;UN022", "Low"),
         (4, "No product evidences V5/V6; V1-V3 covered by Traceseal, Agent Receipts, Drata, Microsoft", "Feature_Benchmark_Summary;TR0014;TR0015", "Medium"),
         ("Unknown", "No pricing or spend evidence for finance-semantic verification (Agent 365 $15/user is adjacent, generic)", "None", "Low"),
         (3, "in-toto detected all 4 failure cases with custom layout; needs key mgmt + ERP read-back", "TR0008-TR0011", "Medium"),
         (4, "in-toto, Rekor, OPA, obsigna all Apache-2.0", "OS075;OS073;OS058;OS088", "High"),
         (4, "Finance semantics + auditor packaging not seen in market", "Feature_Benchmark_Summary", "Low"),
         (5, "Audit + agent auditability research", "Founder profile (brief)", "High")],
}
with open(os.path.join(SD, "opportunity_register.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["Opportunity_ID", "Opportunity", "Definition", "Target_Users", "Need_IDs", "Main_Competitors_and_Components", "Market_Gap", "Key_Risks", "Critical_Assumption", "Next_Validation"])
    w.writerows(REG)
with open(os.path.join(SD, "opportunity_scores.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["Key", "Opportunity_ID", "Criterion", "Score", "Rationale", "Evidence_IDs", "Confidence"])
    for op, lst in SC.items():
        for c, (s, r, e, conf) in zip(CRIT, lst):
            w.writerow([f"{op}|{c}", op, c, s, r, e, conf])
print("ok")
