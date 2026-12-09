"""Phase 1.11 §6: Target_Market_Comparison.xlsx (AU / CN / US) and Customer_Segment_Analysis.xlsx (6 segments).
Desk research only. Every fact cell carries a source ID (S####) or is labelled 'Analyst judgement' / 'Unknown'.
Scores are analyst judgement inputs (blue) with editable weights; totals are formulas."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from r111_common import OUT, plain_table, hdr
from srcreg import SourceRegister
from xlsxlib import BODY_FONT
sr = SourceRegister()
def S(url, title, pub, stype, date, key=""):
    return sr.add(url, title, pub, stype, date, related="Phase1.11-market", key=key)
s_abs = S("https://www.abs.gov.au/statistics/economy/business-indicators/counts-australian-businesses-including-entries-and-exits/jul2022-jun2026",
          "Counts of Australian Businesses, Jul 2022 - Jun 2026", "Australian Bureau of Statistics", "Government Statistics", "2026-08-18",
          "2,814,778 actively trading businesses at 30 Jun 2026; 20-199 employees 68,325; 200+ 5,366")
s_asb = S("https://asbfeo.gov.au/sites/default/files/2025-12/Number%20of%20small%20businesses%20in%20Australia_Aug%202025.pdf",
          "Number of small businesses in Australia (Aug 2025)", "ASBFEO", "Government Statistics", "2025-08", "Small (0-19) 97.3%")
s_peppol = S("https://www.avalara.com/us/en/blog/australia-e-invoicing-2026-deadlines-government-adoption.html",
             "Australia sets timeline for e-invoicing adoption in government", "Avalara", "Industry Blog", "2025-09-12",
             "Commonwealth agencies: 30% supplier invoices via Peppol mid-2026; send/receive automation Dec 2026; no B2B mandate")
s_aiplan = S("https://www.minterellison.com/insights/2025/12/australia-introduces-a-national-ai-plan-four-things-leaders-need-to-know",
             "Australia introduces a national AI plan: four things leaders need to know", "MinterEllison", "Law Firm Analysis", "2025-12-03",
             "No mandatory guardrails, no AI Act; AI Safety Institute; ISO 42001/AI6 as reference")
s_ibisau = S("https://www.ibisworld.com/australia/number-of-businesses/accounting-services/561", "Accounting Services in Australia - Number of Businesses",
             "IBISWorld", "Market Research", "2026", "37,231 accounting services businesses (2026)")
s_asx = S("https://www.asx.com.au/content/dam/asx/about/media-releases/2026/21-july-media-release-asx-updated-corporate-governance-principles.pdf",
          "ASX media release: updated Corporate Governance Principles (draft 5th edition)", "ASX", "Regulator / Exchange", "2026-07-21",
          "Draft 5th edition released for consultation; content not reviewed in detail")
s_cntax = S("https://jiangsu.chinatax.gov.cn/art/2024/11/25/art_8349_480232.html", "国家税务总局关于推广应用全面数字化电子发票的公告（2024年第11号）",
            "国家税务总局", "Government Regulation", "2024-11-12", "数电发票全国推广，2024-12-01施行，与纸质发票同等效力")
s_cndata = S("https://www.cac.gov.cn/2024-03/22/c_1712776611775634.htm", "促进和规范数据跨境流动规定", "国家互联网信息办公室", "Government Regulation",
             "2024-03-22", "不含个人信息/重要数据免申报；10万/100万人门槛")
s_cngai = S("https://m.gmw.cn/2026-07/10/content_1304528476.htm", "国家网信办：截至6月30日累计988款生成式人工智能服务完成备案", "光明网", "News Article",
            "2026-07-10", "988 款备案、598 款应用登记；调用已备案模型的应用需登记并公示")
s_kd = S("https://m.sfccn.com/2026/6-12/yMMDE0NDlfMjE1OTMyMA.html", "金蝶、用友，30年后再度交锋", "21世纪经济报道", "News Article", "2026-06-12",
         "2025 金蝶营收70.06亿元（云82.5%）、用友91.82亿元；金蝶灵基、用友YonClaw；IDC：2025中国AI增强型ERP 3.157亿美元，+96.1%")
s_jm = S("https://www.jiemian.com/article/13307196.html", "界面新闻：ERP 市场与金蝶用友", "界面新闻", "News Article", "2025",
         "ERP市场规模2024年505.3亿元（智研咨询）；用友服务中国500强382家")
s_cncpa = S("https://m.gmw.cn/2026-11/11/content_1304585154.htm", "截至“十四五”末全国执业注册会计师超10万人", "光明网/新华社", "News Article", "2026-11-11",
            "会计师事务所（含分所）超1万家；执业注册会计师超10万人")
s_sba = S("https://advocacy.sba.gov/wp-content/uploads/2026/02/FINAL_FAQsAboutSmallBusiness_2026_012826.pdf", "Frequently Asked Questions About Small Business 2026",
          "SBA Office of Advocacy", "Government Statistics", "2026-01-28", "36,207,130 small businesses; 6,395,635 small employer firms; 21,041 large (500+); 2022 SUSB")
s_ibisus = S("https://www.ibisworld.com/industry-statistics/number-of-businesses/accounting-services-united-states/", "Accounting Services in the US - Number of Businesses",
             "IBISWorld", "Market Research", "2026", "85,412 accounting services businesses (2026)")
s_gong = S("https://www.saastr.com/gong-100k-deals-take-about-days-to-close", "Gong: $100k deals take about 70 days to close", "SaaStr", "Industry Blog",
           "2024-12-26", "$100k deals ~70 days on average (Gong 2025 State of Revenue)")
s_coupa = "S0266"  # Coupa acquires Rossum (registered by ev_1_11_commercial.py)
sr.save()
SID = {r["URL"]: r["Source_ID"] for r in sr.rows}
coupa = SID.get("https://www.coupa.com/newsroom/coupa-acquires-rossum-to-accelerate-end-to-end-autonomous-spend-management/", "Unknown")
AJ = "Analyst judgement"
# ---------------- Target market comparison ----------------
DIM = [
 ("Business population (proxy for SMB TAM)",
  f"2,814,778 actively trading businesses (30 Jun 2026); 97.3% small (0-19 employees) [{s_abs}; {s_asb}]",
  "Not collected this phase (SAMR market-entity counts not retrieved) – Unknown",
  f"36,207,130 small businesses; 6,395,635 small employer firms (2022 SUSB) [{s_sba}]"),
 ("Mid / large enterprise count",
  f"20-199 employees: 68,325; 200+: 5,366 (30 Jun 2026) [{s_abs}]",
  "Unknown (not retrieved). 用友称服务中国500强中382家 [" + s_jm + "]",
  f"Large (500+ employees): 21,041 firms (2022) [{s_sba}]"),
 ("Accounting firms (channel / segment size)",
  f"37,231 accounting services businesses (2026) [{s_ibisau}]",
  f"会计师事务所（含分所）超1万家；执业注册会计师超10万人（十四五末）[{s_cncpa}]",
  f"85,412 accounting services businesses (2026) [{s_ibisus}]"),
 ("Dominant finance systems",
  "SMB: Xero, MYOB, QuickBooks (comparison pages only; no share data retrieved). Mid/large: global ERPs (NetSuite, SAP, Microsoft) – Analyst judgement",
  f"金蝶（2025营收70.06亿元）、用友（91.82亿元）主导；大型企业ERP进入存量竞争 [{s_kd}]",
  "SMB: QuickBooks; mid: NetSuite, Sage Intacct, Microsoft; large: SAP, Oracle – Analyst judgement (share data not retrieved)"),
 ("Local finance-AI / agent supply",
  "No AU-specific finance-agent vendor researched; global vendors (Xero, BlackLine, FloQast) sell into AU – Unknown depth",
  f"金蝶发布企业AI操作系统“灵基”，用友开放“YonClaw”（2026-05）；IDC：2025中国AI增强型ERP 3.157亿美元，同比+96.1% [{s_kd}]",
  "Dense: 43 products researched in Phase 1, most US-based (Competitor_Feature_Matrix)"),
 ("E-invoicing / tax digitisation",
  f"Peppol: Commonwealth agencies 30% supplier invoices via Peppol by mid-2026, send/receive by Dec 2026; no B2B mandate [{s_peppol}]",
  f"数电发票2024-12-01起全国推广，与纸质发票同等效力 [{s_cntax}]；金税工程使税务数据高度数字化 – Analyst judgement",
  "No federal e-invoicing mandate – Analyst judgement (not re-verified this phase)"),
 ("Internal-control regulation (demand driver for controls)",
  f"No SOX-equivalent ICFR attestation for listed companies – Analyst judgement (to verify); ASX Corporate Governance Principles draft 5th edition in consultation (2026-07) [{s_asx}]",
  "《企业内部控制基本规范》及配套指引（上市公司内控评价与审计）– Analyst judgement, 2026 changes not verified",
  "SOX 404 ICFR; Phase 1 evidence: SOX cost rising (UN009), PCAOB AI guidance pressure (S0264)"),
 ("AI regulation",
  f"National AI Plan (Dec 2025): no mandatory guardrails, no AI Act; AI Safety Institute; ISO 42001 as reference [{s_aiplan}]",
  f"生成式AI服务备案制：截至2026-06-30累计988款备案、598款登记；调用已备案模型的应用需登记并公示 [{s_cngai}]",
  "No federal AI statute; state laws and sector regulators – Analyst judgement (not researched this phase)"),
 ("Data residency / cross-border",
  "Privacy Act 1988; government work often needs IRAP-assessed hosting – Analyst judgement",
  f"《促进和规范数据跨境流动规定》(2024-03-22)：不含个人信息/重要数据免申报；个人信息累计10万人以下免于程序，100万人以上需安全评估 [{s_cndata}]。财务数据可能涉及重要数据认定 – Analyst judgement",
  "No general data-localisation rule; customer contracts and SOC 2 drive requirements – Analyst judgement"),
 ("Foreign-vendor entry barriers",
  "Low: English, common-law, similar to US/UK buying patterns – Analyst judgement",
  "High: cloud/value-added telecom licensing, foreign ownership limits, domestic-software preference in SOEs (信创), LLM filing, Chinese-language product and support – Analyst judgement, not verified this phase",
  "Low regulatory barrier; high competitive barrier (most crowded) – Analyst judgement"),
 ("Sales cycle (indicative)",
  "Unknown – no AU-specific data",
  "Unknown – no CN data; large-enterprise ERP projects typically involve implementation partners (汉得、赛意) [" + s_kd + "]",
  f"$100k B2B deals ~70 days average (Gong) [{s_gong}]; enterprise finance tools: multi-month implementation (UN016)"),
 ("User-need evidence available in Phase 1",
  "None (0 of 22 user needs are AU-specific)", "None (0 of 22)", "22 of 22 user needs are US or global surveys"),
 ("Evidence confidence for this market",
  "Low-Medium: official statistics + policy; no customer evidence", "Low: policy + press; no customer evidence; market share not retrieved", "Medium: Phase 1 depth is mostly US"),
]
SCORES = [  # (criterion, weight, AU, CN, US) — analyst judgement 1-5, 5 = most attractive
 ("Need intensity for controls / verification", 0.20, 3, 3, 4),
 ("Ability to pay", 0.15, 4, 3, 5),
 ("Competitive intensity (5 = least crowded)", 0.15, 4, 2, 2),
 ("Regulatory / entry ease for a new foreign-founded vendor (5 = easiest)", 0.15, 4, 1, 4),
 ("Integration ease (dominant systems have APIs)", 0.10, 4, 3, 4),
 ("Reachable sales channel (accounting firms, partners)", 0.10, 3, 2, 3),
 ("Evidence confidence", 0.15, 2, 1, 3),
]
wb = Workbook(); ws = wb.active; ws.title = "README"
for i, n in enumerate([
 "Target Market Comparison — Australia, China, United States (Phase 1.11)",
 "Desk research, 2026-12-09. Facts carry source IDs (S####, see sources.csv). Rows marked 'Analyst judgement' are not sourced and must be verified before use.",
 "No market was assumed to be the target. Phase 1 evidence is US-heavy; AU and CN have no customer evidence at all.",
 "Scoring sheet: blue cells are analyst-judgement inputs (1-5) and editable weights; totals and ranks are formulas. Change the inputs to test sensitivity.",
 "Not done (see Outstanding_Research_Tasks.md): market-share data, AU/CN product research, interviews in AU/CN, legal review of CN licensing.",
], 1):
    ws.cell(row=i, column=1, value=n).font = Font(name="Arial", bold=(i == 1), size=12 if i == 1 else 10)
ws.column_dimensions["A"].width = 150
plain_table(wb, "Comparison", ["Dimension", "Australia", "China", "United States"],
            [list(d) for d in DIM], wrap=("Dimension", "Australia", "China", "United States"), widths={"Dimension": 30, "Australia": 60, "China": 60, "United States": 60})
sc = wb.create_sheet("Scoring")
hdr(sc, 1, ["Criterion", "Weight", "Australia", "China", "United States", "Basis"])
BLUE = Font(name="Arial", color="0000FF")
for i, (c, w, a, cn, us) in enumerate(SCORES, 2):
    sc.cell(row=i, column=1, value=c).font = BODY_FONT
    for j, v in enumerate([w, a, cn, us], 2):
        x = sc.cell(row=i, column=j, value=v); x.font = BLUE
    sc.cell(row=i, column=2).number_format = "0%"
    sc.cell(row=i, column=6, value=AJ + " from Comparison sheet").font = BODY_FONT
t = len(SCORES) + 2
sc.cell(row=t, column=1, value="Weighted score").font = Font(name="Arial", bold=True)
sc.cell(row=t, column=2, value=f"=SUM(B2:B{t-1})").number_format = "0%"
for j in (3, 4, 5):
    L = get_column_letter(j)
    sc.cell(row=t, column=j, value=f"=SUMPRODUCT($B$2:$B${t-1},{L}2:{L}{t-1})").number_format = "0.00"
    sc.cell(row=t + 1, column=j, value=f"=RANK({L}{t},$C${t}:$E${t})")
sc.cell(row=t + 1, column=1, value="Rank").font = BODY_FONT
sc.cell(row=t + 3, column=1, value="Without 'Evidence confidence' (weights renormalised)").font = BODY_FONT
for j in (3, 4, 5):
    L = get_column_letter(j)
    sc.cell(row=t + 3, column=j, value=f"=(SUMPRODUCT($B$2:$B${t-2},{L}2:{L}{t-2}))/SUM($B$2:$B${t-2})").number_format = "0.00"
sc.cell(row=t + 5, column=1, value="Weights must sum to 100%. Scores are judgement, not data; see README.").font = BODY_FONT
sc.column_dimensions["A"].width = 52; sc.column_dimensions["F"].width = 34
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5"); sc.add_data_validation(dv); dv.add(f"C2:E{t-1}")
wb.save(os.path.join(OUT, "Target_Market_Comparison.xlsx"))

# ---------------- Customer segments ----------------
SEG = [
 dict(Segment="Small enterprises (<20 staff; AU 0-19, US <20)",
  Pains="Bookkeeping time; categorisation; bank recon; month-end done by external accountant – Analyst judgement (no SMB user-need evidence in Phase 1)",
  Current_Alternatives="Xero/MYOB/QuickBooks with built-in AI features; outsourced bookkeeper/accountant; Digits (US) [Phase 1 CP013]",
  Budget="Low: SMB tools priced per month; Ramp core free, Digits plans without public prices [EV00129, EV00134]",
  Integration_Difficulty="Low technically (Xero/QBO APIs; Activepieces pieces exist) but platform-gated app marketplaces",
  Sales_Cycle="Short/self-serve; acquisition via app marketplaces or accountants – Analyst judgement",
  Entry_Barriers="Accounting platforms bundle AI; low ARPU; need for self-serve onboarding; trust in a new vendor",
  Controls_Verification_Need="Low: no SOX; owner approves payments directly – Analyst judgement",
  Fit_A="Medium (needs broad automation)", Fit_B="Low", Fit_C="Low", Fit_D="Low", Fit_E="Medium (e.g. reconciliation agent via marketplace)",
  Evidence="Low: no direct user evidence"),
 dict(Segment="Mid-size enterprises (20-199 AU; ~$50M-$500M revenue US)",
  Pains="Close 3-10+ days, waiting for data across systems (UN001); distrust of AI output (UN002); need know-when-to-pause (UN003); named human approval before posting (UN004); enterprise tools heavy to implement (UN016)",
  Current_Alternatives="NetSuite/Sage Intacct + FloQast/Numeric/BlackLine; spreadsheets; ERP-native agents (NetSuite Next)",
  Budget="Indirect only: implementation services $5k-$50k+ for close tools (UN016, competitor-cited); no WTP data for controls/verification",
  Integration_Difficulty="Medium: 1 ERP + bank + a few SaaS; APIs mostly available",
  Sales_Cycle="Indicative ~70 days for ~$100k deals (Gong, cross-industry) [" + s_gong + "]; likely shorter for smaller ACV – Analyst judgement",
  Entry_Barriers="Crowded close/AP vendors; buyers want outcomes (time saved) more than governance – Analyst judgement",
  Controls_Verification_Need="Medium: pre-IPO and PE-backed companies prepare for SOX; approval-before-post demand (UN004)",
  Fit_A="Medium-High", Fit_B="High", Fit_C="Medium", Fit_D="Medium", Fit_E="High",
  Evidence="Medium: 5 user needs (US) from surveys/vendor content; no interviews"),
 dict(Segment="Large enterprises (200+ AU; 500+/$1B+ US)",
  Pains="Accept partial but not full autonomy (UN005); CFO owns AI trust (UN006); SOX cost rising (UN009); ITGC access control challenged, agents add non-human identities (UN020); agent governance lags autonomy (UN018)",
  Current_Alternatives="SAP/Oracle + BlackLine/Trintech + GRC (Optro, Workiva); Big 4 advisory; platform agent governance (Microsoft Agent 365, Drata LA)",
  Budget="Highest; CFO is budget owner for AI trust (UN006, amount unknown); SOX budgets exist (UN009)",
  Integration_Difficulty="High: multiple ERPs, on-prem, security reviews, SSO, data residency",
  Sales_Cycle="Long (multi-quarter) with security/procurement review – Analyst judgement",
  Entry_Barriers="SOC 2/ISO 27001 required (F14.05 DEFER in BAI); incumbent relationships; reference customers",
  Controls_Verification_Need="High: SOX 404, external audit reliance on agent work (UN011)",
  Fit_A="Low (too broad to win vs incumbents)", Fit_B="Medium", Fit_C="High (sits beside existing ERP/agents)", Fit_D="Medium-High", Fit_E="Low",
  Evidence="Medium: several large-sample surveys (Deloitte n=1,434 etc.); no interviews"),
 dict(Segment="Accounting firms (bookkeeping / advisory)",
  Pains="Need a record of each AI step: what it saw, did, who changed/accepted (UN007); reviewers must check claims not prose (UN008)",
  Current_Alternatives="Xero/QBO practice tools; Digits Certified Firm agents (2026-12) [EV00238]; Karbon/practice management – Analyst judgement",
  Budget="Medium: per-client pricing; firms resell to SMB clients – Analyst judgement",
  Integration_Difficulty="Low-Medium: few platforms (Xero/QBO/MYOB) across many clients",
  Sales_Cycle="Short-medium; partner programs – Analyst judgement",
  Entry_Barriers="Platform partner programs control distribution; price sensitivity",
  Controls_Verification_Need="Medium: professional liability and review standards",
  Fit_A="Medium", Fit_B="Medium-High (firm-operated agents with review trail)", Fit_C="Medium", Fit_D="Low", Fit_E="High",
  Evidence=f"Low-Medium: 2 user needs; market size AU 37,231 / US 85,412 accounting businesses [{s_ibisau}; {s_ibisus}]; CN 事务所超1万家 [{s_cncpa}]"),
 dict(Segment="Audit firms (external and internal audit)",
  Pains="Cautious about relying on GenAI-produced work; await PCAOB guidance (UN011); full-population scoring yields false positives (UN017)",
  Current_Alternatives="MindBridge, Optro (AuditBoard), Diligent, in-house analytics; firm methodologies",
  Budget="Medium-High at large firms; methodology change is slow – Analyst judgement",
  Integration_Difficulty="Medium: client GL extracts; firm IT security approval",
  Sales_Cycle="Long; national-office methodology approval – Analyst judgement",
  Entry_Barriers="Methodology acceptance, independence rules, regulator scrutiny (PCAOB/ASIC/财政部)",
  Controls_Verification_Need="Very high for verification evidence; they are the consumer of agent-evidence packages",
  Fit_A="Low", Fit_B="Low", Fit_C="Medium-High (as verifier/consumer)", Fit_D="Low", Fit_E="Low",
  Evidence="Low-Medium: 2 user needs from press/vendor material"),
 dict(Segment="Finance-agent developers / vendors (B2B2B)",
  Pains="Need to prove agent actions were real and within authority (UN021, UN022); governance lags autonomy (UN018)",
  Current_Alternatives="Build own logs; Langfuse/observability; Traceseal, Agent Receipts (obsigna), Drata Agent Governance",
  Budget="Unknown: depends on whether governance is a buyer requirement in their deals",
  Integration_Difficulty="Low: SDK/API integration into their agent runtime",
  Sales_Cycle="Short for developer adoption; revenue depends on their customers – Analyst judgement",
  Entry_Barriers="Open-source substitutes (obsigna, in-toto tested Pass); platform vendors may build it in",
  Controls_Verification_Need="High where their buyers are regulated",
  Fit_A="Low", Fit_B="Low", Fit_C="High", Fit_D="Low", Fit_E="Low",
  Evidence="Low: 2 user needs; vendor launches show supply, not demand"),
]
MKT = [
 dict(Segment="Small enterprises", Australia="Large count (97.3% of 2.8M businesses); Xero/MYOB ecosystem; Peppol not mandatory B2B", China="金蝶/用友小微产品（如金蝶云星辰）+ 数电票；本地化与备案要求", United_States="Largest count; QuickBooks; Digits/Ramp compete"),
 dict(Segment="Mid-size enterprises", Australia="68,325 firms (20-199); global mid-market ERPs; fewer local competitors – Unknown depth", China="金蝶/用友中端产品；外资进入门槛高", United_States="Most crowded; Phase 1 evidence concentrated here"),
 dict(Segment="Large enterprises", Australia="5,366 firms (200+); no SOX ICFR attestation (to verify) weakens controls pull", China="ERP存量竞争；用友服务500强中382家；国产化偏好", United_States="21,041 firms (500+); SOX 404 drives controls budgets"),
 dict(Segment="Accounting firms", Australia="37,231 businesses; Xero partner channel strong – Analyst judgement", China="事务所超1万家（含分所）", United_States="85,412 businesses; Digits firm agents launched 2026-12"),
 dict(Segment="Audit firms", Australia="ASIC audit inspection regime – Analyst judgement", China="财政部/证监会对事务所严监管 – press", United_States="PCAOB pressured to issue AI guidance (S0264)"),
 dict(Segment="Finance-agent developers", Australia="Small developer base – Analyst judgement", China="大模型备案要求影响上游；本地Agent平台（灵基、YonClaw）", United_States="Largest developer base; most agent vendors"),
]
wb = Workbook(); ws = wb.active; ws.title = "README"
for i, n in enumerate([
 "Customer Segment Analysis — 6 segments (Phase 1.11)",
 "Pains cite Phase 1 user needs (UN###, desk research from public surveys and vendor content, NOT interviews). Facts cite evidence IDs (EV#####) or sources (S####). 'Analyst judgement' is unsourced.",
 "Fit_A ... Fit_E: qualitative fit with positioning options A-E (see Product_Positioning_Comparison_v2.xlsx). Analyst judgement.",
 "All 22 Phase 1 user needs are US or global; AU/CN segment pains are not evidenced.",
 "Budget: no willingness-to-pay data exists for any segment (OP05 WTP Unknown). Budget cells give indirect indicators only.",
], 1):
    ws.cell(row=i, column=1, value=n).font = Font(name="Arial", bold=(i == 1), size=12 if i == 1 else 10)
ws.column_dimensions["A"].width = 150
cols = list(SEG[0].keys())
plain_table(wb, "Segments", cols, SEG, wrap=tuple(c for c in cols if not c.startswith("Fit_")), widths={"Segment": 28})
plain_table(wb, "Segment_x_Market", list(MKT[0].keys()), MKT, wrap=("Australia", "China", "United_States"), widths={"Segment": 24, "Australia": 50, "China": 50, "United_States": 50})
# fit matrix with numeric mapping (formulas)
fm = wb.create_sheet("Fit_Matrix")
hdr(fm, 1, ["Segment", "A", "B", "C", "D", "E"])
LV = {"Low": 1, "Medium": 2, "Medium-High": 2.5, "High": 3, "Low-Medium": 1.5}
for i, s in enumerate(SEG, 2):
    fm.cell(row=i, column=1, value=s["Segment"]).font = BODY_FONT
    for j, k in enumerate("ABCDE", 2):
        v = s["Fit_" + k].split(" (")[0]
        c = fm.cell(row=i, column=j, value=LV[v]); c.font = Font(name="Arial", color="0000FF")
t = len(SEG) + 2
fm.cell(row=t, column=1, value="Segments with fit >= 2.5 (Medium-High or High)").font = BODY_FONT
for j in range(2, 7):
    L = get_column_letter(j); fm.cell(row=t, column=j, value=f'=COUNTIF({L}2:{L}{t-1},">=2.5")')
fm.cell(row=t + 1, column=1, value="Average fit").font = BODY_FONT
for j in range(2, 7):
    L = get_column_letter(j); fm.cell(row=t + 1, column=j, value=f"=AVERAGE({L}2:{L}{t-1})").number_format = "0.00"
fm.cell(row=t + 3, column=1, value="Scale: Low 1, Low-Medium 1.5, Medium 2, Medium-High 2.5, High 3 (from Segments sheet, analyst judgement)").font = BODY_FONT
fm.column_dimensions["A"].width = 50
wb.save(os.path.join(OUT, "Customer_Segment_Analysis.xlsx")); print("ok")
