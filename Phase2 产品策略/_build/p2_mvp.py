from p2_common import *
import subprocess, json
O = ROOT + "/08_MVP/"
US, AT = p2rd("user_stories.csv"), p2rd("acceptance_tests.csv")
R = json.load(open(SD + "/p2_roles.json"))
ucols = list(US[0].keys()); L = {c: get_column_letter(i) for i, c in enumerate(ucols, 1)}; n = len(US) + 1
MODS = ["M1 Invoice Inbox","M2 Document Intelligence","M3 Financial Processing","M4 Control Engine","M5 Approval Workspace","M6 Accounting Integration","M7 Payment Preparation","M8 Independent Verification","M9 Audit Evidence","M10 Dashboard","Cross-cutting"]
def stories_sheet(wb):
    return plain_table(wb, "User_Stories", ucols, US, wrap={"User Story","Business Value","Dependencies","Risks","Evidence Requirements","Open-source Candidate","Acceptance Criteria"})
# Requirements matrix
wb = Workbook(); readme(wb, "MVP_Requirements_Matrix – candidate AP MVP (Phase 2A Task 9)", [
 "40 candidate user stories (US-01..US-40) across the 10 candidate modules + cross-cutting. CANDIDATES ONLY – the MVP is not locked (requires sponsor confirmation).",
 "Priority = MoSCoW relative to MVP-Core. Necessity Type separates: Run (product cannot work without), Value (user value), Differentiation (core differentiation), Commercialisation (needed to sell), Defer.",
 "MVP-Lite / MVP-Core / MVP-Extended columns show scope membership (Y/N). Traceability: Requirement ID → MVP_Open_Source_Reuse_Map; Control ID → Risk_Control_Matrix; Process ID → Business_Process_Database; Acceptance Criteria → Acceptance_Criteria.xlsx.",
 "Validation Status Pending for all – no customer evidence yet. Research Confidence reflects desk evidence/tests only.",
 "Source: source_data/p2_user_stories.csv."])
stories_sheet(wb)
ws = wb.create_sheet("Module_Summary"); hdr(ws, 1, ["Module","Stories","MVP-Lite","MVP-Core","MVP-Extended","Must","Should","Could","Won't"])
for i, m in enumerate(MODS, 2):
    ws.cell(row=i, column=1, value=m)
    ws.cell(row=i, column=2, value=f'=COUNTIF(User_Stories!${L["Module"]}$2:${L["Module"]}${n},A{i})')
    for j, sc in enumerate(["MVP-Lite","MVP-Core","MVP-Extended"], 3):
        ws.cell(row=i, column=j, value=f'=COUNTIFS(User_Stories!${L["Module"]}$2:${L["Module"]}${n},$A{i},User_Stories!${L[sc]}$2:${L[sc]}${n},"Y")')
    for j, mo in enumerate(["Must","Should","Could","Won't"], 6):
        ws.cell(row=i, column=j, value=f'=COUNTIFS(User_Stories!${L["Module"]}$2:${L["Module"]}${n},$A{i},User_Stories!${L["Priority (MoSCoW, vs MVP-Core)"]}$2:${L["Priority (MoSCoW, vs MVP-Core)"]}${n},"{mo}")')
k = len(MODS) + 2; ws.cell(row=k, column=1, value="Total")
for j in range(2, 10):
    c = get_column_letter(j); ws.cell(row=k, column=j, value=f"=SUM({c}2:{c}{k-1})")
hdr(ws, k + 2, ["Necessity Type","Stories","in MVP-Core"])
for i, t in enumerate(["Run","Value","Differentiation","Commercialisation","Defer"], k + 3):
    ws.cell(row=i, column=1, value=t); ws.cell(row=i, column=2, value=f'=COUNTIF(User_Stories!${L["Necessity Type"]}$2:${L["Necessity Type"]}${n},A{i})')
    ws.cell(row=i, column=3, value=f'=COUNTIFS(User_Stories!${L["Necessity Type"]}$2:${L["Necessity Type"]}${n},A{i},User_Stories!${L["MVP-Core"]}$2:${L["MVP-Core"]}${n},"Y")')
ws.column_dimensions["A"].width = 30
save_wb(wb, O + "MVP_Requirements_Matrix.xlsx")
# Acceptance criteria
TYPES = ["Normal","Boundary","Exception","Permission","Data integrity","Recovery","Evidence"]
wb = Workbook(); readme(wb, "Acceptance_Criteria – Given/When/Then (Phase 2A Task 9)", [
 f"{len(AT)} acceptance tests (AT-001..AT-{len(AT):03d}) for the candidate stories. Status: Not Run (no product exists). Synthetic data only when executed.",
 "Coverage sheet shows, per story, which test types exist (formula counts). Stories without tests are marked 'To define (Phase 3)' in the requirements matrix.",
 "AT-024 reproduces the brief's example (invoice above staff authority; agent cannot approve)."])
