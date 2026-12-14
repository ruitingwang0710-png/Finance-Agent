"""Task 9 data: user stories US-xx, acceptance tests AT-xx, roles."""
from p2_common import *
OSS = {r["Requirement ID"]: r for r in p2rd("oss_reuse.csv")}
# us, module, rq, fid, pid, role, action, outcome, value, ct, br, deps, risks, evidence, complexity, conf, necessity, L, C, X, moscow
U = [
("US-01","M1 Invoice Inbox","RQ-01","F01.01.008","AP-A01","AP Officer","forward or upload supplier invoices to one inbox","every invoice is captured once with its original file","Removes lost/duplicate intake","CT-18","BR-01;BR-02","Mailbox access","Missed emails","Original file + hash + intake log","Low","Medium","Run",1,1,1,"Must"),
("US-02","M1 Invoice Inbox","RQ-01","F01.05.001","AP-A01","Bookkeeper","see each invoice's processing status and original file","I know what is pending and can check the source","Visibility","—","BR-01","US-01","—","Status history","Low","Medium","Value",1,1,1,"Must"),
("US-03","M2 Document Intelligence","RQ-03;RQ-04","F01.03.001","AP-A02","AP Officer","have header, GST and total fields extracted with confidence and source location","I only review uncertain fields","Core time saving (H-A1)","CT-18","BR-03;BR-04","Extraction engine (Unknown accuracy – TR0019/34 Blocked)","Wrong amounts","Field values, coordinates, confidence, model version, edits","Medium","Low","Value",1,1,1,"Must"),
("US-04","M2 Document Intelligence","RQ-03","F01.03.003","AP-A02","AP Officer","have line items extracted","multi-line bills are coded correctly","Accuracy for E2/E3","CT-18","BR-04","US-03","Line errors","Line-level provenance","Medium","Low","Value",0,0,1,"Could"),
("US-05","M2 Document Intelligence","RQ-03","F01.04.004","AP-A02","AP Officer","correct a low-confidence field side-by-side with the document","the bill is right before it goes to Xero","Trust in AI output","CT-18","BR-03","US-03","—","Before/after values, user, time","Low","Medium","Run",1,1,1,"Must"),
("US-06","M3 Financial Processing","RQ-05","F01.03.002","AP-A03","Bookkeeper","see which ATO tax-invoice elements are missing for the invoice's value band","I can request a valid tax invoice before claiming GST","Compliance (not tax advice)","CT-22","BR-05;BR-06;BR-07","US-03","Misread as advice","Rule ID/version, result","Low","High","Value",1,1,1,"Must"),
("US-07","M3 Financial Processing","RQ-08","F03.01.001","AP-B01","AP Officer","have the supplier ABN checked against the ABR automatically","fake or cancelled suppliers are caught","Fraud prevention","CT-04","BR-11;BR-13","ABR GUID (MA018)","ABR outage","ABR snapshot","Low","High","Differentiation",1,1,1,"Must"),
("US-08","M3 Financial Processing","RQ-06","F02.01.001","AP-A04","Bookkeeper","get account/tax-code suggestions based on supplier history with a reason","coding is faster and consistent","Time saving (commoditised)","CT-20","BR-08","Xero history","Wrong coding","Suggested vs final","Medium","Medium","Value",0,1,1,"Should"),
("US-09","M3 Financial Processing","RQ-11","F01.04.002","AP-B04","AP Officer","have exact and near-duplicate invoices held before they become bills","we never pay twice","Loss prevention","CT-01;CT-02","BR-17","Bill history","False positives","Match keys, score, release reason","Low","Medium","Differentiation",1,1,1,"Must"),
("US-10","M3 Financial Processing","RQ-12","F03.02.004","AP-B06","AP Officer","match invoices to PO and receipt within tolerance","we only pay for what was ordered and received","E3 control","CT-16;CT-17","BR-18;BR-19","PO/receipt source (Xero lacks receipts – to verify)","Data gaps","Match result","Medium","Low","Defer",0,0,1,"Won't"),
("US-11","M4 Control Engine","RQ-13","F10.01.001","AP-D01","Administrator","configure an approval matrix by amount, category and entity with versions","approvals follow our delegation of authority","Core control","CT-09;CT-31","BR-25;BR-26","Policy service (OPA ADOPT)","Misconfiguration","Rule versions, author, approver","Medium","Medium","Differentiation",1,1,1,"Must"),
("US-12","M4 Control Engine","RQ-15","F10.01.004","AP-D04","Administrator","be warned when one user can create, approve and pay","SoD conflicts are visible and compensated","Fraud prevention","CT-14","BR-27;BR-28","Role import","Small teams","SoD scan report","Low","Medium","Differentiation",0,1,1,"Should"),
("US-13","M4 Control Engine","RQ-09;RQ-10","F03.01.002","AP-B03","Finance Manager","have any supplier bank-detail change frozen until verified out-of-band and approved by a second person","payments cannot be redirected by email fraud","Loss prevention (H-A2)","CT-06;CT-07","BR-14;BR-15;BR-16","Supplier master store","Urgent supplier pressure","Change log, call-back record, approver","Medium","Medium","Differentiation",1,1,1,"Must"),
("US-14","M4 Control Engine","RQ-14;RQ-28","F10.05.007","AP-D02","Administrator","restrict which tools/actions the agent may perform per entity","the agent can never approve, pay or change master data","Safe autonomy","CT-15;CT-26","BR-27;BR-10","Execution gateway","Bypass via direct tool call (TR0017)","Policy decision log incl. denials","Medium","Medium","Differentiation",1,1,1,"Must"),
("US-15","M4 Control Engine","RQ-13","F10.04.003","AP-D03","Administrator","see which rule version applied to every decision","reviewers can reproduce the outcome","Auditability","CT-31","BR-25","US-11","—","Version per evaluation","Low","Medium","Differentiation",0,1,1,"Must"),
("US-16","M5 Approval Workspace","RQ-13","F03.02.006","AP-D02","Approver","approve or reject a bill with the invoice, flags and control results in one view","I approve knowingly","Core workflow","CT-09;CT-10","BR-25;BR-27","US-11","Rubber-stamping","Approver identity, what was shown, time","Medium","Medium","Run",1,1,1,"Must"),
("US-17","M5 Approval Workspace","RQ-16","F12.02.004","AP-D02","Approver","be asked to re-approve when amount/supplier changes after my approval","what is paid is what I approved","Control","CT-29","BR-27","Bill hash","—","Hash comparison","Low","Medium","Differentiation",0,1,1,"Must"),
("US-18","M5 Approval Workspace","RQ-16","F10.04.004","AP-E01","Finance Manager","have approvals expire after a configured period","stale approvals cannot be used","Control","CT-30","—","US-11","—","Validity check record","Low","Medium","Differentiation",0,1,1,"Should"),
("US-19","M5 Approval Workspace","—","F10.05.001","AP-B04","Finance Manager","release or reject held items with a mandatory reason","exceptions are resolved accountably","Control","CT-01;CT-06","CR-14","Holds","—","Exception record","Low","Medium","Run",1,1,1,"Must"),
("US-20","M6 Accounting Integration","RQ-07","F01.05.003","AP-A05","AP Officer","have approved data written to Xero as a DRAFT bill with attachment exactly once","we avoid re-keying and duplicates","Core time saving","CT-19;CT-27","BR-10","Xero app (MA019); rate limits","API changes; terms cl.7(b)","Request/response, InvoiceID, idempotency key","Medium","Medium","Run",1,1,1,"Must"),
("US-21","M6 Accounting Integration","RQ-07","F03.01.001","AP-B01","Bookkeeper","sync suppliers, accounts and tax rates from Xero","coding uses current master data","Run","—","—","Xero app","Stale data","Sync log","Low","Medium","Run",1,1,1,"Must"),
("US-22","M6 Accounting Integration","RQ-25","F02.02.007","AP-A05","AP Officer","see failed Xero writes retried or compensated without duplicates","systems stay consistent","Reliability","CT-34;CT-27","—","Workflow engine","Partial completion","Retry/compensation log","Medium","Medium","Run",0,1,1,"Must"),
("US-23","M7 Payment Preparation","RQ-17","F03.02.005","AP-E01","Finance Manager","get a proposed payment run of AUTHORISED, not-held bills","I pay the right bills on time","Value","CT-02;CT-09","BR-29","US-16","—","Proposal snapshot","Low","Medium","Value",0,0,1,"Could"),
("US-24","M7 Payment Preparation","RQ-17;RQ-10","F03.02.008","AP-E02","AP Officer","generate an ABA file from the approved run where every account equals the verified supplier master","the file cannot carry altered bank details","Loss prevention","CT-07;CT-29","BR-16;BR-30;BR-31","US-13","Bank format variants","File hash, count, total, master diff","Low","Medium","Differentiation",0,0,1,"Could"),
("US-25","M7 Payment Preparation","—","F03.02.010","AP-F01","AP Officer","record that a human released the payment in the bank (outside the product)","status reflects reality without the product executing payments","Boundary","—","BR-31;BR-33","—","—","Release record (human)","Low","Medium","Run",0,0,1,"Could"),
("US-26","M8 Independent Verification","RQ-19","F12.04.003","AP-A05","Independent Reviewer","see that every bill the agent claims to have created exists in Xero with the approved values","agent claims are never taken on trust","Core differentiation (V5)","CT-19;CT-28","BR-36","Read-only verifier credential","Xero data edited by humans","Read-back record, result class","Medium","Medium","Differentiation",1,1,1,"Must"),
("US-27","M8 Independent Verification","RQ-20","F12.04.004","AP-D02","Independent Reviewer","see whether each bill's approval was valid at execution (authority, limit, not self, unchanged, not expired, rule version)","authorisation is proven, not assumed","Core differentiation (V6)","CT-09;CT-15;CT-29;CT-30;CT-31","BR-27","US-11;US-16","—","V6 result + rule version","Medium","Medium","Differentiation",0,1,1,"Must"),
("US-28","M8 Independent Verification","RQ-18","F03.02.010","AP-F02","Bookkeeper","match bank feed lines to paid bills incl. batch totals with safe rules","I know which payments actually left the account","Value (H-A5)","CT-03;CT-12","BR-34","Bank feed via Xero","False matches (TR0036)","Match rule, score","Medium","Medium","Differentiation",0,0,1,"Could"),
("US-29","M8 Independent Verification","RQ-19;RQ-21","F12.04.009","AP-F03","Independent Reviewer","get 'Insufficient Evidence' when bank data cannot show the destination account","the product never overstates assurance","Trust (core principle)","CT-13","BR-35","US-28; bank evidence (MA017)","Users read as failure","Evidence gap list","Low","Medium","Differentiation",0,0,1,"Could"),
("US-30","M8 Independent Verification","RQ-19","F12.04.006","AP-F03","Finance Manager","see each verification result class with scope, evidence and gaps","I know what is proven and what is not","Differentiation","CT-28","—","US-26","—","Verification record","Low","Medium","Differentiation",1,1,1,"Must"),
("US-31","M9 Audit Evidence","RQ-22;RQ-24","F12.04.012","AP-G02","Accountant","export an evidence package per bill/payment with manifest and integrity check","reviews and audits take less time","Differentiation (H-A3)","CT-32;CT-33","BR-40","US-26","Not auditor-endorsed","Manifest, hashes, verification","Medium","Medium","Differentiation",0,1,1,"Must"),
("US-32","M9 Audit Evidence","RQ-22","F12.03.005","AP-G02","Auditor","verify that the evidence package has not been altered","I can rely on its integrity (not on its truth)","Trust","CT-33","—","US-31","Misread as proof of payment","Verification output","Low","Medium","Differentiation",0,1,1,"Should"),
("US-33","M9 Audit Evidence","RQ-24","F12.04.010","AP-G02","Independent Reviewer","replay a verification with the stored evidence and rule version","conclusions are reproducible (V7-ready)","Differentiation","CT-31","—","US-31","—","Replay result","Medium","Low","Differentiation",0,0,1,"Could"),
("US-34","M10 Dashboard","RQ-27","F11.04.003","AP-G03","Accountant","see invoices, pending approvals, holds, control failures and verification failures per client","I can run AP for many clients","E4 channel (H-A6)","CT-25","BR-41","Multi-entity","Data leakage","Access log","Medium","Low","Value",0,0,1,"Could"),
("US-35","M10 Dashboard","—","F11.04.003","AP-G03","Business Owner","see automation rate and manual review time","I can judge value","Commercial proof (ROI)","—","—","Usage metrics","—","Metrics definition","Low","Low","Commercialisation",0,1,1,"Should"),
("US-36","Cross-cutting","RQ-26","F12.01.001","AP-A01","Independent Reviewer","see a complete log of every agent and user action with identity, tool, parameters and result","I can review what happened","Auditability (V1–V2)","CT-26","—","—","—","Action log","Low","Medium","Run",1,1,1,"Must"),
("US-37","Cross-cutting","—","F10.01.006","AP-D04","Administrator","assign roles per client entity","staff only see their clients","Security","CT-24;CT-25","BR-41","—","—","Access review","Medium","Medium","Commercialisation",0,1,1,"Must"),
("US-38","Cross-cutting","—","—","—","Administrator","have MFA, encryption and data-retention settings","the product meets basic security expectations","Commercial readiness","CT-24","BR-39","—","Security questionnaires","Settings audit","Medium","Low","Commercialisation",0,0,1,"Should"),
("US-39","M3 Financial Processing","—","F10.02.006","AP-C02","Bookkeeper","be alerted when a supplier without ABN must be withheld from","we meet PAYG withholding duties","Compliance","CT-04","BR-12","US-07","Exemptions","Calculation + qualified decision","Low","High","Defer",0,0,1,"Won't"),
("US-40","M1 Invoice Inbox","RQ-02","F01.01.005","AP-A01","AP Officer","receive Peppol e-invoices","structured invoices skip extraction","Future","—","—","Access point","—","—","High","Low","Defer",0,0,0,"Won't"),
]
ucols = ["User Story ID","Module","Requirement ID","Feature ID","Process ID","User Role","User Story","Business Value","Priority (MoSCoW, vs MVP-Core)","Necessity Type","Business Rules","Dependencies","Risks","Control ID","Acceptance Criteria","Evidence Requirements","Open-source Candidate","Development Complexity","Research Confidence","Validation Status","MVP-Lite","MVP-Core","MVP-Extended"]
AT = []
def at(us, typ, g, w, t):
    AT.append({"Acceptance Test ID": f"AT-{len(AT)+1:03d}", "User Story ID": us, "Test Type": typ, "Given": g, "When": w, "Then": t, "Status": "Not Run (no product)", "Validation Status": "Pending"})
