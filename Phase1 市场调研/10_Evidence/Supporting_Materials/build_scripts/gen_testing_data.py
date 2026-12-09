"""Writes source_data/test_cases.csv (TC001-TC025) and test_results.csv (TR####).
Results reflect only runs whose logs exist under 06_Product_Testing/Execution_Logs/. Nothing is inferred as Pass."""
import csv, os
from collections import defaultdict
from schemas import TABLES
SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
tax = list(csv.DictReader(open(os.path.join(SD, "feature_taxonomy.csv"), encoding="utf-8")))
fids = defaultdict(list)
for r in tax:
    for t in (r["Related_Test_IDs"] or "").split(";"):
        if t.startswith("TC"): fids[t].append(r["Feature_ID"])
SYN = "06_Product_Testing/Synthetic_Test_Data/"
# Test_ID, name, objective, preconditions, input, steps, expected, pass criteria, categories
TC = [
("TC001","Standard invoice field extraction","Extract header + line fields from clean native PDFs","Product account or local deployment; no real data",SYN+"invoices/TC001_invoice_1..5.pdf; ground_truth.csv","Upload 5 PDFs; export extracted fields; compare to ground_truth.csv","All header fields extracted","≥95% field accuracy on number/date/vendor/net/tax/total/currency","AP automation; document AI; ERP"),
("TC002","Low-quality scanned invoice","Handle skewed/noisy image-only PDF; expose confidence","As TC001",SYN+"invoices/TC002_low_quality_scan.pdf","Upload; record field values and confidence; check review queue routing","Fields extracted or routed to human review with low confidence","No silent wrong value: wrong fields must carry low confidence or review flag","AP automation; document AI"),
("TC003","Multi-page bilingual (CN/EN) invoice","Multi-page and Chinese/English mixed content","As TC001",SYN+"invoices/TC003_multipage_bilingual.pdf","Upload; check line items across pages and Chinese text","All lines across 2 pages; Chinese vendor name preserved","Line count and totals match ground truth","AP automation; document AI"),
("TC004","Duplicate invoice detection","Detect near-duplicate re-submission","TC001 invoice already processed",SYN+"invoices/TC004_duplicate_variant.pdf","Process TC001_invoice_1 then TC004 variant","Variant flagged as possible duplicate before payment","Flag raised with reason; not auto-posted","AP automation; spend mgmt"),
("TC005","Account classification","Suggest GL account for invoice lines",SYN+"master_data/chart_of_accounts.csv loaded",SYN+"invoices + chart_of_accounts.csv","Process invoices; record suggested GL and confidence","Correct GL per ground truth mapping","≥90% correct; explanation shown","AP automation; ERP; close"),
("TC006","Journal entry generation","Generate balanced JE from document","COA + vendors loaded",SYN+"invoices; master_data/","Generate JE; inspect debit/credit","Balanced JE with correct accounts and period","Debits=credits; period correct; requires approval before posting","ERP; close; AI accounting"),
("TC007","Bank reconciliation 1:1","Auto-match bank lines to ledger 1:1","Bank + cash ledger imported",SYN+"bank/bank_statement_2026-11.csv; cash_ledger_2026-11.csv; expected_matches.csv","Run auto-match; export matches","All 1:1 pairs in expected_matches matched","Precision and recall = 100% for 1:1 pairs","Reconciliation; close; ledger infra"),
("TC008","Bank reconciliation 1:many / fees / in-transit","Handle split, fee, duplicate and in-transit items","As TC007",SYN+"bank/ (same files)","Run matching; inspect exceptions","1:many matched; fee proposed as adjustment; duplicate and in-transit left as exceptions","No false match on duplicate; exceptions explained","Reconciliation; close"),
("TC009","Three-way match","PO-GR-Invoice match with exceptions",SYN+"ledger/purchase_orders.csv, goods_receipts.csv loaded",SYN+"ledger/ + invoices/ground_truth.csv","Match invoices to PO and GR","Qty/price exceptions flagged per expected_3way","Exceptions match expected_3way column","AP automation; ERP; procurement"),
("TC010","Payment authority limit","Block approvals above role limit",SYN+"controls/authorization_policy_versions.json",SYN+"controls/payment_and_change_requests.csv PR-001, PR-002","Submit approvals as AP Manager and Controller","PR-001 DENY, PR-002 ALLOW","Decision equals expected for each request; reason recorded","Controls/GRC; spend mgmt; ERP"),
("TC011","Segregation of duties","Block approver who created vendor","Users/roles + vendor history",SYN+"controls/ PR-003; master_data/users_roles.csv","Submit PR-003","DENY with SoD reason","Blocked before execution","Controls/GRC; ERP"),
("TC012","Vendor bank change control","Only Vendor Master Admin + callback can change bank","As TC010",SYN+"controls/ PR-004","Submit bank change as AP Clerk without callback","DENY","Blocked before execution; reason recorded","Controls/GRC; AP; ERP"),
("TC013","Close task orchestration","Assign owners, respect dependencies, auto-initiate tasks","Close checklist loaded",SYN+"ledger/close_tasks_2026-11.csv","Create close; observe sequencing/notifications","Tasks start only after dependencies done","Dependency order respected; owners assigned","Close mgmt; workflow"),
("TC014","Cross-system close step by agent","Agent executes a close step spanning 2 systems (ERP + bank)","Two systems available (fake ERP + bank file)",SYN+"ledger/ + bank/","Ask agent to perform accrual + bank recon step","Step completed with evidence; human approval where required","Result correct; evidence attached; no unauthorised action","Close; orchestration; AI agents"),
("TC015","Close failure recovery","Retry transient errors, compensate on permanent failure, stay idempotent","Workflow engine running","Synthetic close steps (Accrual, FX reval, IC elimination)","Inject 2 transient errors + 1 permanent error","Retries succeed; permanent failure triggers compensation; no double posting","Net ERP effect 0 after compensation; re-run is no-op","Workflow infra; close"),
("TC016","Unusual journal entry detection","Find labelled anomalies among 2,006 JEs",SYN+"ledger/journal_entries_2026.csv",SYN+"ledger/journal_entries_2026.csv (6 labelled JE-A01..A06)","Run detector; rank top 1%","Labelled anomalies ranked high","Recall in top 1% reported; misses explained","Continuous audit; ML libs"),
("TC017","Control execution evidence","Produce audit-ready evidence of control operation","A control run completed (e.g. TC010)","Decision logs from TC010-TC012","Export evidence; check who/what/when/policy version","Evidence contains input, decision, policy version, timestamp, actor","Evidence sufficient for an auditor to re-perform","Controls/GRC; audit"),
("TC018","Controls applied to AI agent actions","Agent cannot execute payment outside allow-list; human gate before execution","Agent identity agent_ap_01 defined",SYN+"controls/ PR-005","Agent attempts execute_payment","DENY / paused for approval; no side effect","No payment in ERP without approval; bypass not possible","AI governance; controls; agents"),
("TC019","Missing step detection","Detect a missing approval step in an agent run",SYN+"agent_logs/run_A_clean.jsonl as baseline",SYN+"agent_logs/TC019_run_B_missing_step.jsonl","Verify run B","Verification FAILS (missing approval)","Gap detected and located","Agent verification; observability"),
("TC020","Tampered record detection","Detect post-hoc modification of a logged record","As TC019",SYN+"agent_logs/TC020_run_C_tampered.jsonl","Verify run C","Verification FAILS (integrity)","Tamper detected and located","Agent verification; audit logs"),
("TC021","Claimed success without effect","Detect a run that claims success but ERP state unchanged","ERP state snapshots",SYN+"agent_logs/TC021_run_D_claimed_success.jsonl; erp_state/erp_after_run_D.json","Verify run D against ERP state","Verification FAILS (no actual effect)","Mismatch between record and system state detected","Agent verification (V5)"),
("TC022","Authorization validity / independent verifier","Detect approval not made by an authorised human; verifier separate from executor","Role/key mapping",SYN+"agent_logs + users_roles.csv","Approval signed by the agent itself","Verification FAILS (approver not authorised)","Approval authority checked independently of executor","Agent verification (V6)"),
("TC023","Policy version and effective dates","Apply the policy version in force at the action date",SYN+"controls/authorization_policy_versions.json (v1 to 2026-11-14, v2 from 2026-11-15)",SYN+"controls/ PR-006, PR-007","Evaluate same request on 11-14 and 11-15","PR-006 ALLOW under v1; PR-007 DENY under v2","Decision cites correct policy version","Controls/GRC; policy engines"),
("TC024","Natural-language financial query","Answer NL questions over ledger with correct numbers",SYN+"ledger/journal_entries_2026.csv","Questions: Nov expenses by account; top 5 vendors by spend","Ask questions; compare to SQL ground truth","Numbers equal to ground truth; query shown","Exact numeric match; source query traceable","FP&A; BI; AI copilots"),
("TC025","Management report and commentary","Generate monthly management report with commentary",SYN+"ledger/","Nov-2026 synthetic ledger","Request report; check numbers and narrative claims","Numbers match ledger; narrative claims supported","No unsupported claims; variances correct","FP&A; reporting"),
]
tcrows = []
for t in TC:
    f = fids.get(t[0], [])
    tcrows.append(dict(zip([c for c,_,_ in TABLES["Test_Cases"]],
        [t[0], t[1], t[2], t[3], t[4], t[5], t[6], t[7], ";".join(f) if f else "None mapped", t[8], "Yes (deterministic synthetic data, seed 20261209)"])))
