"""Task 3 workbooks: Business_Process_Database.xlsx, Business_Rules.xlsx, Exception_Scenarios.xlsx"""
from p2_common import *
import subprocess
OUT = ROOT + "/02_Business_Process/"
P, BR, EX = p2rd("process.csv"), p2rd("rules.csv"), p2rd("exceptions.csv")
REF = "Reference practice (no external source)"
ENV = [("E1","Small business, no PO","Owner or external bookkeeper enters and pays bills; approval informal","Hypothetical"),
       ("E2","Growth business, basic approval","AP officer/bookkeeper prepares; manager/owner approves in Xero or ApprovalMax","Hypothetical"),
       ("E3","Mid-size, PO + receipt + 3-way match","Purchasing, receiving and AP separated; ERP or Xero + add-ons","Hypothetical"),
       ("E4","Accounting/bookkeeping firm, many clients","Firm staff process AP for many entities; client owner approves/pays","Hypothetical")]
TOBE = [
("A","Invoice intake & extraction","Download attachments, key fields manually","Dext / Hubdoc / Xero capture OCR; e-invoicing (vendor-stated)","Agent extracts + links source coordinates; confidence-gated review; every field traceable to document (Hypothesis)","Low – OCR commoditised"),
("A","GST/tax invoice check","Reviewer reads invoice","Partial: tax code suggestion (vendor-stated); tax-invoice completeness check not confirmed","Deterministic ATO tax-invoice rule check (BR-05/06) + flag for qualified person; never presented as tax advice (Hypothesis)","Medium"),
("A","Coding","Bookkeeper codes by memory/defaults","Supplier defaults; Xero JAX / MYOB Iris suggestions (vendor-stated)","Suggest with history + explain; deviations flagged (Hypothesis)","Low – commoditised"),
("B","Supplier/ABN validation","Manual ABN Lookup","Some apps do ABN check (to verify in Task 8)","Automatic ABR snapshot at onboarding + change; name/GST-date checks (Hypothesis)","Medium"),
("B","Bank detail change / fraud","Call-back if policy exists","Eftsure (pre-payment verification); Xero Bill Protection beta (flags altered bank details) (vendor-stated)","Detect + hold + require out-of-band verification evidence + dual approval; tie verified master to payment file (Hypothesis)","Low–Medium – crowded"),
("B","Duplicates & matching","Eyeballing; Xero warning","Xero duplicate warning; ApprovalMax/others (vendor-stated)","Exact + fuzzy duplicate rules; 2/3-way match for E3 (Hypothesis)","Low"),
("D","Approval","Email/verbal","Xero approvals; ApprovalMax multi-step, audit trail (vendor-stated)","Policy-as-code routing + SoD checks + approval evidence; AI cannot approve (Hypothesis)","Low–Medium"),
("E","Payment preparation","Key payments in bank portal","Xero batch payment file; Airwallex bill pay (vendor-stated)","Prepare payment proposal and file only; hash + compare to verified master; no execution in v1 (Decision)","Medium"),
("F","Post-payment check","Bank rec, if done","Xero bank rec / JAX auto rec (vendor-stated); no AU tool confirmed that verifies destination account post-payment (Unknown)","Independent verification of payment vs approval vs master vs bank evidence; explicit Insufficient Evidence result (Hypothesis)","Unknown – candidate differentiation"),
("G","Audit evidence","Collect PDFs/emails at year end","Audit trails inside each tool, separate (vendor-stated)","Linked evidence package per payment with integrity checks (Hypothesis); external auditor acceptance NOT claimed","Unknown – candidate differentiation"),
("All","Multi-client (E4)","Per-client manual routines","Xero HQ / practice tools (vendor-stated)","Per-entity controls + firm-wide exception view (Hypothesis)","Medium"),
]
PROVE = ["Payment instruction created","Funds left payer account","Amount","Value date","Destination BSB/account","Payee name matched account","Who authorised in bank","Link to specific bill(s)","Approval complied with DoA"]
EVS = [
("Bank statement / bank feed line","No","Yes","Yes","Yes","Usually No (often only reference/lodgement ref; format varies by bank – Unknown)","No","No","Partial (via reference/amount matching)","No","Feed is bank-originated but may be delivered via aggregator; batch payments may appear as one debit"),
("Accounting system payment record (Xero)","Partial","No (user/agent entered)","Yes (as recorded)","Yes (as recorded)","No","No","No","Yes","No","Created by user or agent – not independent evidence of execution"),
("Bank payment receipt / payment export","Yes","Yes (if issued post-processing)","Yes","Yes","Partial/Unknown (depends on bank)","Unknown","Partial/Unknown","Partial (reference)","No","Availability and fields differ per bank – Unknown; to test with sandbox/bank docs"),
("ABA payment file","Yes","No","Yes (intended)","Intended processing date","Yes (intended, not proof)","No (free-text title only)","No","Yes (if generated from bills)","No","Shows intent; can be altered before upload"),
("Confirmation of Payee result","No","No","No","No","No","Yes (advisory, at time of check)","No","No","No","Availability as exportable evidence Unknown; bulk coverage Unknown"),
("Approval log (Xero/ApprovalMax/our product)","No","No","Yes (approved)","No","No","No","No","Yes","Partial (needs DoA at time)","Shows approval, not execution"),
("AI Agent execution log","Claims","No","Claims","Claims","Claims","No","No","Claims","No","Self-reported; hash/signature proves integrity not truth (Phase 1 TR0012–15)"),
("Supplier remittance acknowledgement / statement","No","Partial (supplier says received)","Yes","Partial","No","No","No","Partial","No","Third-party but delayed; not always available"),
]
def styled(wb, title, cols, rows, wrap):
    return plain_table(wb, title, cols, rows, wrap=wrap)
