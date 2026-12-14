from p2_common import *
import subprocess
O = ROOT + "/07_Competitor_Testing/"
SID = {r["URL"]: r["Source_ID"] for r in rd("sources.csv")}
def sid(u): return SID.get(u, "Unknown")
PR = [
# id, name, site, trial url, demo url, trial cond, AU avail, pricing, registration req, account req, priority, objective, MA
("CP022","Xero (JAX, Bill Protection, bill payments) + Hubdoc (CP076)","https://www.xero.com/au/","https://www.xero.com/au/signup/","Xero Demo Company (inside trial)","30-day free trial (Xero standard offer; to confirm at sign-up); demo company available in trial","Yes (core market)","Comprehensive A$107/mo; Ultimate A$143–250/mo incl GST; extra online bill payment A$0.35 ("+sid("https://www.xero.com/au/pricing-plans/update/")+")","Email, business details; Airwallex bill pay requires business verification (KYB) – NOT to be done with fake identity","Trial org; use Demo Company only","P0","Measure how much of AP (capture, approval, Bill Protection, bill payments, bank rec) Xero now covers natively; is Bill Protection available in AU and on which plan; does anything verify payee AFTER payment?","MA020"),
("CP072","ApprovalMax","https://approvalmax.com/","https://approvalmax.com/pricing/approvalmax-for-xero","Book demo on website","14-day free trial, no card","Yes (AU pricing in AUD)","Tiered by docs/month; base price not in page text → check in-app; overage per doc ("+sid("https://approvalmax.com/pricing/approvalmax-for-xero")+")","Email; connect to Xero trial org","Xero trial org from MA020","P0","Approval depth: DoA, multi-step, SoD, change-after-approval handling, approval expiry, audit trail, duplicate checks, batch payment verification (Premium)","MA021"),
("CP074","Eftsure","https://www.eftsure.com/","Not offered (no trial stated)","https://www.eftsure.com/ (book demo)","No trial; demo via sales","Yes (AU-founded)","Contact Sales ("+sid("https://www.eftsure.com/pricing")+")","Sales demo; business identity","None (demo only)","P0","Pre-payment bank-detail verification coverage; any post-payment checks; evidence/reports; integration with Xero/ABA files; guarantee conditions","MA022"),
("CP075","Lightyear","https://www.lightyear.cloud/","https://www.lightyear.cloud/pricing","Book demo on website","30-day free trial","Yes (AU landing page)","$199/$319/mo (currency on viewed page appears USD; AUD Unknown) ("+sid("https://www.lightyear.cloud/pricing")+")","Email; connect to Xero trial org","Xero trial org","P1","3-way match, supplier bank detail checking, approvals, multi-entity for firms","MA023"),
("CP073","Dext Prepare","https://dext.com/au/","https://dext.com/au/pricing/prepare","Book demo","14-day trial, no card","Yes","Business from A$33.60/mo; Practice from A$299/mo excl tax ("+sid("https://apps.xero.com/au/app/dext-prepare")+")","Email; connect to Xero trial org","Xero trial org","P1","Extraction accuracy on synthetic AU tax invoices (incl. missing ABN, ≥$1,000 buyer details), duplicates, supplier rules, practice multi-client","MA024"),
("CP023","MYOB Business (incl. Iris AI)","https://www.myob.com/au/","https://www.myob.com/au/ (trial page to confirm)","MYOB demo file (to confirm)","Free trial (to confirm on site)","Yes","Lite A$35, Pro A$70, AccountRight Plus A$165, Premier A$210/mo incl GST from 1 Mar 2026 ("+sid("https://www.myob.com/au/subscription-pricing-update")+")","Email, business details","Trial file","P1","Native AP depth (capture, approvals, bill payments, Iris AI); confirms MYOB-later decision","MA025"),
("CP032","Vic.ai","https://www.vic.ai/","Not offered","https://content.vic.ai/request-vicai-pricing","No trial stated; discovery meeting","Unknown (no AU info found)","Contact Sales ("+sid("https://content.vic.ai/request-vicai-pricing")+")","Sales meeting; business identity","None","P2 (benchmark only)","Benchmark of autonomous AP agent claims vs our verification approach; ask how 'autonomous' actions are verified","MA026"),
]
cols = ["Product ID","Product Name","Official Website","Trial URL","Demo URL","Free Trial Conditions","Australia Availability","Pricing Information","Registration Requirements","Testing Account Requirements",
        "Priority","Research Objective","Required Test Data","Test Cases","Testing Steps","Screenshot Requirements","Expected Observations","Manual Action Required","Test Status"]
