from p2_common import *
import subprocess, re
O = ROOT + "/05_Open_Source/"
R = p2rd("oss_reuse.csv"); cols = list(R[0].keys())
wb = Workbook(); readme(wb, "MVP_Open_Source_Reuse_Map – AP Agent + post-payment verification (Phase 2A Task 6)", [
 "28 candidate functional requirements (RQ-01..RQ-28) for the AP scope only; not all 336 L3 features. Requirement IDs are reused by Task 9 user stories.",
 "Three separate questions per row: (1) does the code path exist (Exact Source Code Path, from Phase 1.11 path checks), (2) does it run and behave as needed (Verified/Unverified Capability, Test Status), (3) may it be used commercially (License, Commercial Usage Restriction, Legal Review Status). A 'yes' to one does not imply the others.",
 "Recommendation: ADOPT (use as is) / INTEGRATE (connect external service/API) / EXTEND (use + modify) / BUILD / BUY / DEFER / DROP. Recommendations are preliminary research judgements, not technology-stack decisions (Phase 4).",
 "Commit hashes are the clone HEADs recorded in Phase 1 (clone_heads.txt). Repository Version 'No release checked' means HEAD was used.",
 "Legal Review Status: Pending for all OSS rows (MA015). GPL-3.0 (ERPNext) rows are design reference only.",
 "Source: source_data/p2_oss_reuse.csv."])
plain_table(wb, "Reuse_Map", cols, R, wrap={"Functional Requirement","Verified Capability","Unverified Capability","Missing Capability","Commercial Usage Restriction","Required Modification","Integration Method","Exact Source Code Path","Best Commercial Reference","Alternative Candidate"})
n = len(R) + 1; L = {c: get_column_letter(i) for i, c in enumerate(cols, 1)}
ws = wb.create_sheet("Summary"); hdr(ws, 1, ["Recommendation","Count"])
for i, v in enumerate(["ADOPT","INTEGRATE","EXTEND","BUILD","BUY","DEFER","DROP"], 2):
    ws.cell(row=i, column=1, value=v); ws.cell(row=i, column=2, value=f'=COUNTIF(Reuse_Map!{L["Recommendation"]}2:{L["Recommendation"]}{n},A{i})')
ws.cell(row=9, column=1, value="Total"); ws.cell(row=9, column=2, value="=SUM(B2:B8)")
hdr(ws, 11, ["Test Status (prefix)","Count"])
for i, v in enumerate(["Tested","Code read","Design only","Not tested","Blocked"], 12):
    ws.cell(row=i, column=1, value=v); ws.cell(row=i, column=2, value=f'=COUNTIF(Reuse_Map!{L["Test Status"]}2:{L["Test Status"]}{n},A{i}&"*")')
hdr(ws, 18, ["License","Count"])
for i, v in enumerate(sorted({r["License"] for r in R}), 19):
    ws.cell(row=i, column=1, value=v); ws.cell(row=i, column=2, value=f'=COUNTIF(Reuse_Map!{L["License"]}2:{L["License"]}{n},A{i})')
ws.column_dimensions["A"].width = 28
save_wb(wb, O + "MVP_Open_Source_Reuse_Map.xlsx")
# Test results
TR = rd("test_results.csv"); TCD = {r["Test_ID"]: r for r in rd("test_cases.csv")}
AP_TC = {"TC001","TC002","TC003","TC004","TC005","TC007","TC008","TC009","TC010","TC011","TC012","TC015","TC017","TC018","TC019","TC020","TC021","TC022","TC023","TC026","TC027","TC028","TC029","TC030"}
rows = []
for r in TR:
    tcs = set(re.findall(r"TC\d{3}", r["Test_ID"]))
    if not tcs & AP_TC: continue
    d = {"Phase": "Phase 2A" if r["Run_ID"] >= "TR0033" else "Phase 1", **r, "Test_Name": "; ".join(TCD[t]["Test_Name"] for t in sorted(tcs) if t in TCD), "AP Relevance": "Direct" if tcs & {"TC026","TC027","TC028","TC029","TC004","TC007","TC008","TC010","TC011","TC012","TC021","TC022"} else "Supporting"}
    rows.append(d)