# --- Business_Process_Database
wb = Workbook()
readme(wb, "Business_Process_Database – AP reference processes (Phase 2A Task 3)", [
 "Purpose: catalogue of AP process steps (sections A–G) used as the base for automation, controls, requirements and tests (traceability chain).",
 "IMPORTANT: no real customer interviews have been done. Every step is a 'Reference Process' (based on cited official/vendor documentation) or a 'Hypothetical Process' (general practice, no external source). None is an observed customer process.",
 "Manual Effort and Frequency of exceptions are Unknown until interviews (MA012). Validation Status = Pending for all rows.",
 "Environments: E1 small no-PO; E2 growth basic approval; E3 mid-size PO/3-way; E4 accounting/bookkeeping firm multi-client. Environment profiles are hypothetical.",
 "Vendor capability statements ('vendor-stated') are not tested results.",
 "Sheets: Processes (filterable), Environments, Env_Matrix (formula counts), To_Be_Comparison, Evidence_Proof (what each evidence source can prove), Stats.",
 "Source of truth: source_data/p2_process.csv (generated by _build/p2_process_data.py). Do not hand-edit.",
 "Source IDs refer to 01_Market_Research/10_Evidence/Source_Register (sources.csv)."])
cols = [c for c in P[0].keys() if c != "Environments"]
styled(wb, "Processes", cols, P, wrap={"Business Objective","Input","Output","Current System","Decision Points","Financial Risks","Existing Controls","AI Suitability","Evidence Requirements","Verification Method","Human Approval Requirement","Process Name","Trigger"})
styled(wb, "Environments", ["Env ID","Environment","Description","Basis"], [list(e) for e in ENV], wrap={"Description"})
ws = wb.create_sheet("Env_Matrix"); hdr(ws, 1, ["Section","E1 applicable","E2 applicable","E3 applicable","E4 applicable","Total steps"])
n = len(P) + 1
for i, s in enumerate(list("ABCDEFG"), 2):
    ws.cell(row=i, column=1, value=s)
    for j, e in enumerate(["Y","Z","AA","AB"], 2):  # E1..E4 columns located below
        pass
# compute column letters for E1..E4 and Section in Processes
pc = {c: get_column_letter(k) for k, c in enumerate(cols, 1)}
for i, s in enumerate(list("ABCDEFG"), 2):
    for j, e in enumerate(["E1","E2","E3","E4"], 2):
        ws.cell(row=i, column=j, value=f'=COUNTIFS(Processes!${pc["Section"]}$2:${pc["Section"]}${n},$A{i},Processes!${pc[e]}$2:${pc[e]}${n},"Applicable")')
    ws.cell(row=i, column=6, value=f'=COUNTIF(Processes!${pc["Section"]}$2:${pc["Section"]}${n},$A{i})')
ws.cell(row=9, column=1, value="Total")
for j in range(2, 7):
    L = get_column_letter(j); ws.cell(row=9, column=j, value=f"=SUM({L}2:{L}8)")