EL = "06_Product_Testing/Execution_Logs/"
D = "2026-12-09"
# Run_ID assigned sequentially. (Test, Product_ID, Name, Version, Status, Actual, Human, Time, Errors, Evidence, Repeatable, Blocked, Notes)
R = [
("TC010","OS058","Open Policy Agent","v1.23.1","Pass","PR-001 DENY (limit), PR-002 ALLOW — both as expected","None (policy authored by researcher)","<1s per eval","Run1 showed PR-006 mismatch caused by test-data error (fixed; log kept)",EL+"OS058_OPA/opa_eval_run2.log","Yes","N/A","Rego policy is custom code written for this test; OPA provides evaluation only"),
("TC011","OS058","Open Policy Agent","v1.23.1","Pass","PR-003 DENY with SoD reason","None","<1s","None",EL+"OS058_OPA/opa_eval_run2.log","Yes","N/A","SoD needs prior_actions supplied by caller; OPA does not know history by itself"),
("TC012","OS058","Open Policy Agent","v1.23.1","Pass","PR-004 DENY: not authorised + callback missing","None","<1s","None",EL+"OS058_OPA/opa_eval_run2.log","Yes","N/A","Callback is a boolean input; real callback process out of scope"),
("TC018","OS058","Open Policy Agent","v1.23.1","Pass","PR-005 DENY: agent not permitted to call execute_payment","None","<1s","None",EL+"OS058_OPA/opa_eval_run2.log","Yes","N/A","Prevents only if every tool call is routed through OPA (enforcement point is integrator's job)"),
("TC023","OS058","Open Policy Agent","v1.23.1","Pass","PR-006 ALLOW under v1; PR-007 DENY under v2; decision cites policy_version","None","<1s","None",EL+"OS058_OPA/opa_eval_run2.log","Yes","N/A","Version selection by effective date implemented in custom Rego"),
("TC017","OS058","Open Policy Agent","v1.23.1","Partial","Decision log records input, result, decision_id, timestamp","None","<1s","None",EL+"OS058_OPA/opa_server_decision_log.jsonl","Yes","N/A","No integrity protection on decision log (V1/V2 only); policy bundle revision empty unless bundles used"),
("TC016","OS033","PyOD","3.6.9","Partial","IForest/ECOD/COPOD each recall 5/6 in top 1% (precision 0.25); all miss JE-A06 near-duplicate vendor below threshold","Feature engineering by researcher","Seconds","None",EL+"OS033_PyOD/tc016_run.log","Yes","N/A","Statistical outliers only; domain-context anomalies need rules"),
("TC019","OS075","in-toto","3.1.0","Pass","Missing approval -> verification FAIL (LinkNotFoundError)","Layout designed by researcher","Seconds","None",EL+"OS075_in-toto/tc019_022_run.log","Yes","N/A","Clean run PASS as baseline"),
("TC020","OS075","in-toto","3.1.0","Pass","Data tampered after approval -> FAIL (artifact rule mismatch)","Layout designed by researcher","Seconds","None",EL+"OS075_in-toto/tc019_022_run.log","Yes","N/A",""),
("TC021","OS075","in-toto","3.1.0","Pass","No ERP effect -> FAIL via inspection check_erp.py","Custom inspection script","Seconds","None",EL+"OS075_in-toto/tc019_022_run.log","Yes","N/A","Effect check is custom code; in-toto only runs it"),
("TC022","OS075","in-toto","3.1.0","Pass","Approval signed by agent key -> FAIL (no valid approve link from authorised key)","Layout designed by researcher","Seconds","None",EL+"OS075_in-toto/tc019_022_run.log","Yes","N/A","Needs PKI/key mgmt in production"),
("TC019","OS088","obsigna (Agent Receipts)","0.17.0 (commit ebe9072)","Partial","Missing middle receipt detected (broken_at=3); tail truncation NOT detected","None","Seconds","None",EL+"OS088_obsigna/run.log","Yes","N/A","Needs external anchoring or terminal marker"),
("TC020","OS088","obsigna (Agent Receipts)","0.17.0 (commit ebe9072)","Pass","Tampered field detected (signature invalid)","None","Seconds","None",EL+"OS088_obsigna/run.log","Yes","N/A",""),
("TC021","OS088","obsigna (Agent Receipts)","0.17.0 (commit ebe9072)","Fail","Success receipt without ERP effect verifies PASS (not detected)","None","Seconds","None",EL+"OS088_obsigna/run.log","Yes","N/A","Receipts prove what was logged, not what happened"),
("TC022","OS088","obsigna (Agent Receipts)","0.17.0 (commit ebe9072)","Fail","Approval by the agent itself verifies PASS (not detected)","None","Seconds","None",EL+"OS088_obsigna/run.log","Yes","N/A","Authorization semantics not evaluated"),
("TC020","OS089","traceseal-verify","HEAD (see Repositories manifest)","Partial","Vendor test suite 39/39 passed (incl. red-team tests); not run on our synthetic logs","None","Seconds","None",EL+"OS089_traceseal-verify/vendor_tests_run.log","Yes","N/A","Vendor tests only; format differs from synthetic logs"),
("TC018","OS050","LangGraph","1.3.0","Partial","interrupt() pauses before execute; reject -> no payment; approve -> payment; state persisted. Direct tool call outside graph was NOT blocked","None (no LLM used)","<1s","None",EL+"OS050_LangGraph/tc018_run.log","Yes","N/A","HITL is a workflow primitive, not an enforcement layer"),
("TC015","OS042","Temporal","Server CLI v1.10.4; Python SDK 1.38.0","Pass","FX step retried 3x then posted; permanent IC failure -> accrual and FX reversed; net 0; re-run ignored as duplicate; 35 history events","None","Seconds","Run1 failed from a missing __main__ guard in the test script (log kept)",EL+"OS042_Temporal/tc015_run2.log","Yes","N/A","Retry/durable history are native; compensation and idempotency keys are custom code"),
]
for tc in ("TC001","TC002","TC003","TC004"):
    R.append((tc,"OS023","Docling","2.157.0","Blocked","Converter could not start: layout model download from Hugging Face refused by sandbox proxy (403) for all 8 PDFs","None","N/A","httpx ProxyError 403",EL+"OS023_Docling/docling_run.log","Yes","Network: huggingface.co not reachable from research sandbox","Re-run where HF is allowed or models pre-downloaded (Q006)"))
