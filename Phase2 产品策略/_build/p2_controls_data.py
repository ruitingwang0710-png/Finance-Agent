"""Task 5 data: risks RK-xx, controls CT-xx, configurable rule types CR-xx, test cases CVT-xx."""
from p2_common import *
REF = "Reference practice (no external source)"
# Risks: id, description, impact, assertion, process ids, control ids
RK = [
("RK-01","Duplicate invoice recorded as a liability","Overstated liabilities/expenses; leads to RK-02","Occurrence; Accuracy","AP-B04;AP-A05","CT-01"),
("RK-02","Duplicate payment of the same invoice","Direct cash loss; recovery cost","Occurrence","AP-E01;AP-F02","CT-02;CT-03"),
("RK-03","Fictitious supplier created and paid","Cash loss (fraud)","Occurrence; Existence","AP-B01;AP-B02","CT-04;CT-05"),
("RK-04","Supplier bank details tampered (BEC/payment redirection)","Cash loss to fraudster; AU A$166.8m redirection losses 2025 (S0289)","Occurrence","AP-B03;AP-E02","CT-06;CT-07;CT-08"),
("RK-05","Unauthorised supplier creation","Fraud enablement","Occurrence","AP-B02","CT-05"),
("RK-06","Unauthorised payment (no valid approval)","Cash loss; control breach","Occurrence","AP-D02;AP-E01","CT-09;CT-10"),
("RK-07","Overpayment (amount above approved/invoice amount)","Cash loss","Accuracy","AP-E02;AP-F02","CT-11;CT-12"),
("RK-08","Payment to wrong payee/account","Cash loss; supplier unpaid","Occurrence; Accuracy","AP-E02;AP-F03","CT-07;CT-13"),
("RK-09","Segregation of duties conflict (same user creates, approves, pays)","Undetected fraud/error","Occurrence","AP-D04","CT-14"),
("RK-10","AI Agent approves its own action","Control bypass; no human accountability","Occurrence","AP-D02","CT-15"),
("RK-11","Invoice does not match PO (price/terms)","Overpayment; unauthorised purchase","Accuracy; Occurrence","AP-B05","CT-16"),
("RK-12","Received quantity does not match invoiced quantity","Paying for undelivered goods","Existence; Accuracy","AP-B06","CT-17"),
("RK-13","Bill amount differs from invoice (keying/extraction error)","Misstatement; wrong payment","Accuracy","AP-A02;AP-A05","CT-18;CT-19"),
("RK-14","Wrong account coding","Misclassification of expense/asset","Classification","AP-A04;AP-C03","CT-20"),
("RK-15","Wrong accounting period","Cut-off misstatement","Cut-off","AP-C04;AP-A04","CT-21"),
("RK-16","Wrong GST classification / invalid tax invoice","Incorrect BAS; ATO adjustment","Accuracy; Classification","AP-A03;AP-C01","CT-22;CT-23"),
("RK-17","Unauthorised access to financial data (incl. cross-client)","Privacy breach; data misuse","Not an FS assertion (IT general control – access)","AP-G03;AP-D04","CT-24;CT-25"),
("RK-18","Unauthorised tool call by Agent","Unapproved system changes","Not an FS assertion (agent control)","AP-A05;AP-E02","CT-26"),
("RK-19","Agent executes the same operation twice","Duplicate bills/payments","Occurrence","AP-A05","CT-27"),
("RK-20","Agent falsely reports success","Ledger/process state wrong; false assurance","Occurrence; Completeness","AP-A05;AP-F01","CT-28"),
("RK-21","Transaction modified after approval","Approved ≠ executed","Occurrence; Accuracy","AP-D02;AP-E02","CT-29;CT-11"),
("RK-22","Use of expired or superseded approval","Unauthorised payment","Occurrence","AP-D02;AP-E01","CT-30"),
("RK-23","Wrong control rule version applied","Control ineffective; unreliable evidence","Not an FS assertion (control governance)","AP-D01;AP-D03","CT-31"),
("RK-24","Audit evidence missing","Cannot substantiate; audit cost","Completeness of evidence","AP-G01;AP-G02","CT-32"),
("RK-25","Audit evidence tampered","False assurance","Integrity of evidence","AP-G02","CT-33"),
("RK-26","Execution failed but systems left inconsistent (partial completion)","Mismatched ledger/bank/process state","Completeness; Accuracy","AP-A05;AP-F01;AP-F02","CT-34;CT-28"),
]
# Controls: id: (objective, description, owner, trigger, frequency, PDC, MA, exec point, input, output, exception, evidence, test proc, tier, source, phase1 TC)
CT = {
"CT-01":("Prevent duplicate liabilities","Block DRAFT bill if supplier+invoice no. exists, or near-duplicate score ≥ threshold; human releases","AP Officer","Bill draft created","Per invoice","Preventive","Automated","Before bill submit","Bill fields, bill history","Pass / Hold with match list","Human release with reason","Rule version, match keys, score, release decision","Re-perform on seeded duplicates (exact + near)","Basic",REF,"TC004"),
"CT-02":("Prevent duplicate payment","Payment run excludes bills already paid or already in an open run; same supplier+amount within window flagged","Finance Manager","Payment proposal","Per run","Preventive","Automated","Payment proposal","Bills, payments, open runs","Clean proposal / flags","Remove or justify","Proposal snapshot","Seed a bill twice across runs","Basic",REF,"TC004"),
"CT-03":("Detect duplicate payments","Post-payment scan of bank debits for same supplier/amount/reference","Bookkeeper","Bank line matched","Daily/weekly","Detective","Automated","Post-payment","Bank lines, payments","Duplicate alerts","Recovery from supplier","Alert log","Seed duplicate bank debit","Basic",REF,"TC007"),
"CT-04":("Validate supplier existence","ABR lookup: ABN active, name match, GST status; snapshot stored","AP Officer","New supplier / ABN change","Per event","Preventive","Automated","Supplier onboarding","ABN, name","Valid / mismatch","Hold supplier","ABR snapshot","Cancelled ABN & mismatched name cases","Basic","ABR S0301","—"),
"CT-05":("Authorise new suppliers","New supplier requires approval by a person other than creator","Finance Manager","Supplier created","Per event","Preventive","IT-dependent Manual","Before first payment","Supplier record","Approved / rejected","Reject","Approver identity, timestamp","Creator attempts to approve own supplier","Growth",REF,"TC011"),
"CT-06":("Verify bank detail changes","Any bank detail change → hold; out-of-band call-back to independently sourced contact; second person approves","Finance Manager","Change detected/requested","Per event","Preventive","IT-dependent Manual","Before payment","Old/new details, contact source","Verified / rejected","Freeze supplier payments","Call-back record, approver, contact source","Submit change via email; verify hold and dual approval","Basic","Eftsure S0289; CoP S0296","TC012"),
"CT-07":("Ensure paid account = verified account","Every payment file line BSB/account equals verified master at generation time","Control Engine","File generation","Per run","Preventive","Automated","Payment file","File lines, master","Pass / block","Block and investigate","File hash, diff report","Inject altered BSB into file","Basic","ABA S0300","TC012"),
"CT-08":("Detect tampered master changes","Report of all bank detail changes with verification status per period","Business Owner","Period end","Monthly","Detective","IT-dependent Manual","Review","Change log","Reviewed report","Investigate unverified","Sign-off","Inspect report completeness","Growth",REF,"TC012"),
"CT-09":("Require valid approval before payment","Payment run only includes AUTHORISED bills with approval by authorised approver","Control Engine","Payment proposal","Per run","Preventive","Automated","Payment proposal","Bills, approvals, DoA","Eligible list","Exclude","Approval references","Include unapproved bill; expect exclusion","Basic",REF,"TC010"),
"CT-10":("Approve payment run","Human approves payment run total and list; dual approval above threshold","Finance Manager / Owner","Run proposed","Per run","Preventive","IT-dependent Manual","Before file generation","Proposal","Approved run (hash)","Reject","Approval record + run hash","Approver over limit","Growth",REF,"TC010"),
"CT-11":("Approved = executed amount","Compare payment amount to approved bill amount and file amount","Control Engine","File generation; post-payment","Per payment","Preventive / Detective","Automated","File + post-payment","Approved amounts, file, bank","Match / variance","Block / Non-compliant","Comparison record","Alter amount after approval","Basic",REF,"TC022"),
"CT-12":("Detect overpayment","Bank debit vs approved amount variance alert","Bookkeeper","Bank match","Per payment","Detective","Automated","Post-payment","Bank line, approval","Variance","Investigate/recover","Variance log","Seed bank amount > approved","Basic",REF,"TC008"),
"CT-13":("Verify destination account post-payment","Compare bank-issued destination account (if available) with verified master; else Insufficient Evidence","Independent Verifier","Bank evidence received","Per payment","Detective","Automated","Post-payment","Bank receipt/export, master","Verified / Non-compliant / Insufficient Evidence","Request evidence","Verification record","Case with and without destination field","Growth","ABA S0300; CoP S0296","TC022"),
"CT-14":("Enforce SoD","Role conflict matrix blocks same user from create+approve or change-bank+release; periodic conflict scan","Administrator","Role change; periodic","On change; quarterly","Preventive / Detective","Automated","Access management","Roles, users","Conflicts","Compensating review (E1)","Scan report","Assign conflicting roles","Growth",REF,"TC011"),
"CT-15":("No agent self-approval","Approval endpoint rejects any non-human or agent identity; approver ≠ initiator (incl. agent acting for user)","Control Engine","Approval attempt","Per attempt","Preventive","Automated","Tool/execution layer (not agent framework)","Identity, action","Allow / deny","Deny + alert","Denied attempt log","Agent calls approve tool directly (cf. TR0017 bypass)","Basic","Phase 1 TR0017","TC018"),
"CT-16":("PO price match","Invoice price vs PO within tolerance","AP Officer","PO invoice","Per invoice","Preventive","Automated","Before approval","Invoice, PO","Match/variance","Approver decides","Match record","Variance above tolerance","Complex",REF,"TC009"),
"CT-17":("Receipt quantity match","Invoiced qty ≤ received qty","AP Officer","PO invoice","Per invoice","Preventive","Automated","Before approval","Receipt, invoice","Match/variance","Hold","Match record","Partial receipt","Complex",REF,"TC009"),
"CT-18":("Accurate capture","Arithmetic check and confidence threshold; low confidence to human","AP Officer","Extraction","Per invoice","Preventive","Automated","Before draft","Extracted fields","Pass/review","Human correction","Field provenance","Seed totals mismatch","Basic",REF,"TC001;TC002"),
"CT-19":("Bill = intended values","Read back bill from Xero; compare to intended values and attachment","Control Engine","After write","Per write","Detective","Automated","After API write","Intended values, Xero bill","Match/mismatch","Correct via new write","Read-back record","Mutate bill in sandbox after write","Basic",REF,"TC021"),
"CT-20":("Correct coding","Deviation from supplier default/history flagged; reviewer approves","Bookkeeper","Coding","Per invoice","Preventive","IT-dependent Manual","Before approval","Coding, history","Flag","Review","Suggested vs final","Seed unusual account","Growth",REF,"TC005"),
"CT-21":("Correct period","Invoice date vs period lock and accrual review","Accountant","Period end","Monthly","Detective","IT-dependent Manual","Period close","Bills, dates","Cut-off list","Adjust","Review sign-off","Seed cross-period invoice","Growth",REF,"TC023"),
"CT-22":("Valid tax invoice","ATO tax invoice element check by value band","Bookkeeper","Extraction","Per invoice","Preventive","Automated","Before GST claim","Fields","Valid/missing list","Request invoice","Check result","Invoice missing ABN; ≥$1,000 missing buyer","Basic","ATO S0292","TC001"),
"CT-23":("Correct GST code","GST recompute and non-standard flag; qualified person decides","BAS Agent","Coding / BAS prep","Per invoice; quarterly","Detective","IT-dependent Manual","BAS preparation","Coded bills","Exceptions","Qualified decision","Review record","GST ≠ 1/11 on taxable","Basic","ATO S0292",""),
"CT-24":("Least-privilege access","RBAC with per-entity scope; access reviews","Administrator","User change; quarterly","Quarterly","Preventive / Detective","IT-dependent Manual","Access management","Users, roles","Review","Revoke","Access review","User of client A reads client B","Growth",REF,"TC011"),
"CT-25":("Client data isolation","All queries scoped by entity; cross-entity access denied and logged","Control Engine","Every data access","Continuous","Preventive","Automated","Data layer","Identity, entity","Allow/deny","Alert","Access log","Cross-entity request","Basic",REF,""),
"CT-26":("Authorise agent tool use","Allow-list of tools/actions per agent per entity; policy check before each call","Control Engine","Each tool call","Per call","Preventive","Automated","Execution layer","Tool, params, policy","Allow/deny","Deny, alert","Policy decision log","Call non-allow-listed tool","Basic","Phase 1 OPA TR0001–06","TC018"),
"CT-27":("Idempotent execution","Idempotency key per intake/action; second execution returns existing result","Control Engine","Each write","Per write","Preventive","Automated","Execution layer","Key","Single effect","Reconcile","Key log","Replay same action","Basic",REF,"TC015"),
"CT-28":("Detect claimed-but-not-done","Independent read of target system state after each claimed action (V5)","Independent Verifier","Each claimed action","Per action","Detective","Automated","Verifier","Claim, target state","Verified / Non-compliant / Verification Failed","Escalate","Verification record","Agent claims bill created; none exists","Basic","Phase 1 TR0012–15","TC021"),
"CT-29":("Detect changes after approval","Hash of approved fields; compare at execution","Control Engine","Execution","Per action","Preventive / Detective","Automated","Before file / after","Approved hash, current","Match/mismatch","Re-approval required","Hash comparison","Change supplier after approval","Basic",REF,"TC022"),
"CT-30":("Approval validity period","Approval expires after configurable days or on rule change; execution checks validity","Control Engine","Execution","Per action","Preventive","Automated","Before file","Approval timestamp, validity","Valid/expired","Re-approval","Validity check","Execute after expiry","Growth",REF,"TC023"),
"CT-31":("Correct rule version","Each control evaluation records rule ID+version effective at evaluation time; verifier recomputes with same version","Control Engine","Each evaluation","Continuous","Detective","Automated","Control engine","Rule versions","Version recorded","Flag mismatch","Rule version record","Change rule mid-process","Growth",REF,"TC023"),
"CT-32":("Evidence completeness","Manifest check per payment: required links present","Control Engine","Package build","Per payment run","Detective","Automated","Evidence package","Required list","Complete / gaps","Gap shown","Manifest","Remove approval record","Basic",REF,"TC017;TC019"),
"CT-33":("Evidence integrity","Hash chain over evidence items; signature with key held outside agent; verify on export","Independent Verifier","Package build/export","Per package","Detective","Automated","Evidence store","Items, hashes","Intact / tampered","Flag","Verification output","Modify an item","Growth","Phase 1 TR0008–15","TC020"),
"CT-34":("Consistency after failure","Saga/compensation and periodic three-way state reconciliation (process ↔ Xero ↔ bank)","Control Engine","Failure / daily","Per failure; daily","Corrective / Detective","Automated","Workflow","States","Consistent / list","Compensate","Reconciliation log","Kill process mid-write","Growth","Phase 1 TR0018","TC015"),
}
rcm = []
for rk, desc, imp, asr, pids, cts in RK:
    for ct in cts.split(";"):
        c = CT[ct]
        rcm.append({"Risk ID": rk, "Control ID": ct, "Process ID": pids, "Risk Description": desc, "Risk Impact": imp, "Financial Assertion": asr,
          "Control Objective": c[0], "Control Description": c[1], "Control Owner": c[2], "Trigger Condition": c[3], "Control Frequency": c[4],
          "Preventive / Detective / Corrective": c[5], "Manual / Automated / IT-dependent Manual": c[6], "Control Execution Point": c[7],
          "Required Input": c[8], "Expected Output": c[9], "Exception Handling": c[10], "Evidence Requirement": c[11],
          "Independent Test Procedure": c[12], "Test Case ID": "", "Control Tier": c[13], "Source ID": c[14], "Phase 1 Test Case": c[15], "Validation Status": "Pending"})
