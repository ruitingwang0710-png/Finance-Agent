"""Phase 1.11 §5: Full_Product_Capability_Map.xlsx — all 336 L3 classified into 7 capability categories, with
long-term vision flags kept separate from MVP flags (MVP flags are given per positioning option, because the MVP depends on the option chosen)."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter
from r111_common import rd, L3, NAME, OUT, plain_table, hdr
from xlsxlib import BODY_FONT
EV = rd("feature_evidence.csv"); RM = {r["Feature_ID"]: r for r in rd("r111_reuse_map.csv")}
CATS = ["基础财务能力", "AI 辅助能力", "Agent 自主执行能力", "企业财务协作能力", "内控与风险管理能力", "审计与独立验证能力", "企业基础设施能力"]
def cat(fid):
    l1, l2 = fid[:3], fid[:6]
    over = {
      "F01.03.001": 1, "F01.03.002": 1, "F01.03.003": 1, "F01.03.004": 1, "F01.03.005": 1, "F01.04.005": 1, "F01.01.009": 1,
      "F01.02.005": 1, "F01.04.004": 3, "F01.04.002": 4, "F01.05.004": 2, "F01.05.002": 5,
      "F02.01.001": 1, "F02.01.003": 1, "F02.02.001": 2, "F02.02.005": 4, "F02.02.006": 5, "F02.02.007": 2,
      "F03.01.002": 4, "F03.01.003": 4, "F03.02.006": 4, "F03.02.007": 4, "F03.02.008": 4, "F03.03.004": 4,
      "F04.01.004": 1, "F04.02.001": 1, "F04.02.004": 1, "F04.02.005": 4, "F04.03.003": 4,
      "F05.02.004": 1, "F05.03.002": 3, "F05.03.004": 4, "F05.03.006": 5, "F05.02.007": 4,
      "F07.04.001": 1, "F07.04.003": 5, "F07.04.004": 5, "F07.04.002": 3,
      "F08.02.009": 2, "F08.03.002": 1, "F08.03.003": 5, "F08.03.004": 3, "F08.04.002": 5, "F08.04.001": 2, "F08.01.009": 1,
      "F09.03.002": 2, "F09.04.006": 5, "F09.04.007": 5, "F09.02.003": 5,
      "F13.04.004": 3, "F13.04.002": 3, "F13.04.005": 4, "F13.04.006": 4, "F14.01.004": 4, "F14.01.005": 5,
      "F15.01.005": 1}
    if fid in over: return CATS[over[fid]]
    if l1 in ("F02", "F03", "F04", "F05", "F07"): return CATS[0]
    if l1 == "F01": return CATS[0]
    if l1 == "F06": return CATS[1]
    if l1 == "F08": return CATS[3] if l2 in ("F08.01", "F08.03") else CATS[0]
    if l1 == "F09": return CATS[6] if l2 in ("F09.01", "F09.02") else CATS[2]
    if l1 == "F10": return CATS[4]
    if l1 in ("F11", "F12"): return CATS[5]
    if l1 == "F13": return CATS[2]
    if l1 == "F14": return CATS[6]
    if l1 == "F15": return CATS[3] if l2 == "F15.01" else CATS[6]
ATTR = {"F08.04.003", "F11.04.006", "F12.04.014", "F11.04.004"}  # classification/process attributes, not capabilities
COMMERCIAL = lambda f: f[:6] in ("F15.03", "F15.04") or f[:6] == "F15.02" and f.endswith("002")
CORE = set("""F10.01.001 F10.01.002 F10.01.004 F10.01.005 F10.02.003 F10.02.004 F10.02.005 F10.04.001 F10.04.002 F10.04.003 F10.04.004
F10.04.005 F10.04.006 F10.05.001 F10.05.002 F10.05.005 F10.05.006 F10.05.007 F11.01.004 F11.02.004 F11.03.004 F11.03.005 F11.03.006
F12.02.003 F12.02.004 F12.02.005 F12.02.006 F12.03.002 F12.03.004 F12.03.008 F12.04.001 F12.04.002 F12.04.003 F12.04.004 F12.04.005
F12.04.006 F12.04.007 F12.04.008 F12.04.009 F12.04.010 F12.04.011 F12.04.012 F12.04.013 F09.04.006 F09.04.007 F13.04.005 F13.04.006
F14.01.004""".split())
# MVP sets per positioning option (see Product_Positioning_Comparison_v2.xlsx). These are candidates, not decisions.
LOG = {"F12.01.001", "F12.01.002", "F12.01.003", "F12.01.004", "F12.01.005", "F12.01.006", "F12.01.007", "F12.01.008"}
CTRL = {"F10.01.001", "F10.01.002", "F10.01.004", "F10.01.005", "F10.02.004", "F10.02.003", "F10.04.001", "F10.04.003", "F10.04.006",
        "F10.05.002", "F10.05.003", "F10.05.005", "F10.05.007"}
VER = {"F12.02.001", "F12.02.003", "F12.02.004", "F12.02.005", "F12.03.004", "F12.03.005", "F12.04.001", "F12.04.003", "F12.04.004",
       "F12.04.008", "F12.04.012"}
RECON = {f["Feature_ID"] for f in L3 if f["Feature_ID"][:3] == "F05"} | {"F08.02.005", "F08.02.008", "F09.01.001", "F09.01.003", "F13.04.002"}
AGENT = {"F13.01.001", "F13.02.001", "F13.02.002", "F13.04.002", "F13.04.006", "F13.05.004", "F09.04.002", "F09.04.004", "F09.04.005"}
MVP = {
 "A 完整财务 Agent 平台": RECON | AGENT | LOG | {f["Feature_ID"] for f in L3 if f["Feature_ID"][:6] in ("F02.01", "F02.02", "F03.02", "F07.01", "F08.01")}
      | {"F01.01.001", "F01.01.002", "F01.03.001", "F01.03.002", "F01.03.003", "F01.04.002", "F01.04.004", "F01.05.003", "F04.01.001",
         "F04.02.001", "F04.02.002", "F06.02.001", "F09.01.001", "F09.01.002", "F14.01.001", "F14.01.003", "F10.01.001", "F10.01.002", "F10.01.003"},
 "B 以内控审计为核心的平台": RECON | AGENT | LOG | CTRL | (VER - {"F12.04.003"}) | {"F09.01.001", "F14.01.003"},
 "C 独立控制与验证层": CTRL | VER | LOG | {"F09.04.006", "F09.04.007", "F13.04.005", "F14.01.004", "F14.01.005", "F09.01.009"},
 "D 可定制内控平台": CTRL | {"F10.01.003", "F10.03.001", "F10.03.003", "F10.04.002", "F10.05.001", "F10.05.004", "F10.05.006",
      "F11.01.004", "F11.04.001", "F11.04.002", "F09.01.001"},
 "E 单流程 Agent（以对账为例）": RECON | AGENT | {"F12.01.001", "F12.01.002", "F12.01.005"},
}
rows = []
for t in L3:
    fid = t["Feature_ID"]; rm = RM[fid]
    ev = [e for e in EV if e["Feature_ID"] == fid]
    has_ev = bool(ev); tested = any(e["Evidence_Level"] in ("E4", "E5") for e in ev)
    cand = rm["Best_OSS_Candidate"] != "None identified"
    cx = rm["Dev_Complexity_Estimate"]; rt = rm["Reuse_Type"]
    if fid in ATTR or COMMERCIAL(fid) or rt == "Not applicable":
        approach, mature = "N/A (attribute, not a capability)" if fid in ATTR or rt == "Not applicable" and not COMMERCIAL(fid) else "N/A (commercial term)", "N/A"
    elif fid[:3] == "F14" and fid[:6] == "F14.05":
        approach, mature = "Process (certification)", "N/A"
    elif not cand:
        approach, mature = "Build", "No"
    elif rt.startswith("B"):
        approach, mature = "Integrate (copyleft: separate service or customer's ERP)", "Yes" if cx == "Low" else "Partial"
    elif cx == "Low":
        approach, mature = "Adopt", "Yes"
    else:
        approach, mature = "Extend", "Partial"
    lt = "N/A" if (fid in ATTR or COMMERCIAL(fid)) else "Yes"
    r = {"Feature_ID": fid, "L1": NAME[fid[:3]]["Feature_L1"], "L2": NAME[fid[:6]]["Feature_L2"], "L3": t["Feature_L3"],
         "Capability_Category": cat(fid), "Long_Term_Vision": lt,
         "Core_Differentiation": "Candidate (unvalidated)" if fid in CORE else "No",
         "Mature_OSS_Exists": mature, "Recommended_Approach": approach,
         "Adopt": "Yes" if approach == "Adopt" else "", "Integrate": "Yes" if approach.startswith("Integrate") else "",
         "Extend": "Yes" if approach == "Extend" else "", "Build": "Yes" if approach == "Build" else "",
         "OSS_Candidate": rm["Best_OSS_Candidate"], "Reuse_Type": rm["Reuse_Type"],
         "Evidence_Status": "Tested" if tested else ("Desk/code evidence" if has_ev else "No evidence"),
         "Needs_Further_Research": "Yes" if (lt == "Yes" and (not has_ev or (fid in CORE and not tested))) else "No"}
    for k, s in MVP.items(): r["MVP_if_" + k[0]] = "Yes" if fid in s else ""
    rows.append(r)
cols = list(rows[0].keys())
wb = Workbook(); ws = wb.active; ws.title = "README"
for i, n in enumerate([
 "Full Product Capability Map — Phase 1.11 (all 336 L3)",
 "Long-term scope and MVP are kept separate. Long_Term_Vision = Yes for every real capability, regardless of competition (per brief). Only classification attributes (e.g. F12.04.014 'V1-V7 level') and commercial terms (F15.02.002, F15.03, F15.04) are N/A.",
 "Core_Differentiation 'Candidate (unvalidated)': controls, independent verification and agent-governance items where Phase 1 found no product offering them with evidence AND the founder has domain depth. Willingness to pay is NOT validated (OP05 WTP Unknown).",
 "Mature_OSS_Exists / Recommended_Approach are derived from Open_Source_Reuse_Map: Adopt = permissive OSS, low complexity; Extend = permissive OSS, medium/high complexity; Integrate = copyleft OSS run as separate service or the customer's own ERP; Build = no OSS candidate; Process = certification work.",
 "MVP_if_A ... MVP_if_E: MVP candidate L3s under each positioning option in Product_Positioning_Comparison_v2.xlsx. They are illustrations for comparing scope, not a decision. Option E uses reconciliation as the example single process.",
 "Needs_Further_Research = Yes when there is no evidence for the L3, or it is a core-differentiation candidate with no test evidence.",
 "Summary sheet uses COUNTIFS on the Capability_Map sheet.",
], 1):
    ws.cell(row=i, column=1, value=n).font = Font(name="Arial", bold=(i == 1), size=12 if i == 1 else 10)
ws.column_dimensions["A"].width = 160
plain_table(wb, "Capability_Map", cols, rows, wrap=("Recommended_Approach", "Reuse_Type"), widths={"L3": 36, "Reuse_Type": 36})
s = wb.create_sheet("Summary", 1)
C = {c: get_column_letter(cols.index(c) + 1) for c in cols}
heads = ["Capability_Category", "L3 total", "Core diff. candidates", "Adopt", "Extend", "Integrate", "Build", "Needs research"] + ["MVP " + k[0] for k in MVP]
hdr(s, 1, heads)
rng = lambda c: f"Capability_Map!${C[c]}$2:${C[c]}$337"
for i, ccat in enumerate(CATS, 2):
    s.cell(row=i, column=1, value=ccat)
    s.cell(row=i, column=2, value=f'=COUNTIF({rng("Capability_Category")},A{i})')
    s.cell(row=i, column=3, value=f'=COUNTIFS({rng("Capability_Category")},A{i},{rng("Core_Differentiation")},"Candidate*")')
    for j, c in enumerate(["Adopt", "Extend", "Integrate", "Build"], 4):
        s.cell(row=i, column=j, value=f'=COUNTIFS({rng("Capability_Category")},A{i},{rng(c)},"Yes")')
    s.cell(row=i, column=8, value=f'=COUNTIFS({rng("Capability_Category")},A{i},{rng("Needs_Further_Research")},"Yes")')
    for j, k in enumerate(MVP, 9):
        s.cell(row=i, column=j, value=f'=COUNTIFS({rng("Capability_Category")},A{i},{rng("MVP_if_" + k[0])},"Yes")')
t = len(CATS) + 2
s.cell(row=t, column=1, value="Total")
for j in range(2, len(heads) + 1):
    L = get_column_letter(j); s.cell(row=t, column=j, value=f"=SUM({L}2:{L}{t-1})")
s.cell(row=t + 2, column=1, value="MVP options")
for i, k in enumerate(MVP, t + 3):
    s.cell(row=i, column=1, value=k)
for row in s.iter_rows():
    for c in row:
        if not c.font.bold: c.font = BODY_FONT
s.column_dimensions["A"].width = 30
p = os.path.join(OUT, "Full_Product_Capability_Map.xlsx"); wb.save(p); print(p)
