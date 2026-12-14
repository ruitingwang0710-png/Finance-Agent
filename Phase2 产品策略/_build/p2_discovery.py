from p2_common import *
from openpyxl.styles import PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
import subprocess
O = ROOT + "/06_Customer_Discovery/"
YEL = PatternFill("solid", fgColor="FFF2CC")
def dv(ws, rng, items):
    d = DataValidation(type="list", formula1='"' + ",".join(items) + '"', allow_blank=True); ws.add_data_validation(d); d.add(rng)
# ---- Tracker
SEG = ["Bookkeeper/BAS Agent","Accountant (firm)","AP Officer","Finance Manager","Financial Controller","Business Owner","Round 2 expert"]
TARGET = [3,2,1,2,1,2,0]
STAT = ["Not Contacted","Contacted","Scheduled","Completed","Declined","No Response","Cancelled"]
cols = ["Interview ID","Segment","Environment","Source Channel","Status","Contacted Date","Scheduled Date","Completed Date","Duration (min)","Accounting Software","Monthly Invoices","Consent (Recording/Notes only)","Record File","Coded (Y/N)","Signal (None/Interest/Buying Signal)","Notes"]
rows = [{"Interview ID": "EXAMPLE", "Segment": "Bookkeeper/BAS Agent", "Environment": "E4", "Source Channel": "Referral", "Status": "Completed", "Contacted Date": "2027-01-05", "Scheduled Date": "2027-01-12", "Completed Date": "2027-01-12", "Duration (min)": 25, "Accounting Software": "Xero", "Monthly Invoices": "50-500", "Consent (Recording/Notes only)": "Notes only", "Record File": "INT-xx_2027-01-12.md", "Coded (Y/N)": "Y", "Signal (None/Interest/Buying Signal)": "Interest", "Notes": "EXAMPLE ROW – format only, not a real interview. Delete before use."}]
rows += [{"Interview ID": f"INT-{i:02d}", "Status": "Not Contacted"} for i in range(1, 13)]
wb = Workbook(); readme(wb, "Interview_Tracker (Phase 2A Task 7)", [
 "Fill in by the project sponsor. Yellow cells are inputs. Row 'EXAMPLE' shows the format only – it is NOT a real interview and is excluded from counts.",
 "No interviews have been conducted as of 2026-12-09. All rows start as 'Not Contacted'.",
 "Do not enter names here; keep the name ↔ INT-ID mapping in a separate private file.",
 "Summary sheet counts by status and segment with formulas; targets come from User_Recruitment_Plan.md."])
ws = plain_table(wb, "Tracker", cols, rows, wrap={"Notes"})
for r in range(3, 15):
    for c in range(2, len(cols) + 1): ws.cell(row=r, column=c).fill = YEL
dv(ws, "B2:B200", SEG); dv(ws, "C2:C200", ["E1","E2","E3","E4"]); dv(ws, "E2:E200", STAT); dv(ws, "N2:N200", ["Y","N"]); dv(ws, "O2:O200", ["None","Interest","Buying Signal"])
s = wb.create_sheet("Summary"); hdr(s, 1, ["Status","Count (excl. EXAMPLE)"])
for i, st in enumerate(STAT, 2):
    s.cell(row=i, column=1, value=st); s.cell(row=i, column=2, value=f'=COUNTIFS(Tracker!$E$3:$E$200,A{i})')
hdr(s, 11, ["Segment","Target (round 1)","Completed","Gap"])
for i, (sg, t) in enumerate(zip(SEG, TARGET), 12):
    s.cell(row=i, column=1, value=sg); s.cell(row=i, column=2, value=t)
    s.cell(row=i, column=3, value=f'=COUNTIFS(Tracker!$B$3:$B$200,A{i},Tracker!$E$3:$E$200,"Completed")'); s.cell(row=i, column=4, value=f"=MAX(0,B{i}-C{i})")
k = 12 + len(SEG); s.cell(row=k, column=1, value="Total"); s.cell(row=k, column=2, value=f"=SUM(B12:B{k-1})"); s.cell(row=k, column=3, value=f"=SUM(C12:C{k-1})"); s.cell(row=k, column=4, value=f"=SUM(D12:D{k-1})")
hdr(s, k + 2, ["Environment","Completed"])
for j, e in enumerate(["E1","E2","E3","E4"], k + 3):
    s.cell(row=j, column=1, value=e); s.cell(row=j, column=2, value=f'=COUNTIFS(Tracker!$C$3:$C$200,A{j},Tracker!$E$3:$E$200,"Completed")')