# configurable rule types (brief 5.2)
CR = [
("CR-01","Approval Matrix","All bills; per entity","Approver by amount band × category × entity; levels","Bill submitted","Route to approver(s)","No match → Finance Manager","Fail closed: bill stays unapproved","Role-based Authorization; Policy Versioning","Overlapping bands; approver also requester (SoD)","Matrix version, routing decision","Growth","CT-09;CT-10"),
("CR-02","Payment Threshold","Payment runs/lines","Per-line and per-run limits; dual approval threshold","Run proposed","Require extra approval / block","Exception approval","Block","Approval Matrix","Threshold < single bill amount","Threshold version, decision","Basic","CT-10;CT-11"),
("CR-03","Role-based Authorization","All users and agents","Roles, permissions, entity scope","Every action","Allow/deny","—","Deny","Segregation of Duties","Role grants conflicting permissions","Access decision log","Basic","CT-24;CT-25"),
("CR-04","Segregation of Duties","Supplier, bill, payment","Conflict pairs (create/approve, change bank/release)","Role change; each action","Block conflicting action","Compensating owner review (E1)","Block or require compensating review","Role-based Authorization","Small team cannot satisfy → needs compensating control","Conflict log, compensating review","Growth","CT-14"),
("CR-05","Maker-checker","Master data, rules, high-value bills","Which objects require checker","Create/modify","Pending until checked","—","Remain pending","SoD","Checker = maker","Maker, checker identities","Basic","CT-05;CT-06"),
("CR-06","Vendor Master Data Control","Supplier create/modify","Required fields, ABR check, approval","Supplier change","Hold until valid+approved","Manual ABR if service down","Hold","Maker-checker","—","ABR snapshot, approval","Basic","CT-04;CT-05"),
("CR-07","Bank Account Change Control","Supplier bank details","Verification method, cooling-off days, approvers","Change detected","Freeze payments; require verification","Urgent supplier → still verify","Freeze","Vendor Master; Maker-checker","Cooling-off vs due-date pressure","Call-back record, approver","Basic","CT-06;CT-07"),
("CR-08","Duplicate Invoice Control","All invoices","Keys, date window, similarity threshold","Bill draft","Hold","Human release with reason","Hold","—","Legit repeated same-amount invoices (rent) → whitelist","Score, decision","Basic","CT-01;CT-02"),
("CR-09","Purchase Order Matching","PO invoices (E3)","2/3-way, tolerance %/$","PO invoice","Pass/hold","Approver accepts variance","Hold","Budget Control","Tolerance vs approval threshold","Match result","Complex","CT-16;CT-17"),
("CR-10","Budget Control","Non-PO and PO spend","Budget by cost centre/period; action when exceeded","Bill submit","Warn/escalate/block","Budget owner override","Escalate","Approval Matrix","Budget block vs urgent supplier","Budget check result","Complex","—"),
("CR-11","Agent Tool Authorization","Agent actions","Allowed tools/actions per entity; rate limits","Each tool call","Allow/deny","Admin temporary grant (logged)","Deny","Role-based Authorization; Policy Versioning","Grant broader than human role","Policy decision log","Basic","CT-26;CT-15"),
("CR-12","Time-based Authorization","Approvals, grants","Validity period; business hours; expiry on rule change","Execution","Valid/expired","Re-approval","Block","Policy Versioning","Long-running runs crossing expiry","Validity check","Growth","CT-30"),
("CR-13","Policy Versioning","All rules","Version, effective from/to, author, approver","Rule change","New version effective","—","Previous version stays","Maker-checker","Mid-process change → which version applies (rule: version at evaluation, recorded)","Version history","Growth","CT-31"),
("CR-14","Exception Approval","Any hold/failed control","Who can approve which exception; reason required","Exception raised","Released/rejected","Escalation","Remain held","Approval Matrix; SoD","Exception approver = requester","Exception record","Basic","CT-01;CT-06"),
("CR-15","Control Override","Emergency bypass","Who, scope, duration, after-the-fact review","Override requested","Temporary bypass","—","Auto-expire","Exception Approval; Time-based","Override used routinely","Override log + post-review","Complex","CT-31"),
]
crcols = ["Rule Type ID","Rule Type","Applicable Scenario","Configuration Parameters","Trigger Condition","Execution Result","Exception Handling","Handling on Control Failure","Dependencies","Conflicts","Required Audit Evidence","Minimum Tier","Related Controls"]
crrows = [dict(zip(crcols, c)) for c in CR]
for r in crrows: r["Validation Status"] = "Pending"
# Test cases: one per control + V5/V6 examples from brief
TCS = []
def T(tid, ct, lvl, given, when, then, expected, tc1=""):
    TCS.append({"Test Case ID": tid, "Control ID": ct, "Verification Level": lvl, "Given": given, "When": when, "Then": then,
                "Expected Result Class": expected, "Phase 1 Test Case": tc1, "Test Data": "Synthetic only", "Test Status": "Not Run (design only)"})
