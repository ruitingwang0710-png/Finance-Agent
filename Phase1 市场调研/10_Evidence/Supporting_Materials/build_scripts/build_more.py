"""Builders for taxonomy, testing, evidence, matrices, user research, opportunities, BAI (Phases 1.3+)."""
import os
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule, ColorScaleRule
from schemas import TABLES, ENUMS
from xlsxlib import new_wb, add_lists_sheet, write_table, write_dictionary, write_notes, HDR_FONT, HDR_FILL, BODY_FONT, BORDER
from build_all import csvrows, summary_sheet, P


def build_taxonomy():
    rows = csvrows("feature_taxonomy.csv")
    if not rows:
        return
    wb = new_wb(); refs = add_lists_sheet(wb)
    write_notes(wb, "README", [
        "Financial Agent Feature Taxonomy v1.0 (generated from source_data/feature_taxonomy.csv)",
        "ID format: F## (L1) / F##.## (L2) / F##.##.### (L3). IDs are frozen: never renumber; append new features with Added_Version/Added_Reason/Added_Source.",
        "Priority_Domain=Yes marks the brief's focus domains (F08 close, F09 cross-system, F10 controls, F11 continuous audit, F12 independent verification).",
        "F12 definitions carry the V1–V7 verification ladder level (Research_Protocol §6).",
        "Feature_Definitions.md gives the narrative definitions and assessment rules per domain."])
    write_table(wb, "Taxonomy", TABLES["Feature_Taxonomy"], rows, refs)
    ws = wb.create_sheet("Summary")
    n = len(rows) + 1
    heads = ["Feature_ID", "Domain", "L2_count", "L3_count", "Priority", "L3_with_test"]
    for j, h in enumerate(heads, 1):
        c = ws.cell(row=1, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL
    l1 = [r for r in rows if r["Level"] == "L1"]
    for i, r in enumerate(l1, 2):
        ws.cell(row=i, column=1, value=r["Feature_ID"]); ws.cell(row=i, column=2, value=r["Feature_L1"])
        ws.cell(row=i, column=3, value=f'=COUNTIFS(Taxonomy!$B$2:$B${n},"L2",Taxonomy!$C$2:$C${n},A{i})')
        ws.cell(row=i, column=4, value=f'=COUNTIFS(Taxonomy!$B$2:$B${n},"L3",Taxonomy!$A$2:$A${n},A{i}&".*")')
        ws.cell(row=i, column=5, value=r["Priority_Domain"])
        ws.cell(row=i, column=6, value=f'=COUNTIFS(Taxonomy!$B$2:$B${n},"L3",Taxonomy!$A$2:$A${n},A{i}&".*",Taxonomy!$K$2:$K${n},"<>None")')
    t = len(l1) + 2
    ws.cell(row=t, column=2, value="Total")
    for cl in "CDF":
        ws[f"{cl}{t}"] = f"=SUM({cl}2:{cl}{t-1})"
    ws.column_dimensions["B"].width = 50
    ws.freeze_panes = "A2"
    log = wb.create_sheet("Change_Log")
    for j, h in enumerate(["Version", "Date", "Change", "Feature_IDs", "Reason", "Source"], 1):
        c = log.cell(row=1, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL
    log.append(["v1.0", "2026-12-09", "Initial taxonomy: 15 L1 / 60 L2 / 336 L3", "All",
                "Brief framework + 16 researcher additions (Added_Reason starts 'Added during taxonomy v1.0')", "Phase 1 brief; Market_Landscape research"])
    for c in "ABCDEF":
        log.column_dimensions[c].width = 30
    wb.save(P("02_Feature_Taxonomy", "Feature_Taxonomy.xlsx"))


def build_testing():
    tc, tr = csvrows("test_cases.csv"), csvrows("test_results.csv")
    if not tc:
        return
    wb = new_wb(); refs = add_lists_sheet(wb)
    write_notes(wb, "README", [
        "Test cases TC001-TC025 (generated from source_data/test_cases.csv by build_more.build_testing).",
        "All inputs are fictional synthetic data in 06_Product_Testing/Synthetic_Test_Data/ (company: Aurora Quill Trading, seed 20261209).",
        "Feature_IDs come from Feature_Taxonomy Related_Test_IDs. Results are in Test_Results.xlsx."])
    write_table(wb, "Test_Cases", TABLES["Test_Cases"], tc, refs, min_rows=100)
    write_dictionary(wb, {"Test_Cases": TABLES["Test_Cases"]})
    wb.save(P("06_Product_Testing", "Test_Cases.xlsx"))
    wb = new_wb(); refs = add_lists_sheet(wb)
    write_notes(wb, "README", [
        "Test results (generated from source_data/test_results.csv). One row per test run (Run_ID TR####).",
        "Status: Pass / Partial / Fail / Blocked / Not Tested. Only runs with a log under Execution_Logs/ have Pass/Partial/Fail.",
        "Blocked = could not run for an external reason (network, account, payment, API key); Not Tested = time-boxed out of Phase 1.",
        "Commercial products: hands-on blocked by signup/demo requirements (Manual_Action_Required.xlsx). Their evidence is desk research (E1/E2).",
        "'Pass' means the tool produced the expected decision on synthetic data with the custom policy/layout/script written for the test; it is not a product-readiness verdict."])
    write_table(wb, "Test_Results", TABLES["Test_Results"], tr, refs, min_rows=200)
    summary_sheet(wb, "Summary_by_Test", "Test_Results", tr, "Test_ID", [("Status", ENUMS["Test_Status"])])
    summary_sheet(wb, "Summary_by_Product", "Test_Results", tr, "Product_Name", [("Status", ENUMS["Test_Status"])])
    write_dictionary(wb, {"Test_Results": TABLES["Test_Results"]})
    wb.save(P("06_Product_Testing", "Test_Results.xlsx"))


AV_ORDER = ["Native", "Configurable", "Integration", "Custom Development", "Partial", "Not Supported", "Unknown", "Not Applicable"]
AV_FILL = {"Native": "63BE7B", "Configurable": "A9D08E", "Integration": "9BC2E6", "Custom Development": "FFE699",
           "Partial": "F4B183", "Not Supported": "FF7C80", "Unknown": "D9D9D9", "Not Applicable": "F2F2F2"}


def matrix_products():
    cp = [r for r in csvrows("commercial_products.csv") if r["Research_Status"] in ("Shortlisted", "Desk Research Done", "Hands-on Done")]
    op = [r for r in csvrows("open_source_projects.csv") if r["Research_Status"] in ("Shortlisted", "Desk Research Done", "Hands-on Done")]
    return [(r["Product_ID"], r["Product_Name"], "Commercial") for r in cp] + [(r["Project_ID"], r["Project_Name"], "Open Source") for r in op]


def build_evidence():
    ev = csvrows("feature_evidence.csv")
    if not ev:
        return
    wb = new_wb(); refs = add_lists_sheet(wb)
    write_notes(wb, "README", [
        "Feature Evidence Database (long table: one row = one product x one L3 feature x one source). Generated from source_data/feature_evidence.csv.",
        "Evidence_Level: E0 none / E1 marketing / E2 official docs or API docs / E3 source code / E4 deployed or functional test / E5 repeatable test with saved inputs, outputs and logs.",
        "Commercial rows are desk research (E1/E2) because hands-on access needs signup/demo (Manual_Action_Required.xlsx). E4/E5 rows link to 06_Product_Testing/Execution_Logs.",
        "Availability reflects what the source supports; vendor claims are not treated as verified capability. 'Unknown' = source silent.",
        "The Competitor_Feature_Matrix.xlsx is generated from this table (no manual matrix edits).",
        "Summary sheets use COUNTIFS over the Evidence sheet."])
    write_table(wb, "Evidence", TABLES["Feature_Evidence"], ev, refs, min_rows=1000)
    summary_sheet(wb, "By_Product", "Evidence", ev, "Product_Name", [("Evidence_Level", ENUMS["Evidence_Level"])])
    summary_sheet(wb, "By_L1", "Evidence", ev, "Feature_L1", [("Availability", ENUMS["Availability"])])
    summary_sheet(wb, "By_ProductType", "Evidence", ev, "Product_Type", [("Evidence_Level", ENUMS["Evidence_Level"])])
    write_dictionary(wb, {"Evidence": TABLES["Feature_Evidence"]})
    wb.save(P("05_Feature_Benchmark", "Feature_Evidence_Database.xlsx"))


def build_matrix():
    ev = csvrows("feature_evidence.csv"); tax = csvrows("feature_taxonomy.csv")
    if not ev:
        return
    prods = matrix_products()
    wb = new_wb()
    write_notes(wb, "README", [
        "Competitor Feature Matrix (generated). Every matrix cell is a formula over the Evidence_Data sheet, which is a copy of Feature_Evidence_Database.xlsx > Evidence (key columns).",
        "Detailed: all L3 features x shortlisted products. Cell = best Availability found across evidence rows (order: " + " > ".join(AV_ORDER) + "). 'Unknown' = no evidence row.",
        "Detailed_EvidenceLevel: highest evidence level per cell (E0 = no evidence). Read together with Detailed: 'Native' at E1 is a vendor claim, not a verified capability.",
        "Executive_L1 / Executive_L2: number of L3 features per domain with Native, Configurable or Integration evidence (formula over Detailed). Low numbers often mean 'not researched', see Evidence_Coverage.",
        "Products: 22 shortlisted commercial products + 21 open-source projects researched in Phase 1.6.",
        "To update: add rows to source_data/feature_evidence.csv and run build_scripts/rebuild.sh."])
    lg = wb.create_sheet("Legend")
    lg["A1"] = "Availability (rank order)"; lg["B1"] = "Meaning"
    for i, a in enumerate(AV_ORDER, 2):
        lg.cell(row=i, column=1, value=a).fill = PatternFill("solid", start_color=AV_FILL[a])
    for c in ("A1", "B1"):
        lg[c].font, lg[c].fill = HDR_FONT, HDR_FILL
    lg.column_dimensions["A"].width = 24; lg.column_dimensions["B"].width = 60
    meaning = ["Built in, works out of the box (per source)", "Available via settings/rules without code", "Via a third-party integration/connector",
               "Requires custom code/policies on top of the product", "Partially available or with material limits", "Source states not supported",
               "No evidence found / source silent", "Not relevant to this product type"]
    for i, m in enumerate(meaning, 2):
        lg.cell(row=i, column=2, value=m)
    RANK = f"Legend!$A$2:$A${len(AV_ORDER)+1}"
    # Evidence_Data
    ed = wb.create_sheet("Evidence_Data")
    hd = ["Product_ID", "Feature_ID", "Availability", "Avail_Rank", "Evidence_Level", "E_Num", "Evidence_ID", "Source_ID", "Product_Name"]
    for j, h in enumerate(hd, 1):
        c = ed.cell(row=1, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL
    for i, r in enumerate(ev, 2):
        ed.cell(row=i, column=1, value=r["Product_ID"]); ed.cell(row=i, column=2, value=r["Feature_ID"])
        ed.cell(row=i, column=3, value=r["Availability"])
        ed.cell(row=i, column=4, value=f"=MATCH(C{i},{RANK},0)")
        ed.cell(row=i, column=5, value=r["Evidence_Level"])
        ed.cell(row=i, column=6, value=f'=VALUE(MID(E{i},2,1))')
        ed.cell(row=i, column=7, value=r["Evidence_ID"]); ed.cell(row=i, column=8, value=r["Source_ID"]); ed.cell(row=i, column=9, value=r["Product_Name"])
    n = len(ev) + 1
    ed.freeze_panes = "A2"; ed.auto_filter.ref = f"A1:I{n}"
    A_, B_, D_, F_ = (f"Evidence_Data!${c}$2:${c}${n}" for c in "ABDF")
    l3 = [r for r in tax if r["Level"] == "L3"]
    names = {r["Feature_ID"]: r for r in tax}
    def grid(title, cellf, fills):
        ws = wb.create_sheet(title)
        heads = ["Feature_ID", "L2_ID", "Feature_L1", "Feature_L2", "Feature_L3"]
        for j, h in enumerate(heads, 1):
            for rr in (1, 2):
                c = ws.cell(row=rr, column=j, value=h if rr == 1 else ""); c.font, c.fill = HDR_FONT, HDR_FILL
        for j, (pid, pname, ptype) in enumerate(prods, 6):
            c = ws.cell(row=1, column=j, value=pid); c.font, c.fill = HDR_FONT, HDR_FILL
            c = ws.cell(row=2, column=j, value=f"{pname} ({'C' if ptype == 'Commercial' else 'OSS'})")
            c.font = Font(name="Arial", bold=True, size=8); c.alignment = Alignment(text_rotation=90, vertical="bottom")
            ws.column_dimensions[get_column_letter(j)].width = 6 if title.endswith("Level") else 11
        for i, r in enumerate(l3, 3):
            fid = r["Feature_ID"]
            vals = [fid, fid[:6], names[fid[:3]]["Feature_L1"], names[fid[:6]]["Feature_L2"], r["Feature_L3"]]
            for j, v in enumerate(vals, 1):
                ws.cell(row=i, column=j, value=v).font = BODY_FONT
            for j in range(6, 6 + len(prods)):
                L = get_column_letter(j)
                ws.cell(row=i, column=j, value=cellf(L, i)).font = Font(name="Arial", size=8)
        last = len(l3) + 2; lc = get_column_letter(5 + len(prods))
        rng = f"F3:{lc}{last}"
        for v, col in fills.items():
            ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{v}"'], fill=PatternFill("solid", start_color=col, end_color=col)))
        ws.freeze_panes = "F3"; ws.auto_filter.ref = f"A2:{lc}{last}"
        ws.row_dimensions[2].height = 150
        for L, w in zip("ABCDE", (11, 8, 22, 24, 36)):
            ws.column_dimensions[L].width = w
        return ws, last
    det, last = grid("Detailed", lambda L, i: f'=IF(COUNTIFS({A_},{L}$1,{B_},$A{i})=0,"Unknown",INDEX({RANK},_xlfn.MINIFS({D_},{A_},{L}$1,{B_},$A{i})))', AV_FILL)
    efill = {"E0": "F2F2F2", "E1": "FCE4D6", "E2": "FFF2CC", "E3": "DDEBF7", "E4": "C6E0B4", "E5": "70AD47"}
    grid("Detailed_EvidenceLevel", lambda L, i: f'=IF(COUNTIFS({A_},{L}$1,{B_},$A{i})=0,"E0","E"&_xlfn.MAXIFS({F_},{A_},{L}$1,{B_},$A{i}))', efill)
    def execs(title, level):
        ws = wb.create_sheet(title)
        ids = [r for r in tax if r["Level"] == level]
        ws.cell(row=1, column=1, value="Feature_ID"); ws.cell(row=1, column=2, value="Domain"); ws.cell(row=1, column=3, value="L3_count")
        for j in (1, 2, 3):
            c = ws.cell(row=1, column=j); c.font, c.fill = HDR_FONT, HDR_FILL
        for j, (pid, pname, ptype) in enumerate(prods, 4):
            c = ws.cell(row=1, column=j, value=f"{pid} {pname} ({'C' if ptype == 'Commercial' else 'OSS'})")
            c.font = Font(name="Arial", bold=True, size=8); c.fill = PatternFill("solid", start_color="D9E1F2")
            c.alignment = Alignment(text_rotation=90, vertical="bottom"); ws.column_dimensions[get_column_letter(j)].width = 5
        keycol = "A" if level == "L1" else "B"
        for i, r in enumerate(ids, 2):
            fid = r["Feature_ID"]
            ws.cell(row=i, column=1, value=fid).font = BODY_FONT
            ws.cell(row=i, column=2, value=r["Feature_L1"] if level == "L1" else f'{r["Feature_L1"]} / {r["Feature_L2"]}').font = BODY_FONT
            crit = f'$A{i}&"*"'
            ws.cell(row=i, column=3, value=f'=COUNTIFS(Detailed!$A$3:$A${last},{crit})').font = BODY_FONT
            for j in range(4, 4 + len(prods)):
                DL = get_column_letter(j + 2)  # same product column in Detailed (starts at F)
                f = "+".join(f'COUNTIFS(Detailed!$A$3:$A${last},{crit},Detailed!{DL}$3:{DL}${last},"{v}")' for v in ("Native", "Configurable", "Integration"))
                ws.cell(row=i, column=j, value="=" + f).font = Font(name="Arial", size=8)
        t = len(ids) + 2
        ws.cell(row=t, column=2, value="Evidence rows (any level) for product").font = Font(name="Arial", bold=True, size=8)
        for j, (pid, _, _) in enumerate(prods, 4):
            ws.cell(row=t, column=j, value=f'=COUNTIF({A_},"{pid}")').font = Font(name="Arial", size=8)
        lc = get_column_letter(3 + len(prods))
        ws.conditional_formatting.add(f"D2:{lc}{t-1}", ColorScaleRule(start_type="num", start_value=0, start_color="FFFFFF", end_type="max", end_color="63BE7B"))
        ws.freeze_panes = "D2"; ws.row_dimensions[1].height = 170
        ws.column_dimensions["A"].width = 10; ws.column_dimensions["B"].width = 55 if level == "L2" else 40
    execs("Executive_L1", "L1"); execs("Executive_L2", "L2")
    cov = wb.create_sheet("Evidence_Coverage")
    hh = ["Product_ID", "Product", "Type", "Evidence_rows", "L3_with_evidence", "Supported_L3 (Native/Config/Integration)", "E1", "E2", "E3", "E4", "E5"]
    for j, h in enumerate(hh, 1):
        c = cov.cell(row=1, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL; c.alignment = Alignment(wrap_text=True)
    E_ = f"Evidence_Data!$E$2:$E${n}"
    for i, (pid, pname, ptype) in enumerate(prods, 2):
        DL = get_column_letter(i + 4)
        for j, v in enumerate([pid, pname, ptype, f'=COUNTIF({A_},A{i})', f'=COUNTIF(Detailed!{DL}$3:{DL}${last},"<>Unknown")',
                               "=" + "+".join(f'COUNTIF(Detailed!{DL}$3:{DL}${last},"{v}")' for v in ("Native", "Configurable", "Integration"))]
                              + [f'=COUNTIFS({A_},A{i},{E_},"{e}")' for e in ("E1", "E2", "E3", "E4", "E5")], 1):
            cov.cell(row=i, column=j, value=v).font = BODY_FONT
    cov.freeze_panes = "C2"; cov.auto_filter.ref = f"A1:K{len(prods)+1}"; cov.column_dimensions["B"].width = 40
    # sanity: Detailed column order must match prods order; Evidence_Coverage column E refers to Detailed col (i+4) = F for i=2
    order = ["README", "Legend", "Executive_L1", "Executive_L2", "Evidence_Coverage", "Detailed", "Detailed_EvidenceLevel", "Evidence_Data"]
    wb._sheets = [wb[nm] for nm in order]
    wb.save(P("05_Feature_Benchmark", "Competitor_Feature_Matrix.xlsx"))


def build_user():
    un = csvrows("user_needs.csv")
    if not un:
        return
    wb = new_wb(); refs = add_lists_sheet(wb)
    write_notes(wb, "README", [
        "User Needs Database (public sources only). Generated from source_data/user_needs.csv.",
        "NO user interviews were conducted in Phase 1 and none are simulated here. 'Interview Verified' is intentionally unused until real interviews (MA012, User_Interview_Guide.md).",
        "Validation_Status: Industry Research = surveys, analyst or expert articles; Public Feedback = named user reviews; Researcher Inference = researcher reasoning from evidence; Unvalidated Hypothesis = no public user voice found.",
        "Several surveys are vendor-sponsored (e.g. Wakefield for Maximor/Hyphenate, LiveFlow, Zapier); this is flagged in Frequency. Treat percentages as directional.",
        "Willingness_To_Pay is 'Unknown' unless a source gives direct or indirect spending evidence.",
        "Summary sheets use COUNTIFS over Needs."])
    write_table(wb, "Needs", TABLES["User_Needs"], un, refs, min_rows=300)
    summary_sheet(wb, "By_Status", "Needs", un, "Validation_Status", [])
    summary_sheet(wb, "By_Process", "Needs", un, "Business_Process", [("Validation_Status", ENUMS["Validation_Status"])])
    write_dictionary(wb, {"Needs": TABLES["User_Needs"]})
    wb.save(P("07_User_Research", "User_Needs_Database.xlsx"))


def build_opps():
    reg, sc = csvrows("opportunity_register.csv"), csvrows("opportunity_scores.csv")
    if not reg:
        return
    CRIT = ["Need", "Unmet", "WTP", "Feasibility", "OSS_Reuse", "Differentiation", "Founder_Fit"]
    W = [0.20, 0.20, 0.15, 0.15, 0.10, 0.10, 0.10]
    DESC = ["Need strength (user pain, frequency)", "Degree unmet by existing products", "Willingness to pay",
            "Technical feasibility", "Open-source reuse potential", "Differentiation potential", "Founder fit"]
    BLUE = Font(name="Arial", size=9, color="0000FF")
    wb = new_wb(); refs = add_lists_sheet(wb)
    write_notes(wb, "README", [
        "Opportunity Register OP01-OP05 (generated from source_data/opportunity_register.csv and opportunity_scores.csv).",
        "Scores 1-5 per criterion are researcher judgments on Phase 1 evidence; 'Unknown' where no evidence exists (no interviews yet). Blue cells on Scores_Detail are inputs.",
        "Weights (brief): Need 20%, Unmet 20%, WTP 15%, Feasibility 15%, OSS reuse 10%, Differentiation 10%, Founder fit 10%. Edit on Weights sheet.",
        "Scoring sheet: Score_Known = weighted average over known criteria (weights renormalised); Score_Unknown_as_1 / as_5 show the range if Unknown resolved low/high.",
        "Sensitivity sheet: alternative weight sets; ranks recomputed by formula.",
        "Evidence_Confidence per opportunity = lowest-common judgement of its criterion confidences (High/Medium/Low); see Scores_Detail.",
        "Scores must be revisited after user interviews (User_Interview_Guide.md)."])
    ws = wb.create_sheet("Weights")
    for j, h in enumerate(["Criterion"] + CRIT + ["Sum_check"], 1):
        c = ws.cell(row=1, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL
    ws.cell(row=2, column=1, value="Weight (base, brief)").font = BODY_FONT
    for j, w in enumerate(W, 2):
        c = ws.cell(row=2, column=j, value=w); c.font = BLUE; c.number_format = "0%"
    ws.cell(row=2, column=9, value="=SUM(B2:H2)").number_format = "0%"
    ws.cell(row=3, column=1, value="Description").font = BODY_FONT
    for j, d in enumerate(DESC, 2):
        c = ws.cell(row=3, column=j, value=d); c.font = BODY_FONT; c.alignment = Alignment(wrap_text=True)
    for j in range(1, 10):
        ws.column_dimensions[get_column_letter(j)].width = 18
    ws.row_dimensions[3].height = 45
    # Scores_Detail (inputs)
    sd = wb.create_sheet("Scores_Detail")
    hd = ["Key", "Opportunity_ID", "Criterion", "Score", "Rationale", "Evidence_IDs", "Confidence"]
    for j, h in enumerate(hd, 1):
        c = sd.cell(row=1, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL
    for i, r in enumerate(sc, 2):
        for j, h in enumerate(hd, 1):
            v = r[h]
            if h == "Score" and v.isdigit():
                v = int(v)
            c = sd.cell(row=i, column=j, value=v); c.font = BLUE if h in ("Score", "Confidence") else BODY_FONT
            c.alignment = Alignment(wrap_text=h in ("Rationale", "Evidence_IDs"), vertical="top")
    ns = len(sc) + 1
    dv = DataValidation(type="list", formula1=f"={refs['Score']}", allow_blank=False); dv.add(f"D2:D{ns}"); sd.add_data_validation(dv)
    dv2 = DataValidation(type="list", formula1=f"={refs['Confidence']}", allow_blank=False); dv2.add(f"G2:G{ns}"); sd.add_data_validation(dv2)
    for L, w in zip("ABCDEFG", (16, 10, 14, 8, 60, 34, 11)):
        sd.column_dimensions[L].width = w
    sd.freeze_panes = "B2"; sd.auto_filter.ref = f"A1:G{ns}"
    # Scoring
    so = wb.create_sheet("Scoring")
    hh = ["Opportunity_ID", "Opportunity"] + CRIT + ["Known_Weight", "Score_Known", "Score_Unknown_as_1", "Score_Unknown_as_5", "Rank", "Evidence_Confidence", "Low_conf_criteria"]
    for j, h in enumerate(hh, 1):
        c = so.cell(row=1, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL; c.alignment = Alignment(wrap_text=True)
    K = f"Scores_Detail!$A$2:$A${ns}"; Sv = f"Scores_Detail!$D$2:$D${ns}"; Cf = f"Scores_Detail!$G$2:$G${ns}"; Op = f"Scores_Detail!$B$2:$B${ns}"
    n = len(reg)
    for i, r in enumerate(reg, 2):
        so.cell(row=i, column=1, value=r["Opportunity_ID"]); so.cell(row=i, column=2, value=r["Opportunity"])
        for j, cr in enumerate(CRIT, 3):
            so.cell(row=i, column=j, value=f'=INDEX({Sv},MATCH($A{i}&"|{cr}",{K},0))')
        rng = f"C{i}:I{i}"
        so.cell(row=i, column=10, value=f"=SUMPRODUCT(Weights!$B$2:$H$2,--ISNUMBER({rng}))").number_format = "0%"
        so.cell(row=i, column=11, value=f"=IF(J{i}=0,\"Unknown\",SUMPRODUCT(Weights!$B$2:$H$2,{rng})/J{i})").number_format = "0.00"
        so.cell(row=i, column=12, value=f"=SUMPRODUCT(Weights!$B$2:$H$2,{rng})+(SUM(Weights!$B$2:$H$2)-J{i})*1").number_format = "0.00"
        so.cell(row=i, column=13, value=f"=SUMPRODUCT(Weights!$B$2:$H$2,{rng})+(SUM(Weights!$B$2:$H$2)-J{i})*5").number_format = "0.00"
        so.cell(row=i, column=14, value=f"=RANK(K{i},$K$2:$K${n+1})")
        so.cell(row=i, column=15, value=f'=IF(COUNTIFS({Op},A{i},{Cf},"Low")>=3,"Low",IF(COUNTIFS({Op},A{i},{Cf},"High")>=4,"High","Medium"))')
        so.cell(row=i, column=16, value=f'=COUNTIFS({Op},A{i},{Cf},"Low")')
        for j in range(1, 17):
            so.cell(row=i, column=j).font = BODY_FONT
    so.column_dimensions["B"].width = 44
    for j in range(3, 17):
        so.column_dimensions[get_column_letter(j)].width = 12
    so.row_dimensions[1].height = 45; so.freeze_panes = "C2"
    so.conditional_formatting.add(f"K2:M{n+1}", ColorScaleRule(start_type="num", start_value=1, start_color="F8696B", mid_type="num", mid_value=3, mid_color="FFEB84", end_type="num", end_value=5, end_color="63BE7B"))
    r0 = n + 3
    so.cell(row=r0, column=1, value="Rule: Evidence_Confidence = Low if >=3 criteria Low; High if >=4 criteria High; else Medium.").font = Font(name="Arial", italic=True, size=9)
    # Register (descriptive)
    write_table(wb, "Register", [(c, "", None) for c in reg[0].keys()], reg, None, min_rows=10)
    # Sensitivity
    se = wb.create_sheet("Sensitivity")
    SCEN = [("Base (brief)", "=Weights!B2", None), ("Equal weights", [1/7]*7, None),
            ("Market-first", [0.30, 0.25, 0.25, 0.05, 0.05, 0.05, 0.05], None),
            ("Build-first", [0.10, 0.10, 0.10, 0.30, 0.25, 0.10, 0.05], None),
            ("Differentiation-first", [0.15, 0.25, 0.10, 0.10, 0.05, 0.30, 0.05], None),
            ("No founder fit", [0.22, 0.22, 0.17, 0.17, 0.11, 0.11, 0.0], None)]
    se.cell(row=1, column=1, value="Scenario weights (inputs, blue)").font = Font(name="Arial", bold=True, size=10)
    for j, h in enumerate(["Scenario"] + CRIT + ["Sum"], 1):
        c = se.cell(row=2, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL
    for i, (nm, w, _) in enumerate(SCEN, 3):
        se.cell(row=i, column=1, value=nm).font = BODY_FONT
        for j in range(7):
            L = get_column_letter(j + 2)
            v = f"=Weights!{L}2" if w == "=Weights!B2" else round(w[j], 4)
            c = se.cell(row=i, column=j + 2, value=v); c.font = BODY_FONT if isinstance(v, str) else BLUE; c.number_format = "0%"
        se.cell(row=i, column=9, value=f"=SUM(B{i}:H{i})").number_format = "0%"
    t = len(SCEN) + 5
    se.cell(row=t - 1, column=1, value="Score_Known by scenario (weights renormalised over known criteria) and rank").font = Font(name="Arial", bold=True, size=10)
    heads = ["Opportunity_ID"] + [s[0] for s in SCEN] + [f"Rank: {s[0]}" for s in SCEN] + ["Min score", "Max score", "Best rank", "Worst rank"]
    for j, h in enumerate(heads, 1):
        c = se.cell(row=t, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL; c.alignment = Alignment(wrap_text=True)
    m = len(SCEN)
    for k in range(n):
        i = t + 1 + k; sr = k + 2
        se.cell(row=i, column=1, value=f"=Scoring!A{sr}")
        for s in range(m):
            wr = f"$B${3+s}:$H${3+s}"
            c = se.cell(row=i, column=2 + s, value=f"=SUMPRODUCT({wr},Scoring!C{sr}:I{sr})/SUMPRODUCT({wr},--ISNUMBER(Scoring!C{sr}:I{sr}))")
            c.number_format = "0.00"
        for s in range(m):
            col = get_column_letter(2 + s)
            se.cell(row=i, column=2 + m + s, value=f"=RANK({col}{i},{col}${t+1}:{col}${t+n})")
        a, z = get_column_letter(2), get_column_letter(1 + m)
        ra, rz = get_column_letter(2 + m), get_column_letter(1 + 2 * m)
        se.cell(row=i, column=2 + 2 * m, value=f"=MIN({a}{i}:{z}{i})").number_format = "0.00"
        se.cell(row=i, column=3 + 2 * m, value=f"=MAX({a}{i}:{z}{i})").number_format = "0.00"
        se.cell(row=i, column=4 + 2 * m, value=f"=MIN({ra}{i}:{rz}{i})")
        se.cell(row=i, column=5 + 2 * m, value=f"=MAX({ra}{i}:{rz}{i})")
    se.column_dimensions["A"].width = 22
    for j in range(2, 6 + 2 * m):
        se.column_dimensions[get_column_letter(j)].width = 11
    se.row_dimensions[t].height = 60
    wb._sheets = [wb[x] for x in ("README", "Scoring", "Register", "Scores_Detail", "Weights", "Sensitivity", "Lists")]
    wb.save(P("08_Market_Gap_Analysis", "Opportunity_Register.xlsx"))


def build_bai():
    rows = csvrows("bai_matrix.csv")
    if not rows:
        return
    wb = new_wb(); refs = add_lists_sheet(wb)
    write_notes(wb, "README", [
        "Build / Adopt / Integrate matrix - PRELIMINARY (Phase 1.10). Generated from source_data/bai_matrix.csv. One row per L2 feature group (60).",
        "Decisions assume the leading hypothesis (OP03 + OP05, see Opportunity_Register). They are candidate directions, NOT a final technology-stack choice (brief: no stack decision in Phase 1).",
        "ADOPT = use open-source component largely as-is; INTEGRATE = connect to customer's existing system or third party; EXTEND = build on an open-source base;",
        "BUILD = own development (differentiation); BUY = commercial component/API; DEFER = decide after validation; DROP = out of scope.",
        "Tech_Complexity / Maintenance_Cost / Integration_Cost: 1 = low, 5 = high; Unknown where not assessed (typically DEFER/DROP).",
        "Licence notes come from License_Assessment.xlsx; evidence IDs point to Test_Results (TR####), sources, needs (UN###) or products (CP/OS)."])
    write_table(wb, "BAI_Matrix", TABLES["BAI_Matrix"], rows, refs, min_rows=200)
    summary_sheet(wb, "By_Decision", "BAI_Matrix", rows, "Decision", [("Evidence_Confidence", ENUMS["Confidence"])])
    write_dictionary(wb, {"BAI_Matrix": TABLES["BAI_Matrix"]})
    wb.save(P("09_Product_Strategy", "Build_Adopt_Integrate_Matrix.xlsx"))


def build_all_more():
    build_taxonomy()
    for name in ("build_testing", "build_evidence", "build_matrix", "build_user", "build_opps", "build_bai"):
        fn = globals().get(name)
        if fn:
            fn()
