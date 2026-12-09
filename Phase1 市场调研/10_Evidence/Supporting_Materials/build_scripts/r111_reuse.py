"""Phase 1.11 §4: Open_Source_Reuse_Map.xlsx (one row per L3). Also writes source_data/r111_reuse_map.csv
which r111_detailed.py and r111_capability.py read."""
import os, csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from r111_common import rd, wr, L3, NAME, OUT, plain_table, hdr, SD
from r111_reuse_data import PROJ, M
from xlsxlib import BODY_FONT
SRC = "/workspace/src"
HEADS = {l.split()[0]: l.split()[1][:8] for l in open(os.path.join(SD, "clone_heads.txt")) if l.strip()}
HAVE_CLONES = os.path.isdir(SRC)
PREV = {r["Feature_ID"]: r["Path_Check"] for r in rd("r111_reuse_map.csv")} if os.path.exists(os.path.join(SD, "r111_reuse_map.csv")) else {}
EV = rd("feature_evidence.csv"); LA = {r["Project_ID"]: r for r in rd("license_assessment.csv")}
TC = {r["Test_ID"]: r["Feature_IDs"] for r in rd("test_cases.csv")}
TR = rd("test_results.csv")
REP = {"F01": "Rossum (now Coupa)", "F02": "Oracle NetSuite", "F03": "Tipalti", "F04": "HighRadius", "F05": "BlackLine",
       "F06": "Digits", "F07": "Workiva", "F08": "FloQast", "F09": "UiPath", "F10": "Drata", "F11": "MindBridge",
       "F12": "Traceseal", "F13": "UiPath / Microsoft Agent 365", "F14": "Microsoft Agent 365", "F15": "FloQast"}
LV = {"E0": 0, "E1": 1, "E2": 2, "E3": 3, "E4": 4, "E5": 5}

def reuse_type(pid):
    if not pid: return "D. No OSS candidate identified: commercial implementations are proprietary (design reference only)"
    lic = LA[pid]["Core_License"]
    if pid in ("OS041", "OS066"): return "A. Reusable source (MIT core); exclude ee/ commercial directories"
    if pid == "OS085": return "A. Reusable source (MIT); enterprise modules separate"
    if lic.startswith(("MIT", "Apache", "BSD")): return "A. Reusable source (permissive; keep notices)"
    if lic.startswith("LGPL"): return "B. Copyleft (LGPL-3.0): reuse by linking/as Odoo instance; modified library code must be shared. Enterprise modules proprietary"
    if lic.startswith("GPL"): return "B. Copyleft (GPL-3.0): run as separate service or reuse design; distributing derived code requires GPL"
    if lic.startswith("AGPL"): return "B. Strong copyleft (AGPL-3.0): network use of modified code requires source release; design reference or isolated service"
    return "C. Source-available / restricted: design reference only"