plain_table(wb, "Acceptance_Tests", list(AT[0].keys()), AT, wrap={"Given","When","Then"})
ws = wb.create_sheet("Coverage"); hdr(ws, 1, ["User Story ID","MVP-Core"] + TYPES + ["Total"]); m = len(AT) + 1
core = [u for u in US if u["MVP-Core"] == "Y"]
for i, u in enumerate(core, 2):
    ws.cell(row=i, column=1, value=u["User Story ID"]); ws.cell(row=i, column=2, value="Y")
    for j, t in enumerate(TYPES, 3):
        ws.cell(row=i, column=j, value=f'=COUNTIFS(Acceptance_Tests!$B$2:$B${m},$A{i},Acceptance_Tests!$C$2:$C${m},"{t}")')
    ws.cell(row=i, column=len(TYPES) + 3, value=f"=SUM(C{i}:{get_column_letter(len(TYPES)+2)}{i})")
k = len(core) + 2; ws.cell(row=k, column=1, value="Core stories without any AT"); ws.cell(row=k, column=len(TYPES)+3, value=f'=COUNTIF({get_column_letter(len(TYPES)+3)}2:{get_column_letter(len(TYPES)+3)}{k-1},0)')
ws.cell(row=k+1, column=1, value="Total ATs"); ws.cell(row=k+1, column=len(TYPES)+3, value=f"=COUNTA(Acceptance_Tests!A2:A{m})")
save_wb(wb, O + "Acceptance_Criteria.xlsx")
# Roles
wb = Workbook(); readme(wb, "User_Role_Permission_Matrix (Phase 2A Task 9.2)", [
 "9 human roles from the brief + the AI Agent as a system actor (so its limits are explicit). Candidate design – Pending validation.",
 "Permission values: Allow / Deny / Conditional (with condition). 'Execute bank payment' is outside the product in v1 for every role (D016).",
 "Checks sheet verifies hard boundaries with formulas (e.g. AI Agent can never approve)."])
plain_table(wb, "Roles", ["Role","Responsibilities","Data Access Scope","Operation Permissions","Approval Authority","Control Configuration","Evidence Access","Prohibited Actions"], [list(r) for r in R["ROLES"]], wrap={"Responsibilities","Data Access Scope","Operation Permissions","Approval Authority","Control Configuration","Evidence Access","Prohibited Actions"})
prow = [dict(Role=k, **dict(zip(R["ACTIONS"], v))) for k, v in R["PM"].items()]
plain_table(wb, "Permission_Matrix", ["Role"] + R["ACTIONS"], prow, wrap=set(R["ACTIONS"]))
ws = wb.create_sheet("Checks"); hdr(ws, 1, ["Check","Result"]); pn = len(prow) + 1
A = {a: get_column_letter(i) for i, a in enumerate(["Role"] + R["ACTIONS"], 1)}
chk = [("AI Agent cannot approve bills", f'=IF(LEFT(INDEX(Permission_Matrix!{A["Approve bill"]}2:{A["Approve bill"]}{pn},MATCH("AI Agent (system actor)",Permission_Matrix!A2:A{pn},0)),4)="Deny","OK","FAIL")'),
       ("AI Agent cannot approve bank changes", f'=IF(LEFT(INDEX(Permission_Matrix!{A["Approve supplier/bank change"]}2:{A["Approve supplier/bank change"]}{pn},MATCH("AI Agent (system actor)",Permission_Matrix!A2:A{pn},0)),4)="Deny","OK","FAIL")'),
       ("No role executes bank payments in product", f'=IF(COUNTIF(Permission_Matrix!{A["Execute bank payment"]}2:{A["Execute bank payment"]}{pn},"Deny*")={len(prow)},"OK","FAIL")'),
       ("Administrator cannot approve bills", f'=IF(LEFT(INDEX(Permission_Matrix!{A["Approve bill"]}2:{A["Approve bill"]}{pn},MATCH("Administrator",Permission_Matrix!A2:A{pn},0)),4)="Deny","OK","FAIL")'),
       ("Auditor read-only (no create/edit)", f'=IF(LEFT(INDEX(Permission_Matrix!{A["Create/edit draft bill"]}2:{A["Create/edit draft bill"]}{pn},MATCH("Auditor",Permission_Matrix!A2:A{pn},0)),4)="Deny","OK","FAIL")')]