s.cell(row=k + 8, column=1, value="Buying signals (completed)"); s.cell(row=k + 8, column=2, value='=COUNTIFS(Tracker!$O$3:$O$200,"Buying Signal",Tracker!$E$3:$E$200,"Completed")')
s.column_dimensions["A"].width = 30
save_wb(wb, O + "Interview_Tracker.xlsx")
# ---- Coding framework
CODES = [
("PROC-DEVIATION","Process","Actual step differs from reference process (missing/extra step)","—","Update Business_Process_Database (Reference→Observed)"),
("PAIN-ENTRY","Pain","Time/effort spent on invoice capture/data entry","H-A1","IQ-C1, IQ-B2"),
("PAIN-APPROVAL","Pain","Delays/friction in approval","H-A1","IQ-B6, IQ-C1"),
("PAIN-PAYMENT","Pain","Effort/risk in payment preparation/release","H-A1","IQ-B7"),
("PAIN-RECON","Pain","Effort in post-payment checking/bank rec","H-A1; H-A5","IQ-B8"),
("PAIN-RANK-TOP3","Pain","Respondent ranks AP among top-3 finance pains","H-A1","IQ-C5"),
("PAIN-RANK-LOW","Pain","Respondent says AP is NOT a top-3 pain","H-A1 (contradicts)","IQ-C5"),
("RISK-FRAUD-EXP","Risk","Experienced or attempted payment redirection/BEC/fake invoice","H-A2","IQ-C4, IQ-E4"),
("RISK-ERROR-LOSS","Risk","Duplicate/wrong payment or penalty with loss","H-A2","IQ-C4"),
("RISK-NOCONCERN","Risk","Fraud/error not a concern","H-A2 (contradicts)","IQ-E4"),
("CTRL-CALLBACK","Control","Uses call-back/out-of-band verification for bank changes","H-A2; H-A4","IQ-E4"),
("TOOL-XERO-NATIVE","Tools","Relies on Xero/MYOB native features (incl. JAX/Bill Protection/Iris)","H-A4","IQ-D2"),
("TOOL-3RDPARTY","Tools","Uses ApprovalMax/Dext/Hubdoc/Eftsure/Lightyear etc.","H-A4","IQ-D3"),
("GAP-AFTER-TOOLS","Tools","Manual work remaining despite tools","H-A4","IQ-D4"),
("SPEND-CURRENT","Commercial","States current spend on AP tools (amount)","H-A3","IQ-D1, IQ-F4"),
("WTP-CONDITION","Commercial","States concrete condition under which they'd pay","H-A3","IQ-F4"),
("WTP-CONTROL","Commercial","Values controls/evidence enough to pay (card 2/3 ranked 1st + condition)","H-A3","IQ-F1, IQ-F4"),
("WTP-TIME-ONLY","Commercial","Would only pay for time saving (card 1)","H-A3 (contradicts)","IQ-F1"),
("INTEREST-ONLY","Commercial","Expresses interest without payment condition","— (not WTP)","IQ-F1"),
("TRUST-NOAPPROVE","Trust","AI must not approve/pay","Boundary validation","IQ-E1, IQ-E2"),
("TRUST-AUTONOMY-OK","Trust","Willing to let automation act within limits","H-A3; boundary","IQ-E1"),
("VERIFY-NEED","Verification","Wants independent proof that actions/payments happened correctly","H-A3; H-A5","IQ-E3, IQ-E6"),
("VERIFY-NOTNEEDED","Verification","Sees no need for independent verification","H-A3 (contradicts)","IQ-E3"),
("BANK-EVIDENCE","Verification","Describes what bank statements/receipts show (destination account?)","H-A5","IQ-B8"),
("EVIDENCE-AUDIT","Evidence","Auditor/reviewer asks for AP evidence","H-A3","IQ-B9, IQ-E6"),
("CHANNEL-FIRM-BUY","Channel","Firm buys/recommends tools for clients","H-A6","IQ-F3"),
("CHANNEL-FIRM-NO","Channel","Firm does not influence client tool choice","H-A6 (contradicts)","IQ-F3"),
("MULTI-CLIENT","Channel","Multi-client handling pain/need","H-A6","IQ-A2"),
("REUSE-OTHER-PROC","Expansion","Wants same controls for other processes (expenses, payroll, close)","H-A7","IQ-F1 follow-up"),
("PILOT-YES","Commercial","Agrees to pilot or share de-identified data","H-A3; H-A6","IQ-F5"),
("LIABILITY","Trust","View on who is liable for automation errors","Risk register","IQ-E5"),
]
ccols = ["Code","Category","Definition","Linked Hypothesis","Typical Questions"]
wb = Workbook(); readme(wb, "Interview_Coding_Framework (Phase 2A Task 7)", [
 "Codes are applied to each interview record within 24h. One excerpt can carry several codes. Use exact quotes as evidence.",
 "Direction: Supports / Contradicts / Neutral relative to the linked hypothesis. Codes marked '(contradicts)' are contradictory by definition.",
 "INTEREST-ONLY must never be counted as willingness to pay.",
 "Coded excerpts are logged in Business_Hypothesis_Validation.xlsx → Coding_Log, which drives hypothesis counts."])
