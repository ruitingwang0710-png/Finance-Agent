"""Phase 1.8: User Needs DB from PUBLIC sources only. No interviews were conducted or simulated.
Validation_Status: Industry Research (surveys/analyst/expert articles), Public Feedback (named reviews), Researcher Inference,
Unvalidated Hypothesis. Vendor-sponsored surveys are flagged in Frequency/notes."""
import csv, os
from schemas import TABLES
from srcreg import SourceRegister
SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
tax = {r["Feature_ID"] for r in csv.DictReader(open(os.path.join(SD, "feature_taxonomy.csv"), encoding="utf-8"))}
sr = SourceRegister()
S = lambda url, title, pub, st, d, key="": sr.add(url, title, pub, st, d, related="UN", key=key)
liveflow = S("https://www.cfodive.com/news/cfo-push-faster-month-end-close-stalled-data-bottlenecks-ai/819283/", "Data bottlenecks stall CFOs' push for faster month-end close (LiveFlow Finance in the AI Era 2026)", "CFO Dive", "News Article", "2026-05-05")
wake = S("https://www.cfodive.com/news/massive-trust-gap-hinders-cfo-ai-ambitions-study-finds/810786/", "Massive trust gap hinders CFO AI ambitions (Wakefield for Maximor)", "CFO Dive", "News Article", "2026-01-28")
jofa = S("https://www.journalofaccountancy.com/news/2026/feb/agentic-ai-is-handling-more-finance-work-but-can-cfos-trust-it/", "Agentic AI is handling more finance work, but can CFOs trust it?", "Journal of Accountancy", "News Article", "2026-02-09")
dtt = S("https://www.deloitte.com/us/en/about/press-room/deloitte-finance-trends-2027-finance-leaders-balance-ambition-with-accountability.html", "Deloitte Finance Trends 2027", "Deloitte", "Analyst Report", "2026-09-09")
zap = S("https://www.cfodive.com/news/finance-teams-ramp-agentic-ai-adoption-zapier-survey/874855/", "Finance teams ramp agentic AI adoption: Zapier survey", "CFO Dive", "News Article", "2026-11-17")
ricco = S("https://www.cpapracticeadvisor.com/2026/10/26/the-work-between-the-systems-where-ai-in-the-close-needs-a-reviewer-and-a-record/192513/", "The Work Between the Systems: Where AI in the Close Needs a Reviewer and a Record", "CPA Practice Advisor", "News Article", "2026-10-26")
prot24 = S("https://www.protiviti.com/soxsurvey", "Protiviti SOX compliance survey (2024 poll)", "Protiviti", "Analyst Report", "2024-08")
prot25 = S("https://blog.protiviti.com/2025/10/29/calmer-audits-higher-bar-2025-sox-compliance-trends-and-update/", "Calmer audits, higher bar: 2025 SOX compliance trends", "Protiviti", "Analyst Report", "2025-10-29")
afp = S("https://www.truist.com/content/dam/truist-bank/us/en/documents/info/cci/2026-afp-payments-fraud-control-survey-report-key-highlights.pdf", "2026 AFP Payments Fraud and Control Survey - key highlights", "AFP / Truist", "Analyst Report", "2026-04")
cap = S("https://www.capterra.com/p/114268/Finance-Controls-Automation/reviews", "BlackLine reviews (Capterra)", "Capterra", "Review Site", "Various 2018-2022")
num = S("https://www.numeric.io/blog/blackline-review", "BlackLine Review in 2026 (competitor blog)", "Numeric", "Other", "2026")
pcaob = S("https://news.bgov.com/financial-accounting/auditors-investors-press-us-watchdog-to-fast-track-ai-guidance", "Auditors, Investors Press US Watchdog to Fast-Track AI Guidance", "Bloomberg Government", "News Article", "2026-08-12")
mb = S("https://www.mindbridge.ai/docs/library/MindBridge_for_Journal_Entry_Testing_Memo.pdf", "MindBridge for Journal Entry Testing (memo)", "MindBridge", "Product Docs", "2022")
gart = S("https://www.gartner.com/en/newsroom/new/pr-q-a-new-vis-template/2026-08-20-gartner-says-cfos-mus-pilot-governance-first-before-scaling-ai-agents", "Gartner Says CFOs Must Pilot Governance First Before Scaling AI Agents (headline only; page not retrievable)", "Gartner", "Press Release", "2026-08-20")
FUT = "S0009"; TC = "06_Product_Testing/Test_Results.xlsx (TR0014, TR0015)"
U = "Unknown (no direct WTP evidence in source)"
N = [
("Controller / CFO", "Mid-market (US)", "Month-end close", "Close takes 3-10+ days; ~8 in 10 blame waiting for data from other systems/departments; >50% cite reconciling across platforms",
 "LiveFlow 2026: 37% close in 3-5 days, 21% 5-10, 16% >10 (vendor-sponsored; sample not stated)", "Delayed reporting; overtime", "Spreadsheets; manual exports", "Only 23% rely on AI embedded in finance systems for operational use", "'waiting for data from other systems or departments'",
 liveflow, U, "None found in source", "F08.01.008;F08.01.009;F09.01.001;F09.04.006", "Industry Research"),
("CFO", "Mid-market $50M-$500M (US)", "AI in finance (all)", "AI outputs inaccurate/hallucinated; low complete trust",
 "86% saw inaccurate/hallucinated data; 14% completely trust AI (n=100; Wakefield for Maximor = Hyphenate, a competitor)", "Rework; risk of misstatement", "Human review of all AI output", "Probabilistic outputs without verifiable trace", "'Finance leaders will trust AI when they can audit it'",
 f"{wake};{jofa}", U, "None found in source", "F12.04.009;F12.04.010;F13.04.002", "Industry Research"),
("CFO", "Mid-market (US)", "AI in finance (all)", "Need AI to know when to act and when to pause for human judgment",
 "97% call human oversight critical (same vendor-sponsored study)", "Control failures if agent acts alone", "Approve-before-post gates", "Few products expose configurable escalation thresholds (inference)", "'know when to act autonomously and when to escalate decisions to humans'",
 wake, U, "None found in source", "F13.04.002;F10.05.001;F10.01.002", "Industry Research"),
("CFO / Controller", "Mid-market SaaS", "GL posting", "No AI entry should post without a named human approval",
 "Single CFO statement (Zapier) in survey article", "Unapproved postings = control deficiency", "Human clicks approve in AI system", "Approval often enforced in workflow, not at system/tool level (see TC018 LangGraph bypass)", "'Nothing hits the general ledger ever without a human clicking approved.'",
 zap, U, "None found in source", "F10.05.002;F12.02.004;F13.04.002", "Industry Research"),
("Finance leaders (CFO, senior finance)", "Large ($1B+), 26 countries", "Agentic finance", "Accept partial autonomy but not full autonomy for critical decisions",
 "Deloitte n=1,434: 77% accept some autonomy; 14% support full autonomy for critical decisions", "Bounded adoption of agents", "Human-in-loop for critical steps", "Need graded autonomy by risk/materiality", "'Only 14% support full autonomy for critical decisions' (paraphrase of release)",
 dtt, U, "None found in source", "F10.05.007;F13.04.002;F10.01.002", "Industry Research"),
("CFO", "Large ($1B+)", "AI governance", "CFO now owns AI trust (reliability, accuracy, explainability of outputs)",
 "Deloitte: 48% oversee AI trust; 41% of over-ambitious cite employee trust in output quality as barrier", "Personal accountability of CFO", "Ad hoc reviews", "No finance-native evidence of AI output reliability (inference)", "'48% oversee AI trust'",
 dtt, "Indirect: CFO is budget owner for AI trust (Deloitte); amount unknown", "Deloitte role data", "F12.04.012;F12.04.013;F12.04.014", "Industry Research"),
("Controller / accounting firm partner", "Firms and finance teams", "Month-end close", "For each AI-assisted step need a record: what the system saw, what it did, what a person changed, who accepted",
 "Expert opinion article (single author, consultancy CEO)", "'faster closes that nobody can fully explain'", "Manual notes", "Logs exist but not tied to reviewer acceptance (inference)", "'the system did it' is not an answer a firm can give",
 ricco, U, "None found in source", "F12.01.001;F12.02.004;F12.02.006;F12.03.002", "Industry Research"),
("Reviewer / senior accountant", "Firms and finance teams", "Close review", "AI-confident matches and fluent commentary can be wrong; reviewers must check the claim, not the prose",
 "Expert opinion article", "Errors pass review", "Sampling AI-approved matches", "No automatic claim-to-evidence check found", "'the claim, not the prose'",
 ricco, U, "None found in source", "F07.04.001;F12.04.009;F05.02.001", "Industry Research"),
("SOX / internal control lead", "Public companies", "SOX compliance", "SOX scope and cost rising; little AI use",
 "Protiviti 2024: 63% scope up; 52% internal cost up; 78% no AI in SOX. 2025: 24% use AI/ML; 68% prioritise more tech/automation", "Cost and effort", "GRC tools; consultants; manual testing", "AI not yet trusted for testing", "'urgent need ... to ramp up the development of AI/ML skills'",
 f"{prot24};{prot25}", "Indirect: SOX costs rising (52%) and automation is top priority (68%)", "Protiviti", "F11.03.002;F10.05.006;F10.03.001", "Industry Research"),
("SOX professionals", "Public companies", "SOX tooling", "Skills gap in SOX technology; need lower-skill configuration",
 "Protiviti 2024: 81% lack skills or see room for improvement", "Under-used tools", "External advisors", "Rule configuration requires technical skills (inference)", "'81% lack the necessary skills'",
 prot24, U, "None found in source", "F10.04.002;F15.01.007", "Industry Research"),
("External auditor (via client)", "Public companies", "Audit of AI-assisted work", "Auditors are cautious about relying on GenAI work; profession seeks PCAOB guidance",
 "Protiviti 2025: auditors 'extremely cautious'; Aug-2026 audit firms and investors press PCAOB for AI guidance", "Client AI output may not be relied upon -> re-performance", "Re-perform / extra testing", "No standard auditor-facing evidence for agent work (inference)", "'clear rules of the road'",
 f"{prot25};{pcaob}", U, "None found in source", "F12.04.012;F12.04.013;F12.03.007", "Industry Research"),
("Treasury / AP manager", "Organisations (US), n=465", "Payments / vendor master", "BEC and vendor impersonation to change payment details",
 "AFP 2026: 76% payments fraud attempted/actual; 74% hit by BEC; 94% use callback verification (63% 'very effective')", "Direct financial loss", "Callback to number on file", "Agents in AP add a new path for bank-detail change requests (inference)", "'Fraudsters primarily impersonate vendors or executives'",
 afp, "Indirect: fraud losses; controls widely adopted", "AFP", "F10.02.003;F03.01.002;F10.05.007", "Industry Research"),
("Finance operations lead", "US organisations, n=513", "Agentic AI operations", "Agent adoption rising but few agents finish tasks without people",
 "Zapier 2026: finance agent adoption 24%->41%; 30% say agents complete >60% of tasks without human intervention", "Partial automation; handoffs", "Human takeover", "Exception handling and handoff are weak (inference)", "'agents complete more than 60% of assigned tasks without human intervention' (30%)",
 zap, U, "None found in source", "F13.04.004;F08.01.009;F13.04.002", "Industry Research"),
("Business leaders", "US organisations, n=513", "AI adoption", "Data privacy, security and regulatory compliance are top adoption barriers",
 "Zapier 2026: 27% cite privacy/security/compliance; 24% accuracy", "Blocked deployments", "Avoid sensitive data", "Not product-specific", "27% cite data privacy, security and regulatory compliance risks",
 zap, U, "None found in source", "F14.02.008;F14.02.007;F14.02.004", "Industry Research"),
("Accountants using BlackLine", "Various", "Reconciliation / close tool", "ERP connectivity harder than sold; sync lag; clunky UI; slow with many accounts",
 "6 Capterra reviews 2018-2022 (19 total, 4.3/5)", "Implementation cost; day-plus lag", "Extra development", "Integration and usability", "'Connectivity with ERP ... is a lot more complicated than how it is sold'",
 cap, U, "None found in source", "F09.01.001;F15.01.004;F15.01.001", "Public Feedback"),
("Mid-market finance teams", "Mid-market", "Close tool selection", "Enterprise close tools: multi-month implementation, $5k-$50k+ services, steep learning curve",
 "Competitor blog (Numeric) citing Vendr; not independent", "Long time-to-value", "Spreadsheets / lighter tools", "Fit for mid-market", "'Complex, multi-month implementation and setup'",
 num, "Indirect: services fees $5k-$50k+ (competitor-cited)", "Numeric blog (biased)", "F15.01.001;F15.01.002", "Public Feedback"),
("Auditor / internal audit", "Audit teams", "Journal entry testing", "Full-population scoring yields false positives; tools cannot isolate fraud; judgment still required",
 "Vendor's own memo (MindBridge) + our TC016 (PyOD precision 0.25)", "Review workload", "Recalibrate; sample", "Anomaly detection != audit conclusion", "'cannot identify only those entries that are fraudulent'",
 f"{mb};{TC}", U, "None found in source", "F11.04.006;F11.01.003;F11.03.001", "Industry Research"),
("CFO / ERP owner", "NetSuite customers", "ERP agents", "Governance tooling for agents lags agent autonomy features",
 "Single analyst view (Futurum)", "Unsafe autonomy", "Wait / restrict", "Agent management workspace not yet shipped", "'controls that make autonomy safe are arriving after the autonomy itself'",
 FUT, U, "None found in source", "F10.05.007;F12.01.001", "Industry Research"),
("CFO", "Not stated", "AI agents", "Pilot governance before scaling AI agents",
 "Gartner press release headline only (2026-08-20); body not retrievable", "Not stated", "Not stated", "Not stated", "Headline: 'CFOs Must Pilot Governance First Before Scaling AI Agents'",
 gart, U, "None found in source", "F10.05.007;F12.04.014", "Industry Research"),
("IT / SOX ITGC owner", "Public companies", "Access controls", "IT access controls are the most-challenged control area; agents add new non-human identities",
 "Protiviti 2024: 44% cite IT access/security; agent identity point is inference", "Deficiencies in ITGC", "Access reviews", "Agent permissions often inherit user permissions (inference)", "44% cite IT access controls and security",
 prot24, U, "None found in source", "F10.01.008;F14.01.004;F12.02.001;F10.03.002", "Researcher Inference"),
("Controller / auditor", "Companies deploying finance agents", "Agent execution verification", "Need to confirm an agent's claimed result actually happened in the system of record",
 "No public user voice found; derived from TC021 (receipts verify PASS without ERP effect) and UN007 record needs", "Misstatement if claimed postings did not occur", "Manual tie-out", "Receipt/log tools prove logging, not effect", "None (no public feedback found)",
 f"{ricco};{TC}", U, "None found in source", "F12.04.003;F09.04.007", "Unvalidated Hypothesis"),
("Controller / auditor", "Companies deploying finance agents", "Agent authorization", "Need to prove each agent action was within authority (limits, SoD, policy version at the time)",
 "No public user voice found; derived from OPA/in-toto tests and UN004/UN012", "Control deficiency", "Manual approval evidence", "No product shown to verify authority retrospectively (E-level evidence)", "None (no public feedback found)",
 TC, U, "None found in source", "F12.04.004;F12.04.005;F10.04.004;F12.02.005", "Unvalidated Hypothesis"),
]
cols = [c for c, _, _ in TABLES["User_Needs"]]
rows = []
for i, n in enumerate(N, 1):
    for f in n[12].split(";"):
        assert f in tax, f
    rows.append(dict(zip(cols, [f"UN{i:03d}"] + list(n))))
with open(os.path.join(SD, "user_needs.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
sr.save(); print(len(rows))
