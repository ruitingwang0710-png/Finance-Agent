"""Phase 1.5 batch 5: pricing/trial evidence, product table updates for shortlist, manual actions."""
import csv, os
from evlib import Evidence, SD
e = Evidence()
PP = "Pricing Page"

s = e.src("https://www.floqast.com/pricing", "FloQast Pricing & Packaging", "FloQast", PP, "Unknown", "CP042")
e.add("CP042", "F15.03.007", "Not Supported", s, "Three packages (Close Management, Close AI, Risk & Compliance), each 'Get a Quote'; no public prices", impl="Not Applicable", elevel="E2", price="Quote only; 'No Per-User Fees'")
e.add("CP042", "F15.03.006", "Partial", s, "AI agents bundled in 'Close AI' package ('Start fast with prebuilt agents or your own')", impl="Not Applicable", elevel="E2", plan="Close AI", price="AI agents require Close AI package")
e.add("CP042", "F10.03.001", "Native", s, "Risk & Compliance package: 'Controls, audit readiness, enterprise risk management, operational audits, and testing'", impl="Manual Workflow", auto="A1", mat="GA", elevel="E2", plan="Risk & Compliance")
e.add("CP042", "F15.03.001", "Not Supported", s, "No free trial mentioned; only 'Get a Demo'", impl="Not Applicable", elevel="E2", notes="Absence on pricing page; treat as 'demo-led sales'")
s = e.src("https://support.ramp.com/hc/en-us/articles/360043056073-How-much-does-Ramp-cost-", "How much does Ramp cost?", "Ramp", "Product Docs", "Unknown", "CP026")
e.add("CP026", "F15.03.002", "Native", s, "'Our core Ramp card and expense management software is free to use'", impl="Not Applicable", elevel="E2", plan="Ramp (free)")
e.add("CP026", "F15.03.006", "Partial", s, "'AI agents and review automation' listed as Ramp Plus capability (paid)", impl="Not Applicable", elevel="E2", plan="Ramp Plus", price="AI agents require paid Ramp Plus; price on ramp.com/pricing")
s = e.src("https://numeric.io/pricing", "Numeric pricing", "Numeric", PP, "Unknown", "CP043")
e.add("CP043", "F15.03.007", "Not Supported", s, "No dollar amounts; custom quotes reflecting 'transaction volume and number of seats'", impl="Not Applicable", elevel="E2", price="Quote; onboarding/migration scoped separately")
e.add("CP043", "F10.01.001", "Native", s, "ERP Replacement plan includes 'policy-enforcing workflows'", impl="Rule-based", mat="GA", elevel="E2", plan="ERP Replacement")
e.add("CP043", "F05.02.001", "Native", s, "Cash Management: 'Cash matching for up to 95% of bank transactions', 'AI parsing of bank statements'", impl="Hybrid", auto="A2", ai="Extraction", mat="GA", elevel="E2", plan="Cash Management module")
s = e.src("https://digits.com/pricing", "Digits pricing", "Digits", PP, "Unknown", "CP013")
e.add("CP013", "F15.03.007", "Not Supported", s, "Plans Free Firm Books / Essentials / Core; no dollar amounts listed", impl="Not Applicable", elevel="E2", price="Per client account; no seat limit")
e.add("CP013", "F15.03.002", "Partial", s, "'Free Firm Books' runs a partner firm's own books free on most advanced plan", impl="Not Applicable", elevel="E2", plan="Free Firm Books (accounting firms only)",
      notes="Possible hands-on route for researcher via accounting-firm signup — requires firm identity (manual action)")
e.save()

# ---- Update shortlisted product rows (pricing/trial/docs where evidenced) ----
p = os.path.join(SD, "commercial_products.csv")
rows = list(csv.DictReader(open(p, encoding="utf-8"))); cols = list(rows[0].keys())
U = {
 "CP042": dict(Pricing_URL="https://www.floqast.com/pricing", Pricing_Model="Quote-based packages (Close Management / Close AI / Risk & Compliance); 'No Per-User Fees'", Free_Trial_Or_Sandbox="No trial; demo only"),
 "CP026": dict(Pricing_URL="https://support.ramp.com/hc/en-us/articles/360043056073-How-much-does-Ramp-cost-", Pricing_Model="Free core; Ramp Plus paid tier incl. AI agents", Free_Trial_Or_Sandbox="Free plan (requires US business account sign-up)"),
 "CP043": dict(Pricing_URL="https://numeric.io/pricing", Pricing_Model="Custom quote by transaction volume and seats; modules or ERP replacement", Free_Trial_Or_Sandbox="No trial; demo only"),
 "CP013": dict(Pricing_URL="https://digits.com/pricing", Pricing_Model="Per client account (no seat limit); prices not public", Free_Trial_Or_Sandbox="Free Firm Books for partner accounting firms; no general trial"),
 "CP066": dict(Pricing_Model="USD 15 per user/month standalone or in Microsoft 365 E7", Free_Trial_Or_Sandbox="Not verified (requires M365 tenant)"),
 "CP010": dict(Pricing_Model="Not public; sales-contact form (per Sentra, Dec 2026)", Free_Trial_Or_Sandbox="No public trial found"),
 "CP060": dict(Pricing_Model="Not disclosed", Free_Trial_Or_Sandbox="Limited Availability by application (Anthropic-based agents)"),
 "CP070": dict(Pricing_Model="Not stated ('Talk to us')", Free_Trial_Or_Sandbox="Open-source verifier/observe packages (licence to verify)"),
 "CP071": dict(Pricing_Model="Not stated", Free_Trial_Or_Sandbox="Open-source repo github.com/agent-receipts/obsigna (licence to verify)"),
}
for r in rows:
    if r["Research_Status"] == "Shortlisted":
        r.update(U.get(r["Product_ID"], {}))
        for k in ("Docs_URL", "API_Docs_URL", "Pricing_URL", "Pricing_Model", "Free_Trial_Or_Sandbox"):
            if r[k].startswith("Not yet researched"):
                r[k] = "Not located in Phase 1.5 desk pass (see Open_Questions Q004)"
        r["Research_Status"] = "Desk Research Done"; r["Hands_On_Tested"] = "No"; r["Last_Verified"] = "2026-12-09"