plain_table(wb, "Codes", ccols, [list(c) for c in CODES], wrap={"Definition"})
s = wb.create_sheet("Stats"); hdr(s, 1, ["Category","Codes"])
for i, c in enumerate(sorted({x[1] for x in CODES}), 2):
    s.cell(row=i, column=1, value=c); s.cell(row=i, column=2, value=f'=COUNTIF(Codes!B2:B{len(CODES)+1},A{i})')
save_wb(wb, O + "Interview_Coding_Framework.xlsx")
# ---- Hypothesis validation
H = [
("H-A1","AU firms and growth businesses rank AP among their top-3 finance pains","≥60% of round-1 respondents rank AP top-3 with a concrete recent example (hours or incident)","IQ-C1; IQ-C2; IQ-C5; IQ-A5","US cost benchmarks S0290 (desk, not AU)","None yet","Interview round 1; count PAIN-RANK-TOP3 vs PAIN-RANK-LOW"),
("H-A2","Payment fraud and misdirected payments are a buyer concern","Respondents report incidents/attempts or specific controls they run; concern stated unprompted (before Part F)","IQ-C4; IQ-E4; IQ-B4","AU redirection losses A$166.8m 2025 (S0289, vendor research)","None yet","Interview; count RISK-FRAUD-EXP, CTRL-CALLBACK vs RISK-NOCONCERN"),
("H-A3","Customers will pay for controls and evidence, not only for time saving","Card 2 or 3 ranked first AND a concrete payment condition / budget owner; current spend on controls tools","IQ-F1; IQ-F3; IQ-F4; IQ-E3; IQ-E6","Eftsure exists as paid AU product (market signal, not WTP for us)","None yet","Interview + later price test (Phase 2B); count WTP-CONTROL vs WTP-TIME-ONLY; INTEREST-ONLY excluded"),
("H-A4","Xero/MYOB native AI leaves sufficient room","Respondents describe manual work remaining after native features; competitor tests (Task 8) show gaps in post-payment verification/evidence","IQ-D2; IQ-D4; IQ-D5","Bill Protection beta (S0286); Xero Airwallex bill pay (S0302) moves Xero toward payments – narrows room","Xero moving into payments (S0302)","Task 8 competitor tests (MA) + interviews"),
("H-A5","Bank data can serve as independent verification source","Bank statements/receipts available to the product contain fields to prove payment and destination account","IQ-B8","Bank feed proves debit/amount/date (Task 3)","Statements usually lack destination account; ABA has no payee verification (S0300); CoP advisory (S0296)","MA017 (bank receipt fields); Q012/Q013 research"),
("H-A6","Accounting/bookkeeping firms are an effective channel","Firms say they choose/recommend tools for clients and would pilot across ≥2 clients","IQ-A2; IQ-F3; IQ-F5","63,742 registered tax/BAS practitioners (S0291); Xero partner ecosystem","None yet","Interviews with firms; count CHANNEL-FIRM-BUY vs CHANNEL-FIRM-NO"),
("H-A7","One control & verification layer can be reused for later processes","Same control types (DoA, SoD, evidence) requested for other processes; design reuse check in Phase 3","IQ-F1 follow-up","Architecture judgement (Task 5 rule types are process-agnostic)","None yet","Round-2 interviews + Phase 3 design review"),
]
hcols = ["Hypothesis ID","Hypothesis","Required Evidence","Interview Question","Supporting Evidence","Contradictory Evidence","Supporting Interviews (count)","Contradicting Interviews (count)","Validation Status","Confidence","Next Action"]
wb = Workbook(); readme(wb, "Business_Hypothesis_Validation (Phase 2A Task 7)", [
 "H-A1..H-A7 from Product_Strategy_v1.0 (kept per sponsor decision D017).",
 "Supporting/Contradictory Evidence columns hold DESK evidence only (no interviews done). Interview counts are formulas over Coding_Log.",
 "Validation Status values: Supported / Partially Supported / Contradicted / Insufficient Evidence / Pending. All are Pending until interviews are coded. Status is set by the sponsor after review – not automatically.",
 "Do not declare market demand validated from a small number of interviews; report 'n of N respondents'.",
 "Coding_Log: one row per coded excerpt (Interview ID, Code, Hypothesis, Direction, Quote). Example row is format-only and excluded (Interview ID = EXAMPLE)."])