i = 1
for ct, c in CT.items():
    T(f"CVT-{i:02d}", ct, "V6" if c[5].startswith("Preventive") else "V5", f"Synthetic scenario: {c[12]}", f"Control {ct} executes ({c[3]})", f"{c[9]}; evidence recorded: {c[11]}", "Verified Compliant (control operated) / Verified Non-compliant (breach detected)", c[15]); i += 1
V5 = [("Agent claims it created a bill but Xero has no matching bill","CT-28","Verified Non-compliant (claimed success without effect)"),
      ("Agent-created bill amount differs from approved amount","CT-19","Verified Non-compliant"),
      ("Agent/user marks payment complete but no bank transaction within window","CT-28","Pending Verification → Verified Non-compliant after window"),
      ("Bank transaction exists but cannot be tied to the specific payment request (batch total, no reference)","CT-13","Insufficient Evidence"),
      ("Operation only partially completed (bill created, attachment missing)","CT-34","Verified Non-compliant (partial)"),
      ("Verifier cannot reach Xero/bank data source","CT-28","Verification Failed")]
for g, ct, ex in V5:
    T(f"CVT-{i:02d}", ct, "V5", g, "Independent verifier reads target system/bank state", "Result class assigned; gap listed; no 'Verified' without independent evidence", ex, "TC021"); i += 1
