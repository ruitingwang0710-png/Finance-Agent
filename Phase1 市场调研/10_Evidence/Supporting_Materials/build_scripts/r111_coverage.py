"""1.11 §2: Research_Coverage_Matrix.xlsx (formula-based counts over a Coverage long table)."""
import collections, os
from openpyxl.formatting.rule import ColorScaleRule
from r111_common import *
from build_more import matrix_products
prods = matrix_products()
tests = rd("test_results.csv")
tested = collections.defaultdict(set)
tc_f = {}
for r in rd("test_cases.csv"):
    tc_f[r["Test_ID"]] = [f for f in r["Feature_IDs"].split(";") if f.startswith("F")]
for t in tests:
    if t["Status"] in ("Pass", "Partial", "Fail"):
        for f in tc_f.get(t["Test_ID"], []): tested[t["Product_ID"]].add(f)
best = {}
for e in EV:
    k = (e["Product_ID"], e["Feature_ID"]); lv = int(e["Evidence_Level"][1])
    a = e["Availability"]
    if k not in best or lv > best[k][1]: best[k] = (a, lv)
# long table: one row per product x L3 (43 x 336)
rows = []
for pid, pname, ptype in prods:
    for f in L3:
        fid = f["Feature_ID"]; b = best.get((pid, fid))
        if b is None: status = "Unknown (not researched)"
        elif b[0] == "Not Applicable": status = "Not Applicable"
        elif b[0] == "Unknown": status = "Unknown (source silent)"
        else: status = "Researched"
        rows.append([pid, pname, ptype, fid, fid[:3], status, b[0] if b else "No evidence", f"E{b[1]}" if b else "E0",
                     "Tested" if fid in tested[pid] else "Not Tested"])
wb = new_wb()
write_notes(wb, "README", [
    "Research Coverage Matrix (Phase 1.11 review). Generated from feature_evidence.csv, test_results.csv, feature_taxonomy.csv. Phase 1 originals unchanged.",
    "Coverage_Long: one row per shortlisted product (43) x L3 feature (336) = 14,448 rows. Status: Researched / Unknown (not researched) / Unknown (source silent) / Not Applicable.",
    "'Unknown (not researched)' means NO evidence row exists: it must never be read as 'feature absent'.",
    "Test_Status: Tested if a Pass/Partial/Fail run covers the feature (via Test_Cases Feature_IDs); otherwise Not Tested.",
    "All counts on By_Product, By_L1, By_Feature and Evidence_Reconciliation are COUNTIFS formulas over Coverage_Long or Evidence_Rows."])
cols = ["Product_ID", "Product_Name", "Product_Type", "Feature_ID", "L1", "Coverage_Status", "Best_Availability", "Max_Evidence_Level", "Test_Status"]
plain_table(wb, "Coverage_Long", cols, rows)
N = len(rows) + 1
R = lambda c: f"Coverage_Long!${c}$2:${c}${N}"
# By_Product
ws = wb.create_sheet("By_Product", 1)
hd = ["Product_ID", "Product", "Type", "Researched_L3", "Unknown_not_researched", "Unknown_source_silent", "Not_Applicable", "Tested_L3", "Not_Tested_L3", "Coverage_%", "Evidence_rows"]
hdr(ws, 1, hd)
for i, (pid, pn, pt) in enumerate(prods, 2):
    ws.cell(row=i, column=1, value=pid); ws.cell(row=i, column=2, value=pn); ws.cell(row=i, column=3, value=pt)
    for j, s in zip((4, 5, 6, 7), ("Researched", "Unknown (not researched)", "Unknown (source silent)", "Not Applicable")):
        ws.cell(row=i, column=j, value=f'=COUNTIFS({R("A")},$A{i},{R("F")},"{s}")')
    ws.cell(row=i, column=8, value=f'=COUNTIFS({R("A")},$A{i},{R("I")},"Tested")')
    ws.cell(row=i, column=9, value=f'=COUNTIFS({R("A")},$A{i},{R("I")},"Not Tested")')
    ws.cell(row=i, column=10, value=f"=D{i}/{len(L3)}").number_format = "0.0%"
    ws.cell(row=i, column=11, value=f'=COUNTIF(Evidence_Rows!$B$2:$B${len(EV)+1},$A{i})')
ws.column_dimensions["B"].width = 38; ws.freeze_panes = "C2"
ws.conditional_formatting.add(f"J2:J{len(prods)+1}", ColorScaleRule(start_type="num", start_value=0, start_color="F8696B", end_type="num", end_value=0.1, end_color="63BE7B"))
# By_L1 (distinct L3 coverage across all products)
fstat = collections.defaultdict(lambda: [0, 0, 0, 0, 0])  # rows, products, maxE, has_cp, has_os
for e in EV:
    s = fstat[e["Feature_ID"]]; s[0] += 1; s[2] = max(s[2], int(e["Evidence_Level"][1]))
pp = collections.defaultdict(set)
for e in EV: pp[e["Feature_ID"]].add(e["Product_ID"])
frows = []
for f in L3:
    fid = f["Feature_ID"]; s = fstat.get(fid, [0, 0, 0, 0, 0]); p = pp.get(fid, set())
    frows.append([fid, fid[:3], NAME[fid[:3]]["Feature_L1"], f["Feature_L3"], s[0], len(p),
                  sum(1 for x in p if x.startswith("CP")), sum(1 for x in p if x.startswith("OS")), f"E{s[2]}" if s[0] else "E0",
                  "Yes" if any(fid in tested[x] for x in tested) else "No", "Yes" if s[0] else "No"])