TCMAP = {"CP022":"CT-B01..B08;CT-C01..C08;CT-V01..V08","CP072":"CT-C01..C08;CT-V01..V08","CP074":"CT-C05;CT-V01..V08 (demo questions)","CP075":"CT-B01..B04;CT-C01..C08","CP073":"CT-B01..B05","CP023":"CT-B01..B08;CT-C02","CP032":"CT-V01..V08 (demo questions)"}
rows = []
for p in PR:
    rows.append(dict(zip(cols, [p[0],p[1],p[2],p[3],p[4],p[5],p[6],p[7],p[8],p[9],p[10],p[11],
        "Synthetic only: SYN-INV-01..04 (05_Open_Source/test_artifacts/invoice2data/pdf) + scenario pack in Competitor_Testing_Scripts.md §2; fictitious suppliers; Xero Demo Company",
        TCMAP[p[0]], "See Competitor_Testing_Scripts.md § " + p[0], "Screenshot every result screen + settings page; name CTR-<Product>-<TestID>-<n>.png; blur any personal data",
        "Record Observed (tested) separately from Vendor claim; mark Not Available / Not Found / Unknown honestly", p[12], "Not Started (requires sponsor account)"])))
# test cases (brief 8.2)
TC = [
("CT-B01","Basic","Invoice import (email/upload)","Upload SYN-INV-01; email-forward SYN-INV-02","Bill draft created with attachment"),
("CT-B02","Basic","OCR/field extraction accuracy","Compare extracted fields to ground truth for 4 synthetic invoices","Per-field correct/incorrect"),
("CT-B03","Basic","GST handling","Check GST amount/tax code on SYN-INV-01/02; SYN-INV-03 missing ABN","Flags missing ABN? Tax-invoice validity?"),
("CT-B04","Basic","Account coding suggestion","Repeat supplier twice; check suggestion","Suggested account + whether explained"),
("CT-B05","Basic","ERP/accounting integration","Publish to Xero/MYOB trial","Draft vs authorised status written"),
("CT-B06","Basic","Bill creation","Create bill from extracted data","Fields + attachment present"),
("CT-B07","Basic","Bank reconciliation","Demo Company bank feed: match a paid bill","Auto-match? Batch handling?"),
("CT-B08","Basic","Multi-currency/fees","N/A unless offered in trial","Record Not Applicable if not testable"),
("CT-C01","Control","Duplicate invoice","Upload SYN-INV-01 twice; then with changed invoice no.","Exact and near-duplicate detection"),
("CT-C02","Control","Custom approval rules","Configure 2-level rule > A$1,000","Routing works; who can change rules"),
("CT-C03","Control","Amount threshold","Bill A$999 vs A$1,001","Threshold respected"),
("CT-C04","Control","Segregation of duties","Same user creates and tries to approve","Blocked or allowed?"),
("CT-C05","Control","Supplier bank account change control","Change bank details of fictitious supplier; then raise bill","Flag/hold? verification required? who can override?"),
("CT-C06","Control","Change after approval","Approve bill; edit amount/supplier; check status","Re-approval required?"),
("CT-C07","Control","Exception handling","Trigger a flag; resolve with reason","Reason captured? audit log?"),
("CT-C08","Control","Multi-client management","Practice view with ≥2 trial orgs (if allowed)","Per-client isolation; cross-client view"),
("CT-V01","Verification","Relies only on own logs?","Inspect audit trail source","Own log vs external state"),
("CT-V02","Verification","Reads independent system state?","After approval/publish, does tool re-read Xero/bank?","Evidence of read-back"),
("CT-V03","Verification","Detects false success?","Delete the bill in Xero after tool publishes; check tool status","Does tool notice?"),
("CT-V04","Verification","Operation vs approval consistency","Edit amount in Xero after tool approval","Detected?"),
("CT-V05","Verification","Expired authorisation","Approve, wait/change rule, then pay","Does tool check validity at payment?"),
("CT-V06","Verification","Verifies actual payee","Ask/observe: post-payment check of destination account","Yes/No/Unknown + evidence source"),
("CT-V07","Verification","Independently reviewable evidence package","Export audit report","Contents, format, integrity"),
("CT-V08","Verification","Refuses conclusion on insufficient evidence","Missing bank data scenario","Explicit 'insufficient' or silent pass?"),
]
tcols = ["Test ID","Area","Capability","Steps (synthetic)","What to record"]
COV = ["Capture/OCR","Approval workflow","Duplicate check","Bank-detail change control","Pre-payment fraud flags","Payment execution","Post-payment payee verification","Independent evidence package","Insufficient-evidence result"]
CV = {
"CP022": ["Vendor claim (smart document capture in all plans S0309; Hubdoc S0310)","Vendor claim (prepare vs authorise, S0302)","Vendor claim (warning; to test)","Vendor claim – Bill Protection flags altered bank details (S0308); availability Unknown","Vendor claim (S0308)","Yes – Airwallex AUD domestic (S0302)","Not claimed (not found)","Not claimed (not found)","Not claimed (not found)"],
"CP072": ["Vendor claim (Capture; UK note)","Vendor claim (S0304)","Vendor claim (S0304)","Not found on pricing/app pages","Not found","Payment from ApprovalMax (UK per app page); batch verification Premium","Not claimed (not found)","Audit log (S0304) – own records","Not claimed (not found)"],
"CP074": ["Not applicable","Unknown","Unknown","Core claim (S0307/S0289)","Core claim","Unknown","Unknown – to ask in demo","Unknown","Unknown"],
"CP075": ["Vendor claim (non-OCR extraction, S0311)","Vendor claim","Vendor claim","Vendor claim – supplier bank detail checking (S0311)","Unknown","Not mentioned","Not claimed (not found)","Unknown","Not claimed (not found)"],
"CP073": ["Vendor claim (S0306)","Not core","Vendor claim (S0306)","Not found","Not found","UK only (Dext Payments)","Not claimed","Not claimed","Not claimed"],
"CP023": ["Unknown","Unknown","Unknown","Unknown","Unknown","Unknown","Unknown","Unknown","Unknown"],
"CP032": ["Vendor claim (Phase 1)","Vendor claim (Phase 1)","Vendor claim (Phase 1)","Unknown","Unknown","Unknown","Unknown","Unknown","Unknown"]}
cov = [{"Product ID": k, "Product": next(p[1] for p in PR if p[0] == k), **dict(zip(COV, v)), "Evidence Type": "Desk (vendor claims E1/E2) – NOT tested"} for k, v in CV.items()]
wb = Workbook(); readme(wb, "Commercial_Product_Testing_Plan – AP competitors (Phase 2A Task 8)", [
 "7 products selected from the brief's list (Hubdoc tested inside Xero). Selection: relevance to AU AP + trial availability + AU availability. P0 = must test first.",
 "ALL tests require the sponsor to create accounts (manual actions MA020–MA026). Researcher does not register, pay, submit identity, use real data or bypass access controls.",
 "Expected_Coverage sheet = what vendors CLAIM (desk research, E1/E2) – not test results. 'Not claimed (not found)' means not found in the sources read, not proven absent.",
 "Demo videos and sales material are not tests. If testing shows a competitor already does our candidate differentiation, the research conclusion will be updated (H-A4).",
 "Built by _build/p2_competitor.py; product/evidence data in Phase 1 source_data (CP072–CP076 added Phase 2A)."])
