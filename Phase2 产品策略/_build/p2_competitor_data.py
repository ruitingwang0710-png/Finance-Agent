"""Task 8 + R05 + Task 10 pricing: sources, new AU AP products (CP072+), evidence rows, testing plan & pricing CSVs."""
from p2_common import *
from evlib import Evidence
E = Evidence(); T = "Phase2A-competitor"
s = {}
s["AMX_PRICE"] = E.src("https://approvalmax.com/pricing/approvalmax-for-xero","ApprovalMax for Xero pricing","ApprovalMax","Pricing Page","2026",T,"Standard/Advanced/Premium; Small/Medium/Large = up to 100/300/500 documents/month; unlimited approvers; overage per doc (Std 0.43/0.25/0.22, Adv 0.70/0.39/0.33, excl tax, currency per PDF); annual 17% discount; 14-day free trial no card; batch payment verification in Premium only; base prices not in page text")
s["AMX_APP"] = E.src("https://apps.xero.com/au/app/approvalmax","ApprovalMax – Xero App Store AU","Xero","Official Website","2026",T,"Rule-based approval routing; approve via mobile/email; budget impact; audit log of who saw/approved; duplicate invoice flag vs supplier history; two-way Xero sync; 14-day trial; 4.79/5 from 667 reviews")
s["DEXT_PRICE"] = E.src("https://dext.com/au/pricing/prepare","Dext Prepare pricing (AU)","Dext","Pricing Page","2026",T,"Practice plans Essentials/Advanced per client per month, minimum 10 clients, annual billed monthly (13% off); add-ons $10/client/month; 14-day trial no card; base prices not in page text")
s["DEXT_APP"] = E.src("https://apps.xero.com/au/app/dext-prepare","Dext Prepare – Xero App Store AU","Xero","Official Website","2026",T,"Business plan from A$33.60/month; Practice from A$299/month (excl tax); 14-day trial; OCR + line items; supplier rules, duplicate detection, bank feed matching; 4.8/5 from 1,122 reviews")
s["EFT_PRICE"] = E.src("https://www.eftsure.com/pricing","Eftsure pricing","Eftsure","Pricing Page","2026",T,"No public prices; scales by annual expenditure and monthly new vendor onboarding; all features included; Eftsure Guarantee up to $1m for verified payment lost to social engineering (agreements after 10 Mar 2025); onboarding incl. vendor master health check and 2h training")
s["XERO_LDN"] = E.src("https://www.xero.com/au/media-releases/xero-announces-new-ai-innovations-xerocon-london/","Xero announces new AI innovations at Xerocon London","Xero","Press Release","2026-07-09",T,"JAX Bill Protection reviews every bill before payment and flags unusual amounts, altered bank details or unfamiliar suppliers; availability/plans/beta status not stated")
s["XERO_PLANS"] = E.src("https://www.xero.com/au/pricing-plans/update/","Xero AU plans","Xero","Pricing Page","2026",T,"Comprehensive A$107/mo (10 online bill payments), Ultimate 10/20/50 A$143/180/250 (15 bill payments), incl GST; extra bill payments A$0.35; smart document capture in all plans; bill approvals/JAX not listed per plan")
s["HUBDOC_APP"] = E.src("https://apps.xero.com/au/app/hubdoc","Hubdoc – Xero App Store AU","Xero","Official Website","2026",T,"Included in Xero Starter/Standard/Premium plans (page wording); capture by mobile/email/scanner, extraction, publish to Xero with document; 3.3/5 from 233 reviews")
s["LY_AU"] = E.src("https://www.lightyear.cloud/lp/en-au-lightyear-ap-automation","Lightyear AP automation (AU)","Lightyear","Official Website","2026",T,"No OCR reliance (PDF metadata extraction); line items; PO and 3-way matching; approval workflows; duplicate flagging; supplier bank detail checking; Xero and MYOB integration; free trial")
s["LY_PRICE"] = E.src("https://www.lightyear.cloud/pricing","Lightyear pricing","Lightyear","Pricing Page","2026",T,"Essentials 125 credits $199/mo; Standard 250 credits $319/mo (3-way matching); Professional custom; unlimited users and sub-entities; 30-day trial; currency shown as $ (page viewed appears US) – AUD price Unknown; integration fee may apply")
s["MYOB_PRICE"] = E.src("https://www.myob.com/au/subscription-pricing-update","MYOB subscription pricing update","MYOB","Pricing Page","2026",T,"From 1 Mar 2026 (incl GST/month): Business Lite $35, Business Pro $70, AccountRight Plus $165, Premier $210; AP features not described on this page")
s["VIC_PRICE"] = E.src("https://content.vic.ai/request-vicai-pricing","Request Vic.ai pricing","Vic.ai","Pricing Page","2026",T,"No public pricing; custom proposal after discovery meeting; trial and regional availability not stated")
# New products (stable IDs CP072+)
P = rd("commercial_products.csv"); have = {r["Product_ID"] for r in P}; cols = list(P[0].keys())
NEWP = [("CP072","ApprovalMax","ApprovalMax","AP Automation","Approval workflow","AU/NZ/UK","SMB; accounting firms","Approval workflows for bills/POs with audit trail; Xero/QBO/NetSuite sync","None stated","F03;F10","https://approvalmax.com/","https://approvalmax.com/pricing/approvalmax-for-xero","Tiered by documents/month + overage","14-day free trial",s["AMX_PRICE"]+";"+s["AMX_APP"]),
        ("CP073","Dext Prepare","Dext","AP Automation","Document capture","UK (global)","SMB; accounting firms","Receipt/invoice capture, OCR, line items, supplier rules, publish to Xero/MYOB","AI extraction","F01;F03","https://dext.com/au/","https://dext.com/au/pricing/prepare","Per client (practice) / per business","14-day free trial",s["DEXT_PRICE"]+";"+s["DEXT_APP"]),
        ("CP074","Eftsure","Eftsure","Payment Fraud Prevention","Supplier/payment verification","AU","Mid-market, enterprise, public sector","Supplier bank detail verification and payment protection","None stated","F03;F10;F11","https://www.eftsure.com/","https://www.eftsure.com/pricing","Contact Sales (spend + onboarding volume)","Not stated",s["EFT_PRICE"]+";"+S("EFTSURE_IDX")),
        ("CP075","Lightyear","Lightyear","AP Automation","AP + PO","AU","SMB to mid-market; accounting firms","AP automation, PO, 3-way match, approvals, Xero/MYOB integration","Data extraction (non-OCR claim)","F01;F03;F10","https://www.lightyear.cloud/","https://www.lightyear.cloud/pricing","Credits per month","30-day free trial",s["LY_AU"]+";"+s["LY_PRICE"]),
        ("CP076","Hubdoc","Xero (Hubdoc)","AP Automation","Document capture","CA/NZ (Xero-owned)","Xero users","Document capture and extraction, publish to Xero","Extraction","F01","https://www.hubdoc.com/","https://apps.xero.com/au/app/hubdoc","Included with Xero plans (per app listing)","Via Xero trial",s["HUBDOC_APP"])]
