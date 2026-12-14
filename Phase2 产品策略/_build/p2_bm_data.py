"""Phase 2A Task 10 data: new sources, competitor pricing rows, commercial risks -> source_data p2_*.csv"""
from p2_common import *
from srcreg import SourceRegister
R = SourceRegister(); T = "Phase2A-business-model"
NEW = {
 "TEXTRACT": R.add("https://aws.amazon.com/textract/pricing/", "Amazon Textract pricing", "Amazon Web Services", "Pricing Page", "2026", T,
   "Pricing examples use US West (Oregon): AnalyzeExpense US$0.01/page first 1M pages, US$0.008 after; DetectDocumentText US$0.0015/page first 1M, US$0.0006 after; Sydney region price not shown in captured page (Unknown)"),
 "CLAUDE_PRICE": R.add("https://platform.claude.com/docs/en/about-claude/pricing", "Claude API pricing", "Anthropic", "Pricing Page", "2026", T,
   "USD per million tokens: Haiku 5.5 input 0.10 / output 0.50 (prompts <=100k tokens); Sonnet 5.5 2 / 10; Opus 5.5 4 / 20; Batch API 50% discount. Not tested: no API key (MA013)"),
 "AZURE_DI": R.add("https://azure.microsoft.com/en-au/pricing/details/document-intelligence/", "Azure AI Document Intelligence pricing", "Microsoft", "Pricing Page", "2026", T,
   "Prebuilt (incl. invoice) priced per 1,000 pages with monthly commitment tiers; actual amounts not rendered in captured page (Unknown)"),
 "S3_PRICE": R.add("https://aws.amazon.com/s3/pricing/", "Amazon S3 pricing", "Amazon Web Services", "Pricing Page", "2026", T,
   "S3 Standard / Glacier storage table not rendered in captured page (Unknown); storage cost in unit economics is an Assumption"),
 "FX_WBC": R.add("https://www.westpaciq.com.au/markets/2026/12/australian_dollar_update_20261207", "Australian dollar update 7 Dec 2026", "Westpac IQ", "Industry Report", "2026-12-07", T,
   "AUD/USD started the week around 0.6570 (used as FX assumption, not a forecast)"),
}
R.save()
print(NEW)