ws.freeze_panes = "A2"
styled(wb, "To_Be_Comparison", ["Section","Activity","Manual (reference)","Current commercial software (vendor-stated)","Our product (Hypothesis)","Room for differentiation (judgement)"], [list(t) for t in TOBE], wrap={"Manual (reference)","Current commercial software (vendor-stated)","Our product (Hypothesis)"})
styled(wb, "Evidence_Proof", ["Evidence source"] + PROVE + ["Notes"], [list(e) for e in EVS], wrap=set(PROVE) | {"Notes"})
ws = wb.create_sheet("Stats"); hdr(ws, 1, ["Metric","Value"])
stats = [("Process steps", f"=COUNTA(Processes!A2:A{n})"),
 ("Reference Process", f'=COUNTIF(Processes!{pc["Process Type"]}2:{pc["Process Type"]}{n},"Reference Process")'),
 ("Hypothetical Process", f'=COUNTIF(Processes!{pc["Process Type"]}2:{pc["Process Type"]}{n},"Hypothetical Process")'),
 ("Observed customer process", 0),
 ("Steps requiring human approval (starts 'Yes')", f'=COUNTIF(Processes!{pc["Human Approval Requirement"]}2:{pc["Human Approval Requirement"]}{n},"Yes*")'),
 ("Research Confidence High", f'=COUNTIF(Processes!{pc["Research Confidence"]}2:{pc["Research Confidence"]}{n},"High")'),
 ("Research Confidence Medium", f'=COUNTIF(Processes!{pc["Research Confidence"]}2:{pc["Research Confidence"]}{n},"Medium")'),
 ("Research Confidence Low", f'=COUNTIF(Processes!{pc["Research Confidence"]}2:{pc["Research Confidence"]}{n},"Low")'),
 ("Validation Pending", f'=COUNTIF(Processes!{pc["Validation Status"]}2:{pc["Validation Status"]}{n},"Pending")'),
 ("Manual Effort Unknown", f'=COUNTIF(Processes!{pc["Manual Effort"]}2:{pc["Manual Effort"]}{n},"Unknown*")')]
for i, (a, b) in enumerate(stats, 2):
    ws.cell(row=i, column=1, value=a); ws.cell(row=i, column=2, value=b)
ws.column_dimensions["A"].width = 48; ws.freeze_panes = "A2"
save_wb(wb, OUT + "Business_Process_Database.xlsx")
# --- Business_Rules
wb = Workbook(); readme(wb, "Business_Rules – AP rules (Phase 2A Task 3)", [
 "Rule types: Regulatory (ATO etc.), Policy (configurable per customer), Product rule (tentative – our design proposal), Third-party terms, Decision (sponsor).",
 "Regulatory rules summarise official ATO pages; they are not tax advice. Items marked 'Qualified Person Required' must be confirmed by a registered tax/BAS agent.",
 "Thresholds marked Unknown must be set per customer; no defaults were validated with customers.",
 "Source of truth: source_data/p2_rules.csv."])
styled(wb, "Rules", list(BR[0].keys()), BR, wrap={"Rule Statement","Parameters","Rule Name"})
ws = wb.create_sheet("Stats"); hdr(ws, 1, ["Rule Type","Count"]); m = len(BR) + 1
for i, t in enumerate(sorted({b["Rule Type"] for b in BR}), 2):
    ws.cell(row=i, column=1, value=t); ws.cell(row=i, column=2, value=f'=COUNTIF(Rules!D2:D{m},A{i})')
k = i + 1; ws.cell(row=k, column=1, value="Total"); ws.cell(row=k, column=2, value=f"=SUM(B2:B{i})")
ws.cell(row=k+1, column=1, value="Check: equals rule count"); ws.cell(row=k+1, column=2, value=f'=IF(B{k}=COUNTA(Rules!A2:A{m}),"OK","MISMATCH")')
ws.column_dimensions["A"].width = 40
save_wb(wb, OUT + "Business_Rules.xlsx")
# --- Exceptions
wb = Workbook(); readme(wb, "Exception_Scenarios – AP exceptions (Phase 2A Task 3)", [
 "All scenarios are Hypothetical (derived from reference processes and fraud/industry sources), not observed in customer data. Frequency Unknown.",
 "Ardent Partners 2025 (S0290, US-centric, Low credibility secondary) reports an average invoice exception rate of 22% vs 9% best-in-class – not validated for Australia.",
 "Source of truth: source_data/p2_exceptions.csv."])
styled(wb, "Exceptions", list(EX[0].keys()), EX, wrap={"Exception Scenario","Detection Signal","Reference Handling","Financial Risk","Evidence to Retain"})
ws = wb.create_sheet("Stats"); hdr(ws, 1, ["Escalation Role","Count"]); m = len(EX) + 1
for i, t in enumerate(sorted({e["Escalation Role"] for e in EX}), 2):
    ws.cell(row=i, column=1, value=t); ws.cell(row=i, column=2, value=f'=COUNTIF(Exceptions!H2:H{m},A{i})')
k = i + 1; ws.cell(row=k, column=1, value="Total"); ws.cell(row=k, column=2, value=f"=SUM(B2:B{i})")
ws.cell(row=k+1, column=1, value="Unlinked to any process"); ws.cell(row=k+1, column=2, value=f'=COUNTIF(Exceptions!C2:C{m},"")')
ws.column_dimensions["A"].width = 30
save_wb(wb, OUT + "Exception_Scenarios.xlsx")
for f in ["Business_Process_Database","Business_Rules","Exception_Scenarios"]:
    print(f, subprocess.run(["python3", RECALC, OUT + f + ".xlsx", "60"], capture_output=True, text=True).stdout.replace("\n"," ")[:160])
