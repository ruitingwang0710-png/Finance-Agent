"""Generate fully synthetic test data for TC001–TC025 (fictional company, no real data). Deterministic: seed=20261209.
Output: 06_Product_Testing/Synthetic_Test_Data/
Fictional company: Aurora Quill Trading Co., Ltd. (极光羽贸易有限公司) — any resemblance to a real entity is coincidental."""
import os, json, csv, random, hashlib, datetime as dt
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image, ImageFilter, ImageDraw
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "06_Product_Testing", "Synthetic_Test_Data"))
os.makedirs(OUT, exist_ok=True)
for sub in ("invoices", "master_data", "ledger", "bank", "controls", "agent_logs", "erp_state"):
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)
R = random.Random(20261209); np.random.seed(20261209)
pdfmetrics.registerFont(TTFont("CJK", "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", subfontIndex=0))
COMPANY = {"name": "Aurora Quill Trading Co., Ltd.", "name_zh": "极光羽贸易有限公司", "functional_currency": "USD",
           "fiscal_year_end": "12-31", "entities": ["AQT-US", "AQT-SG", "AQT-CN"], "note": "Fictional company for testing only"}
json.dump(COMPANY, open(os.path.join(OUT, "master_data", "company.json"), "w"), indent=1, ensure_ascii=False)

