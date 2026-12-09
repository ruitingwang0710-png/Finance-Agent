"""Phase 1.11 §7: Product_Positioning_Comparison_v2.xlsx — options A-E on 9 criteria, weight scenarios, sensitivity.
Scores are analyst judgement (blue inputs) with a written basis per cell; all totals/ranks are formulas.
Founder background is deliberately NOT a criterion (brief: do not default to the option that fits the founder's background)."""
import os
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from r111_common import OUT, plain_table, hdr
from xlsxlib import BODY_FONT
BLUE = Font(name="Arial", color="0000FF"); BOLD = Font(name="Arial", bold=True)
OPT = [("A", "完整企业财务 AI Agent 平台", "Full enterprise finance AI agent platform"),
       ("B", "以内控与审计为核心差异化的财务 Agent 平台", "Finance agent platform, controls & audit as core differentiation"),
       ("C", "独立的财务控制与执行验证层", "Independent control & verification layer for finance agents"),
       ("D", "可定制财务内控平台", "Customisable finance internal-control platform"),
       ("E", "单流程财务 Agent（结账 / 应付 / 对账）", "Single-process finance agent (close, AP or reconciliation)")]
# criterion, basis per option, score per option (1-5, 5 = most favourable)
CRIT = [
 ("Commercial value (revenue pool if successful)", [5, 4, 3, 3, 3], [
   "Largest budget pool (ERP + close + AP + AR + controls); but captured today by ERPs and suites",
   "Close/AP/recon budgets plus controls premium; differentiation supports price",
   "New category; pool depends on agent adoption; WTP Unknown (OP05)",
   "Existing SOX/GRC budgets (UN009) but GRC suites dominate",
   "One process budget (e.g. recon/close tools); proven spend (BlackLine, FloQast)"]),
 ("User need (strength of evidence that the need exists)", [3, 4, 3, 3, 4], [
   "Close/data pain evidenced (UN001) but largely served by incumbents",
   "Trust-before-automation evidenced: UN002-UN005 (Deloitte n=1,434 etc.)",
   "UN021/UN022/UN018 from vendor and press material; no buyer interviews",
   "SOX cost and skills (UN009, UN010); AI-specific control demand less evidenced",
   "Concrete operational pain (UN001: 3-10+ day close, data waiting)"]),
 ("Competition (5 = least crowded)", [1, 2, 4, 2, 2], [
   "Competes with ERPs (NetSuite, SAP, 金蝶/用友) and every point vendor",
   "Incumbents shipping controlled agents (BlackLine, FloQast, Digits approvals EV00237)",
   "Few: Traceseal, Drata Agent Governance (LA), Microsoft Agent 365, OSS obsigna/in-toto; V5/V6 not seen (absence of evidence)",
   "Optro, Workiva, Diligent, Drata; Phase 1 OP03 found configurability gaps",
   "Recon/close/AP each crowded (BlackLine, FloQast, Numeric, HighRadius, Vic.ai)"]),
 ("Open-source reuse (5 = most reusable)", [3, 3, 4, 4, 4], [
   "ERP core reusable only via copyleft (ERPNext GPL, Odoo LGPL); many AI/agent parts build",
   "Agent runtime (LangGraph MIT), OPA, Temporal reusable; finance core integrate",
   "OPA, in-toto, obsigna tested Pass; Rekor, OTel, Langfuse core permissive; V5/V6 build",
   "OPA tested; GRC reference CISO Assistant is AGPL (design only)",
   "Blnk (Apache-2.0), ERPNext bank tool (GPL), Temporal tested; matching workflow build"]),
 ("Development cost (5 = cheapest)", [1, 2, 3, 3, 4], [
   "Largest MVP scope (see Inputs sheet); 7 capability categories",
   "Platform + one process + controls + verification",
   "Narrow surface, but V5 needs connectors into each system of record",
   "Policy engine + UI + control library",
   "Smallest scope; one process, one or two connectors"]),
 ("Sales difficulty (5 = easiest)", [1, 2, 2, 3, 3], [
   "Rip-and-replace of finance systems; long enterprise cycles",
   "Must win the process sale AND the governance story",
   "New category; buyer unclear (CFO, CIO, CISO, internal audit); category education needed",
   "Existing SOX/GRC budget line and buyer (controller / SOX lead)",
   "Clear ROI (hours saved); crowded, price competition"]),
 ("Deployment barrier (5 = lowest)", [1, 2, 3, 4, 3], [
   "System-of-record migration; data conversion; audit implications",
   "Needs ERP write access and process change",
   "Sidecar, but must sit in the only execution path (TR0017 bypass) and read ERP/bank for V5",
   "Configuration over existing ERP; read access",
   "One integration; write access for that process"]),
 ("Long-term extensibility toward the full vision", [5, 5, 4, 3, 3], [
   "Is the full vision", "Platform from day one with differentiation",
   "Can expand into B (add agents) or be embedded by agent vendors",
   "Controls can extend to agents, but platform jump is larger",
   "Adjacent processes one by one; risk of staying a point tool"]),
 ("Evidence confidence of this assessment", [2, 3, 3, 3, 3], [
   "F02/F04/F06/F07 barely researched (6-17% L3 coverage)",
   "Mixed: controls well researched, process side thin",
   "OSS tested; commercial E1 only; WTP Unknown",
   "Controls F10 67% L3 coverage; GRC buyers not interviewed",
   "Recon/close researched at E1/E2; no hands-on"]),
]
SCEN = {  # weight scenarios (sum to 1)
 "Equal": [1 / 9] * 9,
 "Commercial-first": [0.25, 0.20, 0.15, 0.05, 0.05, 0.15, 0.05, 0.05, 0.05],
 "Feasibility-first": [0.05, 0.10, 0.10, 0.20, 0.20, 0.10, 0.15, 0.05, 0.05],
 "Long-term-first": [0.20, 0.10, 0.05, 0.10, 0.05, 0.05, 0.05, 0.30, 0.10],
 "Evidence-weighted": [0.10, 0.20, 0.10, 0.10, 0.05, 0.10, 0.05, 0.05, 0.25],
}
# MVP inputs from Full_Product_Capability_Map.xlsx (values of the Capability_Map sheet)
cm = load_workbook(os.path.join(OUT, "Full_Product_Capability_Map.xlsx"))["Capability_Map"]
hd = [c.value for c in cm[1]]; ix = {h: i for i, h in enumerate(hd)}
inp = {k: dict(n=0, build=0, reuse=0, core=0, noev=0) for k, *_ in OPT}
for r in cm.iter_rows(min_row=2, values_only=True):
    for k, *_ in OPT:
        if r[ix["MVP_if_" + k]] == "Yes":
            d = inp[k]; d["n"] += 1
            d["build"] += r[ix["Build"]] == "Yes"; d["reuse"] += (r[ix["Adopt"]] == "Yes" or r[ix["Extend"]] == "Yes")
            d["core"] += str(r[ix["Core_Differentiation"]]).startswith("Candidate"); d["noev"] += r[ix["Evidence_Status"]] == "No evidence"

