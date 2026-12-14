"""Phase2_Progress.xlsx + Manual_Action_Required.xlsx (10_Project_Management) + Updated_Manual_Action_Required.xlsx (07).
Deliverable status is derived from file existence; task-level checks come from TASK_CHECKS."""
from p2_common import *
import subprocess, datetime
D = {
 "T1": ("Product strategy", ["00_Strategy/Product_Strategy_v1.0.md"]),
 "T2": ("First product selection", ["01_Product_Selection/First_Product_Selection_Matrix.xlsx"]),
 "T3": ("AP business process", ["02_Business_Process/AP_Process_Analysis.md","02_Business_Process/Bank_Reconciliation_Process_Analysis.md",
        "02_Business_Process/Business_Process_Database.xlsx","02_Business_Process/Business_Rules.xlsx","02_Business_Process/Exception_Scenarios.xlsx"]
        + [f"02_Business_Process/Process_Maps/{n}.svg" for n in ["01_AP_End_to_End_Process_Map","02_As_Is_Swimlane","03_To_Be_Swimlane","04_Invoice_Processing_Flow",
        "05_Approval_and_Control_Flow","06_Exception_Handling_Flow","07_Payment_Preparation_Flow","08_Post_Payment_Verification_Flow","09_Audit_Evidence_Flow"]]),
 "T4": ("Automation decisions", ["03_Automation/Automation_Decision_Matrix.xlsx","03_Automation/Agent_Autonomy_Boundary.md"]),
 "T5": ("Controls & verification", ["04_Controls/Financial_Control_Requirements.xlsx","04_Controls/Risk_Control_Matrix.xlsx","04_Controls/Independent_Verification_Requirements.md",
        "04_Controls/Evidence_Package_Requirements.md","04_Controls/Control_and_Verification_Test_Cases.xlsx"]),
 "T6": ("Open-source reuse for AP", ["05_Open_Source/MVP_Open_Source_Reuse_Map.xlsx","05_Open_Source/Open_Source_Feasibility_Report.md","05_Open_Source/Updated_Open_Source_Test_Results.xlsx"]),
 "T7": ("Customer discovery prep", ["06_Customer_Discovery/User_Interview_Guide.md","06_Customer_Discovery/User_Recruitment_Plan.md","06_Customer_Discovery/Interview_Tracker.xlsx",
        "06_Customer_Discovery/Interview_Record_Template.md","06_Customer_Discovery/Interview_Coding_Framework.xlsx","06_Customer_Discovery/Business_Hypothesis_Validation.xlsx",
        "06_Customer_Discovery/Interview_Templates.md","06_Customer_Discovery/Product_Concept_Validation.md"]),
 "T8": ("Competitor testing plan", ["07_Competitor_Testing/Commercial_Product_Testing_Plan.xlsx","07_Competitor_Testing/Competitor_Testing_Scripts.md","07_Competitor_Testing/Updated_Manual_Action_Required.xlsx"]),
 "T9": ("MVP candidates", ["08_MVP/AP_MVP_Proposal.md","08_MVP/Post_Payment_Verification_Proposal.md","08_MVP/MVP_Requirements_Matrix.xlsx","08_MVP/MVP_Scope_Comparison.xlsx",
        "08_MVP/Acceptance_Criteria.xlsx","08_MVP/User_Role_Permission_Matrix.xlsx","08_MVP/Concept_Prototypes/index.html"]),
 "T10": ("Business model", ["09_Business_Model/Business_Model_Options.md","09_Business_Model/Competitor_Pricing_Database.xlsx","09_Business_Model/Customer_ROI_Model.xlsx",
        "09_Business_Model/Preliminary_Unit_Economics.xlsx","09_Business_Model/Commercial_Risk_Register.xlsx"]),
 "PM": ("Project management", ["00_Strategy/Product_Vision_v1.md","00_Strategy/Ideal_Customer_Profile.md","00_Strategy/Business_Assumption_Register.xlsx",
        "10_Project_Management/Decision_Log.md","10_Project_Management/Outstanding_Questions.md","10_Project_Management/Executive_Summary.md"]),
}
CHECKS = ["Deliverables saved","Sources registered","Phase 1 linkage checked","Decisions/hypotheses recorded","Manual actions recorded","File & formula check"]
TASK_CHECKS = {  # task -> (checks status list, completed date, notes)
 "T1": (["Done"]*6, "2026-12-09", "Tags 证据/决策/假设; H-A1..H-A7"),
 "T2": (["Done"]*6, "2026-12-09", "AP 1st in all 5 weight sets; WTP Unknown for all"),
 "T3": (["Done"]*6, "2026-12-09", "34 steps (17 Reference/17 Hypothetical, 0 observed); 42 rules; 43 exceptions; 9 diagrams (.mmd+.svg); sources S0292–S0302"),
}
import json, os
extra = os.path.join(os.path.dirname(__file__), "p2_task_checks.json")
if os.path.exists(extra): TASK_CHECKS.update({k: tuple(v) for k, v in json.load(open(extra)).items()})
rows = []
for t, (name, files) in D.items():
    for f in files:
        rows.append({"Task": t, "Task Name": name, "Deliverable": f.split("/")[-1], "Path": f,
                     "Status": "Done" if os.path.exists(os.path.join(ROOT, f)) else "Not Started"})
