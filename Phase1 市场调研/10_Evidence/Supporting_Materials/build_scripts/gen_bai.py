"""Phase 1.10: preliminary Build/Adopt/Integrate decisions per L2 feature group (all 60 L2).
Decisions are candidates conditional on the OP03+OP05 hypothesis; NOT a final tech-stack choice (brief forbids that in Phase 1).
Columns: Feature_ID, Decision, Candidate_Solutions, Rationale, Tech, Maint, Integ, Restrictions, Alternatives, Confidence, Evidence."""
import csv, os
from schemas import TABLES
SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
tax = {r["Feature_ID"]: r for r in csv.DictReader(open(os.path.join(SD, "feature_taxonomy.csv"), encoding="utf-8"))}
U = "Unknown"
R = [
("F01.01","INTEGRATE","Customer's AP/OCR tool or ERP capture; candidate OSS: Docling, PaddleOCR","Document capture is commoditised (AP vendors) and not core to OP03/OP05",2,3,2,"Model licences unverified (MA014)","BUY OCR API","Medium","OS023;OS024;TR0019"),
("F01.02","DEFER","PaddleOCR (Chinese) if China confirmed","Depends on Q002",U,U,U,"Model licences","Docling","Low","OS024;Q002"),
("F01.03","INTEGRATE","Existing AP capture products","Not core",2,3,2,"None","Docling (EXTEND)","Medium","CP032;CP063"),
("F01.04","DEFER","—","Review queue only relevant if we own capture",U,U,U,"—","—","Low",""),
("F01.05","BUILD","Own evidence linkage from source document hash to posting","Document-to-posting provenance feeds V5 verification",3,2,3,"None","—","Medium","F12.03.002"),
("F02.01","INTEGRATE","Customer ERP (NetSuite, SAP, Oracle, ERPNext/Odoo)","System of record stays in ERP",2,2,4,"ERP API terms","—","High","OS001;OS002;CP003"),
("F02.02","INTEGRATE","Customer ERP JE APIs (read-back for verification)","We verify postings, we do not own the ledger",2,2,4,"ERP API access per customer","Formance ledger as test ledger","High","TR0018"),
("F02.03","INTEGRATE","ERP / close tools","Not core",2,2,3,"—","—","Medium",""),
("F02.04","INTEGRATE","ERP","Not core",1,1,2,"—","—","Medium",""),
("F03.01","INTEGRATE","ERP vendor master + change logs","Vendor bank change control is a key rule (TC012) but data stays in ERP",2,2,3,"—","—","High","TR0003;UN012"),
("F03.02","INTEGRATE","ERP/P2P suites (Coupa, Tipalti, ERPNext)","Source of PO/GR/invoice facts for 3-way rules",2,2,4,"—","—","Medium","CP034"),
("F03.03","DROP","—","Spend management crowded (Ramp, Brex/Capital One); outside OP03/OP05",U,U,U,"—","—","Medium","CP026"),
("F04.01","DROP","—","Outside focus",U,U,U,"—","—","Medium",""),
("F04.02","DEFER","—","Possible later control domain (cash application)",U,U,U,"—","—","Low",""),
("F04.03","DEFER","—","Rev-rec controls could be a later rule pack",U,U,U,"—","—","Low","CP010"),
("F05.01","INTEGRATE","Bank feeds via ERP/aggregators","Not core",2,2,3,"Aggregator contracts","—","Medium",""),
("F05.02","INTEGRATE","Customer reconciliation tool; candidate OSS Blnk (Apache-2.0)","Matching is mature in market; verify outcomes instead",3,3,3,"None (Blnk Apache-2.0)","EXTEND Blnk","Medium","OS086;EV (E3)"),
("F05.03","EXTEND","Reconciliation exceptions as verification inputs","Exceptions become evidence items",3,2,3,"—","—","Low",""),
("F06.01","DEFER","—","LLM Q&A not differentiating; TC024 blocked (MA013)",U,U,U,"—","—","Low","MA013"),
("F06.02","DEFER","—","Same",U,U,U,"—","—","Low","MA013"),
("F06.03","DROP","—","FP&A analytics crowded",U,U,U,"—","—","Medium",""),
("F07.01","DROP","—","Reporting owned by ERP/Workiva",U,U,U,"—","—","Medium","CP057"),
("F07.02","DROP","—","FP&A out of scope",U,U,U,"—","—","Medium",""),
("F07.03","DROP","—","Consolidation out of scope",U,U,U,"—","—","Medium",""),
("F07.04","DEFER","—","Report lineage may later feed verification",U,U,U,"—","—","Low","CP057"),
("F08.01","INTEGRATE","Customer close tool (FloQast, BlackLine, Numeric, Trintech)","OP01 crowded; consume close task events",2,2,4,"Partner APIs (MA001-MA004)","—","Medium","CP041;CP042;CP043;CP044"),
("F08.02","INTEGRATE","Close vendors' agents; our role = verify their outputs","Avoid competing with incumbents' agents",3,2,4,"Partner APIs","BUILD own close agents (rejected for now)","Medium","Feature_Benchmark_Summary"),
("F08.03","EXTEND","Close evidence packaging on top of verification engine","Review evidence overlaps with F12",3,2,3,"—","—","Low","UN007"),
("F08.04","EXTEND","Temporal-style durable execution (candidate)","Recovery/idempotency needed for any agent action layer",3,3,2,"MIT","LangGraph checkpointer","High","TR0018"),
("F09.01","INTEGRATE","Customer ERP/bank/HR APIs; iPaaS where present","Connector breadth is not our moat",3,4,5,"Per-vendor API terms","UiPath/Workato","Medium","CP053;UN001"),
("F09.02","BUILD","Finance canonical model for events (account, amount, period, actor, policy version)","Needed for finance-semantic rules and verification",4,3,3,"None","—","Medium","TR0001-TR0005"),
("F09.03","ADOPT","Candidates: Temporal (MIT), LangGraph (MIT)","Orchestration is commodity OSS; TC015 Pass",3,3,2,"MIT; Temporal Cloud optional/paid","n8n rejected (SUL)","High","TR0018;TR0017;OS040"),
("F09.04","EXTEND","Temporal + own compensation/idempotency patterns","Compensation and idempotency are custom (TC015)",3,3,2,"MIT","—","High","TR0018"),
("F10.01","EXTEND","Policy engine candidates: OPA (Apache-2.0), Cedar (Apache-2.0)","Engine mature (7/7); finance rules are ours",3,3,2,"Apache-2.0","OpenFGA for relationship auth","High","TR0001-TR0005;OS060"),
("F10.02","BUILD","Finance control rule library (limits, SoD, vendor master, JE controls)","Core OP03 differentiation; nothing in OSS",3,4,2,"None","Buy content from audit firms (partnership)","Medium","Commercial_vs_Open_Source"),
("F10.03","BUILD","Mapping of rules to SOX/ITGC/RCM","Founder expertise; GRC tools hold frameworks",2,3,3,"Framework texts licence (COSO)","INTEGRATE with GRC (Optro, CISO Assistant)","Medium","CP056;OS082"),
("F10.04","EXTEND","Policy versioning/effective dates on top of policy engine + NL-to-rule (LLM) later","TC023 shows feasible; NL-to-rule exists in market (Digits, Drata)",3,3,2,"—","—","Medium","TR0005;CP013;CP060"),
("F10.05","BUILD","Tool-call enforcement point (PEP) for agents + people, decision evidence","TC018: workflow gates bypassable; enforcement must sit at tool layer",4,3,4,"—","Drata Mission Control (LA)","Medium","TR0017;CP060"),
("F11.01","DEFER","—","OP04 low score; revisit after interviews",U,U,U,"—","MindBridge/Optro","Medium","CP061;CP056"),
("F11.02","ADOPT","PyOD (BSD-2) for statistical layer if needed","Commodity; needs domain rules on top",2,2,2,"BSD-2","—","Medium","TR0007"),
("F11.03","DEFER","—","Audit execution owned by Optro/MindBridge; integrate later",U,U,U,"—","—","Low","CP056"),
("F11.04","DEFER","—","—",U,U,U,"—","—","Low",""),
("F12.01","EXTEND","OpenTelemetry (Apache-2.0) for capture; receipts format candidates (obsigna Apache-2.0)","V1/V2 commodity",2,2,3,"Apache-2.0","Langfuse (MIT core; ee excluded)","Medium","OS065;OS088;OS066"),
("F12.02","BUILD","Agent identity + authorization context (who/on whose behalf/which policy version)","Needed for V6; integrates with Entra/IdP",3,3,4,"—","Microsoft Agent 365/Entra Agent ID (INTEGRATE)","Medium","CP066"),
("F12.03","EXTEND","in-toto/obsigna-style signing + Rekor anchoring (Apache-2.0)","V3/V4 primitives exist; anchoring fixes truncation gap (TC019b)",3,3,2,"Apache-2.0","Traceseal (BUY)","High","TR0008-TR0015;OS073"),
("F12.04","BUILD","Finance-semantic verifier: effect read-back (V5), authority/controls at time (V6), auditor evidence pack (V7)","Core OP05 gap; no product evidence",5,4,4,"None","in-toto inspections as prototype base (EXTEND)","Medium","TR0010;TR0011;TR0014;TR0015"),
("F13.01","ADOPT","LLM provider + agent framework (candidates only)","Not differentiating; avoid early lock-in",2,2,2,"Provider terms","—","Low","MA013"),
("F13.02","ADOPT","MCP/tool calling via framework; tool calls routed through PEP (F10.05)","—",2,2,3,"—","—","Medium","CP057;CP061"),
("F13.03","ADOPT","Framework memory/RAG","Not core",2,2,2,"—","—","Low",""),
("F13.04","EXTEND","Human approval UX on top of PEP decisions","Must be enforced below the workflow (TC018)",3,2,3,"—","—","Medium","TR0017;UN004"),
("F13.05","BUY","Commercial LLM APIs (synthetic-data tests first)","No model training planned",2,2,2,"Data-use terms","Open-weight models (later)","Low","MA013"),
("F14.01","INTEGRATE","Customer IdP (Entra, Okta); OpenFGA/Cedar for fine-grained auth","Do not build identity",2,2,3,"—","—","Medium","OS059;CP066"),
("F14.02","BUILD","Encryption, tenant isolation, retention — standard engineering","Required for finance data",3,3,2,"—","—","Medium","UN014"),
("F14.03","EXTEND","Prompt-injection/tool-abuse defences via PEP","Policy enforcement doubles as AI security",3,3,2,"—","—","Low",""),
("F14.04","DEFER","—","SaaS vs on-prem depends on segment (Q003)",U,U,U,"GPL components affect on-prem","—","Low","Q003"),
("F14.05","DEFER","SOC 2 / ISO 27001 later","Required for enterprise sales; not Phase 2",U,U,U,"—","—","Medium",""),
("F15.01","BUILD","Control-owner and auditor UX (no-code rules, evidence review)","Skills gap (81%) argues for no-code",3,3,1,"—","—","Low","UN010"),
("F15.02","DEFER","—","—",U,U,U,"—","—","Low",""),
("F15.03","DEFER","—","WTP unknown (OP05)",U,U,U,"—","—","Low","Opportunity_Register"),
("F15.04","DEFER","—","—",U,U,U,"—","—","Low",""),
]
cols = [c for c, _, _ in TABLES["BAI_Matrix"]]
rows = []
for r in R:
    assert r[0] in tax, r[0]
    rows.append(dict(zip(cols, [r[0], tax[r[0]]["Feature_L2"], r[1], r[2], r[3], str(r[4]), str(r[5]), str(r[6]), r[7], r[8], r[9], r[10] or "None"])))
assert len(rows) == 60
with open(os.path.join(SD, "bai_matrix.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
import collections; print(collections.Counter(r["Decision"] for r in rows))