w = csv.DictWriter(open(p, "w", newline="", encoding="utf-8"), fieldnames=cols); w.writeheader(); w.writerows(rows)

# ---- Manual actions ----
MA = [
 ("CP042", "FloQast", "https://www.floqast.com/pricing", "Request demo / sandbox of Close AI agents and Risk & Compliance", "Sales demo", "Verify agent audit trail contents (F12.01.*), SOX controls module (F10.03.001), TC013/TC017", "F12.01.001;F10.03.001;TC013;TC017", "High"),
 ("CP041", "BlackLine (Verity Prepare)", "https://www.blackline.com/", "Request Verity Prepare demo incl. audit trail export", "Sales demo / enterprise customer only", "Verify 'complete audit trail' and confidence scoring; ladder level", "F12.04.014;F08.02.008", "High"),
 ("CP043", "Numeric", "https://numeric.io/pricing", "Request demo of close management + transaction monitors", "Sales demo", "Verify flux analysis, MCP, policy-enforcing workflows", "F08.03.002;F13.02.003;F10.01.001", "Medium"),
 ("CP013", "Digits", "https://digits.com/pricing", "Sign up as accounting firm (Free Firm Books) to test Agent Instructions → deterministic checks", "Firm identity + billing details", "Hands-on test of NL→rule (OP03) and Agentic Close (OP01) with synthetic company", "F10.04.002;F08.02.009;TC005;TC006;TC007", "High"),
 ("CP026", "Ramp", "https://ramp.com/", "Open Ramp account and Ramp Plus trial to test policy agents", "US business entity / EIN, bank verification; paid tier", "Test TC010 (over-limit payment) and preventive vs detective policy enforcement", "F10.05.002;TC010", "Medium"),
 ("CP010", "Rillet", "https://www.rillet.com/", "Request demo + SOC 1 Type II / SOC 2 reports under NDA", "Sales demo; NDA", "Verify amount-based approval gating of agent drafts and audit log; review SOC 1 control descriptions", "F10.01.002;F12.01.001;F14.05.001", "High"),
 ("CP060", "Drata Agent Governance", "https://drata.com/products/agent-governance", "Apply for Limited Availability programme", "Enterprise application", "Test inline blocking at MCP proxy (TC018) and tamper-evident evidence feed (TC020)", "F10.05.002;F12.03.004;TC018;TC020", "High"),
 ("CP070", "Traceseal", "https://traceseal.io/", "Contact vendor for pricing/customers; researcher will test open-source verifier in 1.6", "Email contact", "Confirm maturity, customers, key custody model", "F12.03.008;F12.04.014", "Medium"),
 ("CP066", "Microsoft Agent 365", "https://learn.microsoft.com/en-ca/microsoft-agent-365/overview", "Trial in a Microsoft 365 tenant", "M365 tenant + licence (USD 15/user/month)", "Check audit log contents for agent actions; agent identity; policy controls", "F12.02.001;F12.01.001", "Low"),
 ("CP061", "MindBridge", "https://www.mindbridge.ai/", "Request demo / trial with synthetic GL", "Sales demo", "TC016 unusual journal entry detection on synthetic GL", "F11.02.003;TC016", "Medium"),
 ("CP063", "AppZen", "https://www.appzen.com/", "Request demo of AP Inbox agents", "Sales demo", "Confirm whether policy violations block payment (preventive) and bank-change workflow (TC012)", "F10.05.002;F03.01.002;TC012", "Medium"),
 ("ALL", "User interviews", "N/A", "Conduct real user interviews per 07_User_Research/User_Interview_Guide.md", "Requires founder network / recruiting", "Validate needs and willingness to pay", "UN*", "High"),
]
mp = os.path.join(SD, "manual_actions.csv")
mrows = list(csv.DictReader(open(mp, encoding="utf-8")))
have = {(r["Product_ID"], r["Action_Required"]) for r in mrows}
for (pid, name, url, act, blk, purpose, feats, pri) in MA:
    if (pid, act) in have:
        continue
    mrows.append(dict(Action_ID=f"MA{len(mrows)+1:03d}", Product_ID=pid, Product_Name=name, URL=url, Action_Required=act, Blocker_Type=blk,
                      Research_Purpose=purpose, Features_To_Test=feats, Priority=pri, Status="Open", Logged_Date="2026-12-09", Notes="Researcher did not sign up, pay, or submit identity"))
from schemas import TABLES
w = csv.DictWriter(open(mp, "w", newline="", encoding="utf-8"), fieldnames=[c for c, _, _ in TABLES["Manual_Actions"]]); w.writeheader(); w.writerows(mrows)
print(len(e.rows), "evidence;", len(mrows), "manual actions")