wb = Workbook(); ws = wb.active; ws.title = "README"
for i, n in enumerate([
 "Product Positioning Comparison v2 — options A-E (Phase 1.11)",
 "Replaces nothing: Phase 1 Product_Positioning_Options.md (options A-D of that file) is kept. Letters here follow the Phase 1.11 brief: A full platform, B platform with controls/audit core, C independent control & verification layer, D customisable internal-control platform, E single-process agent.",
 "Scores sheet: 9 criteria x 5 options, 1-5 (5 = most favourable). Scores are ANALYST JUDGEMENT (blue), each with a written basis in Basis sheet. Founder background is intentionally not a criterion.",
 "Scenarios sheet: 5 weight sets; totals and ranks are formulas. Sensitivity sheet: effect of the main Unknowns.",
 "Inputs sheet: MVP scope per option counted from Full_Product_Capability_Map.xlsx (illustrative MVP sets).",
 "Vision_Layers sheet: for each option, Long-term vision / Core differentiation / Supporting capabilities / MVP scope / Future roadmap kept separate (brief §1).",
 "This is decision support, not a decision. The positioning decision belongs to the project sponsor.",
], 1):
    ws.cell(row=i, column=1, value=n).font = Font(name="Arial", bold=(i == 1), size=12 if i == 1 else 10)
