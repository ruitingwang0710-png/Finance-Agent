"""Phase 1.11 §3: Detailed_Commercial_vs_Open_Source.xlsx"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font
from r111_common import rd, L3, NAME, OUT, plain_table, hdr
from r111_pairs import DIMS, Q, PAIRS
from xlsxlib import BODY_FONT
EV = rd("feature_evidence.csv"); RM = {r["Feature_ID"]: r for r in rd("r111_reuse_map.csv")}
LV = {"E0": 0, "E1": 1, "E2": 2, "E3": 3, "E4": 4, "E5": 5}
UNK = "Unknown – not researched"
rows = []
for t in L3:
    fid = t["Feature_ID"]; rm = RM[fid]
    com = sorted([e for e in EV if e["Feature_ID"] == fid and e["Product_Type"] != "Open Source"], key=lambda e: -LV[e["Evidence_Level"]])
    c = com[0] if com else None
    f = lambda k: (c[k] if c and c[k] not in ("", "Unknown", "Not stated in source") else UNK)
    tested = rm["Test_Status"].startswith("Tested")
    rows.append({
        "Feature_ID": fid, "L3": t["Feature_L3"], "Commercial_Ref": rm["Best_Commercial_Reference"], "OSS_Ref": rm["Best_OSS_Candidate"],
        "Commercial_Implementation": (f'{c["Availability"]}: {c["Official_Claim"][:200]}' if c else UNK),
        "OSS_Implementation": (f'{rm["Code_Module"]}: {rm["What_The_Module_Provides"]}' if rm["Code_Module"] else rm["What_The_Module_Provides"]),
        "User_Flow": UNK + " (no hands-on access to commercial products)",
        "Maturity_Commercial": f("Maturity"), "Maturity_OSS": rm["Maintenance_Risk"],
        "Automation_Commercial": f("Automation_Level"), "AI_Involvement_Commercial": f("AI_Involvement"),
        "Accuracy_Stability": ("OSS: " + rm["Test_Status"]) if tested else "Unknown – no test on either side",
        "Exception_Handling": UNK, "Human_Review": UNK,
        "Enterprise_Integration_Commercial": f("Integration_Required"), "OSS_API": rm["Callable_API"],
        "UX": "Unknown – not tested", "Security_Controls": UNK, "Auditability": UNK,
        "Test_Evidence": f'Commercial: {c["Evidence_Level"] if c else "none"}; OSS: {rm["Test_Status"]}',
        "Comparable": ("No – commercial evidence E0-E2 vs OSS tested" if (c and tested) else
                       "No – one side has no evidence" if (bool(c) != bool(rm["Code_Module"])) or not c else
                       "Weak – both desk/code-level only"),
        "Gap_Closable_By_Secondary_Dev": rm["Secondary_Development"], "Dev_Complexity_Estimate": rm["Dev_Complexity_Estimate"],
        "Barriers": rm["Reuse_Type"],
    })
# fill exception/human-review/auditability from keywords in commercial claim where evidence exists (still vendor claims)
for r, t in zip(rows, L3):
    cl = r["Commercial_Implementation"].lower()
    if any(k in cl for k in ("approv", "human", "review", "sign-off")): r["Human_Review"] = "Commercial claims approval/review step (see Commercial_Implementation)"
    if any(k in cl for k in ("exception", "flag", "unmatched")): r["Exception_Handling"] = "Commercial claims exception routing (see Commercial_Implementation)"
    if any(k in cl for k in ("audit", "log", "trace", "tamper")): r["Auditability"] = "Commercial claims logging/traceability (see Commercial_Implementation)"

wb = Workbook(); ws = wb.active; ws.title = "README"
for i, n in enumerate([
 "Detailed Commercial vs Open Source — Phase 1.11",
 "Pairs_13_Dimensions: for each L1, the representative commercial product vs the best OSS candidate, on the 13 dimensions in the brief. Each cell states its evidence basis in brackets.",
 "Five_Questions: the five questions from the brief, answered per L1.",
 "Per_L3: one row per L3 (336). Cells are filled only from recorded evidence (feature_evidence.csv, Open_Source_Reuse_Map); everything else says Unknown.",
 "Important: no commercial product was hands-on tested (no trial/sandbox access without sign-up; see Manual_Action_Required). Commercial cells are vendor claims (E0-E2). OSS cells range from 'path located' to tested on synthetic data (E5). The two sides are therefore NOT comparable on accuracy, UX or user flow; this file does not score them.",
 "Representative choice: the commercial product with the most evidence for that L1 in our database, and the OSS project whose code covers the most L3 in that L1. It is a reference pair, not a market-leader judgement.",
 "Summary sheet counts how many Per_L3 cells are Unknown, by dimension (formulas).",
], 1):
    ws.cell(row=i, column=1, value=n).font = Font(name="Arial", bold=(i == 1), size=12 if i == 1 else 10)
ws.column_dimensions["A"].width = 160
prs = [dict([("L1", k), ("L1 name", NAME[k]["Feature_L1"]), ("Commercial representative", v["com"]), ("OSS representative", v["oss"])] +
            list(zip(DIMS, v["d"]))) for k, v in PAIRS.items()]
plain_table(wb, "Pairs_13_Dimensions", list(prs[0].keys()), prs, wrap=tuple(list(prs[0].keys())[1:]), widths={"L1": 6})
qs = [dict([("L1", k), ("L1 name", NAME[k]["Feature_L1"])] + list(zip(Q, v["q"]))) for k, v in PAIRS.items()]
plain_table(wb, "Five_Questions", list(qs[0].keys()), qs, wrap=tuple(list(qs[0].keys())[1:]), widths={"L1": 6})
cols = list(rows[0].keys())
plain_table(wb, "Per_L3", cols, rows, wrap=("Commercial_Implementation", "OSS_Implementation", "Gap_Closable_By_Secondary_Dev", "Barriers", "Maturity_OSS", "OSS_API", "Comparable"))
s = wb.create_sheet("Summary", 1)
hdr(s, 1, ["Per_L3 column", "Cells starting 'Unknown'", "Total rows", "% Unknown"])
from openpyxl.utils import get_column_letter
for i, c in enumerate([c for c in cols if c not in ("Feature_ID", "L3", "Commercial_Ref", "OSS_Ref", "Barriers", "Dev_Complexity_Estimate", "Gap_Closable_By_Secondary_Dev", "Comparable")], 2):
    L = get_column_letter(cols.index(c) + 1)
    s.cell(row=i, column=1, value=c)
    s.cell(row=i, column=2, value=f'=COUNTIF(Per_L3!{L}2:{L}337,"Unknown*")')
    s.cell(row=i, column=3, value="=COUNTA(Per_L3!A2:A337)")
    s.cell(row=i, column=4, value=f"=IF(C{i}=0,0,B{i}/C{i})").number_format = "0.0%"
n = i + 2
hdr(s, n, ["Comparable (Per_L3)", "Count"])
for j, pat in enumerate(["No – commercial*", "No – one side*", "Weak*"], n + 1):
    s.cell(row=j, column=1, value=pat.rstrip("*")); s.cell(row=j, column=2, value=f'=COUNTIF(Per_L3!U2:U337,"{pat}")')
for row in s.iter_rows():
    for c in row:
        if not c.font.bold: c.font = BODY_FONT
s.column_dimensions["A"].width = 34
assert cols.index("Comparable") == 20  # column U
p = os.path.join(OUT, "Detailed_Commercial_vs_Open_Source.xlsx"); wb.save(p); print(p)
