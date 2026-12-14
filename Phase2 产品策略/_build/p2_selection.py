"""Phase 2 Task 2: First_Product_Selection_Matrix.xlsx
Five candidate first products compared on the 19 dimensions in the Phase 2 brief.
Facts carry source IDs (S####, Phase 1 sources.csv) or Phase 1 evidence IDs (EV/UN/TR/OS/CP).
'Unknown' is kept wherever there is no evidence. Scores are analyst judgement (blue inputs); totals are formulas,
Unknown is excluded from the weighted score (weights renormalised) and shown as a range (Unknown=1 .. Unknown=5)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Phase1 市场调研", "10_Evidence", "Supporting_Materials", "build_scripts"))
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from r111_common import plain_table, hdr
from xlsxlib import BODY_FONT
from srcreg import SourceRegister
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "01_Product_Selection")
sr = SourceRegister()
def S(url, title, pub, stype, date, key=""):
    return sr.add(url, title, pub, stype, date, related="Phase2-selection", key=key)
s_xero = S("https://blog.xero.com/us/product-updates/xerocon-london-2026-agentic-era-small-business-finance/", "Xerocon London 2026: the agentic era of small business finance",
           "Xero", "Official Website", "2026", "JAX Bill Protection (beta): checks every bill before paid for unusual amounts, altered bank details, unfamiliar suppliers; Auto Bank Reconciliation; Smart Document Capture; Partner Hub month-end readiness; XeroForce agents (early access)")
s_myob = S("https://www.accountantsdaily.com.au/technology/23060-myob-launches-agentic-ai-foundation-for-businesses-iris-by-myob", "MYOB launches agentic AI foundation, Iris by MYOB",
           "Accountants Daily", "News Article", "2026-10-29", "AI BAS data preparation, smart reconciliation, category suggestions, Ask Iris chat; AP not mentioned")
s_apps = S("https://apps.xero.com/au/collection/accounts-payable-software", "Xero App Store (AU): Accounts payable software collection", "Xero", "Official Website", "2026",
           "21 AP apps listed incl. Hubdoc, Dext, ApprovalMax, Lightyear, Tipalti, DOKKA, Precoro; several AI claims")
s_eft = S("https://www.eftsure.com/en-au/statistics/payment-fraud-index/", "Eftsure Payment Fraud Index (AU)", "Eftsure", "Vendor Research", "2026-06-02",
          "AU 2025: total scam losses A$2.18bn; payment redirection A$166.8m (+9.3%); small business 2,228 reports, A$9.5m; Eftsure verifies supplier bank details before payment")
s_ard = S("https://www.wexinc.com/resources/blog/what-does-it-cost-to-process-an-invoice-ap-benchmarks-every-finance-team-should-know/", "What does it cost to process an invoice? (citing Ardent Partners 2025)",
          "WEX", "Industry Blog", "2025", "Ardent 2025: avg $9.40/invoice, best-in-class $2.78; 9.2 days avg, 3.1 best-in-class; exception rate 22% avg vs 9% BIC; 75% use some AI/automation")
s_tpb = S("https://www.accountantsdaily.com.au/business/21408-tpb-statistics-reveal-ageing-tax-practitioner-population", "TPB statistics reveal ageing tax practitioner population",
          "Accountants Daily", "News Article", "2025", "46,849 tax agents; 16,893 BAS agents (63,742 practitioners)")
sr.save()
SID = {k: v for k, v in [("xero", s_xero), ("myob", s_myob), ("apps", s_apps), ("eft", s_eft), ("ard", s_ard), ("tpb", s_tpb)]}
C = ["Accounts Payable Agent", "Bank Reconciliation Agent", "Financial Close Agent", "Intelligent Bookkeeping Agent", "Financial Analysis Agent"]
U = "Unknown"
D = [
 ("目标用户 Target users",
  ["AU bookkeepers/BAS agents processing client bills; AP clerk or owner in growth SMB; AP team in mid-size firm",
   "Bookkeepers/BAS agents; SMB owner; mid-size accountant reconciling multiple accounts/entities",
   "Mid-size finance team (controller); accounting firm doing month-end for clients",
   "Bookkeeping firms; SMB owners doing own books",
   "SMB owner / CFO; accounting firm advisory partner"]),
 ("实际业务痛点 Pain (evidence)",
  [f"Payment-redirection fraud: AU A$166.8m lost in 2025 (+9.3%) [{s_eft}]; vendor impersonation is primary fraud vector (UN012, US); manual invoice handling cost and delay [{s_ard}, US]",
   "Reconciling across platforms named by >50% of US mid-market controllers (UN001); ERP connectivity harder than sold (UN015). AU-specific pain: Unknown",
   "Close 3-10+ days, waiting for data from other systems (UN001, US mid-market); heavy implementation of close tools (UN016). AU: Unknown",
   "Categorisation and data entry workload – analyst judgement; no Phase 1 user-need record specific to bookkeeping (UN007/UN008 cover AI review trail)",
   "AI outputs not trusted (UN002) – applies against this candidate; analysis pain itself not evidenced in Phase 1"]),
 ("当前人工处理流程 Current manual process",
  ["Receive bill (email/portal) → capture (Hubdoc/Dext or manual) → code GL/tax → match PO (if any) → approve (email/ApprovalMax) → pay via bank (batch/ABA file) → reconcile. Analyst judgement from tool workflows [" + s_apps + "]",
   "Bank feed into Xero/MYOB → accept suggested matches → manually match/split remainder → create missing transactions → review. Platforms now auto-match [" + s_xero + "; " + s_myob + "]",
   "Checklist in spreadsheet/practice tool → reconcile balance sheet accounts → accruals/prepayments → flux review → sign-off. FloQast data sheet workflow (Phase 1.11 evidence, E2)",
   "Collect receipts → capture → categorise → reconcile → BAS prep. JAX Smart Document Capture, MYOB category suggestions [" + s_xero + "; " + s_myob + "]",
   "Export reports → spreadsheet → commentary for owner/board. Analyst judgement"]),
 ("工作发生频率 Frequency",
  ["Daily/weekly per client (bills arrive continuously) – analyst judgement", "Daily/weekly (bank feeds daily) – analyst judgement",
   "Monthly (plus quarterly/annual)", "Daily/weekly", "Monthly/quarterly; ad hoc"]),
 ("当前处理成本 Current cost",
  [f"US benchmark: avg US$9.40 per invoice, best-in-class US$2.78; 9.2 days avg cycle; 22% exception rate avg (Ardent 2025) [{s_ard}]. AU cost: {U}",
   U, U + " (US: 3-10+ day close, UN001)", U, U]),
 ("现有商业解决方案 Commercial solutions (AU-relevant)",
  [f"21 AP apps in Xero AU app store incl. Hubdoc, Dext, ApprovalMax, Lightyear, Tipalti, DOKKA [{s_apps}]; Xero JAX Bill Protection (beta) checks altered bank details/unusual amounts [{s_xero}]; Eftsure supplier bank verification [{s_eft}]; US: Vic.ai, AppZen, Tipalti (Phase 1)",
   f"Built into ledgers: Xero Auto Bank Reconciliation (JAX) [{s_xero}], MYOB smart reconciliation [{s_myob}]; mid/large: BlackLine, Numeric (Phase 1 EV E2)",
   f"Xero Partner Hub month-end readiness view (Oct 2026) [{s_xero}]; FloQast, BlackLine, Numeric (US-led; AU presence Unknown)",
   f"Dext, Hubdoc, JAX Smart Document Capture, MYOB Iris category suggestions [{s_xero}; {s_myob}]; Digits (US)",
   f"Ask Iris (MYOB), JAX, Fathom/Syft (analyst knowledge, not researched) [{s_myob}; {s_xero}]"]),
 ("现有开源方案 OSS solutions",
  ["ERPNext purchase invoice/PO/payment order (GPL); invoice2data (MIT); Docling (MIT, untested: HF blocked); OPA payment policies (tested Pass TR0001-3) – Open_Source_Reuse_Map",
   "Blnk reconciliation (Apache-2.0, E3: 1:1, 1:many, many:1, Levenshtein); ERPNext bank reconciliation tool (GPL)",
   "No OSS close product; ERPNext tasks/period closing; Temporal (tested TR0018)",
   "Docling/PaddleOCR + invoice2data; no OSS categorisation-learning loop found",
   "Vanna text-to-SQL (MIT, untested); ERPNext reports"]),
 ("开源模块复用程度 OSS reuse degree",
  ["Partial: capture + policy reusable; matching/approval workflow build; payments not in OSS",
   "High for matching core; exception/approval workflow build",
   "Low: primitives only", "Partial: capture reusable; categorisation build", "Partial: text-to-SQL reusable; accuracy/permissions build"]),
 ("技术实现复杂度 Technical complexity",
  ["Medium-High: document extraction accuracy, supplier matching, approval rules, payment file generation; payment execution excluded from MVP",
   "Low-Medium: deterministic matching + exception queue", "High: many account types, multi-system data, judgement",
   "Medium: extraction + categorisation learning", "Medium: numerical accuracy and hallucination risk (TC024 blocked, MA013)"]),
 ("所需外部数据 External data",
  ["Bills (PDF/email/e-invoice Peppol), supplier master incl. bank details, POs (mid-size), approval matrix, bank payment confirmations",
   "Bank feeds/statements, ledger transactions, invoices/bills", "Trial balance, subledgers, bank, schedules, prior-period data",
   "Receipts/bills, bank feeds, chart of accounts", "Ledger and report data, budgets"]),
 ("所需系统集成 Integrations",
  ["Xero/MYOB bills API (write), email inbox, bank (ABA file export or bank API), optional Peppol access point – analyst judgement",
   "Xero/MYOB bank transactions API (read/write)", "Ledger + bank + spreadsheets + practice tools", "Xero/MYOB, document inbox", "Xero/MYOB reporting APIs"]),
 ("内控及审计需求 Controls & audit needs",
  ["High: approval limits, SoD (enter vs approve vs pay), supplier bank-detail change verification, duplicate payment prevention (F10.01.*, F10.02.003/004, F03.02.007)",
   "Medium: reconciliation review/approval, adjustment approval (F05.03.004)", "High: sign-off, evidence, cut-off (F08.03.*)",
   "Low-Medium: categorisation review trail (UN007/UN008)", "Low: read-only"]),
 ("独立执行验证的实际价值 Independent verification value",
  ["High: verify paid amount/payee in bank feed equals approved bill and approved bank details (V5), and that approval was valid at the time (V6). Bank feed is an independent source – analyst judgement",
   "Medium: reconciliation itself is a verification activity; verifying agent-made matches/adjustments has value", "Medium-High: evidence that close tasks were actually done",
   "Medium: verify agent postings against source documents", "Low: no execution"]),
 ("用户可能的购买理由 Likely purchase reasons (hypotheses)",
  ["Save processing time per bill; prevent payment fraud/duplicates; approval trail for clients/auditors (hypothesis – WTP Unknown)",
   "Save reconciliation time (but ledger already does much)", "Shorten close; audit readiness", "Save data-entry time", "Better insight for owners"]),
 ("市场竞争 Competition (AU)",
  ["High: 21 marketplace apps + Xero native JAX Bill Protection (beta) + Eftsure; but few combine capture + controls + post-payment verification (absence of evidence)",
   "Very high: commoditised inside Xero and MYOB", "Medium for SMB/firms (Xero Partner Hub); high for mid/large (FloQast, BlackLine)",
   "Very high: Dext, Hubdoc, JAX, Iris", "High: JAX, Ask Iris, Fathom, Syft"]),
 ("MVP 范围 MVP scope (candidate, not confirmed)",
  ["Bill capture → coding suggestion → duplicate & bank-detail checks → policy-based approval routing → create bill in Xero → post-payment verification against bank feed → evidence pack. Excludes executing payments",
   "Rule + fuzzy matching on Xero bank lines → exception queue → reviewer approval → evidence pack",
   "Close checklist + balance-sheet recon + flux explanation for one ledger", "Capture + categorisation with confidence + review queue", "NL Q&A over Xero data with cited numbers"]),
 ("后续扩展路径 Expansion path (E→B→A)",
  ["→ purchase orders/3-way match, AR, bank rec (as verification), close accruals; controls layer reused across processes (B)",
   "→ AP/AR matching, close", "→ recon, accruals, reporting (B)", "→ AP, BAS, close", "→ reporting, FP&A"]),
 ("可量化的产品价值 Quantifiable value",
  [f"Per-invoice cost/time (US benchmark {s_ard}); exception rate; prevented fraudulent/duplicate payments (AU payment-redirection losses {s_eft}). AU baseline: {U}",
   "Minutes per reconciliation; auto-match rate. Baseline: " + U, "Days to close. AU baseline: " + U, "Documents processed per hour. Baseline: " + U, U]),
 ("证据可信度 Evidence confidence",
  ["Medium: AU fraud data official-sourced via vendor index; AP cost is US; no AU user evidence",
   "Medium on supply side (platform features); low on AU pain", "Low for AU", "Medium on supply; low on pain", "Low"]),
]
# Scoring criteria (1-5, 5 = favourable); "Unknown" allowed
SC = [
 ("Pain evidence strength", 0.12, [4, 3, 3, 2, 2]),
 ("Frequency", 0.08, [5, 5, 2, 5, 2]),
 ("Quantifiable value", 0.10, [4, 3, 3, 3, 2]),
 ("Willingness to pay (AU)", 0.12, [U, U, U, U, U]),
 ("Competition in AU (5 = least crowded)", 0.12, [2, 1, 3, 1, 2]),
 ("OSS reuse", 0.06, [3, 4, 2, 3, 3]),
 ("Technical complexity (5 = simplest)", 0.08, [2, 4, 2, 3, 3]),
 ("Integration ease", 0.06, [3, 4, 2, 4, 4]),
 ("Controls & independent-verification value (C built in)", 0.12, [5, 3, 4, 2, 1]),
 ("Expansion path toward B/A", 0.08, [5, 3, 4, 3, 3]),
 ("Evidence confidence", 0.06, [3, 3, 2, 3, 2]),
]
wb = Workbook(); ws = wb.active; ws.title = "README"
for i, n in enumerate([
 "First Product Selection Matrix — Phase 2 Task 2 (2026-12-09)",
 "Candidates: Accounts Payable, Bank Reconciliation, Financial Close, Intelligent Bookkeeping, Financial Analysis agents. Market focus: Australia (P0) per sponsor decision; US data used only as benchmark and labelled.",
 "Dimensions sheet: the 19 dimensions from the brief. Facts cite S#### (sources.csv in 01_Market_Research/10_Evidence/Supporting_Materials/source_data) or Phase 1 IDs (UN user needs, TR test runs, EV evidence). 'Unknown' = no evidence. 'Analyst judgement' = unsourced reasoning.",
 "Scores sheet: analyst-judgement scores (blue, 1-5). Unknown is excluded and weights renormalised; Range columns show the score if every Unknown were 1 or 5. Willingness to pay is Unknown for every candidate: no AU interviews yet.",
 "Sensitivity sheet: ranks under alternative weightings, incl. one WITHOUT the controls/verification criterion, to check the result is not driven only by the founder's preferred differentiation.",
 "No candidate is selected here as a confirmed scope. The sponsor's preference (AP, then Bank Rec) is tested, not assumed.",
], 1):
    ws.cell(row=i, column=1, value=n).font = Font(name="Arial", bold=(i == 1), size=12 if i == 1 else 10)
ws.column_dimensions["A"].width = 160
rows = [[d] + v for d, v in D]
plain_table(wb, "Dimensions", ["Dimension"] + C, rows, wrap=tuple(["Dimension"] + C), widths={"Dimension": 26, **{c: 46 for c in C}})
# Scores
sc = wb.create_sheet("Scores")
hdr(sc, 1, ["Criterion", "Weight"] + C)
BLUE = Font(name="Arial", color="0000FF")
for i, (c, w, v) in enumerate(SC, 2):
    sc.cell(row=i, column=1, value=c).font = BODY_FONT
    x = sc.cell(row=i, column=2, value=w); x.font = BLUE; x.number_format = "0%"
    for j, s in enumerate(v, 3):
        sc.cell(row=i, column=j, value=s).font = BLUE
n = len(SC) + 1
sc.cell(row=n + 1, column=1, value="Weight total").font = BODY_FONT
sc.cell(row=n + 1, column=2, value=f"=SUM(B2:B{n})").number_format = "0%"
labels = [("Score (known criteria, renormalised)", "base"), ("Range low (Unknown = 1)", "lo"), ("Range high (Unknown = 5)", "hi"),
          ("Rank (base)", "rank"), ("Weight share Unknown", "unk")]
for k, (lab, kind) in enumerate(labels, n + 3):
    sc.cell(row=k, column=1, value=lab).font = Font(name="Arial", bold=(kind == "base"))
    for j in range(3, 3 + len(C)):
        L = get_column_letter(j); rng = f"{L}2:{L}{n}"; w = f"$B$2:$B${n}"
        if kind == "base":
            f = f"=SUMPRODUCT({w},{rng})/SUMIF({rng},\"<>Unknown\",{w})"
        elif kind == "lo":
            f = f"=SUMPRODUCT({w},{rng})+SUMIF({rng},\"Unknown\",{w})*1"
        elif kind == "hi":
            f = f"=SUMPRODUCT({w},{rng})+SUMIF({rng},\"Unknown\",{w})*5"
        elif kind == "rank":
            f = f"=RANK({L}{n+3},$C${n+3}:${get_column_letter(2+len(C))}${n+3})"
        else:
            f = f"=SUMIF({rng},\"Unknown\",{w})"
        c = sc.cell(row=k, column=j, value=f)
        c.number_format = "0" if kind == "rank" else ("0%" if kind == "unk" else "0.00")
sc.cell(row=n + 9, column=1, value="Note: SUMPRODUCT treats text 'Unknown' as 0, so the base score divides by the weight of known criteria only.").font = BODY_FONT
dv = DataValidation(type="list", formula1='"1,2,3,4,5,Unknown"', allow_blank=False); sc.add_data_validation(dv); dv.add(f"C2:{get_column_letter(2+len(C))}{n}")
sc.column_dimensions["A"].width = 52
for j in range(3, 3 + len(C)): sc.column_dimensions[get_column_letter(j)].width = 18
# Sensitivity
se = wb.create_sheet("Sensitivity")
SCEN = {
 "Base (Scores weights)": None,
 "Equal weights": [1] * len(SC),
 "Without controls/verification criterion": [w if "Controls" not in c else 0 for c, w, _ in SC],
 "Market-first (pain, competition, WTP x2)": [w * (2 if c.startswith(("Pain", "Competition", "Willingness")) else 1) for c, w, _ in SC],
 "Build-first (OSS, complexity, integration x2)": [w * (2 if c.startswith(("OSS", "Technical", "Integration")) else 1) for c, w, _ in SC],
}
hdr(se, 1, ["Criterion"] + list(SCEN.keys()))
for i, (c, w, _) in enumerate(SC, 2):
    se.cell(row=i, column=1, value=c).font = BODY_FONT
    for j, (k, ws_) in enumerate(SCEN.items(), 2):
        x = se.cell(row=i, column=j, value=(f"=Scores!B{i}" if ws_ is None else ws_[i - 2]))
        x.font = BODY_FONT if ws_ is None else BLUE
r0 = n + 3
hdr(se, r0, ["Score (known, renormalised)"] + list(SCEN.keys()))
for ci, cand in enumerate(C):
    r = r0 + 1 + ci
    se.cell(row=r, column=1, value=cand).font = BODY_FONT
    sl = get_column_letter(3 + ci)
    for j in range(2, 2 + len(SCEN)):
        L = get_column_letter(j)
        f = (f"=SUMPRODUCT(${L}$2:${L}${n},Scores!{sl}$2:{sl}${n})/SUMIF(Scores!{sl}$2:{sl}${n},\"<>Unknown\",${L}$2:${L}${n})")
        se.cell(row=r, column=j, value=f).number_format = "0.00"
r1 = r0 + len(C) + 2
hdr(se, r1, ["Rank"] + list(SCEN.keys()))
for ci, cand in enumerate(C):
    r = r1 + 1 + ci
    se.cell(row=r, column=1, value=cand).font = BODY_FONT
    for j in range(2, 2 + len(SCEN)):
        L = get_column_letter(j)
        se.cell(row=r, column=j, value=f"=RANK({L}{r0+1+ci},{L}${r0+1}:{L}${r0+len(C)})")
se.column_dimensions["A"].width = 52
for j in range(2, 2 + len(SCEN)): se.column_dimensions[get_column_letter(j)].width = 22
# Sources
srows = [r for r in sr.rows if "Phase2-selection" in r["Related_IDs"] or r["Source_ID"] in ("S0253", "S0261", "S0262", "S0263")]
plain_table(wb, "Sources", ["Source_ID", "Title", "URL", "Publisher", "Published_Date", "Key_Content"],
            [{k: r[k] for k in ["Source_ID", "Title", "URL", "Publisher", "Published_Date", "Key_Content"]} for r in srows],
            wrap=("Title", "Key_Content"), widths={"URL": 50})
p = os.path.join(OUT, "First_Product_Selection_Matrix.xlsx"); wb.save(p); print(p)
