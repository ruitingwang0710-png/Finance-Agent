"""Phase 1.11 evidence additions: commercial product docs used for the per-L3 commercial vs OSS comparison.
All rows are vendor documentation / vendor marketing (E1/E2); nothing here was hands-on tested.
Also records Rossum's acquisition by Coupa (2026-05-12)."""
import csv, os
from evlib import Evidence, SD
e = Evidence(); V = "2026-12-09"
# Rossum -> Coupa
s = e.src("https://www.coupa.com/newsroom/coupa-acquires-rossum-to-accelerate-end-to-end-autonomous-spend-management/",
          "Coupa Acquires Rossum to Accelerate End-to-End Autonomous Spend Management", "Coupa", "Press Release", "2026-05-12",
          related="CP036;CP037", key="Coupa acquired Rossum; Rossum docs now redirect to Coupa")
e.add("CP037", "F01.01.001", "Native", s, "Rossum (IDP for transactional documents) acquired by Coupa to embed document AI into Coupa spend management",
      elevel="E1", mat="GA", impl="Hybrid", ai="Extraction", notes="Status change: standalone roadmap/pricing after acquisition Unknown", verified=V)
# BlackLine transaction matching PDF
s = e.src("https://pages.blackline.com/rs/blacklinesystems/images/BlackLine-Transaction-Matching-Module-Overview.pdf",
          "BlackLine Transaction Matching Module Overview (PDF)", "BlackLine", "Product Docs", "Unknown", related="CP041")
for fid, av, claim in [
 ("F05.02.001", "Native", "Configurable matching rules auto-match high volumes (vendor: millions of transactions per minute)"),
 ("F05.02.002", "Native", "One-to-one matching"),
 ("F05.02.003", "Native", "One-to-many, many-to-one and many-to-many matching"),
 ("F05.03.003", "Native", "Bulk journal entry creation from unmatched items with reason codes"),
 ("F05.03.004", "Native", "Manual matches routed for approval")]:
    e.add("CP041", fid, av, s, claim, elevel="E2", mat="GA", impl="Rule Engine", auto="A2", ai="None", verified=V,
          notes="Vendor module overview; throughput figure is a vendor claim, not verified")
# BlackLine automated reconciliations page
s = e.src("https://www.blackline.com/record-to-report/automated-account-reconciliations/",
          "BlackLine Automated Account Reconciliations", "BlackLine", "Official Website", "Unknown", related="CP041")
for fid, av, claim in [
 ("F08.02.008", "Native", "Auto-certification of low-risk and zero-balance accounts using materiality thresholds"),
 ("F05.03.004", "Native", "Human-in-the-loop approval for all adjustments; risk-based routing"),
 ("F10.02.001", "Native", "System-enforced segregation of duties in reconciliation workflow"),
 ("F05.03.006", "Native", "Automated audit trail of reconciliation activity")]:
    if fid in e.tax:
        e.add("CP041", fid, av, s, claim, elevel="E1", mat="GA", impl="Hybrid", auto="A2", ai="Unknown", verified=V,
              notes="Marketing page; configuration depth not documented")
# HighRadius cash application
s = e.src("https://www.highradius.com/resources/blog/how-agentic-ai-improves-accuracy-and-speed-in-cash-application/",
          "How agentic AI improves accuracy and speed in cash application", "HighRadius", "Official Website", "2026-08-27", related="CP038")
for fid, av, claim in [
 ("F04.02.001", "Native", "Probabilistic remittance/payment matching; confidence tiers: high auto-posted, medium to analyst, low flagged; customer claim 98% auto-applied (Keurig Dr Pepper)"),
 ("F05.02.004", "Native", "Fuzzy/probabilistic matching of payments to open invoices")]:
    e.add("CP038", fid, av, s, claim, elevel="E1", mat="GA", impl="ML Model", auto="A3", ai="Recommendation", verified=V,
          notes="Vendor blog; accuracy/auto-apply figures are vendor case claims, not verified")
# FloQast data sheet
s = e.src("https://cfoleadership.com/wp-content/uploads/2023/05/FloQast-Product-Overview-Data-Sheet-External-Feb-2023.pdf",
          "FloQast Product Overview Data Sheet (Feb 2023)", "FloQast", "Product Docs", "2023-02", related="CP042")
for fid, av, claim in [
 ("F08.01.001", "Native", "Close checklists with task owners and due dates"),
 ("F08.01.008", "Native", "Close status dashboard"),
 ("F08.02.008", "Native", "AutoRec: automated matching for balance sheet reconciliations"),
 ("F08.03.002", "Native", "Flux analysis with thresholds and explanations"),
 ("F08.03.004", "Native", "Sign-off history for preparers and reviewers"),
 ("F02.01.001", "Unknown", "Connect for on-premise ERPs; Excel-native workflow (FloQast is not a GL)")]:
    if fid in e.tax:
        e.add("CP042", fid, av, s, claim, elevel="E2", mat="GA", impl="Hybrid", auto="A2", ai="None", verified=V, version="Feb 2023 data sheet",
              notes="Data sheet is from 2023; newer agent capabilities documented separately (EV00001-2)")
# Digits
s = e.src("https://developer.digits.com/docs/digits-ai-categorization", "Digits AI categorization (developer docs)", "Digits", "Product Docs", "Unknown", related="CP013")
for fid, av, claim in [
 ("F01.04.004", "Native", "Categorization with confidence score; low-confidence items go to a review queue"),
 ("F06.02.001", "Native", "Ask Digits: natural-language questions over the books")]:
    e.add("CP013", fid, av, s, claim, elevel="E2", mat="GA", impl="ML Model", auto="A2", ai="Classification", verified=V)
s = e.src("https://www.cpapracticeadvisor.com/2026/12/07/digits-introduces-smb-accounting-agents-built-into-its-agentic-general-ledger/195403/",
          "Digits introduces SMB accounting agents", "CPA Practice Advisor", "News Article", "2026-12-07", related="CP013")
for fid, av, claim in [
 ("F12.01.001", "Native", "Each agent action recorded in the audit log under its own agent identity"),
 ("F13.04.002", "Native", "Firms set which agent actions need approval"),
 ("F15.03.002", "Partial", "Agents available to Digits Certified Firm partners at launch")]:
    if fid in e.tax:
        e.add("CP013", fid, av, s, claim, elevel="E1", mat="Preview", impl="LLM Agent", auto="A3", ai="Generation", verified=V,
              notes="Trade-press report of vendor announcement")
n = e.save()
# Rossum status note
p = os.path.join(SD, "commercial_products.csv"); rows = list(csv.DictReader(open(p, encoding="utf-8")))
for r in rows:
    if r["Product_ID"] == "CP037":
        r["Operational_Status"] = "Acquired"; r["Status_Note"] = "Acquired by Coupa (CP036), announced 2026-05-12; rossum.ai docs redirect to Coupa"
with open(p, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("evidence rows", n)