for i, (a, b) in enumerate(chk, 2): ws.cell(row=i, column=1, value=a); ws.cell(row=i, column=2, value=b)
ws.column_dimensions["A"].width = 44
save_wb(wb, O + "User_Role_Permission_Matrix.xlsx")
# Scope comparison
DIM = [
("User value","Controlled capture→draft bill loop with basic controls and V5 bill verification; saves keying, prevents duplicates/bank-change fraud","+ approval workspace, V6 authorisation verification, evidence package, SoD, coding suggestions → full 'controlled + verified' story","+ payment file, bank matching & post-payment payee verification, PO matching, multi-client dashboard → end-to-end AP for firms"),
("Integration complexity","Xero (draft bills, contacts, accounts) + ABR + email","+ Xero read-only verifier credential; approval sync","+ bank feed via Xero; ABA formats; PO/receipt source; many tenants (rate limits)"),
("Development complexity","Medium (extraction is main unknown)","Medium–High (policy gateway, verifier, evidence)","High (matching guard rails, payee evidence, multi-tenant)"),
("Open-source reuse","invoice2data (EXTEND), OPA (ADOPT), Temporal optional","+ in-toto (INTEGRATE), OTel","+ Blnk design (EXTEND), Rekor (DEFER)"),
("Data requirements","Synthetic invoices; Xero Demo Company; real pilot invoices only with consent","+ approval/DoA data from pilot customers","+ bank feed/receipt samples (MA017), PO/receipts, multi-client pilot data"),
("Testing requirements","Extraction accuracy (Blocked: MA013/MA014), CT/AT for Lite stories","+ V5/V6 test suite (CVT-35..46), permission tests","+ bank matching false-positive tests (TR0036 findings), payee-evidence tests"),
("Customer pilot feasibility","High for E1/E2 single entity; low risk (draft only)","Medium – needs approver adoption","Lower – needs firm with many clients + bank evidence access"),
("Commercial validation ability","Tests 'automation + basic control' WTP (Card 1+2)","Tests H-A3 directly (controls + evidence WTP, Card 2+3)","Tests H-A6 (firm channel) and H-A5 (bank evidence)"),
("Relation to long-term vision (E→B→A, C built in)","E with minimal C (V5 only)","E with full C core (V5+V6+evidence) – closest to D010 decision","E + early B (multi-client, more processes' foundations)"),
]
wb = Workbook(); readme(wb, "MVP_Scope_Comparison – MVP-Lite vs MVP-Core vs MVP-Extended (Phase 2A Task 9.8)", [
 "Three candidate scopes; NOT a decision. Story counts are formulas over the User_Stories sheet (copy of MVP_Requirements_Matrix).",
 "Qualitative dimensions are research judgements (Hypothesis). No scope is recommended as final until interviews (MA012) and competitor tests (MA020–MA026) are done."])
stories_sheet(wb)
ws = wb.create_sheet("Comparison"); hdr(ws, 1, ["Dimension","MVP-Lite","MVP-Core","MVP-Extended"])
ws.cell(row=2, column=1, value="Function count (user stories)")
for j, sc in enumerate(["MVP-Lite","MVP-Core","MVP-Extended"], 2):
    ws.cell(row=2, column=j, value=f'=COUNTIF(User_Stories!${L[sc]}$2:${L[sc]}${n},"Y")')
ws.cell(row=3, column=1, value="…of which Differentiation stories")
for j, sc in enumerate(["MVP-Lite","MVP-Core","MVP-Extended"], 2):
    ws.cell(row=3, column=j, value=f'=COUNTIFS(User_Stories!${L[sc]}$2:${L[sc]}${n},"Y",User_Stories!${L["Necessity Type"]}$2:${L["Necessity Type"]}${n},"Differentiation")')
ws.cell(row=4, column=1, value="…of which High complexity")
for j, sc in enumerate(["MVP-Lite","MVP-Core","MVP-Extended"], 2):
    ws.cell(row=4, column=j, value=f'=COUNTIFS(User_Stories!${L[sc]}$2:${L[sc]}${n},"Y",User_Stories!${L["Development Complexity"]}$2:${L["Development Complexity"]}${n},"High")')
ws.cell(row=5, column=1, value="Modules touched")
for j, sc in enumerate(["MVP-Lite","MVP-Core","MVP-Extended"], 2):
    ws.cell(row=5, column=j, value=f'=SUMPRODUCT((COUNTIFS(User_Stories!${L["Module"]}$2:${L["Module"]}${n},Modules!$A$2:$A${len(MODS)+1},User_Stories!${L[sc]}$2:${L[sc]}${n},"Y")>0)*1)')
for i, d in enumerate(DIM, 6):
    for j, v in enumerate(d, 1):
        c = ws.cell(row=i, column=j, value=v); c.alignment = Alignment(wrap_text=True, vertical="top"); c.font = BODY_FONT
for c, w in zip("ABCD", [30, 48, 48, 48]): ws.column_dimensions[c].width = w
ws.freeze_panes = "B2"
mws = wb.create_sheet("Modules"); mws["A1"] = "Module"
for i, m in enumerate(MODS, 2): mws.cell(row=i, column=1, value=m)
save_wb(wb, O + "MVP_Scope_Comparison.xlsx")
for f in ["MVP_Requirements_Matrix","Acceptance_Criteria","User_Role_Permission_Matrix","MVP_Scope_Comparison"]:
    print(f, subprocess.run(["python3", RECALC, O + f + ".xlsx", "60"], capture_output=True, text=True).stdout.replace("\n"," ")[:110])
from openpyxl import load_workbook
print([r for r in load_workbook(O+"MVP_Scope_Comparison.xlsx", data_only=True)["Comparison"].iter_rows(min_row=1, max_row=5, values_only=True)])
print([r for r in load_workbook(O+"User_Role_Permission_Matrix.xlsx", data_only=True)["Checks"].iter_rows(values_only=True)])
ws = load_workbook(O+"Acceptance_Criteria.xlsx", data_only=True)["Coverage"]
print([r for r in ws.iter_rows(values_only=True) if r[0] and (r[-1] == 0 or "Total" in str(r[0]) or "without" in str(r[0]))])