rows = []
for t in L3:
    fid = t["Feature_ID"]; l1 = fid[:3]
    # commercial reference = strongest commercial evidence for this L3
    com = [e for e in EV if e["Feature_ID"] == fid and e["Product_Type"] != "Open Source"]
    com.sort(key=lambda e: (-LV[e["Evidence_Level"]], e["Availability"] != "Native"))
    if com:
        c = com[0]; cref = f'{c["Product_Name"]} ({c["Product_ID"]})'
        cev = f'{c["Evidence_ID"]} {c["Evidence_Level"]} {c["Availability"]}: {c["Official_Claim"][:160]}'
        cother = "; ".join(sorted({f'{e["Product_Name"]}:{e["Availability"]}' for e in com[1:]}))[:300]
    else:
        cref = f"{REP[l1]} (L1 representative; no evidence for this L3)"; cev = "Unknown – not researched at L3"; cother = ""
    if l1 == "F15":
        pid, path, gives, dev, cx = "", "", "Product/commercial attribute (UX, pricing, fit); not reusable code", "Not applicable", "N/A"
    else:
        pid, path, gives, dev, cx = M[fid]
    p = PROJ.get(pid, {})
    if pid:
        full = os.path.join(SRC, p["clone"], path)
        head = HEADS.get(p["repo"], "?")
        if HAVE_CLONES:
            pcheck = f"Path present at {head}" if os.path.exists(full) else "PATH NOT FOUND"
        else:  # clones are not persistent; keep the result of the last verified run
            pcheck = PREV.get(fid, "Not re-checked (clones unavailable)")
    else:
        pcheck = "N/A"
    # tests and OSS evidence on this L3
    tests = [r["Run_ID"] + " " + r["Status"] for r in TR if r["Product_ID"] == pid and fid in TC.get(r["Test_ID"], "")]
    oev = [f'{e["Evidence_ID"]} {e["Evidence_Level"]}' for e in EV if e["Feature_ID"] == fid and e["Product_ID"] == pid]
    if tests: tstat = "Tested: " + ", ".join(tests)
    elif any(x.endswith(("E3", "E4", "E5")) for x in oev): tstat = "Code inspected (E3), not run"
    elif pid: tstat = "Module path located only; behaviour not tested"
    else: tstat = "N/A"
    lic = LA.get(pid, {})
    rows.append({
        "Feature_ID": fid, "L1": NAME[l1]["Feature_L1"], "L2": NAME[fid[:6]]["Feature_L2"], "L3": t["Feature_L3"],
        "Best_Commercial_Reference": cref, "Commercial_Evidence": cev, "Other_Commercial_Evidence": cother,
        "Best_OSS_Candidate": f'{p["name"]} ({pid})' if pid else "None identified",
        "Repo": p.get("repo", ""), "Code_Module": path, "Path_Check": pcheck,
        "What_The_Module_Provides": gives,
        "Callable_API": p.get("api", "N/A"), "Standalone_Component": p.get("standalone", "N/A"),
        "Requires_Whole_Project": p.get("whole", "N/A"), "Independent_Service": p.get("service", "N/A"),
        "License": lic.get("Core_License", "N/A"), "Commercial_Obligations": lic.get("Key_Obligations", "N/A"),
        "Reuse_Type": reuse_type(pid) if l1 != "F15" else "Not applicable",
        "Secondary_Development": dev, "Capability_Gap_vs_Commercial": gives if not pid else ("See secondary development; commercial depth " + ("documented" if com else "Unknown")),
        "Dev_Complexity_Estimate": cx, "Maintenance_Risk": p.get("maint", "N/A"),
        "Test_Status": tstat, "OSS_Evidence_IDs": "; ".join(oev),
        "Evidence_Source": (f'github.com/{p["repo"]}/{path}' if pid else "") + (f' | {com[0]["Evidence_URL"]}' if com else ""),
    })
assert not [r for r in rows if r["Path_Check"] == "PATH NOT FOUND"], [r["Feature_ID"] for r in rows if r["Path_Check"] == "PATH NOT FOUND"]
wr("r111_reuse_map.csv", rows)
cols = list(rows[0].keys())

wb = Workbook(); ws = wb.active; ws.title = "README"
notes = [
 "Open Source Reuse Map — Phase 1.11 (one row per L3 feature, 336 rows)",
 "Purpose: for each L3, the strongest commercial reference we have evidence for and the best open-source candidate found in the 89-project long list, with the specific code module.",
 "Path_Check: 'Path present at <commit>' = the file/folder exists in a shallow clone at that commit. It does NOT mean the behaviour works; see Test_Status.",
 "Test_Status: 'Tested' = run on synthetic data in Phase 1.6 (TR IDs); 'Code inspected (E3)' = read, not run; 'Module path located only' = path found, nothing read beyond layout.",
 "Reuse_Type distinguishes: A = legally reusable source (permissive), B = copyleft (reuse with obligations or as separate service), C = source-available/restricted (design reference only), D = no OSS candidate (commercial products are proprietary; only their publicly described design can be referenced, never their code or assets).",
 "Commercial products are never a source of code. 'Best_Commercial_Reference' is for product-design comparison only.",
 "Dev_Complexity_Estimate is the analyst's estimate (Low/Medium/High) from code layout and gap, not a measured effort.",
 "Licence data from License_Assessment (04_Open_Source_Projects). Licences are as of the inspected commit; re-check before any reuse (no legal advice).",
 "Rows for F15 (UX, pricing, fit) are commercial attributes and have no OSS mapping.",
 "Source: build_scripts/r111_reuse.py + r111_reuse_data.py; CSV copy at source_data/r111_reuse_map.csv.",
]
for i, n in enumerate(notes, 1):
    ws.cell(row=i, column=1, value=n).font = Font(name="Arial", bold=(i == 1), size=12 if i == 1 else 10)
