from p2_common import *
from srcreg import SourceRegister
R = SourceRegister(); T = "Phase2A-process"
U = SRC_URL
R.add(U["ATO_TAXINV"], "Tax invoices (GST)", "Australian Taxation Office", "Regulatory Filing", "Unknown", T,
  "Tax invoice within 28 days of request unless sale <= $82.50 incl GST; <$1,000: 7 required details (intended as tax invoice, seller identity, seller ABN, date, description/qty/price, GST amount or 'total price includes GST', extent taxable); >=$1,000 also buyer identity or ABN; RCTI requires written agreement, both GST-registered, issue within 28 days")
R.add(U["ATO_NOABN"], "Withholding if ABN not provided", "Australian Taxation Office", "Regulatory Filing", "Unknown", T,
  "Withhold at top marginal rate if supplier does not quote ABN and payment > $75 excl GST (exceptions apply, e.g. Statement by supplier); do not pay in full on promise of later ABN; report via PAYG annual report")
R.add(U["ATO_TPAR"], "Taxable payments annual report", "Australian Taxation Office", "Regulatory Filing", "Unknown", T,
  "TPAR required for businesses paying contractors in building & construction, cleaning, courier/road freight, IT, security/investigation/surveillance services; due 28 August")
R.add(U["ATO_RECORDS"], "Records to keep longer than five years", "Australian Taxation Office", "Regulatory Filing", "Unknown", T,
  "General business record retention 5 years; longer for amended assessments, depreciating assets and CGT assets (ownership + 5 years after disposal)")
R.add(U["ABA_COP"], "Confirmation of Payee (Scam-Safe Accord)", "Australian Banking Association", "Official Website", "2025", T,
  "CoP checks account name vs BSB/account number; results Match / Close match / No match; advisory, customer may still proceed; domestic; rollout from July 2025, >100 institutions by July 2026; coverage of bulk/batch (ABA) files not stated")
R.add(U["XERO_LIMITS"], "Xero API limits FAQ", "Xero", "API Docs", "Unknown", T,
  "Per tenant: 5 concurrent, 60 calls/min, daily limit 1,000 (Starter) or 5,000; app-wide 10,000/min; HTTP 429 on exceed")
R.add(U["XERO_DEVPRICE"], "Xero developer app plans and fees", "Xero", "Pricing Page", "2026", T,
  "Multi-org app tiers (AUD/month): Starter 5 connections free; Core 50 conn $35 (10GB egress); Plus 1,000 conn $245 (50GB); Advanced 10,000 conn $1,445 (250GB); overage $2.40/GB")
R.add(U["XERO_TERMS"], "Xero Developer Platform Terms and Conditions", "Xero", "Official Website", "2025-12-04", T,
  "Cl.7(b)(i): API Data cannot be used to train, fine tune, adapt or enhance any AI Models; 7(b)(ii) no pass to third party without user consent; use limited to developing/testing/supporting app features; applies to pre-Dec-2025 developers from 2 Mar 2026")
R.add(U["BOQ_ABA"], "Direct Entry (ABA) file specification", "Bank of Queensland", "Product Docs", "Unknown", T,
  "Detail record (type 1): BSB, account number, indicator, transaction code, amount (cents), Title of Account (32 chars free text), Lodgement Reference (18), trace BSB/account, remitter name, withholding amount; spec describes format validation only, no payee-name verification")
R.add(U["ABR_JSON"], "ABN Lookup JSON services", "Australian Business Register", "API Docs", "Unknown", T,
  "JSON endpoints AbnDetails / AcnDetails / MatchingNames, require GUID parameter; lookup displays entity name, ABN status, GST registration date; usage terms not on this page")
R.add(U["XERO_BILLPAY"], "Xero AU bill payments FAQ", "Xero", "Product Docs", "2026", T,
  "Online bill payments via Airwallex (bank transfer/PayID/BPAY, AUD domestic); batch payment file download still available; approval workflow (prepare vs authorise); Ignite $0.35/payment, Grow/Comprehensive/Ultimate/Ultra 5/10/15/20 free payments; supplier bank detail verification and CoP not described; scheduled & international payments planned later 2026")
R.save()
for k in SRC_URL: print(k, S(k))
