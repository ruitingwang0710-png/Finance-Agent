"""Phase 2A Task 10 workbooks: pricing DB, ROI model, unit economics, commercial risk register."""
import subprocess, json
from p2_common import *
from openpyxl.styles import PatternFill
from openpyxl.comments import Comment
OUT = ROOT + "/09_Business_Model/"
os.makedirs(OUT, exist_ok=True)
BLUE = Font(name="Arial", color="0000FF"); BOLD = Font(name="Arial", bold=True)
YEL = PatternFill("solid", fgColor="FFFF00"); GREY = PatternFill("solid", fgColor="EEEEEE")
SRC = {r["Source_ID"]: r["URL"] for r in rd("sources.csv")}

def recalc(p):
    r = subprocess.run(["python3", RECALC, p, "60"], capture_output=True, text=True).stdout
    j = json.loads(r); print(os.path.basename(p), j.get("status"), j.get("total_errors"), j.get("total_formulas")); return j

def cell(ws, ref, v, font=BODY_FONT, fmt=None, fill=None):
    c = ws[ref]; c.value = v; c.font = font; c.border = BORDER
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    return c

# ---------------- 1. Competitor pricing ----------------
def pricing():
    rows = p2rd("pricing.csv")
    cols = list(rows[0].keys())
    for r in rows:
        for k in ("Monthly Price", "Annual Price"):
            try: r[k] = float(r[k])
            except ValueError: pass
    wb = Workbook()
    readme(wb, "Competitor_Pricing_Database – Phase 2A Task 10.2", [
        "Public prices only, as shown on vendor pages viewed on the Last Verified date. No price was invented.",
        "Monthly/Annual Price: a number only where the vendor page shows it. Otherwise 'Unknown' (not shown), 'Contact Sales' (vendor says ask), 'Not Applicable' or 'Included in Xero plan'.",
        "Currency and tax basis differ between vendors (incl GST vs excl tax; Lightyear page shows $ without AUD confirmation). Do NOT compare numbers across rows without normalising.",
        "'From' prices are entry prices, not typical spend. Trials have not been used (MA020–MA026 are sponsor tasks).",
        "Source data: source_data/p2_pricing.csv (built by _build/p2_bm_data.py). Stats sheet uses formulas.",
    ])
    ws = plain_table(wb, "Pricing", cols, rows, widths={"Notes": 44, "Additional Usage Fees": 34, "Included Invoices": 28, "Source URL": 40},
                     wrap={"Notes", "Additional Usage Fees", "Implementation Fees", "Included Invoices", "Pricing Plan"})
    n = len(rows) + 1
    for i in range(2, n + 1):
        for col in ("D", "E"):
            if isinstance(ws[f"{col}{i}"].value, float): ws[f"{col}{i}"].number_format = "#,##0.00"
    st = wb.create_sheet("Stats"); hdr(st, 1, ["Measure", "Count"])
    M = [("Pricing rows", f"=COUNTA(Pricing!A2:A{n})"),
         ("Monthly price shown (numeric)", f"=COUNT(Pricing!D2:D{n})"),
         ("Monthly price Unknown", f'=COUNTIF(Pricing!D2:D{n},"Unknown")'),
         ("Monthly price Contact Sales", f'=COUNTIF(Pricing!D2:D{n},"Contact Sales")'),
         ("Monthly price included in another plan", f'=COUNTIF(Pricing!D2:D{n},"Included*")'),
         ("Annual price shown (numeric)", f"=COUNT(Pricing!E2:E{n})"),
         ("Rows with a free trial stated", f'=COUNTIF(Pricing!L2:L{n},"*trial*")'),
         ("Rows available in Australia = Yes", f'=COUNTIF(Pricing!M2:M{n},"Yes")'),
         ("Rows whose currency is not confirmed AUD", f'=COUNTA(Pricing!F2:F{n})-COUNTIF(Pricing!F2:F{n},"AUD*")')]
    for i, (a, f) in enumerate(M, 2):
        st.cell(row=i, column=1, value=a).font = BODY_FONT; st.cell(row=i, column=2, value=f).font = BODY_FONT
    prods = sorted({r["Product Name"] for r in rows})
    hdr(st, len(M) + 3, ["Product", "Plans listed", "Plans with numeric monthly price"])
    for j, p in enumerate(prods, len(M) + 4):
        st.cell(row=j, column=1, value=p).font = BODY_FONT
        st.cell(row=j, column=2, value=f'=COUNTIF(Pricing!B$2:B${n},A{j})').font = BODY_FONT
        st.cell(row=j, column=3, value=f'=COUNTIFS(Pricing!B$2:B${n},A{j},Pricing!D$2:D${n},">0")').font = BODY_FONT
    st.column_dimensions["A"].width = 44; st.column_dimensions["B"].width = 14; st.column_dimensions["C"].width = 30
    p = OUT + "Competitor_Pricing_Database.xlsx"; save_wb(wb, p); recalc(p)