wb = Workbook(); readme(wb, "Phase 2 Progress", [
 "Deliverables: Status derived automatically from file existence at build time (Done / Not Started).",
 "Task_Checks: per-task completion checks required by the Phase 2A brief (Done / Pending / Not Started / Not Applicable).",
 "Summary: formulas. Built by _build/p2_pm.py. Last build (UTC): " + datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%d %H:%M")])
plain_table(wb, "Deliverables", ["Task","Task Name","Deliverable","Path","Status"], rows, wrap={"Path"})
tc = []
for t, (name, _) in D.items():
    st, dt, nt = TASK_CHECKS.get(t, (["Not Started"]*6, "", ""))
    r = {"Task": t, "Task Name": name}; r.update(dict(zip(CHECKS, st))); r["Completed Date"] = dt; r["Notes"] = nt; tc.append(r)
plain_table(wb, "Task_Checks", ["Task","Task Name"] + CHECKS + ["Completed Date","Notes"], tc, wrap={"Notes"})
ws = wb.create_sheet("Summary"); hdr(ws, 1, ["Task","Deliverables","Done","% Done","All checks Done?"])
n = len(rows) + 1
for i, t in enumerate(D, 2):
    ws.cell(row=i, column=1, value=t)
    ws.cell(row=i, column=2, value=f'=COUNTIF(Deliverables!$A$2:$A${n},A{i})')
    ws.cell(row=i, column=3, value=f'=COUNTIFS(Deliverables!$A$2:$A${n},A{i},Deliverables!$E$2:$E${n},"Done")')
    c = ws.cell(row=i, column=4, value=f'=IF(B{i}=0,0,C{i}/B{i})'); c.number_format = "0%"
    rng = f'INDEX(Task_Checks!$C$2:$H${len(tc)+1},MATCH(A{i},Task_Checks!$A$2:$A${len(tc)+1},0),0)'
    ws.cell(row=i, column=5, value=f'=IF(COUNTIF({rng},"Done")+COUNTIF({rng},"Not Applicable")=6,"Yes","No")')
k = len(D) + 2; ws.cell(row=k, column=1, value="Total"); ws.cell(row=k, column=2, value=f"=SUM(B2:B{k-1})"); ws.cell(row=k, column=3, value=f"=SUM(C2:C{k-1})")
c = ws.cell(row=k, column=4, value=f"=IF(B{k}=0,0,C{k}/B{k})"); c.number_format = "0%"
ws.freeze_panes = "A2"
save_wb(wb, ROOT + "/10_Project_Management/Phase2_Progress.xlsx")
# Manual actions (shared register; Phase 2 rows MA017+)
MA = rd("manual_actions.csv")
for path, title in [(ROOT + "/10_Project_Management/Manual_Action_Required.xlsx", "Manual_Action_Required (Phase 1 + Phase 2)"),
                    (ROOT + "/07_Competitor_Testing/Updated_Manual_Action_Required.xlsx", "Updated_Manual_Action_Required (incl. Task 8 competitor testing actions)")]:
    if "07_" in path and not any(r["Action_ID"] >= "MA017" and "Task 8" in r.get("Notes","") for r in MA): continue
    wb = Workbook(); readme(wb, title, [
      "Actions the project sponsor (Bonnie) must do. Researcher never signs up, pays, submits identity, bypasses access controls or contacts customers.",
      "IDs are stable: MA001–MA016 from Phase 1; MA017+ added in Phase 2A. Status values: Open / In Progress / Done / Blocked / Not Applicable.",
      "Source of truth: Phase 1 source_data/manual_actions.csv."])
    plain_table(wb, "Actions", list(MA[0].keys()), MA, wrap={"Action_Required","Research_Purpose","Notes","Features_To_Test"})
    ws = wb.create_sheet("Summary"); hdr(ws, 1, ["Status","Count"]); m = len(MA) + 1
    for i, s in enumerate(["Open","In Progress","Done","Blocked","Not Applicable"], 2):
        ws.cell(row=i, column=1, value=s); ws.cell(row=i, column=2, value=f'=COUNTIF(Actions!J2:J{m},A{i})')
    ws.cell(row=7, column=1, value="Total"); ws.cell(row=7, column=2, value=f"=COUNTA(Actions!A2:A{m})")
    ws.cell(row=8, column=1, value="Phase 2 actions (MA017+)"); ws.cell(row=8, column=2, value=f'=COUNTIF(Actions!A2:A{m},">=MA017")')
    save_wb(wb, path)
for f in [ROOT + "/10_Project_Management/Phase2_Progress.xlsx", ROOT + "/10_Project_Management/Manual_Action_Required.xlsx"]:
    print(f.split("/")[-1], subprocess.run(["python3", RECALC, f, "60"], capture_output=True, text=True).stdout.replace("\n", " ")[:120])