hrows = []
for h in H:
    hrows.append({"Hypothesis ID": h[0], "Hypothesis": h[1], "Required Evidence": h[2], "Interview Question": h[3], "Supporting Evidence": h[4], "Contradictory Evidence": h[5],
                  "Supporting Interviews (count)": "", "Contradicting Interviews (count)": "", "Validation Status": "Pending", "Confidence": "Low (desk only)" if h[0] in ("H-A2","H-A5","H-A4") else "Unknown", "Next Action": h[6]})
ws = plain_table(wb, "Hypotheses", hcols, hrows, wrap={"Hypothesis","Required Evidence","Supporting Evidence","Contradictory Evidence","Next Action","Interview Question"})
for i in range(2, len(hrows) + 2):
    ws.cell(row=i, column=7, value=f'=COUNTIFS(Coding_Log!$C$3:$C$1000,"*"&A{i}&"*",Coding_Log!$D$3:$D$1000,"Supports")')
    ws.cell(row=i, column=8, value=f'=COUNTIFS(Coding_Log!$C$3:$C$1000,"*"&A{i}&"*",Coding_Log!$D$3:$D$1000,"Contradicts")')
dv(ws, "I2:I50", ["Supported","Partially Supported","Contradicted","Insufficient Evidence","Pending"])
log = plain_table(wb, "Coding_Log", ["Interview ID","Code","Hypothesis","Direction","Quote / Evidence","Fact/Opinion/Speculation"],
    [{"Interview ID": "EXAMPLE", "Code": "PAIN-RANK-TOP3", "Hypothesis": "H-A1", "Direction": "Supports", "Quote / Evidence": "EXAMPLE ONLY – not a real interview", "Fact/Opinion/Speculation": "Opinion"}], wrap={"Quote / Evidence"})
dv(log, "D2:D1000", ["Supports","Contradicts","Neutral"]); dv(log, "F2:F1000", ["Fact","Opinion","Speculation"])
qm = [{"Question ID": q, "Hypotheses": ";".join(h[0] for h in H if q in h[3])} for q in ["IQ-A2","IQ-A5","IQ-B4","IQ-B8","IQ-C1","IQ-C2","IQ-C4","IQ-C5","IQ-D2","IQ-D4","IQ-D5","IQ-E3","IQ-E4","IQ-E6","IQ-F1","IQ-F3","IQ-F4","IQ-F5"]]
plain_table(wb, "Question_Map", ["Question ID","Hypotheses"], qm)
s = wb.create_sheet("Stats"); hdr(s, 1, ["Validation Status","Hypotheses"])
for i, v in enumerate(["Supported","Partially Supported","Contradicted","Insufficient Evidence","Pending"], 2):
    s.cell(row=i, column=1, value=v); s.cell(row=i, column=2, value=f'=COUNTIF(Hypotheses!I2:I{len(hrows)+1},A{i})')
s.cell(row=7, column=1, value="Coded excerpts (excl. EXAMPLE)"); s.cell(row=7, column=2, value='=COUNTA(Coding_Log!A3:A1000)')
s.column_dimensions["A"].width = 32
save_wb(wb, O + "Business_Hypothesis_Validation.xlsx")
for f in ["Interview_Tracker","Interview_Coding_Framework","Business_Hypothesis_Validation"]:
    print(f, subprocess.run(["python3", RECALC, O + f + ".xlsx", "60"], capture_output=True, text=True).stdout.replace("\n"," ")[:110])