plain_table(wb, "By_Feature", ["Feature_ID", "L1", "Domain", "Feature_L3", "Evidence_rows", "Products_with_evidence", "Commercial_products", "OSS_projects", "Max_Evidence_Level", "Tested_any", "Any_evidence"], frows, wrap=("Feature_L3",))
ws = wb.create_sheet("By_L1", 2)
hdr(ws, 1, ["L1", "Domain", "L3_total", "L3_with_any_evidence", "L3_with_E2plus", "L3_tested", "L3_with_commercial_evidence", "L3_with_OSS_evidence", "Coverage_%"])
F = lambda c: f"By_Feature!${c}$2:${c}${len(L3)+1}"
l1s = [r for r in TAX if r["Level"] == "L1"]
for i, r in enumerate(l1s, 2):
    ws.cell(row=i, column=1, value=r["Feature_ID"]); ws.cell(row=i, column=2, value=r["Feature_L1"])
    ws.cell(row=i, column=3, value=f'=COUNTIF({F("B")},A{i})')
    ws.cell(row=i, column=4, value=f'=COUNTIFS({F("B")},A{i},{F("K")},"Yes")')
    ws.cell(row=i, column=5, value=f'=COUNTIFS({F("B")},A{i},{F("I")},"E2")+COUNTIFS({F("B")},A{i},{F("I")},"E3")+COUNTIFS({F("B")},A{i},{F("I")},"E4")+COUNTIFS({F("B")},A{i},{F("I")},"E5")')
    ws.cell(row=i, column=6, value=f'=COUNTIFS({F("B")},A{i},{F("J")},"Yes")')
    ws.cell(row=i, column=7, value=f'=COUNTIFS({F("B")},A{i},{F("G")},">0")')
    ws.cell(row=i, column=8, value=f'=COUNTIFS({F("B")},A{i},{F("H")},">0")')
    ws.cell(row=i, column=9, value=f"=D{i}/C{i}").number_format = "0.0%"
t = len(l1s) + 2
ws.cell(row=t, column=2, value="Total")
for c in "CDEFGH": ws[f"{c}{t}"] = f"=SUM({c}2:{c}{t-1})"
ws[f"I{t}"] = f"=D{t}/C{t}"; ws[f"I{t}"].number_format = "0.0%"
ws.column_dimensions["B"].width = 44
# Evidence reconciliation
plain_table(wb, "Evidence_Rows", ["Evidence_ID", "Product_ID", "Product_Type", "Feature_ID", "Availability", "Evidence_Level", "Test_ID", "Phase"],
            [[e["Evidence_ID"], e["Product_ID"], e["Product_Type"], e["Feature_ID"], e["Availability"], e["Evidence_Level"], e["Test_ID"],
              "Phase 1" if int(e["Evidence_ID"][2:]) <= 215 else "Phase 1.11"] for e in EV])
ws = wb.create_sheet("Evidence_Reconciliation", 3)
hdr(ws, 1, ["Evidence_Level", "Count (formula)", "Reported in Feature_Benchmark_Summary.md", "Match?", "Commercial rows", "Open-source rows"])
rep = {"E0": None, "E1": None, "E2": 32, "E3": 20, "E4": None, "E5": None}
EVN = len(EV) + 1
for i, lv in enumerate(["E0", "E1", "E2", "E3", "E4", "E5"], 2):
    ws.cell(row=i, column=1, value=lv)
    ws.cell(row=i, column=2, value=f'=COUNTIFS(Evidence_Rows!$F$2:$F${EVN},A{i},Evidence_Rows!$H$2:$H${EVN},"Phase 1")')
    ws.cell(row=i, column=5, value=f'=COUNTIFS(Evidence_Rows!$F$2:$F${EVN},A{i},Evidence_Rows!$C$2:$C${EVN},"<>Open Source",Evidence_Rows!$H$2:$H${EVN},"Phase 1")')
    ws.cell(row=i, column=6, value=f'=COUNTIFS(Evidence_Rows!$F$2:$F${EVN},A{i},Evidence_Rows!$C$2:$C${EVN},"Open Source",Evidence_Rows!$H$2:$H${EVN},"Phase 1")')
ws["C2"] = "E0-E1 combined: 129"; ws["C3"] = "(see E0)"; ws["C4"] = 32; ws["C5"] = 20; ws["C6"] = "E4-E5 combined: 34"; ws["C7"] = "(see E4)"
ws["D2"] = '=IF(B2+B3=129,"Yes","No")'; ws["D4"] = '=IF(B4=C4,"Yes","No")'; ws["D5"] = '=IF(B5=C5,"Yes","No")'; ws["D6"] = '=IF(B6+B7=34,"Yes","No")'
ws["A9"] = "Total"; ws["B9"] = "=SUM(B2:B7)"; ws["C9"] = 215; ws["D9"] = '=IF(B9=C9,"Yes","No")'; ws["E9"] = "=SUM(E2:E7)"; ws["F9"] = "=SUM(F2:F7)"
ws["A12"] = "Phase 1.11 additions (commercial docs, E1/E2)"; ws["B12"] = f'=COUNTIF(Evidence_Rows!$H$2:$H${EVN},"Phase 1.11")'
ws["A13"] = "Current total"; ws["B13"] = f"=COUNTA(Evidence_Rows!$A$2:$A${EVN})"
ws["A15"] = "Rows 2-9 reconcile the 215 Phase 1 rows only. Coverage sheets (By_Product, By_L1, Coverage_Long) use the current total incl. Phase 1.11 additions."
ws["A11"] = "Note: Executive_Summary.md (Phase 1) states 'E5 33, E3 20, E2 32, E1 127'. E0 (2) and E4 (1) were not listed separately there."
for c, w in zip("ABCDEF", (16, 16, 34, 10, 16, 16)): ws.column_dimensions[c].width = w
wb.save(os.path.join(OUT, "Research_Coverage_Matrix.xlsx")); print("ok", len(rows))