# ---------------- 2. Customer ROI model ----------------
ROI_P = [  # id, name, unit, cons, base, opt, rationale
 ("P01", "Monthly invoices", "invoices / month", 300, 300, 300, "Same volume in all scenarios so scenarios differ only in performance. Replace with customer's actual count (interview IQ-B*)."),
 ("P02", "Current minutes per invoice (routine handling)", "minutes", 6, 8, 10, "No AU customer data (Q016). Replace with timed observation or interview estimate."),
 ("P03", "Hourly cost (fully loaded)", "A$ / hour", 45, 55, 65, "No customer data. Replace with customer's payroll cost incl. on-costs."),
 ("P04", "Current AP software cost that would be replaced", "A$ / month", 0, 30, 60, "Conservative assumes nothing is replaced (e.g. customer keeps Dext/Hubdoc)."),
 ("P05", "Automation coverage (share of non-exception invoices needing only review)", "%", 0.40, 0.60, 0.80, "Extraction accuracy not tested (TR0034 Blocked; MA013/MA014)."),
 ("P06", "Post-automation review minutes per automated invoice", "minutes", 3, 2, 1, "Hypothesis; measure in pilot."),
 ("P07", "Exception rate (share of all invoices)", "%", 0.25, 0.15, 0.08, "No customer data; exceptions catalogue EX-01..43 has no frequencies."),
 ("P08", "Exception handling minutes (extra, per exception)", "minutes", 15, 12, 10, "Assumed unchanged by automation (agent does not resolve exceptions alone)."),
 ("P09", "Subscription fee", "A$ / month", 250, 250, 250, "PLACEHOLDER – not a pricing decision. Same in all scenarios."),
 ("P10", "Integration / implementation cost (one-off)", "A$", 1500, 1000, 500, "Customer-side set-up time + any fee. No data."),
 ("P11", "Maintenance cost (customer admin of rules, users)", "A$ / month", 150, 100, 50, "No data."),
]
def roi():
    wb = Workbook()
    readme(wb, "Customer_ROI_Model – Phase 2A Task 10.3", [
        "EVERY input is an Assumption. There is no real customer data yet (interviews MA012 not done). Do not quote outputs as customer results.",
        "How to use: change the blue cells on the Inputs sheet (yellow = key assumptions). All outputs are formulas and recalculate.",
        "Model: current hours = N × (routine minutes + exception rate × exception minutes) / 60.",
        "Post-automation hours = exceptions × (routine + exception minutes) + non-exceptions × [coverage × review minutes + (1 − coverage) × routine minutes], ÷ 60.",
        "Monthly saving = (current labour + software replaced) − (post labour + subscription + maintenance). Year-1 net saving deducts the one-off implementation cost.",
        "ROI (year 1) = year-1 net saving ÷ (12 × (subscription + maintenance) + implementation).",
        "Fraud/loss avoidance is NOT included in ROI (brief: do not count theoretical avoided fraud). See Excluded_Value for a separate, optional expected-value calculation.",
        "Example row: Base scenario uses 300 invoices, 8 minutes, A$55/hour – these are illustrative placeholders, not market data.",
    ])
    ws = wb.create_sheet("Inputs")
    hdr(ws, 1, ["ID", "Parameter", "Unit", "Conservative", "Base", "Optimistic", "Status", "Rationale / how to replace"])
    for i, (pid, nm, unit, c, b, o, why) in enumerate(ROI_P, 2):
        for j, v in enumerate([pid, nm, unit], 1): cell(ws, ws.cell(row=i, column=j).coordinate, v)
        fmt = "0%" if unit == "%" else ("#,##0" if "A$" in unit or "invoices" in unit else "0.0")
        for j, v in enumerate([c, b, o], 4):
            cc = cell(ws, ws.cell(row=i, column=j).coordinate, v, BLUE, fmt, YEL if pid in ("P01", "P02", "P03", "P05") else None)
        cell(ws, f"G{i}", "Assumption"); cell(ws, f"H{i}", why).alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "D2"; ws.auto_filter.ref = f"A1:H{len(ROI_P)+1}"
    for col, w in zip("ABCDEFGH", (6, 52, 18, 14, 12, 12, 12, 70)): ws.column_dimensions[col].width = w
    r = {pid: i for i, (pid, *_ ) in enumerate(ROI_P, 2)}
    out = wb.create_sheet("Outputs")
    hdr(out, 1, ["ID", "Output", "Unit", "Conservative", "Base", "Optimistic", "Formula note"])
    def R(p, col): return f"Inputs!{col}{r[p]}"
    O = [
     ("O01", "Current AP hours", "hours / month", lambda c: f"={R('P01',c)}*({R('P02',c)}+{R('P07',c)}*{R('P08',c)})/60", "0.0"),
     ("O02", "Post-automation AP hours", "hours / month", lambda c: f"=({R('P01',c)}*{R('P07',c)}*({R('P02',c)}+{R('P08',c)})+{R('P01',c)}*(1-{R('P07',c)})*({R('P05',c)}*{R('P06',c)}+(1-{R('P05',c)})*{R('P02',c)}))/60", "0.0"),
     ("O03", "Time saved", "hours / month", lambda c: f"={c}2-{c}3", "0.0"),
     ("O04", "Current monthly cost", "A$ / month", lambda c: f"={c}2*{R('P03',c)}+{R('P04',c)}", "#,##0;(#,##0);-"),
     ("O05", "Post-automation monthly cost", "A$ / month", lambda c: f"={c}3*{R('P03',c)}+{R('P09',c)}+{R('P11',c)}", "#,##0;(#,##0);-"),
     ("O06", "Money saved (net)", "A$ / month", lambda c: f"={c}5-{c}6", "#,##0;(#,##0);-"),
     ("O07", "Annual saving (year 1, after implementation)", "A$ / year", lambda c: f"={c}7*12-{R('P10',c)}", "#,##0;(#,##0);-"),
     ("O08", "ROI (year 1)", "%", lambda c: f"=IFERROR({c}8/(12*({R('P09',c)}+{R('P11',c)})+{R('P10',c)}),0)", "0%;(0%);-"),
     ("O09", "Payback period", "months", lambda c: f'=IF({c}7<=0,"Not reached",{R("P10",c)}/{c}7)', "0.0"),
     ("O10", "Saving per invoice (labour, before fees)", "A$ / invoice", lambda c: f"=(1-{R('P07',c)})*{R('P05',c)}*({R('P02',c)}-{R('P06',c)})/60*{R('P03',c)}", "0.00"),
     ("O11", "Break-even invoice count", "invoices / month", lambda c: f'=IF({c}11<=0,"Not reached",MAX(0,({R("P09",c)}+{R("P11",c)}-{R("P04",c)})/{c}11))', "#,##0"),
    ]
    for i, (oid, nm, unit, f, fmt) in enumerate(O, 2):
        cell(out, f"A{i}", oid); cell(out, f"B{i}", nm); cell(out, f"C{i}", unit)
        for col in "DEF": cell(out, f"{col}{i}", f(col), BODY_FONT, fmt)
        cell(out, f"G{i}", "Formula over Inputs; inherits Assumption status")
    out.freeze_panes = "D2"
    for col, w in zip("ABCDEFG", (6, 46, 16, 14, 12, 12, 44)): out.column_dimensions[col].width = w
    # sensitivity
    s = wb.create_sheet("Breakeven_Sensitivity")
    s["A1"] = "Net monthly saving (A$) by invoice volume – all other inputs from Inputs sheet"; s["A1"].font = BOLD
    hdr(s, 2, ["Monthly invoices", "Conservative", "Base", "Optimistic"])
    for i, v in enumerate([50, 100, 200, 300, 500, 1000, 2000, 5000], 3):
        cell(s, f"A{i}", v, BLUE, "#,##0")
        for col in "BCD":
            ic = {"B": "D", "C": "E", "D": "F"}[col]
            cell(s, f"{col}{i}", f"=A{i}*Outputs!{ic}11+{R('P04',ic)}-{R('P09',ic)}-{R('P11',ic)}", BODY_FONT, "#,##0;(#,##0);-")
    s.freeze_panes = "B3"; s.auto_filter.ref = "A2:D10"
    for col in "ABCD": s.column_dimensions[col].width = 18
    # excluded value
    x = wb.create_sheet("Excluded_Value")
    x["A1"] = "Optional expected-value view of loss avoidance – NOT included in ROI"; x["A1"].font = BOLD
    lines = [("Annual probability of a successful payment fraud / error incident", None, "Unknown – no AU customer data; leave blank until sourced"),
             ("Average loss per incident (A$)", None, "Unknown"),
             ("Share of such incidents our controls would stop (control effectiveness)", None, "Unknown – controls not tested with real data"),
             ("Expected annual loss avoided (A$)", "=IF(COUNT(B3:B5)<3,\"Unknown\",B3*B4*B5)", "Shown separately; never added to ROI")]
    hdr(x, 2, ["Item", "Value", "Note"])
    for i, (a, b, c) in enumerate(lines, 3):
        cell(x, f"A{i}", a); cell(x, f"B{i}", b, BLUE if b is None else BODY_FONT, "#,##0.00", YEL if b is None else None); cell(x, f"C{i}", c)
    x.column_dimensions["A"].width = 70; x.column_dimensions["B"].width = 16; x.column_dimensions["C"].width = 60
    p = OUT + "Customer_ROI_Model.xlsx"; save_wb(wb, p); recalc(p)