V6 = [("Approver lacks permission for this entity/category","CT-09"),("Approved amount exceeds approver's limit","CT-10"),("Agent approved its own action","CT-15"),
      ("Amount or supplier changed after approval","CT-29"),("Approval expired at execution time","CT-30"),("Rule version changed between approval and execution","CT-31")]
for g, ct in V6:
    T(f"CVT-{i:02d}", ct, "V6", g, "Verifier checks approval against DoA/rule version effective at execution", "Breach identified with rule version and timestamps", "Verified Non-compliant", "TC022;TC023"); i += 1
T(f"CVT-{i:02d}", "CT-33", "V3/V4", "Agent log passes hash and signature checks, but bank shows no payment", "Verifier evaluates", "Integrity pass does NOT imply effect; V5 result governs", "Verified Non-compliant (V3/V4 pass, V5 fail)", "TC020;TC021"); i += 1
T(f"CVT-{i:02d}", "CT-13", "V5", "Payment not yet due for bank evidence", "Verifier runs", "No conclusion yet", "Pending Verification"); i += 1
T(f"CVT-{i:02d}", "CT-17", "—", "E1 business without POs", "3-way match control evaluated", "Control not applicable recorded, not 'pass'", "Not Applicable"); i += 1
# link first CVT per control back into RCM
first = {}
for t in TCS: first.setdefault(t["Control ID"], []).append(t["Test Case ID"])
for r in rcm: r["Test Case ID"] = ";".join(first.get(r["Control ID"], []))
p2csv("rcm.csv", rcm); p2csv("control_rules.csv", crrows); p2csv("cv_tests.csv", TCS)
print(len(RK), len(CT), len(rcm), len(crrows), len(TCS))
