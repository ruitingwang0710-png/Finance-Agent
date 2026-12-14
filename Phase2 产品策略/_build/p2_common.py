"""Phase 2A shared helpers. Reuses Phase 1 source_data + build helpers (single source of truth)."""
import sys, os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
BS = os.path.join(REPO, "Phase1 市场调研", "10_Evidence", "Supporting_Materials", "build_scripts")
sys.path.insert(0, BS)
from r111_common import rd, wr, plain_table, hdr, SD
from xlsxlib import HDR_FONT, HDR_FILL, BODY_FONT, BORDER
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
ROOT = os.path.join(REPO, "Phase2 产品策略")
RECALC = os.environ.get("RECALC", "recalc.py")
# Phase 2A source keys -> URL (registered in sources.csv by p2_sources.py)
SRC_URL = {
 "ATO_TAXINV": "https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices",
 "ATO_NOABN": "https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/payments-you-need-to-withhold-from/withholding-from-suppliers/withholding-if-abn-not-provided",
 "ATO_TPAR": "https://www.ato.gov.au/business/reports-and-returns/taxable-payments-annual-report/",
 "ATO_RECORDS": "https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/record-keeping-for-business/overview-of-record-keeping-rules-for-business/records-to-keep-longer-than-five-years",
 "ABA_COP": "https://www.ausbanking.org.au/scam-safe-accord/confirmation-of-payee/",
 "XERO_LIMITS": "https://developer.xero.com/faq/limits",
 "XERO_DEVPRICE": "https://developer.xero.com/pricing",
 "XERO_TERMS": "https://developer.xero.com/xero-developer-platform-terms-conditions",
 "BOQ_ABA": "https://boq.com.au/content/dam/boq/files/help-and-support/internet-and-apps/direct-entry-file-specification.pdf",
 "ABR_JSON": "https://abr.business.gov.au/json/",
 "XERO_BILLPAY": "https://www.xero.com/au/accounting-software/bill-payments-faqs/",
 "XERO_AP_APPS": "https://apps.xero.com/au/collection/accounts-payable-software",
 "EFTSURE_IDX": "https://www.eftsure.com/en-au/statistics/payment-fraud-index/",
 "ARDENT": "https://www.wexinc.com/resources/blog/what-does-it-cost-to-process-an-invoice-ap-benchmarks-every-finance-team-should-know/",
}
_ID = None
def S(key):
    global _ID
    if _ID is None:
        _ID = {r["URL"]: r["Source_ID"] for r in rd("sources.csv")}
    return _ID.get(SRC_URL.get(key, key), "UNREGISTERED:" + key)
def S_find(fragment):
    for r in rd("sources.csv"):
        if fragment.lower() in (r["Title"] + r["URL"] + r["Publisher"]).lower(): return r["Source_ID"]
    return "Unknown"
def save_wb(wb, path):
    if "Sheet" in wb.sheetnames and len(wb.sheetnames) > 1: del wb["Sheet"]
    os.makedirs(os.path.dirname(path), exist_ok=True); wb.save(path)
def readme(wb, title, lines):
    ws = wb.active; ws.title = "README"
    ws["A1"] = title; ws["A1"].font = Font(name="Arial", bold=True, size=13)
    for i, l in enumerate(lines, 3):
        c = ws.cell(row=i, column=1, value=l); c.font = BODY_FONT; c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 130
    return ws
def p2csv(name, rows, cols=None): wr("p2_" + name, rows, cols)
def p2rd(name): return rd("p2_" + name)