# ---------------- 3. Unit economics ----------------
def unit():
    wb = Workbook()
    readme(wb, "Preliminary_Unit_Economics – Phase 2A Task 10.4", [
        "Per-invoice cost of running the AP Agent at three volume scenarios. Every operating parameter is an Assumption; vendor list prices carry a Source ID.",
        "Nothing here was measured: no LLM API key (MA013), OCR not run on real invoices (TR0034 Blocked), no infrastructure built (Phase 2 forbids production systems).",
        "Vendor prices are USD list prices converted with the FX input (S0319). AWS Textract price is the published US West (Oregon) example; Sydney price Unknown.",
        "S3 and Azure Document Intelligence price tables could not be captured (S0317, S0318): storage price is a placeholder Assumption.",
        "Assumed price per invoice is a PLACEHOLDER used only to show gross margin mechanics. It is not a pricing proposal.",
        "Blue = editable input; yellow = key assumption. Outputs sheet is all formulas.",
    ])
    g = wb.create_sheet("Global_Inputs")
    hdr(g, 1, ["Key", "Parameter", "Value", "Unit", "Status", "Source ID", "Note"])
    G = [
     ("FX", "AUD per 1 USD", "=1/0.657", "A$/US$", "Assumption", "S0319", "AUD/USD ~0.6570 on 7 Dec 2026; not a forecast"),
     ("OCR_PRICE", "OCR price per page (Textract AnalyzeExpense, first 1M pages)", 0.01, "US$/page", "Vendor list price", "S0315", "US West (Oregon) example; Sydney Unknown; after 1M pages US$0.008"),
     ("PAGES", "Pages per invoice", 1.5, "pages", "Assumption", "", "No sample of real AU invoices"),
     ("MODEL", "LLM model used for extraction check / coding", "Haiku 5.5", "name", "Assumption", "S0316", "Choose a name from the LLM_Prices table"),
     ("TIN", "LLM input tokens per invoice", 4000, "tokens", "Assumption", "", "Not measured (MA013)"),
     ("TOUT", "LLM output tokens per invoice", 800, "tokens", "Assumption", "", "Not measured"),
     ("STORE_PRICE", "Object storage price", 0.025, "US$/GB-month", "Assumption", "S0318", "Placeholder – S3 table not captured"),
     ("MB_DOC", "Stored original invoice + extraction record", 0.5, "MB / invoice", "Assumption", "", ""),
     ("MB_EVID", "Evidence package (manifest, logs, read-backs)", 0.2, "MB / invoice", "Assumption", "", "Evidence_Package_Requirements EP-01..19"),
     ("RETAIN", "Retention period", 60, "months", "Assumption", "S0295", "ATO general 5-year record keeping; customer may need longer"),
     ("SUPPORT_RATE", "Support / ops staff cost", 60, "A$/hour", "Assumption", "", ""),
     ("EXC_MIN", "Minutes per invoice escalated to our ops team", 10, "minutes", "Assumption", "", "Only if we offer assisted exception handling"),
    ]
    for i, row in enumerate(G, 2):
        for j, v in enumerate(row, 1):
            f = BLUE if j == 3 else BODY_FONT
            cell(g, g.cell(row=i, column=j).coordinate, v, f, None, YEL if (j == 3 and row[0] in ("TIN", "PAGES", "MB_DOC")) else None)
    g["C2"].number_format = "0.000"
    g.freeze_panes = "C2"; g.auto_filter.ref = f"A1:G{len(G)+1}"
    for col, w in zip("ABCDEFG", (14, 56, 14, 14, 18, 10, 60)): g.column_dimensions[col].width = w
    gi = {row[0]: f"Global_Inputs!$C${i}" for i, row in enumerate(G, 2)}
    lp = wb.create_sheet("LLM_Prices")
    hdr(lp, 1, ["Model", "Input US$/MTok", "Output US$/MTok", "Source ID", "Note"])
    for i, (m, a, b, n) in enumerate([("Haiku 5.5", 0.10, 0.50, "prompts <=100k tokens"), ("Sonnet 5.5", 2, 10, ""), ("Opus 5.5", 4, 20, "")], 2):
        cell(lp, f"A{i}", m); cell(lp, f"B{i}", a, BLUE, "0.00"); cell(lp, f"C{i}", b, BLUE, "0.00"); cell(lp, f"D{i}", "S0316"); cell(lp, f"E{i}", n + "; Batch API −50% not applied")
    for col, w in zip("ABCDE", (14, 16, 16, 10, 50)): lp.column_dimensions[col].width = w
    sc = wb.create_sheet("Scenario_Inputs")
    hdr(sc, 1, ["Parameter", "Pilot", "Early", "Scale", "Unit", "Status", "Note"])
    SC = [("Client entities (Xero connections)", 5, 50, 500, "count", "Assumption", ""),
          ("Invoices per month (all clients)", 500, 10000, 100000, "invoices", "Assumption", ""),
          ("Database (managed) monthly cost", 100, 400, 3000, "A$/month", "Assumption", "No architecture chosen (Phase 4)"),
          ("Workflow / compute monthly cost", 100, 500, 4000, "A$/month", "Assumption", "e.g. Temporal + app servers; not designed"),
          ("Verification compute monthly cost", 50, 200, 1500, "A$/month", "Assumption", "Read-back API calls are within Xero plan; this is compute only"),
          ("Monitoring, logging, security tools", 50, 300, 2000, "A$/month", "Assumption", ""),
          ("Support hours per client per month", 2, 1, 0.5, "hours", "Assumption", "Onboarding-heavy at pilot"),
          ("Share of invoices escalated to our ops team", 0.02, 0.01, 0.005, "%", "Assumption", "0 if no assisted service"),
          ("Assumed price per invoice (PLACEHOLDER)", 1.00, 0.80, 0.60, "A$/invoice", "Assumption", "Not a pricing proposal")]
    for i, row in enumerate(SC, 2):
        for j, v in enumerate(row, 1):
            fmt = "0.0%" if row[4] == "%" else ("#,##0.00" if isinstance(v, float) else None)
            cell(sc, sc.cell(row=i, column=j).coordinate, v, BLUE if j in (2, 3, 4) else BODY_FONT, fmt if j in (2, 3, 4) else None)
    sc.freeze_panes = "B2"
    for col, w in zip("ABCDEFG", (44, 12, 12, 12, 12, 12, 50)): sc.column_dimensions[col].width = w
    o = wb.create_sheet("Outputs")
    hdr(o, 1, ["Component", "Pilot", "Early", "Scale", "Unit", "Formula basis"])
    llm_in = f"INDEX(LLM_Prices!$B$2:$B$4,MATCH({gi['MODEL']},LLM_Prices!$A$2:$A$4,0))"
    llm_out = f"INDEX(LLM_Prices!$C$2:$C$4,MATCH({gi['MODEL']},LLM_Prices!$A$2:$A$4,0))"
    def xero(c): return f"IF(Scenario_Inputs!{c}2<=5,0,IF(Scenario_Inputs!{c}2<=50,35,IF(Scenario_Inputs!{c}2<=1000,245,1445)))"
    rows = [
     ("OCR", lambda c: f"={gi['OCR_PRICE']}*{gi['PAGES']}*{gi['FX']}", "pages × price × FX"),
     ("LLM tokens", lambda c: f"=({gi['TIN']}*{llm_in}+{gi['TOUT']}*{llm_out})/1000000*{gi['FX']}", "tokens × model price × FX"),
     ("Storage – original documents (lifetime)", lambda c: f"={gi['MB_DOC']}/1024*{gi['STORE_PRICE']}*{gi['RETAIN']}*{gi['FX']}", "MB/1024 × price × months (undiscounted)"),
     ("Evidence retention (lifetime)", lambda c: f"={gi['MB_EVID']}/1024*{gi['STORE_PRICE']}*{gi['RETAIN']}*{gi['FX']}", "as above"),
     ("Database", lambda c: f"=Scenario_Inputs!{c}4/Scenario_Inputs!{c}3", "monthly cost ÷ invoices"),
     ("Xero API (developer plan)", lambda c: f"={xero(c)}/Scenario_Inputs!{c}3", "S0298 tiers: ≤5 free, ≤50 A$35, ≤1,000 A$245, ≤10,000 A$1,445 (egress overage ignored)"),
     ("ABR lookup", lambda c: "=0", "Free web service; usage terms Unknown (MA018)"),
     ("Workflow / compute", lambda c: f"=Scenario_Inputs!{c}5/Scenario_Inputs!{c}3", "monthly cost ÷ invoices"),
     ("Verification", lambda c: f"=Scenario_Inputs!{c}6/Scenario_Inputs!{c}3", "monthly cost ÷ invoices"),
     ("Monitoring / security tools", lambda c: f"=Scenario_Inputs!{c}7/Scenario_Inputs!{c}3", "monthly cost ÷ invoices"),
     ("Customer support", lambda c: f"=Scenario_Inputs!{c}2*Scenario_Inputs!{c}8*{gi['SUPPORT_RATE']}/Scenario_Inputs!{c}3", "clients × hours × rate ÷ invoices"),
     ("Manual exception handling (our ops)", lambda c: f"=Scenario_Inputs!{c}9*{gi['EXC_MIN']}/60*{gi['SUPPORT_RATE']}", "share × minutes × rate"),
    ]
    for i, (nm, f, basis) in enumerate(rows, 2):
        cell(o, f"A{i}", nm)
        for c in "BCD": cell(o, f"{c}{i}", f(c), BODY_FONT, "0.0000")
        cell(o, f"E{i}", "A$/invoice"); cell(o, f"F{i}", basis)
    t = len(rows) + 2
    cell(o, f"A{t}", "Total cost per invoice", BOLD)
    for c in "BCD": cell(o, f"{c}{t}", f"=SUM({c}2:{c}{t-1})", BOLD, "0.0000")
    cell(o, f"E{t}", "A$/invoice")
    extra = [("Monthly total cost", lambda c: f"={c}{t}*Scenario_Inputs!{c}3", "A$/month", "#,##0"),
             ("Assumed revenue (placeholder price)", lambda c: f"=Scenario_Inputs!{c}10*Scenario_Inputs!{c}3", "A$/month", "#,##0"),
             ("Gross margin", lambda c: f"=IFERROR(1-{c}{t+1}/{c}{t+2},0)", "%", "0%;(0%);-"),
             ("Largest cost component", lambda c: f"=INDEX($A$2:$A${t-1},MATCH(MAX({c}2:{c}{t-1}),{c}2:{c}{t-1},0))", "", None),
             ("Share of cost that is AI (OCR + LLM)", lambda c: f"=IFERROR(({c}2+{c}3)/{c}{t},0)", "%", "0%")]
    for k, (nm, f, unit, fmt) in enumerate(extra, t + 1):
        cell(o, f"A{k}", nm)
        for c in "BCD": cell(o, f"{c}{k}", f(c), BODY_FONT, fmt)
        cell(o, f"E{k}", unit)
    o.freeze_panes = "B2"
    for col, w in zip("ABCDEF", (40, 14, 14, 14, 12, 70)): o.column_dimensions[col].width = w
    p = OUT + "Preliminary_Unit_Economics.xlsx"; save_wb(wb, p); recalc(p)