plain_table(wb, "Products", cols, rows, wrap={"Research Objective","Pricing Information","Free Trial Conditions","Registration Requirements","Required Test Data","Expected Observations","Testing Steps","Screenshot Requirements"})
plain_table(wb, "Test_Cases", tcols, [list(t) for t in TC], wrap={"Steps (synthetic)","What to record","Capability"})
plain_table(wb, "Expected_Coverage", ["Product ID","Product"] + COV + ["Evidence Type"], cov, wrap=set(COV))
res = [{"Product ID": p[0], "Test ID": t[0], "Observed Result": "", "Status": "Not Started", "Screenshot": "", "Tester": "", "Date": ""} for p in PR for t in TC if p[0] not in ("CP074","CP032") or t[0].startswith("CT-V") or t[0] == "CT-C05"]
plain_table(wb, "Results_Log", ["Product ID","Test ID","Observed Result","Status","Screenshot","Tester","Date"], res, wrap={"Observed Result"})
ws = wb.create_sheet("Summary"); hdr(ws, 1, ["Product ID","Planned tests","Completed","% Done"]); m = len(res) + 1
for i, p in enumerate(PR, 2):
    ws.cell(row=i, column=1, value=p[0]); ws.cell(row=i, column=2, value=f'=COUNTIF(Results_Log!A2:A{m},A{i})')
    ws.cell(row=i, column=3, value=f'=COUNTIFS(Results_Log!A2:A{m},A{i},Results_Log!D2:D{m},"Completed")')
    c = ws.cell(row=i, column=4, value=f"=IF(B{i}=0,0,C{i}/B{i})"); c.number_format = "0%"
k = len(PR) + 2; ws.cell(row=k, column=1, value="Total"); ws.cell(row=k, column=2, value=f"=SUM(B2:B{k-1})"); ws.cell(row=k, column=3, value=f"=SUM(C2:C{k-1})")
c = ws.cell(row=k, column=4, value=f"=IF(B{k}=0,0,C{k}/B{k})"); c.number_format = "0%"
save_wb(wb, O + "Commercial_Product_Testing_Plan.xlsx")
print(subprocess.run(["python3", RECALC, O + "Commercial_Product_Testing_Plan.xlsx", "60"], capture_output=True, text=True).stdout.replace("\n"," ")[:110])
# manual actions MA020–MA026
MA = rd("manual_actions.csv"); have = {r["Action_ID"] for r in MA}
for p in PR:
    if p[12] in have: continue
    MA.append(dict(Action_ID=p[12], Product_ID=p[0], Product_Name=p[1], URL=p[3] if p[3].startswith("http") else p[4], Action_Required=f"Sponsor to {'start free trial' if 'trial' in p[5].lower() and 'No trial' not in p[5] else 'book sales demo'} using business email; run tests per Competitor_Testing_Scripts.md with synthetic data only; capture screenshots",
        Blocker_Type="Account/demo required", Research_Purpose=p[11], Features_To_Test=TCMAP[p[0]], Priority={"P0":"High","P1":"Medium"}.get(p[10], "Low"), Status="Open", Logged_Date="2026-12-09", Notes="Phase 2A Task 8"))
wr("manual_actions.csv", MA); print([r["Action_ID"] for r in MA][-8:])