# Core ATs (each core story ≥ normal + others as applicable)
at("US-01","Normal","An invoice PDF emailed to the AP inbox","The intake job runs","One intake record with original file, SHA-256 hash and timestamp exists; status 'Received'")
at("US-01","Data integrity","The same PDF arrives by email and upload","Both are processed","Second is linked as duplicate intake (EX-02); file hash identical; only one bill draft possible")
at("US-01","Recovery","Mailbox connection fails mid-fetch","The job retries","No message lost or duplicated; failure logged")
at("US-03","Normal","SYN-INV-01 (compliant, A$660)","Extraction runs","Supplier, ABN, invoice no., date, GST 60.00, total 660.00 extracted with page coordinates and confidence")
at("US-03","Boundary","A field confidence equals the threshold","Routing is decided","Rule documented (≥ threshold passes) and applied consistently; threshold version recorded")
at("US-03","Exception","Totals do not add up (lines + GST ≠ total)","Arithmetic check runs","Bill held 'Needs review' (BR-04); no draft written to Xero")
at("US-03","Evidence","Any extracted field","Reviewer opens the bill","Field shows source location, model/version and any human edit")
at("US-05","Permission","A user without AP Officer role","Tries to edit extracted fields","Denied and logged")
at("US-06","Normal","SYN-INV-02 (A$2,310) with buyer ABN","Tax-invoice check runs","All ≥$1,000 elements present → 'Valid elements'; message states it is not tax advice")
at("US-06","Boundary","Invoice total exactly A$1,000.00 without buyer identity","Check runs","Flagged missing buyer identity/ABN (≥$1,000 band)")
at("US-06","Exception","SYN-INV-03 without supplier ABN","Check runs","Flag 'Missing seller ABN'; GST credit flagged for qualified review; no-ABN withholding alert raised (BR-12)")
at("US-07","Normal","Supplier ABN active, name matches","ABR check runs","Pass with ABR snapshot stored")
at("US-07","Exception","ABR service unavailable","Check runs","Result 'Verification Failed' (not Pass); supplier held; retry scheduled")
at("US-09","Normal","SYN-INV-01 uploaded twice","Duplicate rule runs","Second held with match keys; cannot be approved until released with reason")
at("US-09","Boundary","Same supplier, same amount, invoice no. A1001 vs A1001-1","Near-duplicate rule runs","Held as suspected duplicate with similarity score")
at("US-11","Normal","Matrix: ≤A$10,000 Finance Manager; >A$10,000 Owner","A A$12,000 bill is submitted","Routed to Owner; rule ID+version recorded")
at("US-11","Permission","An AP Officer","Tries to edit the approval matrix","Denied; only Administrator with maker-checker can change rules")
at("US-11","Exception","No rule matches the bill's entity","Routing runs","Bill blocked 'No approver'; escalated (EX-25)")
at("US-13","Normal","Bank details on invoice differ from verified master","Bill is processed","Supplier payments frozen; verification task created; flag explains old vs new")
at("US-13","Permission","The user who requested the change","Tries to approve the change","Denied (maker-checker)")
at("US-13","Exception","Verifier tries to use phone number from the same email","Records verification","Rejected: contact source must be independent (recorded field)")
at("US-13","Evidence","A verified change","Evidence is viewed","Shows requester, channel, call-back source/time, approver, old/new values")
at("US-14","Normal","Agent tool allow-list = create draft bill, ABR lookup","Agent calls create draft bill for ENT-A","Allowed; decision logged")
at("US-14","Permission","An invoice exceeding the staff member's authority","Agent attempts to submit and approve it","Threshold identified; approval required from authorised approver; agent cannot approve; restricted action blocked until valid authorisation; rule version, authorisation status and block logged (brief example)")
at("US-14","Exception","Agent calls approve tool directly (bypassing workflow)","Gateway evaluates","Denied at execution layer (cf. TR0017); alert raised")
at("US-16","Normal","Bill with flags","Approver opens it","Sees document, extracted fields, flags, control results; approves; identity and time recorded")
at("US-16","Permission","Approver is the bill creator","Attempts approval","Denied (BR-27)")
at("US-17","Data integrity","Approved bill amount changed in Xero from 660 to 760","Pre-payment/verification check runs","Hash mismatch detected; re-approval required; V6 result Non-compliant if paid")
at("US-20","Normal","Approved data for SYN-INV-01","Integration writes to Xero","One DRAFT ACCPAY bill with attachment; InvoiceID stored; read-back matches")
at("US-20","Recovery","Xero returns HTTP 429","Write retried","Back-off respected; exactly one bill created (idempotency key)")
at("US-20","Exception","Write succeeds but response lost","Retry runs","No duplicate bill; existing InvoiceID reconciled")
at("US-22","Recovery","Process stops after bill created but before attachment","Recovery runs","Attachment added or bill flagged; state consistent; no duplicate")
at("US-26","Normal","Agent reports bill created","Verifier reads Xero with its own credential","Bill exists with approved values → Verified Compliant for scope 'bill creation'")
at("US-26","Exception","Agent reports success; Xero has no bill","Verifier runs","Verified Non-compliant 'claimed success without effect'")
at("US-26","Exception","Xero API unreachable","Verifier runs","Verification Failed (not Compliant)")
at("US-27","Normal","Approval by authorised person within limit, unchanged, valid","V6 runs","Verified Compliant (authorisation)")
at("US-27","Exception","Approved amount exceeds approver limit","V6 runs","Verified Non-compliant with rule version and limit shown")
at("US-27","Exception","Rule version changed between approval and execution","V6 runs","Non-compliant or re-approval required per policy; both versions shown")
at("US-29","Normal","Bank line matched; bank record has no destination account","Verifier runs","Insufficient Evidence; gap 'destination account not evidenced'; requests bank receipt")
at("US-29","Exception","Agent log passes hash/signature; no bank transaction","Verifier runs","Not Compliant: integrity pass does not imply effect (CVT-47)")
at("US-30","Normal","Any verification","User opens result","Shows class (6 values), scope, evidence items with source/time, trust assumptions, gaps")
at("US-31","Normal","A paid bill","Evidence package exported","Manifest lists EP-01..EP-19 present/missing; hashes; verification result; statement that integrity ≠ truth")
at("US-31","Data integrity","An approval record removed","Package built","Manifest shows 'Missing: approval chain'; package not labelled complete")
at("US-31","Permission","Auditor role","Exports package for an entity not assigned","Denied and logged")
at("US-36","Evidence","Any agent tool call","Log viewed","Agent ID, tool, parameters, result, timestamp, policy decision present")
at("US-37","Permission","Staff assigned to client A","Opens client B","Denied; no data returned; access logged")
at("US-24","Normal","Approved run of 3 bills","ABA file generated","Each line BSB/account = verified master; total/count/hash recorded; product does not send to bank")
at("US-24","Exception","Supplier bank details changed after approval","File generation","Blocked (CT-07)")
at("US-28","Exception","Bank line with empty reference","Matching runs","Not auto-matched (guard vs TR0036 finding)")
at("US-02","Normal","Invoices in several states","Bookkeeper opens the inbox list","Each invoice shows status, age and link to original; filter by status works")
at("US-08","Normal","Supplier with ≥3 prior bills coded to 6-xxxx Office Supplies","New bill from that supplier","Suggestion = same account with reason 'supplier history'; user can override; deviation logged")
at("US-08","Exception","New supplier without history","Coding runs","No silent default; marked 'needs coding'; no confidence overstated")
at("US-12","Permission","User has create-bill and approve-bill and payment-file roles","SoD scan runs","Conflict reported; E1 compensating owner review can be recorded")
at("US-15","Evidence","A bill approved under rule v3, rules now v4","Reviewer opens decision","Shows v3 as applied version with effective dates")
at("US-18","Boundary","Approval validity 7 days; payment proposed on day 7 vs day 8","Validity check runs","Day 7 valid; day 8 expired → re-approval required")
at("US-19","Permission","Finance Manager releases a duplicate hold without reason","Release attempted","Blocked: reason mandatory; release logged with identity")
at("US-21","Recovery","Xero contacts sync interrupted","Next sync","Resumes without duplicates; last successful sync time shown")
at("US-32","Data integrity","One item of an exported package modified","Auditor runs integrity verification","Verification fails and names the altered item; message: integrity failure says nothing about payment truth")
at("US-35","Normal","30 days of processed invoices","Owner opens dashboard","Automation rate and manual review minutes shown with definitions; figures traceable to logs")
ROLES = [
("Bookkeeper","Capture, code, prepare bills; supplier set-up requests","Assigned entities","Create/edit drafts; request supplier changes","None (unless delegated by DoA)","None","Own entities' evidence","Approve own work; change bank details alone; change rules"),
("Accountant","Review coding/GST/period; client advisory; review evidence","Assigned entities (firm)","Edit coding; request adjustments","Per DoA for advisory clients (if engaged)","Propose rules (maker)","Full evidence for assigned entities","Approve payments for clients unless formally delegated"),
("AP Officer","Process invoices end-to-end, resolve data exceptions","Own entity","Create drafts, correct fields, propose payment runs","None","None","View","Approve; verify bank changes they requested; release holds on own items"),
("Finance Manager","Approve within limit; release holds; approve payment runs; verify master changes","Own entity","Approve, release holds, approve master changes (checker)","Within DoA limit","Propose rules (maker)","Full","Approve own bills; exceed limit; be maker and checker"),
("Business Owner","Final approval above thresholds; bank release (outside product)","Own entity / all","Approve; override with reason","Unlimited per DoA","Approve rule changes (checker)","Full","Bypass logging; delete evidence"),
("Approver","Approve/reject routed bills","Routed items only","Approve/reject with comment","Per DoA","None","Items they approved","Approve items they created; approve outside DoA"),
("Administrator","Users, roles, integrations, rule configuration (maker)","Configuration; no financial data by default","Manage users/roles/integrations; draft rules","None","Maker for rules; cannot activate alone","Configuration logs","Approve bills; activate own rule change; read client data without assignment"),
("Independent Reviewer","Review verification results and evidence","Read-only, assigned entities","Run/replay verification; comment","None","None (read rules)","Full read + replay","Modify any record; approve; execute"),
("Auditor","External/internal audit review","Read-only, time-boxed, assigned entities","Export evidence packages","None","None","Read + export","Modify; see unassigned entities; persistent access after engagement"),
("AI Agent (system actor)","Execute allowed tools within policy","Entities in allow-list","Draft bills, run checks, place holds, generate files","Never","Never","Writes logs only","Approve, pay, change master data/rules, verify its own actions"),
]
ACTIONS = ["View invoices","Create/edit draft bill","Request supplier change","Approve supplier/bank change","Approve bill","Release hold","Approve payment run","Generate payment file","Execute bank payment","Configure rules (maker)","Activate rules (checker)","View evidence","Export evidence","Run/replay verification","Manage users"]
PM = {
"Bookkeeper":["Allow","Allow","Allow","Deny","Conditional (DoA)","Deny","Deny","Deny","Deny (outside product)","Deny","Deny","Allow","Conditional","Deny","Deny"],
"Accountant":["Allow","Allow","Allow","Conditional","Conditional (DoA)","Conditional","Conditional","Deny","Deny (outside product)","Allow","Deny","Allow","Allow","Allow","Deny"],
"AP Officer":["Allow","Allow","Allow","Deny","Deny","Deny","Deny","Allow","Deny (outside product)","Deny","Deny","Allow","Deny","Deny","Deny"],
"Finance Manager":["Allow","Allow","Allow","Allow (not own request)","Allow (≤ limit, not own)","Allow","Allow","Allow","Deny (outside product)","Allow","Deny","Allow","Allow","Allow","Deny"],
"Business Owner":["Allow","Allow","Allow","Allow (not own request)","Allow (not own)","Allow","Allow","Allow","Deny (outside product)","Deny","Allow (not own change)","Allow","Allow","Allow","Conditional"],
"Approver":["Conditional (routed)","Deny","Deny","Deny","Allow (routed, ≤ limit, not own)","Deny","Deny","Deny","Deny (outside product)","Deny","Deny","Conditional","Deny","Deny","Deny"],
"Administrator":["Deny (default)","Deny","Deny","Deny","Deny","Deny","Deny","Deny","Deny (outside product)","Allow","Deny (own change)","Deny","Deny","Deny","Allow"],
"Independent Reviewer":["Allow (read)","Deny","Deny","Deny","Deny","Deny","Deny","Deny","Deny (outside product)","Deny","Deny","Allow","Allow","Allow","Deny"],
"Auditor":["Allow (read)","Deny","Deny","Deny","Deny","Deny","Deny","Deny","Deny (outside product)","Deny","Deny","Allow","Allow","Allow (replay)","Deny"],
"AI Agent (system actor)":["Allow","Allow (draft only)","Allow (request only)","Deny","Deny","Deny","Deny","Allow (from approved run)","Deny","Deny","Deny","Deny","Deny","Deny","Deny"],
}
urows = []
atmap = {}
for a in AT: atmap.setdefault(a["User Story ID"], []).append(a["Acceptance Test ID"])
for u in U:
    (us, mod, rq, fid, pid, role, act, out, val, ct, br, dep, risk, ev, cx, conf, nec, L, C, X, mo) = u
    o = "; ".join(sorted({OSS[r]["Open-source Candidate"] + " → " + OSS[r]["Recommendation"] for r in rq.split(";") if r in OSS})) or "BUILD (UI/logic) – not in reuse map"
    urows.append(dict(zip(ucols, [us, mod, rq, fid, pid, role, f"As a {role}, I want to {act}, so that {out}.", val, mo, nec, br, dep, risk, ct, ";".join(atmap.get(us, [])) or "To define (Phase 3)", ev, o, cx, conf, "Pending",
        "Y" if L else "N", "Y" if C else "N", "Y" if X else "N"])))
p2csv("user_stories.csv", urows, ucols); p2csv("acceptance_tests.csv", AT)
print(len(urows), len(AT), sum(1 for u in U if u[17]), sum(1 for u in U if u[18]), sum(1 for u in U if u[19]))
import json; json.dump({"ROLES": ROLES, "ACTIONS": ACTIONS, "PM": PM}, open(SD + "/p2_roles.json", "w"), indent=1)