wb = Workbook(); readme(wb, "Updated_Open_Source_Test_Results – AP-relevant (Phase 2A Task 6)", [
 "Phase 1 runs relevant to AP (TR0001–TR0032 subset) plus Phase 2A runs TR0033–TR0037. All tests use synthetic data only.",
 "Status values: Pass / Partial / Fail / Blocked / Not Run. 'Pass' means the module behaved as expected on the synthetic cases – NOT that it meets production needs or may be used commercially.",
 "Case-level results for Phase 2A runs are in the *_Cases sheets; raw outputs in 05_Open_Source/test_artifacts/.",
 "R07 (OCR models) and R08 (LLM) remain Blocked: model hosts refused by egress proxy (TR0034), no LLM API key (MA013)."])
cols2 = ["Phase","Run_ID","Test_ID","Test_Name","Product_ID","Product_Name","Product_Version","Run_Date","Status","Actual_Result","Blocked_Reason","Evidence_Path","AP Relevance","Notes"]
plain_table(wb, "Results", cols2, rows, wrap={"Actual_Result","Notes","Test_Name","Blocked_Reason"})
A = ROOT + "/05_Open_Source/test_artifacts/"
bl = [l.strip().split("|")[1:] for l in open(A + "blnk_r09_results.txt") if l.startswith("RESULT")]
exp = {"R09-B01":"true","R09-B02":"false","R09-B03":"true","R09-B04":"false","R09-B05":"false (desired)","R09-B06":"false (desired)","R09-B07":"true","R09-B08":"false","R09-B09":"true (total only)","R09-B10":"false (desired)","R09-B11":"false (desired)","R09-B12":"Unit check"}
brow = [{"Case": c, "Scenario": s, "Matched": m, "Desired for AP": exp[c], "Assessment": ("OK" if exp[c].split()[0] == m else "Finding")} for c, s, m in bl]
plain_table(wb, "Blnk_Cases", ["Case","Scenario","Matched","Desired for AP","Assessment"], brow, wrap={"Scenario"})
orow = [dict(zip(["Case","Scenario","Outcome","Result"], [x.split("|")[0], x.split("|")[1], "|".join(x.split("|")[2:-1]), x.split("|")[-1]])) for x in open(A + "opa_ap/results.txt").read().split("\n") if x]
plain_table(wb, "OPA_Cases", ["Case","Scenario","Outcome","Result"], orow, wrap={"Scenario","Outcome"})
irow = [{"File":"SYN-INV-01","Scenario":"Compliant <$1,000 tax invoice","Result":"All 5 fields extracted"},{"File":"SYN-INV-02","Scenario":"≥$1,000 with buyer ABN","Result":"5 fields extracted; buyer ABN not in template (not extracted)"},
        {"File":"SYN-INV-03","Scenario":"Missing supplier ABN","Result":"4 fields; warning 'supplier_abn didn't match' – usable as missing-element signal"},{"File":"SYN-INV-04","Scenario":"Unknown layout","Result":"No template → no extraction"}]
plain_table(wb, "invoice2data_Cases", ["File","Scenario","Result"], irow, wrap={"Result"})
ws = wb.create_sheet("Summary"); hdr(ws, 1, ["Status","Runs"]); m = len(rows) + 1
for i, v in enumerate(["Pass","Partial","Fail","Blocked","Not Run","Not Tested"], 2):
    ws.cell(row=i, column=1, value=v); ws.cell(row=i, column=2, value=f'=COUNTIF(Results!I2:I{m},A{i})')
ws.cell(row=8, column=1, value="Total"); ws.cell(row=8, column=2, value="=SUM(B2:B7)")
ws.cell(row=9, column=1, value="Check = rows"); ws.cell(row=9, column=2, value=f'=IF(B8=COUNTA(Results!B2:B{m}),"OK","MISMATCH (other status values present)")')
ws.cell(row=10, column=1, value="Blnk findings"); ws.cell(row=10, column=2, value=f'=COUNTIF(Blnk_Cases!E2:E{len(brow)+1},"Finding")')
save_wb(wb, O + "Updated_Open_Source_Test_Results.xlsx")
for f in ["MVP_Open_Source_Reuse_Map","Updated_Open_Source_Test_Results"]:
    print(f, subprocess.run(["python3", RECALC, O + f + ".xlsx", "60"], capture_output=True, text=True).stdout.replace("\n"," ")[:110])
from openpyxl import load_workbook
for f in ["MVP_Open_Source_Reuse_Map","Updated_Open_Source_Test_Results"]:
    print([r for r in load_workbook(O+f+".xlsx", data_only=True)["Summary"].iter_rows(values_only=True) if r[0]])