# ---------------- 4. Commercial risk register ----------------
def risks():
    rows = p2rd("commercial_risks.csv"); cols = list(rows[0].keys())
    wb = Workbook()
    readme(wb, "Commercial_Risk_Register – Phase 2A Task 10.5", [
        "Likelihood and impact are research judgements (High/Medium/Low) or Unknown where there is no basis. They are not measured probabilities.",
        "Legal, contractual and professional-qualification matters are marked Pending: no legal advice has been obtained.",
        "IDs CRK-xx are new and stable (CR- is already used for configurable rule types). Source: source_data/p2_commercial_risks.csv.",
    ])
    plain_table(wb, "Risks", cols, rows, wrap={"Risk", "Evidence / Source", "Mitigation (proposed)"})
    n = len(rows) + 1
    st = wb.create_sheet("Stats"); hdr(st, 1, ["Measure", "Count"])
    M = [("Risks", f"=COUNTA(Risks!A2:A{n})")]
    for lv in ("High", "Medium", "Low", "Unknown"):
        M.append((f"Likelihood = {lv}", f'=COUNTIF(Risks!E2:E{n},"{lv}")'))
    for lv in ("High", "Medium", "Low"):
        M.append((f"Impact = {lv}", f'=COUNTIF(Risks!F2:F{n},"{lv}")'))
    M += [("High impact AND likelihood High or Unknown", f'=COUNTIFS(Risks!F2:F{n},"High",Risks!E2:E{n},"High")+COUNTIFS(Risks!F2:F{n},"High",Risks!E2:E{n},"Unknown")'),
          ("Legal / professional review Pending", f'=COUNTIF(Risks!I2:I{n},"Pending")'),
          ("Status Open (any)", f'=COUNTIF(Risks!J2:J{n},"Open*")')]
    for i, (a, f) in enumerate(M, 2):
        st.cell(row=i, column=1, value=a).font = BODY_FONT; st.cell(row=i, column=2, value=f).font = BODY_FONT
    st.column_dimensions["A"].width = 50
    p = OUT + "Commercial_Risk_Register.xlsx"; save_wb(wb, p); recalc(p)

if __name__ == "__main__":
    pricing(); roi(); unit(); risks()