ws.column_dimensions["A"].width = 160
# Options
plain_table(wb, "Options", ["Option", "名称", "Name", "Primary buyer (hypothesis)", "Best-fit segments (Customer_Segment_Analysis)"], [
 ["A", OPT[0][1], OPT[0][2], "CFO (replaces or sits over ERP)", "Mid-size (Medium-High)"],
 ["B", OPT[1][1], OPT[1][2], "Controller / CFO", "Mid-size (High), accounting firms (Medium-High)"],
 ["C", OPT[2][1], OPT[2][2], "CFO / CIO / internal audit; or agent vendors (OEM)", "Large (High), agent developers (High), audit firms (Medium-High)"],
 ["D", OPT[3][1], OPT[3][2], "SOX lead / controller", "Large (Medium-High)"],
 ["E", OPT[4][1], OPT[4][2], "Controller / AP or close owner", "Mid-size (High), accounting firms (High)"],
], wrap=("名称", "Name", "Primary buyer (hypothesis)", "Best-fit segments (Customer_Segment_Analysis)"), widths={"Option": 8})
# Scores
sc = wb.create_sheet("Scores")
hdr(sc, 1, ["Criterion"] + [k for k, *_ in OPT])
for i, (c, s, _) in enumerate(CRIT, 2):
    sc.cell(row=i, column=1, value=c).font = BODY_FONT
    for j, v in enumerate(s, 2):
        sc.cell(row=i, column=j, value=v).font = BLUE
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5"); sc.add_data_validation(dv); dv.add("B2:F10")
sc.cell(row=11, column=1, value="Unweighted sum").font = BOLD
for j in range(2, 7):
    L = get_column_letter(j); sc.cell(row=11, column=j, value=f"=SUM({L}2:{L}10)")
sc.cell(row=12, column=1, value="Min criterion score (weakest point)").font = BODY_FONT
for j in range(2, 7):
    L = get_column_letter(j); sc.cell(row=12, column=j, value=f"=MIN({L}2:{L}10)")
sc.column_dimensions["A"].width = 50
# Basis
brows = [[c] + b for c, _, b in CRIT]
plain_table(wb, "Basis", ["Criterion", "A", "B", "C", "D", "E"], brows, wrap=("Criterion", "A", "B", "C", "D", "E"),
            widths={"Criterion": 30, "A": 40, "B": 40, "C": 40, "D": 40, "E": 40})
# Scenarios
sn = wb.create_sheet("Scenarios")
hdr(sn, 1, ["Criterion"] + list(SCEN.keys()))
for i, (c, _, _) in enumerate(CRIT, 2):
    sn.cell(row=i, column=1, value=c).font = BODY_FONT
    for j, w in enumerate(SCEN.values(), 2):
        x = sn.cell(row=i, column=j, value=round(w[i - 2], 4)); x.font = BLUE; x.number_format = "0.0%"
sn.cell(row=11, column=1, value="Weight total").font = BODY_FONT
for j in range(2, 2 + len(SCEN)):
    L = get_column_letter(j); sn.cell(row=11, column=j, value=f"=SUM({L}2:{L}10)").number_format = "0%"
r0 = 13
hdr(sn, r0, ["Weighted score"] + list(SCEN.keys()))
for i, (k, *_) in enumerate(OPT, r0 + 1):
    sn.cell(row=i, column=1, value=k).font = BODY_FONT
    sc_col = get_column_letter(i - r0 + 1)  # B..F in Scores
    for j in range(2, 2 + len(SCEN)):
        L = get_column_letter(j)
        sn.cell(row=i, column=j, value=f"=SUMPRODUCT(Scores!${sc_col}$2:${sc_col}$10,{L}$2:{L}$10)").number_format = "0.00"
