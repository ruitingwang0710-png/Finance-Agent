"""Phase 1.11 shared helpers (reads existing source_data; never modifies Phase 1 originals)."""
import csv, os
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter
from xlsxlib import new_wb, add_lists_sheet, write_table, write_notes, HDR_FONT, HDR_FILL, BODY_FONT, BORDER
SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "..", "12_Research_Refinement")
os.makedirs(OUT, exist_ok=True)
def rd(n): return list(csv.DictReader(open(os.path.join(SD, n), encoding="utf-8")))
def wr(n, rows, cols=None):
    cols = cols or list(rows[0].keys())
    with open(os.path.join(SD, n), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
TAX = rd("feature_taxonomy.csv")
L3 = [r for r in TAX if r["Level"] == "L3"]
NAME = {r["Feature_ID"]: r for r in TAX}
EV = rd("feature_evidence.csv")
def plain_table(wb, title, cols, rows, widths=None, wrap=()):
    ws = wb.create_sheet(title)
    for j, c in enumerate(cols, 1):
        x = ws.cell(row=1, column=j, value=c); x.font, x.fill, x.border = HDR_FONT, HDR_FILL, BORDER
        x.alignment = Alignment(wrap_text=True, vertical="center")
    for i, r in enumerate(rows, 2):
        for j, c in enumerate(cols, 1):
            v = r.get(c, "") if isinstance(r, dict) else r[j - 1]
            x = ws.cell(row=i, column=j, value=v); x.font = BODY_FONT; x.border = BORDER
            x.alignment = Alignment(wrap_text=(c in wrap), vertical="top")
    ws.freeze_panes = "B2"; ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{max(len(rows)+1,2)}"
    for j, c in enumerate(cols, 1):
        ws.column_dimensions[get_column_letter(j)].width = (widths or {}).get(c, 44 if c in wrap else max(11, min(26, len(c) + 3)))
    ws.row_dimensions[1].height = 32
    return ws
def hdr(ws, row, vals):
    for j, v in enumerate(vals, 1):
        c = ws.cell(row=row, column=j, value=v); c.font, c.fill = HDR_FONT, HDR_FILL; c.alignment = Alignment(wrap_text=True)