ws.column_dimensions["A"].width = 150
# summary with formulas
s = wb.create_sheet("Summary")
hdr(s, 1, ["Reuse_Type (prefix)", "L3 count"])
for i, (lab, pat) in enumerate([("A. Reusable source", "A.*"), ("B. Copyleft", "B.*"), ("C. Restricted", "C.*"),
                                ("D. No OSS candidate", "D.*"), ("Not applicable (F15)", "Not applicable")], 2):
    s.cell(row=i, column=1, value=lab); s.cell(row=i, column=2, value=f'=COUNTIF(Reuse_Map!S:S,"{pat}")')
s.cell(row=7, column=1, value="Total"); s.cell(row=7, column=2, value="=SUM(B2:B6)")
hdr(s, 9, ["Test_Status (prefix)", "L3 count"])
for i, (lab, pat) in enumerate([("Test run (incl. Blocked)", "Tested*"), ("Code inspected (E3)", "Code inspected*"), ("Path located only", "Module path*"), ("N/A", "N/A")], 10):
    s.cell(row=i, column=1, value=lab); s.cell(row=i, column=2, value=f'=COUNTIF(Reuse_Map!X:X,"{pat}")')
hdr(s, 15, ["L1", "L3 total", "A reusable", "B copyleft", "D none", "Tested"])
l1s = sorted({r["Feature_ID"][:3] for r in rows})
for i, l in enumerate(l1s, 16):
    s.cell(row=i, column=1, value=l)
    s.cell(row=i, column=2, value=f'=COUNTIF(Reuse_Map!A:A,"{l}*")')
    for j, pat in enumerate(["A.*", "B.*", "D.*"], 3):
        s.cell(row=i, column=j, value=f'=COUNTIFS(Reuse_Map!A:A,"{l}*",Reuse_Map!S:S,"{pat}")')
    s.cell(row=i, column=6, value=f'=COUNTIFS(Reuse_Map!A:A,"{l}*",Reuse_Map!X:X,"Tested*")')
for row in s.iter_rows():
    for c in row:
        if c.font is None or not c.font.bold: c.font = BODY_FONT
s.column_dimensions["A"].width = 26
plain_table(wb, "Reuse_Map", cols, rows, wrap=("Commercial_Evidence", "What_The_Module_Provides", "Secondary_Development",
            "Commercial_Obligations", "Reuse_Type", "Capability_Gap_vs_Commercial", "Maintenance_Risk", "Callable_API"),
            widths={"L3": 34, "Feature_ID": 12, "Code_Module": 40, "Evidence_Source": 50})
proj_rows = [dict(Project_ID=k, Name=v["name"], Repo=v["repo"], Head=HEADS.get(v["repo"], ""), License=LA[k]["Core_License"],
                  SaaS_Risk=LA[k]["Risk_For_SaaS_Embedding"], Reuse_Type=reuse_type(k), Callable_API=v["api"],
                  Standalone=v["standalone"], Whole_Project=v["whole"], Independent_Service=v["service"], Maintenance=v["maint"],
                  L3_Mapped=sum(1 for r in rows if r["Best_OSS_Candidate"].endswith(f"({k})"))) for k, v in PROJ.items()]
plain_table(wb, "Projects", list(proj_rows[0].keys()), proj_rows, wrap=("Reuse_Type", "Callable_API", "Maintenance", "Whole_Project", "Independent_Service"))
p = os.path.join(OUT, "Open_Source_Reuse_Map.xlsx"); wb.save(p); print(p, len(rows))