r1 = r0 + 7
hdr(sn, r1, ["Rank (1 = best)"] + list(SCEN.keys()))
for i, (k, *_) in enumerate(OPT, r1 + 1):
    sn.cell(row=i, column=1, value=k).font = BODY_FONT
    for j in range(2, 2 + len(SCEN)):
        L = get_column_letter(j)
        sn.cell(row=i, column=j, value=f"=RANK({L}{i - r1 + r0},{L}${r0+1}:{L}${r0+5})")
r2 = r1 + 7
sn.cell(row=r2, column=1, value="Spread between best and worst option (Equal weights)").font = BODY_FONT
sn.cell(row=r2, column=2, value=f"=MAX(B{r0+1}:B{r0+5})-MIN(B{r0+1}:B{r0+5})").number_format = "0.00"
sn.cell(row=r2 + 1, column=1, value="Gap between 1st and 2nd (Equal weights)").font = BODY_FONT
sn.cell(row=r2 + 1, column=2, value=f"=LARGE(B{r0+1}:B{r0+5},1)-LARGE(B{r0+1}:B{r0+5},2)").number_format = "0.00"
sn.cell(row=r2 + 3, column=1, value="Read: a gap below ~0.3 on a 1-5 judgement scale is within the noise of the scoring; treat such options as tied.").font = BODY_FONT
sn.column_dimensions["A"].width = 50
# Sensitivity: key unknowns
se = wb.create_sheet("Sensitivity")
hdr(se, 1, ["Unknown", "Option affected", "Criterion", "Base score", "If unfavourable", "If favourable", "Base total (Equal)", "Total if unfavourable", "Total if favourable", "Resolve via"])
SENS = [
 ("OP05 willingness to pay for verification", "C", 1, 3, 1, 5, "MA012 interviews (WTP questions H5-H6)"),
 ("Do incumbents ship V5/V6 soon? (absence of evidence today)", "C", 3, 4, 2, 5, "Vendor demos MA001-MA011; watch releases"),
 ("Buyer for C exists with budget (CFO vs CIO vs audit)", "C", 6, 2, 1, 4, "Interviews; pilot LOIs"),
 ("Process side of B is as crowded as E", "B", 3, 2, 1, 3, "Hands-on comparison vs BlackLine/FloQast"),
 ("Recon/close incumbents leave mid-market gaps (UN015, UN016)", "E", 3, 2, 1, 4, "Interviews with mid-market controllers"),
 ("AU/CN markets less crowded for A/B", "A", 3, 1, 1, 3, "AU/CN product research (Outstanding tasks)"),
 ("SOX/GRC buyers want AI-agent controls now", "D", 2, 3, 2, 4, "Interviews with SOX leads"),
]
idx = {k: i for i, (k, *_) in enumerate(OPT)}
for i, (u, o, ci, b, lo, hi, res) in enumerate(SENS, 2):
    col = get_column_letter(idx[o] + 2); crow = ci + 1
    vals = [u, o, CRIT[ci - 1][0], f"=Scores!{col}{crow}", lo, hi,
            f"=Scenarios!B{r0 + 1 + idx[o]}",
            f"=G{i}+(E{i}-D{i})*Scenarios!B{crow}", f"=G{i}+(F{i}-D{i})*Scenarios!B{crow}", res]
    for j, v in enumerate(vals, 1):
        x = se.cell(row=i, column=j, value=v); x.font = BLUE if j in (5, 6) else BODY_FONT
        if j in (7, 8, 9): x.number_format = "0.00"
