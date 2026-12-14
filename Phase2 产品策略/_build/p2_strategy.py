"""Phase 2A: Business_Assumption_Register (H-A1..H-A7 kept + H-A8.. new). Source: source_data/p2_assumptions.csv"""
import subprocess
from p2_common import *
C = ["Assumption ID","Assumption","Category","Origin","Current Evidence (desk only)","Evidence Type","Impact if False","Validation Method","Linked IDs","Owner","Validation Status","Confidence","Pivot / Kill Signal"]
A = [
 ("H-A1","AU firms and growth businesses rank AP among their top-3 finance pains","Customer pain","Product_Strategy_v1.0","US cost benchmarks only (S0290)","Directional (non-AU)","High – first product choice weakens","Interviews IQ-C1/C2/C5","MA012;Business_Hypothesis_Validation","Sponsor","Pending","Unknown","<40% of round-1 respondents rank AP top-3"),
 ("H-A2","Payment fraud and misdirected payments are a buyer concern","Customer pain","Product_Strategy_v1.0","AU redirection losses A$166.8m 2025 (S0289, vendor-cited)","Directional (aggregate)","Medium – control value story weakens","Interviews IQ-C4/E4/B4","MA012","Sponsor","Pending","Low","Concern only appears when prompted"),
 ("H-A3","Customers will pay for controls and evidence, not only for time saving","Willingness to pay","Product_Strategy_v1.0","Eftsure sells payment protection (Contact Sales, S0307) – market signal, not WTP for us","Market signal","High – C capability cannot be monetised; MVP-Core rationale (D026) fails","Concept cards 2–3; price questions (Q020); later price test","MA012;Q020;D026","Sponsor","Pending","Unknown","Card 1 (time saving) ranked first by most; no budget owner for controls"),
 ("H-A4","Xero/MYOB native AI leaves sufficient room","Competition","Product_Strategy_v1.0","Bill Protection announced (S0308); Xero bill pay via Airwallex (S0302)","Vendor claim","High – differentiation shrinks","Competitor tests MA020–MA026; interviews IQ-D2/D4/D5","MA020;MA021;Q015;Q018","Sponsor","Pending","Low","Xero/ApprovalMax tests show post-payment verification and evidence already covered"),
 ("H-A5","Bank data can serve as independent verification source","Technical / data","Product_Strategy_v1.0","Statements prove debit/amount; usually not destination account (S0300, S0296; D020)","Desk analysis","Medium – post-payment payee verification mostly 'Insufficient Evidence'","Bank receipt field check MA017; Q012/Q013","MA017;Q012;Q013;D020","Sponsor","Pending","Low (weakened)","No AU bank export contains destination account"),
 ("H-A6","Accounting/bookkeeping firms are an effective channel","Channel","Product_Strategy_v1.0","63,742 registered tax/BAS practitioners (S0291)","Supply-side count","High – go-to-market changes to direct SMB","Firm interviews IQ-A2/F3/F5","MA012","Sponsor","Pending","Unknown","Firms say clients choose tools; no pilot interest"),
 ("H-A7","One control & verification layer can be reused for later processes","Product / architecture","Product_Strategy_v1.0","Rule types CR-01..15 are process-agnostic (Task 5)","Design judgement","Medium – B stage costs more","Round-2 interviews; Phase 3 design review","CR-01..15;IVR-01..12","Research","Pending","Unknown","Other processes need fundamentally different control types"),
 ("H-A8","Extraction is accurate enough that most invoices need only quick review","Technical","Phase 2A Task 4/6","Not tested on AU invoices: TR0034 Blocked; invoice2data template-only (TR0033)","None","High – time-saving value and ROI fall (coverage drives ROI)","Accuracy test with LLM key / HF access on synthetic + consented invoices","MA013;MA014;TR0034","Sponsor / Research","Pending","Unknown","Coverage below ~40% (Conservative ROI scenario)"),
 ("H-A9","Users accept 'Insufficient Evidence' as a useful, honest result rather than a product failure","Value / UX","Phase 2A Task 5/9","None","None","Medium – core verification principle becomes a selling handicap","Concept card 3 reaction; prototype screen 8","MA012;D020;D027","Sponsor","Pending","Unknown","Respondents read 'Insufficient Evidence' as 'doesn't work'"),
 ("H-A10","Customers and firms will give an AI agent access to Xero and invoices","Trust / adoption","Phase 2A Task 7/10","Directional: 77% of finance leaders accept partial autonomy (UN005, non-AU)","Directional (non-AU)","High – no usage possible","Interviews Part E; pilot consent","MA012;CRK-05","Sponsor","Pending","Unknown","Refusal to connect Xero even with draft-only + read-only verifier"),
 ("H-A11","Xero developer terms permit our use of API data with LLM inference","Legal","Phase 2A Task 3","Cl.7(b)(i) bans using API data to train/fine-tune/adapt/enhance AI models (S0299)","Contract text (unreviewed)","High – Xero-first strategy blocked or redesigned","Legal opinion","MA015;Q014;CRK-03","Sponsor / lawyer","Pending","Unknown","Legal advice: inference use prohibited"),
 ("H-A12","Support and onboarding effort per client can fall well below 1 hour/month at scale","Unit economics","Phase 2A Task 10","None – support is the largest modelled cost (all Assumption)","None","High – gross margin negative at pilot and thin at scale","Measure in pilots; self-service onboarding","Preliminary_Unit_Economics;CRK-13","Research","Pending","Unknown","Pilot support > 2 h per client per month after onboarding"),
 ("H-A13","Buyers prefer invoice-volume tiers (businesses) and per-client pricing (firms)","Pricing","Phase 2A Task 10","Competitors use both structures (ApprovalMax tiers S0303; Dext per client S0305)","Market signal","Medium – packaging changes","Interview Part F; Q020","Q020","Sponsor","Pending","Unknown","Consistent preference for flat per-entity fee"),
 ("H-A14","Customers buy controls/time saving; the 'AI Agent' label is neutral or positive","Positioning","Phase 2A Task 4 (Q017)","Only 1 of 34 steps needs AI (Task 4)","Design analysis","Low–Medium – naming/messaging changes","Concept card wording test","Q017","Sponsor","Pending","Unknown","'AI' framing reduces trust in interviews"),
 ("H-A15","An accounting firm will run a multi-client pilot with draft-only writes","Channel / pilot","Phase 2A Task 9","None","None","Medium – MVP-Extended multi-client features lose priority","Firm interviews; pilot ask after concept test","MA012;US-34;US-37","Sponsor","Pending","Unknown","No firm willing to pilot on ≥2 clients"),
]
rows = [dict(zip(C, a)) for a in A]
p2csv("assumptions.csv", rows, C)
wb = Workbook()
readme(wb, "Business_Assumption_Register – Phase 2A", [
    "H-A1..H-A7 come from Product_Strategy_v1.0 and are kept unchanged (D017). H-A8..H-A15 are new assumptions surfaced in Phase 2A Tasks 3–10.",
    "Evidence column holds DESK evidence only. No interview has been done; every status is Pending and is changed only by the sponsor after interviews/tests.",
    "Interview-level coding for H-A1..H-A7 lives in 06_Customer_Discovery/Business_Hypothesis_Validation.xlsx; this register is the strategy-level list.",
    "Source data: source_data/p2_assumptions.csv (built by _build/p2_strategy.py). Stats sheet uses formulas.",
])
plain_table(wb, "Assumptions", C, rows, wrap={"Assumption", "Current Evidence (desk only)", "Impact if False", "Validation Method", "Pivot / Kill Signal"})
n = len(rows) + 1
st = wb.create_sheet("Stats"); hdr(st, 1, ["Measure", "Count"])
M = [("Assumptions", f"=COUNTA(Assumptions!A2:A{n})"),
     ("From Product_Strategy_v1.0", f'=COUNTIF(Assumptions!D2:D{n},"Product_Strategy_v1.0")'),
     ("New in Phase 2A", f'=COUNTIF(Assumptions!D2:D{n},"Phase 2A*")'),
     ("Status Pending", f'=COUNTIF(Assumptions!K2:K{n},"Pending")'),
     ("Status Supported", f'=COUNTIF(Assumptions!K2:K{n},"Supported")'),
     ("Status Contradicted", f'=COUNTIF(Assumptions!K2:K{n},"Contradicted")'),
     ("Impact High", f'=COUNTIF(Assumptions!G2:G{n},"High*")'),
     ("Evidence type None", f'=COUNTIF(Assumptions!F2:F{n},"None")'),
     ("Owner includes Sponsor", f'=COUNTIF(Assumptions!J2:J{n},"*Sponsor*")')]
for i, (a, f) in enumerate(M, 2):
    st.cell(row=i, column=1, value=a).font = BODY_FONT; st.cell(row=i, column=2, value=f).font = BODY_FONT
st.column_dimensions["A"].width = 40
p = ROOT + "/00_Strategy/Business_Assumption_Register.xlsx"; save_wb(wb, p)
print(subprocess.run(["python3", RECALC, p, "60"], capture_output=True, text=True).stdout)