U = "Unknown"; CS = "Contact Sales"; NA = "Not Applicable"; LV = "2026-12-09"
# Product, Plan, Monthly, Annual, Currency, Users, Invoices, Entities, AddUsage, Impl, Trial, AU, URL, LastVerified, SourceID, PriceBasis, Notes
P = [
 ("Xero","Comprehensive",107,U,"AUD (incl GST)",U,"10 online bill payments incl.","1 organisation","A$0.35 per extra online bill payment",U,U,"Yes",
  "https://www.xero.com/au/pricing-plans/update/",LV,"S0309;S0302","Public list price","Bill approvals/JAX Bill Protection not listed per plan (Q018)"),
 ("Xero","Ultimate 10",143,U,"AUD (incl GST)",U,"15 online bill payments incl.","1 organisation","A$0.35 per extra online bill payment",U,U,"Yes",
  "https://www.xero.com/au/pricing-plans/update/",LV,"S0309","Public list price","10/20/50 variant meaning not recorded (likely payroll headcount – to verify MA020)"),
 ("Xero","Ultimate 20",180,U,"AUD (incl GST)",U,"15 online bill payments incl.","1 organisation","A$0.35 per extra online bill payment",U,U,"Yes",
  "https://www.xero.com/au/pricing-plans/update/",LV,"S0309","Public list price","As above"),
 ("Xero","Ultimate 50",250,U,"AUD (incl GST)",U,"15 online bill payments incl.","1 organisation","A$0.35 per extra online bill payment",U,U,"Yes",
  "https://www.xero.com/au/pricing-plans/update/",LV,"S0309","Public list price","As above"),
 ("Hubdoc (Xero)","Included with Xero","Included in Xero plan",NA,"AUD",U,U,"Per Xero organisation",U,NA,"Via Xero trial","Yes",
  "https://apps.xero.com/au/app/hubdoc",LV,"S0310","App listing wording","Plan names on listing (Starter/Standard/Premium) differ from current plan names – to verify"),
 ("ApprovalMax","Standard (Small/Medium/Large)",U,U,"Unknown (per PDF)","Unlimited approvers","Up to 100 / 300 / 500 documents per month",U,"Overage per document 0.43 / 0.25 / 0.22 (excl tax)",U,"14-day free trial, no card","Yes",
  "https://approvalmax.com/pricing/approvalmax-for-xero",LV,"S0303;S0304","Base price not visible (Q019)","Annual billing 17% discount"),
 ("ApprovalMax","Advanced (Small/Medium/Large)",U,U,"Unknown (per PDF)","Unlimited approvers","Up to 100 / 300 / 500 documents per month",U,"Overage per document 0.70 / 0.39 / 0.33 (excl tax)",U,"14-day free trial, no card","Yes",
  "https://approvalmax.com/pricing/approvalmax-for-xero",LV,"S0303","Base price not visible (Q019)","Annual billing 17% discount"),
 ("ApprovalMax","Premium",U,U,U,"Unlimited approvers",U,U,U,U,"14-day free trial, no card","Yes",
  "https://approvalmax.com/pricing/approvalmax-for-xero",LV,"S0303","Base price not visible (Q019)","Batch payment verification only in Premium (vendor claim)"),
 ("Dext Prepare","Business (from)",33.60,U,"AUD (excl tax)",U,U,"1 business",U,U,"14-day free trial","Yes",
  "https://apps.xero.com/au/app/dext-prepare",LV,"S0306","'From' price on Xero App Store","Tier contents Unknown"),
 ("Dext Prepare","Practice (from)",299,U,"AUD (excl tax)",U,U,"Minimum 10 clients","Add-ons $10 per client per month",U,"14-day free trial, no card","Yes",
  "https://dext.com/au/pricing/prepare",LV,"S0305;S0306","'From' price on Xero App Store","Practice Essentials/Advanced priced per client; annual billed monthly 13% off"),
 ("Eftsure","All features",CS,CS,"AUD",U,NA,U,"Scales by annual expenditure and monthly new vendor onboarding","Onboarding incl. vendor master health check + 2h training (price Unknown)","Not stated","Yes",
  "https://www.eftsure.com/pricing",LV,"S0307","No public price","Guarantee up to $1m for verified payment lost to social engineering (terms apply)"),
 ("Lightyear","Essentials",199,U,"USD shown (AUD Unknown)","Unlimited users","125 credits per month","Unlimited sub-entities",U,"Integration fee may apply (amount Unknown)","30-day free trial","Yes",
  "https://www.lightyear.cloud/pricing",LV,"S0312;S0311","Public list price (currency to verify)","Credit-to-invoice conversion Unknown"),
 ("Lightyear","Standard",319,U,"USD shown (AUD Unknown)","Unlimited users","250 credits per month","Unlimited sub-entities",U,"Integration fee may apply (amount Unknown)","30-day free trial","Yes",
  "https://www.lightyear.cloud/pricing",LV,"S0312","Public list price (currency to verify)","3-way matching in Standard"),
 ("Lightyear","Professional",CS,CS,U,"Unlimited users",U,"Unlimited sub-entities",U,U,"30-day free trial","Yes",
  "https://www.lightyear.cloud/pricing",LV,"S0312","Custom",""),
 ("MYOB","Business Lite",35,U,"AUD (incl GST)",U,U,"1 business",U,U,U,"Yes",
  "https://www.myob.com/au/subscription-pricing-update",LV,"S0313","Public list price from 1 Mar 2026","AP features not described on pricing page"),
 ("MYOB","Business Pro",70,U,"AUD (incl GST)",U,U,"1 business",U,U,U,"Yes",
  "https://www.myob.com/au/subscription-pricing-update",LV,"S0313","Public list price from 1 Mar 2026",""),
 ("MYOB","AccountRight Plus",165,U,"AUD (incl GST)",U,U,"1 business",U,U,U,"Yes",
  "https://www.myob.com/au/subscription-pricing-update",LV,"S0313","Public list price from 1 Mar 2026",""),
 ("MYOB","AccountRight Premier",210,U,"AUD (incl GST)",U,U,"1 business",U,U,U,"Yes",
  "https://www.myob.com/au/subscription-pricing-update",LV,"S0313","Public list price from 1 Mar 2026",""),
 ("Vic.ai","Custom",CS,CS,U,U,U,U,U,U,"Not stated",U,
  "https://content.vic.ai/request-vicai-pricing",LV,"S0314","No public price","Benchmark only (D025)"),
]
COLS = ["Price ID","Product Name","Pricing Plan","Monthly Price","Annual Price","Currency","Included Users","Included Invoices","Included Entities",
        "Additional Usage Fees","Implementation Fees","Trial Availability","Australia Availability","Source URL","Last Verified","Source ID","Price Basis","Notes"]
rows = []
for i, p in enumerate(P, 1):
    rows.append(dict(zip(COLS, ["PR-%02d" % i] + [str(x) for x in p])))
p2csv("pricing.csv", rows, COLS)