for p in NEWP:
    if p[0] in have: continue
    r = {c: "" for c in cols}
    r.update(Product_ID=p[0], Product_Name=p[1], Company=p[2], Category=p[3], Sub_Category=p[4], Product_Type="Commercial", Operational_Status="Active",
             Status_Note="Added Phase 2A (AP competitor set)", HQ_Region=p[5], Target_Segment=p[6], Core_Offering=p[7], AI_Agent_Positioning=p[8], Primary_Domains=p[9],
             Opportunity_Relevance="AP (Phase 2A)", Relevance="High", Website=p[10], Docs_URL="Not researched", API_Docs_URL="Not researched", Pricing_URL=p[11],
             Pricing_Model=p[12], Free_Trial_Or_Sandbox=p[13], Research_Status="Phase 2A addition", Hands_On_Tested="No", Key_Source_IDs=p[14],
             Research_Notes="Added 2026-12-09 for AP competitor testing plan; desk research only (E1/E2)", Last_Verified="2026-12-09")
    P.append(r)
for r in P:
    if r["Product_ID"] == "CP022" and "Phase 2A" not in r["Research_Notes"]:
        r["Pricing_URL"] = "https://www.xero.com/au/pricing-plans/update/"; r["Pricing_Model"] = "Subscription per organisation (AU plans A$107–250/mo incl GST) + A$0.35 per extra online bill payment"
        r["Research_Notes"] += " | Phase 2A: AP features researched (Bill Protection, Airwallex bill payments)"
    if r["Product_ID"] == "CP023" and "Phase 2A" not in r["Research_Notes"]:
        r["Pricing_URL"] = "https://www.myob.com/au/subscription-pricing-update"; r["Pricing_Model"] = "Subscription (Lite $35 – Premier $210/mo incl GST from 1 Mar 2026)"
        r["Research_Notes"] += " | Phase 2A: pricing updated; AP feature depth Unknown"
    if r["Product_ID"] == "CP032" and "Phase 2A" not in r["Research_Notes"]:
        r["Pricing_Model"] = "Contact Sales"; r["Research_Notes"] += " | Phase 2A: pricing not public (S" + s["VIC_PRICE"][1:] + ")"