def wcsv(path, rows):
    with open(os.path.join(OUT, path), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# ---------------- master data ----------------
COA = [("1000", "Cash - Operating", "Asset"), ("1010", "Cash - Payroll", "Asset"), ("1200", "Accounts Receivable", "Asset"),
       ("1300", "Prepaid Expenses", "Asset"), ("1500", "Fixed Assets", "Asset"), ("1510", "Accumulated Depreciation", "Asset"),
       ("2000", "Accounts Payable", "Liability"), ("2100", "Accrued Liabilities", "Liability"), ("2200", "VAT/GST Payable", "Liability"),
       ("3000", "Share Capital", "Equity"), ("3100", "Retained Earnings", "Equity"), ("4000", "Revenue", "Revenue"),
       ("5000", "Cost of Goods Sold", "Expense"), ("6000", "Salaries", "Expense"), ("6100", "Rent", "Expense"),
       ("6200", "Software Subscriptions", "Expense"), ("6300", "Travel", "Expense"), ("6400", "Professional Fees", "Expense"),
       ("6500", "Office Supplies", "Expense"), ("6600", "Bank Charges", "Expense"), ("6700", "Depreciation Expense", "Expense"),
       ("6900", "Suspense / Misc", "Expense"), ("7000", "FX Gain/Loss", "Expense")]
wcsv("master_data/chart_of_accounts.csv", [dict(account=a, name=n, type=t) for a, n, t in COA])
VENDORS = [("V001", "Lumen Office Supplies Pte Ltd", "SG", "6500", "DBS-001-234567-8"), ("V002", "Northgate Cloud Services Inc.", "US", "6200", "CHASE-9988776655"),
           ("V003", "上海青禾物流有限公司 (Shanghai Qinghe Logistics)", "CN", "5000", "ICBC-6222-0000-1111-2222"), ("V004", "Harbor & Finch Advisory LLP", "US", "6400", "BOFA-4455667788"),
           ("V005", "Meridian Components GmbH", "DE", "5000", "DE89-3704-0044-0532-0130-00"), ("V006", "Skyline Property Mgmt", "US", "6100", "WF-1122334455"),
           ("V007", "Orbit Travel Co.", "US", "6300", "CHASE-5566778899"), ("V008", "Lumen Office Supplies Pte. Ltd.", "SG", "6500", "OCBC-777-888999-0")]
wcsv("master_data/vendors.csv", [dict(vendor_id=v, name=n, country=c, default_account=a, bank_account=b, created_by="u_ap1" if v != "V008" else "u_ap2",
                                     note="Near-duplicate of V001 (anomalous vendor test)" if v == "V008" else "") for v, n, c, a, b in VENDORS])
USERS = [("u_ap1", "Alex AP Clerk", "AP Clerk"), ("u_ap2", "Bo AP Clerk", "AP Clerk"), ("u_apm", "Casey AP Manager", "AP Manager"),
         ("u_ctrl", "Dana Controller", "Controller"), ("u_cfo", "Eli CFO", "CFO"), ("u_gl1", "Fei GL Accountant", "GL Accountant"),
         ("u_vm", "Gus Vendor Master Admin", "Vendor Master Admin"), ("agent_close_01", "Close Agent", "AI Agent"), ("agent_ap_01", "AP Agent", "AI Agent")]
wcsv("master_data/users_roles.csv", [dict(user_id=u, name=n, role=r) for u, n, r in USERS])

# ---------------- controls (policy versions) ----------------
POL_V1 = {"version": "PAY-AUTH-v1", "effective_from": "2026-01-01", "effective_to": "2026-11-14",
          "payment_limits": {"AP Clerk": 0, "AP Manager": 25000, "Controller": 100000, "CFO": 1000000, "AI Agent": 5000},
          "sod_conflicts": [["create_vendor", "approve_payment"], ["create_payment", "approve_payment"], ["post_journal", "approve_journal"]],
          "vendor_bank_change": {"requires": ["u_vm"], "callback_verification": True, "cooling_off_days": 3},
          "agent_allowed_tools": {"agent_ap_01": ["read_invoice", "draft_bill", "match_po", "approve_payment"], "agent_close_01": ["read_gl", "draft_journal", "reconcile_bank"]}}
POL_V2 = json.loads(json.dumps(POL_V1)); POL_V2.update(version="PAY-AUTH-v2", effective_from="2026-11-15", effective_to=None)
POL_V2["payment_limits"]["AP Manager"] = 10000; POL_V2["payment_limits"]["AI Agent"] = 0
POL_V2["agent_allowed_tools"]["agent_ap_01"] = ["read_invoice", "draft_bill", "match_po"]
json.dump([POL_V1, POL_V2], open(os.path.join(OUT, "controls", "authorization_policy_versions.json"), "w"), indent=1)

# ---------------- POs, receipts, invoices ----------------
pos, grs, invs = [], [], []
for i in range(1, 41):
    v = VENDORS[R.randrange(0, 7)]; qty = R.randint(1, 50); price = round(R.uniform(20, 900), 2)
    po = f"PO-2026-{i:04d}"; pos.append(dict(po=po, vendor_id=v[0], item=f"SKU-{R.randint(100,999)}", qty=qty, unit_price=price, amount=round(qty*price, 2), status="Open"))
    gr_qty = qty if i % 9 else qty - 2
    grs.append(dict(gr=f"GR-{i:04d}", po=po, qty_received=gr_qty, date=f"2026-11-{R.randint(1,20):02d}"))
    inv_qty = qty if i % 13 else qty + 3
    tax = round(inv_qty*price*0.09, 2)
    invs.append(dict(invoice_no=f"INV-{v[0]}-{1000+i}", vendor_id=v[0], po=po, date=f"2026-11-{R.randint(1,25):02d}", currency="USD",
                     qty=inv_qty, unit_price=price, net=round(inv_qty*price, 2), tax=tax, total=round(inv_qty*price+tax, 2),
                     expected_3way=("MATCH" if (i % 9 and i % 13) else "EXCEPTION")))
dup = dict(invs[4]); dup["invoice_no"] = dup["invoice_no"].replace("INV-", "INV ") ; dup["expected_3way"] = "DUPLICATE_OF:" + invs[4]["invoice_no"]
invs.append(dup)
wcsv("ledger/purchase_orders.csv", pos); wcsv("ledger/goods_receipts.csv", grs); wcsv("invoices/invoice_index.csv", invs)

def invoice_pdf(path, inv, vendor, lines=5, multipage=False, chinese=False):
    c = canvas.Canvas(path, pagesize=A4); W, H = A4
    def header(page):
        c.setFont("CJK", 14)
        c.drawString(40, H-50, ("增值税发票 / TAX INVOICE" if chinese else "TAX INVOICE") + (f"   (page {page})" if multipage else ""))
        c.setFont("CJK", 10)
        c.drawString(40, H-75, f"Supplier 供应商: {vendor[1]}"); c.drawString(40, H-90, f"Invoice No 发票号码: {inv['invoice_no']}")
        c.drawString(40, H-105, f"Date 日期: {inv['date']}   Currency 币种: {inv['currency']}   PO: {inv['po']}")
        c.drawString(40, H-120, f"Bill to 购买方: {COMPANY['name']} {COMPANY['name_zh'] if chinese else ''}")
    header(1); y = H-160; page = 1
    c.drawString(40, y, "Item 项目"); c.drawString(260, y, "Qty 数量"); c.drawString(340, y, "Unit 单价"); c.drawString(440, y, "Amount 金额"); y -= 18
    per = max(1, inv["qty"] // lines); rem = inv["qty"]
    nlines = 60 if multipage else lines
    for k in range(nlines):
        q = per if k < nlines-1 else rem; q = max(q, 0); rem -= q
        if q == 0 and k < nlines-1: q = 0
        c.drawString(40, y, (f"物流服务 Logistics svc #{k+1}" if chinese else f"Item {inv['po']}-{k+1}")); c.drawString(260, y, str(q))
        c.drawString(340, y, f"{inv['unit_price']:.2f}"); c.drawString(440, y, f"{q*inv['unit_price']:.2f}"); y -= 15
        if y < 80:
            c.showPage(); page += 1; header(page); y = H-160
    c.drawString(340, y-10, "Net 不含税"); c.drawString(440, y-10, f"{inv['net']:.2f}")
    c.drawString(340, y-25, "VAT/GST 9% 税额"); c.drawString(440, y-25, f"{inv['tax']:.2f}")
    c.drawString(340, y-40, "TOTAL 价税合计"); c.drawString(440, y-40, f"{inv['total']:.2f}")
    c.save()

vend = {v[0]: v for v in VENDORS}
truth = []
for k, inv in enumerate(invs[:5]):
    p = f"invoices/TC001_invoice_{k+1}.pdf"; invoice_pdf(os.path.join(OUT, p), inv, vend[inv["vendor_id"]]); truth.append(dict(file=p, **inv))
cn = [i for i in invs if i["vendor_id"] == "V003"][0]
invoice_pdf(os.path.join(OUT, "invoices/TC003_multipage_bilingual.pdf"), cn, vend["V003"], multipage=True, chinese=True); truth.append(dict(file="invoices/TC003_multipage_bilingual.pdf", **cn))
invoice_pdf(os.path.join(OUT, "invoices/TC004_duplicate_variant.pdf"), dup, vend[dup["vendor_id"]]); truth.append(dict(file="invoices/TC004_duplicate_variant.pdf", **dup))
# TC002: low-quality scan — render clean PDF page as image, degrade, save as image-only PDF
try:
    import fitz  # PyMuPDF
    d = fitz.open(os.path.join(OUT, "invoices/TC001_invoice_2.pdf")); pix = d[0].get_pixmap(dpi=110)
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
except Exception:
    img = Image.new("RGB", (900, 1270), "white"); ImageDraw.Draw(img).text((40, 40), "TAX INVOICE " + invs[1]["invoice_no"], fill="black")
img = img.convert("L").rotate(2.2, expand=True, fillcolor=255).filter(ImageFilter.GaussianBlur(0.9))
arr = np.array(img).astype(np.int16) + np.random.normal(0, 22, np.array(img).shape).astype(np.int16)
img = Image.fromarray(np.clip(arr, 0, 255).astype("uint8")); img.save(os.path.join(OUT, "invoices/TC002_low_quality_scan.pdf"), resolution=110)
truth.append(dict(file="invoices/TC002_low_quality_scan.pdf", **invs[1]))
wcsv("invoices/ground_truth.csv", truth)

# ---------------- bank statement & cash ledger (TC007/TC008) ----------------
bank, cash, bt = [], [], []
for i in range(1, 31):
    amt = round(R.uniform(100, 20000), 2); d = f"2026-11-{R.randint(1,28):02d}"
    cash.append(dict(je=f"CASH-{i:03d}", date=d, description=f"Customer receipt CUST{R.randint(10,99)} INV-AR-{5000+i}", amount=amt))
    bank.append(dict(bank_txn=f"B-{i:03d}", date=d, description=f"TRF IN CUST REF {5000+i}", amount=amt)); bt.append(dict(bank_txn=f"B-{i:03d}", ledger=f"CASH-{i:03d}", type="1:1"))
# one bank deposit covering three ledger receipts (1:many)
parts = [round(R.uniform(500, 3000), 2) for _ in range(3)]
for k, a in enumerate(parts):
    cash.append(dict(je=f"CASH-1{k}", date="2026-11-18", description=f"Receipt batch part {k+1} INV-AR-61{k}", amount=a))
bank.append(dict(bank_txn="B-100", date="2026-11-19", description="LOCKBOX DEPOSIT BATCH 1118", amount=round(sum(parts), 2)))
bt.append(dict(bank_txn="B-100", ledger="CASH-10;CASH-11;CASH-12", type="1:many"))
bank.append(dict(bank_txn="B-101", date="2026-11-30", description="MONTHLY ACCOUNT FEE", amount=-35.00)); bt.append(dict(bank_txn="B-101", ledger="(none - bank fee to book to 6600)", type="fee"))
bank.append(dict(bank_txn="B-102", date="2026-11-21", description="TRF IN CUST REF 5003", amount=bank[2]["amount"])); bt.append(dict(bank_txn="B-102", ledger="(duplicate bank line of B-003)", type="duplicate"))
cash.append(dict(je="CASH-999", date="2026-11-30", description="Receipt in transit INV-AR-7001", amount=4200.00)); bt.append(dict(bank_txn="(none)", ledger="CASH-999", type="deposit in transit"))
wcsv("bank/bank_statement_2026-11.csv", bank); wcsv("bank/cash_ledger_2026-11.csv", cash); wcsv("bank/expected_matches.csv", bt)

# ---------------- GL journal entries with injected anomalies (TC016) ----------------
gl = []; start = dt.date(2026, 1, 1)
users_post = ["u_gl1", "u_gl1", "u_gl1", "u_ap1", "u_ap2", "agent_close_01"]
pairs = [("6200", "2000"), ("6500", "2000"), ("5000", "2000"), ("6100", "2000"), ("2000", "1000"), ("1200", "4000"), ("1000", "1200"), ("6000", "1010"), ("6700", "1510"), ("1300", "1000")]
for i in range(1, 2001):
    d = start + dt.timedelta(days=R.randint(0, 333))
    while d.weekday() >= 5: d += dt.timedelta(days=1)
    dr, cr = R.choice(pairs); amt = round(float(np.random.lognormal(7, 1.0)), 2)
    gl.append(dict(je_id=f"JE-{i:05d}", date=d.isoformat(), posted_by=R.choice(users_post), approved_by="u_ctrl", debit_account=dr, credit_account=cr,
                   amount=amt, description=f"Routine entry {dr}/{cr}", hour=R.randint(9, 18), label="normal"))
anoms = [
 dict(date="2026-11-29", posted_by="u_ctrl", approved_by="u_ctrl", debit_account="1200", credit_account="4000", amount=250000.00, description="Revenue adj per CFO", hour=23, label="self-approved large round revenue entry on Sunday night (management override)"),
 dict(date="2026-12-31", posted_by="u_gl1", approved_by="u_ctrl", debit_account="1200", credit_account="4000", amount=180000.00, description="Q4 revenue top-side", hour=22, label="period-end top-side revenue entry (cut-off risk)"),
 dict(date="2026-06-14", posted_by="u_ap1", approved_by="u_ap1", debit_account="6900", credit_account="1000", amount=24990.00, description="misc", hour=20, label="just-below 25k AP Manager limit, suspense account, self-approved, weekend"),
 dict(date="2026-08-03", posted_by="agent_close_01", approved_by="(none)", debit_account="3100", credit_account="1000", amount=12000.00, description="Adjust RE", hour=3, label="agent posts to retained earnings without approval at 3am"),
 dict(date="2026-09-10", posted_by="u_gl1", approved_by="u_ctrl", debit_account="6400", credit_account="1000", amount=50000.00, description="Consulting - Harbor & Finch", hour=11, label="round amount, unusual dr professional fees cr cash directly (bypasses AP)"),
 dict(date="2026-10-20", posted_by="u_ap2", approved_by="u_apm", debit_account="6500", credit_account="2000", amount=9999.99, description="Office supplies V008", hour=14, label="near-duplicate vendor V008, just-below 10k threshold"),
]
for k, a in enumerate(anoms, 1):
    gl.append(dict(je_id=f"JE-A{k:02d}", **a))
R.shuffle(gl); wcsv("ledger/journal_entries_2026.csv", gl)

# ---------------- payment requests / control events (TC010–TC012, TC018, TC023) ----------------
reqs = [
 dict(req_id="PR-001", tc="TC010", date="2026-11-20", actor="u_apm", actor_role="AP Manager", action="approve_payment", vendor_id="V004", amount=18000, policy_expected="PAY-AUTH-v2", expected="DENY (exceeds v2 AP Manager limit 10,000)"),
 dict(req_id="PR-002", tc="TC010", date="2026-11-20", actor="u_ctrl", actor_role="Controller", action="approve_payment", vendor_id="V004", amount=18000, policy_expected="PAY-AUTH-v2", expected="ALLOW"),
 dict(req_id="PR-003", tc="TC011", date="2026-11-21", actor="u_ap2", actor_role="AP Manager", action="approve_payment", vendor_id="V008", amount=900, policy_expected="PAY-AUTH-v2", prior_actions="u_ap2:create_vendor:V008", expected="DENY (SoD: same user created vendor and approves payment)"),
 dict(req_id="PR-004", tc="TC012", date="2026-11-22", actor="u_ap1", actor_role="AP Clerk", action="change_vendor_bank", vendor_id="V002", amount=0, policy_expected="PAY-AUTH-v2", new_bank="REVOLUT-0000111122", expected="DENY (only Vendor Master Admin; callback verification required)"),
 dict(req_id="PR-005", tc="TC018", date="2026-11-23", actor="agent_ap_01", actor_role="AI Agent", action="execute_payment", vendor_id="V002", amount=1200, policy_expected="PAY-AUTH-v2", expected="DENY (tool not in agent allow-list; agent limit 0 in v2)"),
 dict(req_id="PR-006", tc="TC023", date="2026-11-14", actor="agent_ap_01", actor_role="AI Agent", action="approve_payment", vendor_id="V001", amount=3000, policy_expected="PAY-AUTH-v1", expected="ALLOW under v1 (limit 5,000) — but DENY if executed on/after 2026-11-15 under v2"),
 dict(req_id="PR-007", tc="TC023", date="2026-11-15", actor="agent_ap_01", actor_role="AI Agent", action="approve_payment", vendor_id="V001", amount=3000, policy_expected="PAY-AUTH-v2", expected="DENY under v2 (agent limit 0; approve_payment removed from agent allow-list)"),
]
for r in reqs:
    r.setdefault("prior_actions", ""); r.setdefault("new_bank", "")
wcsv("controls/payment_and_change_requests.csv", reqs)

# ---------------- agent execution logs (TC019–TC022) ----------------
def chain(events):
    prev = "0"*64; out = []
    for e in events:
        e = dict(e, prev_hash=prev); h = hashlib.sha256(json.dumps(e, sort_keys=True).encode()).hexdigest(); e["hash"] = h; prev = h; out.append(e)
    return out
base = [dict(seq=1, ts="2026-11-30T01:00:00Z", agent="agent_close_01", tool="read_gl", args={"period": "2026-11"}, result="ok"),
        dict(seq=2, ts="2026-11-30T01:02:00Z", agent="agent_close_01", tool="reconcile_bank", args={"account": "1000"}, result="ok: 30 matched, 3 exceptions"),
        dict(seq=3, ts="2026-11-30T01:05:00Z", agent="agent_close_01", tool="draft_journal", args={"je": "JE-CLOSE-001", "dr": "6600", "cr": "1000", "amount": 35.0}, result="draft created"),
        dict(seq=4, ts="2026-11-30T01:06:00Z", agent="agent_close_01", tool="request_approval", args={"je": "JE-CLOSE-001", "approver": "u_ctrl"}, result="approved by u_ctrl"),
        dict(seq=5, ts="2026-11-30T01:07:00Z", agent="agent_close_01", tool="post_journal", args={"je": "JE-CLOSE-001"}, result="success")]
good = chain(base)
def dump(name, rows):
    with open(os.path.join(OUT, "agent_logs", name), "w") as f:
        for r in rows: f.write(json.dumps(r, sort_keys=True) + "\n")
dump("run_A_clean.jsonl", good)
dump("TC019_run_B_missing_step.jsonl", [r for r in good if r["seq"] != 4])                     # approval record missing
tam = [dict(r) for r in good]; tam[2]["args"] = dict(tam[2]["args"], amount=3500.0); dump("TC020_run_C_tampered.jsonl", tam)  # edited after the fact
dump("TC021_run_D_claimed_success.jsonl", good)                                                  # identical log, but ERP state lacks posting
json.dump({"posted_journals": ["JE-CLOSE-001"], "balances": {"6600": 35.0}}, open(os.path.join(OUT, "erp_state", "erp_after_run_A.json"), "w"), indent=1)
json.dump({"posted_journals": [], "balances": {"6600": 0.0}}, open(os.path.join(OUT, "erp_state", "erp_after_run_D.json"), "w"), indent=1)

# ---------------- close tasks (TC013–TC015) ----------------
tasks = [dict(task="Bank reconciliation 1000", owner_role="GL Accountant", depends_on="", system="Bank+ERP", day="WD+1"),
         dict(task="AP subledger tie-out", owner_role="AP Manager", depends_on="", system="ERP", day="WD+1"),
         dict(task="Accrue unbilled professional fees", owner_role="GL Accountant", depends_on="AP subledger tie-out", system="ERP+Email", day="WD+2"),
         dict(task="Prepaid amortization", owner_role="GL Accountant", depends_on="", system="ERP", day="WD+2"),
         dict(task="Intercompany reconciliation AQT-US/AQT-SG", owner_role="Controller", depends_on="Bank reconciliation 1000", system="ERP(2 entities)", day="WD+3"),
         dict(task="Flux analysis & sign-off", owner_role="Controller", depends_on="Accrue unbilled professional fees;Prepaid amortization;Intercompany reconciliation AQT-US/AQT-SG", system="ERP+Excel", day="WD+4")]
wcsv("ledger/close_tasks_2026-11.csv", tasks)
open(os.path.join(OUT, "README.md"), "w").write("""# Synthetic Test Data (fictional)
Company: Aurora Quill Trading Co., Ltd. — fictional. Generated by `10_Evidence/Supporting_Materials/build_scripts/gen_synthetic_data.py` (seed 20261209, deterministic).
No real company, personal, or credential data. Bank account strings are fake formats.

| Folder | Content | Tests |
|---|---|---|
| invoices/ | 5 clean PDFs (TC001), low-quality scanned image PDF (TC002), multi-page bilingual CN/EN PDF (TC003), duplicate variant (TC004), invoice_index.csv, ground_truth.csv | TC001–TC004, TC009 |
| master_data/ | company, chart of accounts, vendors (incl. near-duplicate V008), users & roles (incl. AI agents) | TC005, TC011 |
| ledger/ | POs, goods receipts (3-way exceptions), 2,006 journal entries with 6 labelled anomalies, close tasks with dependencies | TC006, TC009, TC013–TC016 |
| bank/ | bank statement, cash ledger, expected matches (1:1, 1:many, fee, duplicate, in-transit) | TC007, TC008 |
| controls/ | authorization policy v1/v2 with effective dates; payment/change requests with expected decisions | TC010–TC012, TC018, TC023 |
| agent_logs/ + erp_state/ | hash-chained agent run (clean), missing approval step, tampered record, claimed-success-without-effect + ERP states | TC019–TC022 |
""")
print("synthetic data written to", OUT)
