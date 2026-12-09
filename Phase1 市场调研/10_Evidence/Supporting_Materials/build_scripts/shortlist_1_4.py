"""Phase 1.4 shortlist. Criteria (Research_Protocol §7): relevance High, coverage of OP01-OP05, market position, evidence availability."""
import csv, os
SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
CP = {
 "BlackLine": "Close/recon incumbent; Verity multi-agent GA; 'governed AI' claim to test against F12 (OP01/OP03)",
 "FloQast": "Close leader for mid-market; 'auditable AI agents' + agent builder + SOX module (OP01/OP03/OP05)",
 "Numeric": "AI-native close challenger (OP01)",
 "Trintech": "Enterprise R2R incumbent with agentic AI (OP01)",
 "Rillet": "AI-native ERP unicorn; agents in GL (OP01 substitute threat)",
 "Digits": "Agentic GL + Agentic Close for SMB/firms (OP01)",
 "Hyphenate": "Agents over existing ERP/Excel — closest to cross-system agent thesis (OP01/OP02)",
 "Safebooks": "Cross-system finance data governance + audit evidence (OP02/OP04)",
 "Vic.ai": "Autonomous AP benchmark for F01/F03",
 "Tipalti": "AP agent + MCP (OP02 integration pattern)",
 "AppZen": "Pre-payment AI audit = preventive control benchmark (OP03/OP04)",
 "Ramp": "Policy/controller agents in spend (OP03)",
 "AuditBoard": "SOX/internal audit leader (OP03/OP04)",
 "Workiva": "SOX controls + reporting (OP03/OP04)",
 "Diligent": "GRC + ACL analytics continuous monitoring (OP04)",
 "MindBridge": "Continuous risk monitoring/anomaly leader; agentic oversight claim (OP04/OP05)",
 "UiPath": "Agentic orchestration incumbent (OP02)",
 "Oracle NetSuite": "Mid-market ERP with agents — platform baseline (OP01/OP02)",
 "Microsoft Agent 365": "Agent registry/identity/governance GA — OP05 adjacent incumbent",
 "Drata": "Agent governance from GRC side (OP05)",
 "Traceseal": "Early-stage cryptographic agent receipts — OP05 direct signal (watch)",
 "Agent Receipts": "Early-stage cryptographic agent audit trail — OP05 direct signal (watch)",
}
OS = {
 "ERPNext": "Most mature OSS ERP with accounting; GPL — reference + integration target",
 "Frappe Framework": "MIT low-code platform with workflow/permissions/audit trail — component candidate",
 "Odoo Community": "Most widely used OSS ERP; LGPL community vs proprietary enterprise split",
 "Docling": "MIT document parsing (F01) with layout/tables",
 "PaddleOCR": "Apache OCR with strong Chinese support (F01 multilingual)",
 "Blnk": "Apache ledger + reconciliation engine (F05)",
 "Formance Ledger": "MIT programmable ledger with immutable log (F02/F12)",
 "Temporal": "MIT durable execution: idempotency, retries, compensation (F09)",
 "n8n": "Most adopted workflow automation; licence restricts SaaS embedding (F09)",
 "LangGraph": "MIT agent framework with checkpoints + HITL interrupts (F13)",
 "Open Policy Agent": "Apache policy-as-code with decision logs (F10)",
 "Cedar": "Apache policy language with formal analysis (F10 rule conflict detection)",
 "OpenFGA": "Apache fine-grained authorization (F10/F14)",
 "Langfuse": "MIT LLM tracing (F12 V1/V2 baseline)",
 "OpenTelemetry Collector": "Apache telemetry standard incl. GenAI conventions (F12 V1)",
 "in-toto": "Apache attestation framework with independent verification (F12 V4–V7 reference)",
 "Rekor": "Apache transparency log (F12 external anchoring V3/V7)",
 "CISO Assistant": "AGPL OSS GRC with control mapping/evidence (F10/F11)",
 "PyOD": "BSD anomaly detection library (F11)",
}
def upd(fn, idcol, namecol, sel):
    p = os.path.join(SD, fn); rows = list(csv.DictReader(open(p, encoding="utf-8"))); cols = rows[0].keys(); hit = set()
    for r in rows:
        for k, why in sel.items():
            if r[namecol].startswith(k):
                r["Research_Status"] = "Shortlisted"; hit.add(k)
                if "Shortlist_Reason" in r: r["Shortlist_Reason"] = why
                else: r["Research_Notes"] = "SHORTLIST: " + why
        if r["Research_Status"] == "Longlisted" and "Shortlist_Reason" in r:
            r["Shortlist_Reason"] = "Not shortlisted: lower relevance or covered by a shortlisted peer"
    w = csv.DictWriter(open(p, "w", newline="", encoding="utf-8"), fieldnames=cols); w.writeheader(); w.writerows(rows)
    print(fn, len(hit), "missing:", set(sel) - hit)
upd("commercial_products.csv", "Product_ID", "Product_Name", CP)
upd("open_source_projects.csv", "Project_ID", "Project_Name", OS)