wr("commercial_products.csv", P)
E.prod.update({p[0]: (p[1], "Commercial") for p in NEWP})
# R05 evidence (vendor claims E1/E2 – never 'tested')
EVR = [
("CP072","F10.01.001","Native",s["AMX_APP"],"Routes bills to approvers based on configurable rules","E2"),
("CP072","F10.01.003","Native",s["AMX_PRICE"],"Multi-step approvals on all tiers","E2"),
("CP072","F12.02.004","Native",s["AMX_APP"],"Logs who saw, who approved and when for audit","E2"),
("CP072","F01.04.002","Native",s["AMX_APP"],"Flags duplicate invoices against supplier history before payment","E2"),
("CP072","F03.02.006","Native",s["AMX_PRICE"],"Verify Xero batch payments (Premium tier)","E2"),
("CP073","F01.03.003","Native",s["DEXT_APP"],"OCR and AI data extraction incl. line items","E2"),
("CP073","F01.04.002","Native",s["DEXT_APP"],"Duplicate detection","E2"),
("CP074","F03.01.002","Native",s["EFT_PRICE"],"Supplier verification and payment protection; guarantee up to $1m for verified payments lost to social engineering","E1"),
("CP075","F03.02.004","Native",s["LY_AU"],"Automated 3-way matching","E1"),
("CP075","F03.01.002","Native",s["LY_AU"],"Supplier bank detail checking","E1"),
("CP075","F10.01.001","Native",s["LY_AU"],"Customisable approval workflows","E1"),
("CP076","F01.03.001","Native",s["HUBDOC_APP"],"Key information extracted and published to Xero with original document","E2"),
("CP022","F03.01.002","Native",s["XERO_LDN"],"JAX Bill Protection flags altered bank details, unusual amounts, unfamiliar suppliers before payment","E1"),
("CP022","F11.02.008","Native",s["XERO_LDN"],"Bill Protection flags anomalies before payment","E1"),
("CP022","F03.02.005","Native",S("XERO_BILLPAY"),"Online bill payments via Airwallex (AUD domestic); prepare vs authorise roles","E2"),
]
for pid, fid, av, sid, claim, el in EVR:
    E.add(pid, fid, av, sid, claim, elevel=el, mat="Beta/Unknown" if pid == "CP022" and "Bill Protection" in claim else "GA",
          notes="Phase 2A R05 desk evidence; not tested")
n = E.save(); print("evidence rows", n, "sources", s)