# Commercial risks
RC = ["Risk ID","Category","Risk","Evidence / Source","Likelihood (research judgement)","Impact (research judgement)","Mitigation (proposed)","Related IDs","Legal / Professional Review","Status","Owner"]
J = "Research judgement"
K = [
 ("Native competition","Xero or MYOB ships native AP automation/controls (JAX Bill Protection, Airwallex bill pay) that covers our core value",
  "S0308 (Bill Protection announced 2026-07); S0302 (bill pay via Airwallex); S0309","High","High",
  "Position on independent verification + evidence (not in public competitor material, Task 8); test MA020; keep 'works with Xero' not 'replaces'","Q015;Q018;H-A4","Not Applicable","Open","Sponsor"),
 ("API dependency","Xero API rate limits (60/min/tenant), plan costs and term changes constrain the product",
  "S0297; S0298; S0299","Medium","High","Batch/backoff design; budget connection tiers; monitor terms; MYOB later as second integration (D015)","BR-42;RQ-07","Not Applicable","Open","Research"),
 ("Data use terms","Xero developer terms cl.7(b)(i) ban using API data to train/fine-tune/adapt/enhance AI models; whether inference use is allowed is unclear",
  "S0299","Unknown","High","Legal opinion before any build (MA015); design so that no Xero data is used for training","Q014;MA015","Pending","Open – Pending legal","Sponsor / lawyer"),
 ("Marketplace admission","Xero App Store certification may be required or slow; listing requirements Unknown",
  "S0298 (developer plans); certification steps not researched","Unknown","Medium","Research certification requirements in Phase 2B; register developer account (MA019)","MA019","Not Applicable","Open","Research"),
 ("Customer data access","Customers or firms may refuse to give an AI agent access to Xero and invoices",
  "Phase 1 user needs (trust concerns); no AU interview data yet","Unknown","High","Draft-only writes, read-only verifier, agent tool restrictions (US-14); test in interviews (Part E)","H-A3;MA012","Not Applicable","Open","Sponsor"),
 ("Bank data access","Bank receipts with destination account may not be available via API; CDR accreditation is costly",
  "S0300; S0296; Q012","High","High","Treat 'Insufficient Evidence' as honest default; manual upload; research CDR intermediaries","Q012;Q013;MA017;BR-35","Pending","Open","Sponsor"),
 ("Security requirements","Firms and mid-size customers will ask for security questionnaires/certifications (e.g. SOC 2, ISO 27001) we do not have",
  "No source yet (Phase 2B research)","Medium","Medium","Plan security baseline (US-38); research certification cost/time in Phase 2B","US-38","Not Applicable","Open","Research"),
 ("Liability for financial errors","Wrong extraction/coding or a missed fraud leads to customer loss and a claim against us",
  "BR-10; competitor Eftsure offers $1m guarantee (S0307)","Medium","High","Draft-only, human approval, no payment execution (D016); clear contract terms; insurance research","D016;CT-*","Pending","Open – Pending legal","Sponsor / lawyer"),
 ("Professional qualification boundary","GST, withholding or accounting judgements could be read as tax/accounting advice",
  "ATO rules S0292/S0293; brief constraint","Medium","High","Checks only flag missing elements; conclusions by qualified people; wording in UI (US-06)","US-06;US-39;BR-05","Pending","Open – Pending legal","Sponsor / lawyer"),
 ("Procurement cycle","Mid-size companies and firms have slow buying cycles; pilots may not convert",
  "No AU data","Unknown","Medium","Start with E1/E2 and firms with self-serve trial; measure in Phase 2B","H-A6","Not Applicable","Open","Sponsor"),
 ("Multi-client data isolation","Accounting firm users could see or act on the wrong client's data",
  "RK- risks in Task 5; US-37","Medium","High","Per-entity roles, entity banner, separate Xero connections and rules (Interaction flow 7)","US-37;CT-24;CT-25","Not Applicable","Open","Research"),
 ("Open-source licences","Copyleft (e.g. AGPL/GPL) components could constrain a commercial SaaS",
  "Phase 1 license_assessment.csv; Task 6 reuse map","Low","Medium","Licence review before adopting each component; prefer Apache/MIT (OPA, in-toto)","OS*","Pending","Open – Pending legal","Research / lawyer"),
 ("Operations and support cost","Exception handling and onboarding per client may be labour-heavy and erode margin",
  "Unit economics model (all Assumption)","Unknown","High","Measure support minutes per client in pilots; self-service onboarding","Preliminary_Unit_Economics","Not Applicable","Open","Research"),
 ("LLM cost and availability","Model prices or availability change; accuracy unknown (not tested)",
  "S-CLAUDE pricing; TR0034 Blocked","Medium","Medium","Only one step needs AI (Q017); deterministic checks elsewhere; model-agnostic interface","MA013;MA014;Q017","Not Applicable","Open","Research"),
 ("Value proof","Customers may not pay for controls/verification (H-A3) – only for time saving, which is commoditised",
  "Task 8 competitors; H-A3 Pending","Unknown","High","Concept card tests (Task 7); MVP-Core designed to test H-A3","H-A3;D026","Not Applicable","Open","Sponsor"),
]
krows = []
for i, k in enumerate(K, 1):
    k = list(k)
    k[2] = k[2].replace("S-CLAUDE", NEW["CLAUDE_PRICE"])
    krows.append(dict(zip(RC, ["CRK-%02d" % i] + k)))
p2csv("commercial_risks.csv", krows, RC)
print(len(rows), "pricing rows;", len(krows), "risks")