t = len(SENS) + 3
se.cell(row=t, column=1, value="Equal-weight totals for comparison").font = BOLD
for i, (k, *_) in enumerate(OPT, t + 1):
    se.cell(row=i, column=1, value=k).font = BODY_FONT
    se.cell(row=i, column=2, value=f"=Scenarios!B{r0 + 1 + idx[k]}").number_format = "0.00"
for c, w in zip("ABCDEFGHIJ", (48, 8, 40, 10, 12, 12, 14, 16, 16, 40)): se.column_dimensions[c].width = w
# Inputs from capability map
irows = [[k, d["n"], d["reuse"], d["build"], d["core"], d["noev"], f"=IF(B{i}=0,0,D{i}/B{i})"] for i, (k, d) in enumerate(inp.items(), 2)]
ip = plain_table(wb, "Inputs", ["Option", "MVP candidate L3 (count)", "Adopt or Extend OSS", "Build", "Core-diff candidates in MVP", "MVP L3 with no evidence", "Build share"], irows)
for i in range(2, 7):
    ip.cell(row=i, column=7).number_format = "0%"
ip.cell(row=8, column=1, value="Source: Full_Product_Capability_Map.xlsx, Capability_Map sheet (MVP_if_* columns). Counts are hardcoded copies; rebuild with r111_positioning.py after changing the map.").font = BODY_FONT
# Vision layers
VL = [
 ["Long-term product vision", "Complete enterprise finance AI agent (original vision)", "Same complete vision", "Same complete vision, reached by extending outward from the control layer", "Same complete vision, reached via controls first", "Same complete vision, reached process by process"],
 ["Core differentiation", "Breadth + integration", "Controls + independent verification embedded in every agent action", "Independent, vendor-neutral control and verification of any agent's finance actions (V5/V6)", "Customisable controls applied equally to humans and agents", "Depth in one process"],
 ["Supporting capabilities", "All 7 categories", "Agent runtime, integrations, one or more processes", "Connectors to systems of record (read), policy engine, evidence store", "ERP connectors, control library, evidence", "Connectors, matching/close logic, review UI"],
 ["MVP scope (illustrative, see Inputs)", f"{inp['A']['n']} L3", f"{inp['B']['n']} L3", f"{inp['C']['n']} L3", f"{inp['D']['n']} L3", f"{inp['E']['n']} L3"],
 ["Future roadmap (hypothesis)", "Expand modules", "Add processes (AP, AR, close) under the same control layer", "Add own agents (-> B), or OEM to agent vendors", "Add agent controls (-> C) and agents (-> B)", "Add controls (-> B), then adjacent processes (-> A)"],
]
plain_table(wb, "Vision_Layers", ["Layer", "A", "B", "C", "D", "E"], VL, wrap=("Layer", "A", "B", "C", "D", "E"),
            widths={"Layer": 26, "A": 36, "B": 36, "C": 36, "D": 36, "E": 36})
# Paths
plain_table(wb, "Staged_Paths", ["Path", "Sequence", "Why consider it", "Main risk"], [
 ["E -> B -> A", "Single-process agent with controls built in, then more processes", "Fastest to revenue; controls become differentiation once there is a product to differentiate", "Stays a point tool in a crowded category"],
 ["C -> B -> A", "Control/verification layer first, then own agents", "Least crowded entry; reusable OSS tested; fits large-enterprise and agent-vendor demand", "WTP and buyer unproven; incumbents may bundle governance"],
 ["D -> C -> B", "Controls platform for SOX teams, then agent controls", "Existing budget line", "GRC suites dominate"],
 ["A directly", "Full platform from the start", "Matches the vision", "Highest cost and sales difficulty for a new entrant; lowest evidence confidence"],
], wrap=("Sequence", "Why consider it", "Main risk"), widths={"Path": 14})
wb._sheets = [wb[n] for n in ["README", "Options", "Scenarios", "Scores", "Basis", "Sensitivity", "Inputs", "Vision_Layers", "Staged_Paths"]]
p = os.path.join(OUT, "Product_Positioning_Comparison_v2.xlsx"); wb.save(p); print(p, inp)