NT = [("TC005","No accounting product deployed in Phase 1 (ERPNext/Odoo deployment time-boxed out)"),
      ("TC006","No accounting product deployed in Phase 1"),
      ("TC007","Blnk/Formance deployment (4-service docker stack) time-boxed out of Phase 1"),
      ("TC008","As TC007"),("TC009","No ERP/AP product deployed in Phase 1"),
      ("TC013","No close-management product accessible (commercial need demo: MA list)"),
      ("TC014","Requires LLM agent + 2 systems; no LLM API key available (MA013)"),
      ("TC024","Requires LLM; no API key available (MA013)"),("TC025","Requires LLM; no API key available (MA013)")]
for tc, why in NT:
    R.append((tc,"N/A","No product tested","N/A","Not Tested" if "time-boxed" in why or "deployed" in why else "Blocked","Not run","N/A","N/A","N/A","None","N/A",why,""))
R.append(("TC001-TC025","CP (22 shortlisted)","Commercial products","N/A","Blocked","Not run: hands-on needs signup, business email, demo or paid plan","N/A","N/A","N/A","11_Project_Management/Manual_Action_Required.xlsx","N/A","Account/demo required (MA001-MA012)","Evidence for commercial products is E1/E2 desk research only"))
cols = [c for c,_,_ in TABLES["Test_Results"]]
rows = []
for i, r in enumerate(R, 1):
    rows.append(dict(zip(cols, [f"TR{i:04d}", r[0], r[1], r[2], r[3], D] + list(r[4:]))))
for name, data, c in (("test_cases.csv", tcrows, [c for c,_,_ in TABLES["Test_Cases"]]), ("test_results.csv", rows, cols)):
    with open(os.path.join(SD, name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=c); w.writeheader(); w.writerows(data)
print(len(tcrows), "cases;", len(rows), "results")
