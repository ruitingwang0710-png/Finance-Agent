"""Shared helpers: consistent table styling, frozen header, autofilter, dropdown validation."""
import csv, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
from schemas import ENUMS

FONT = "Arial"
HDR_FILL = PatternFill("solid", start_color="1F3864")
HDR_FONT = Font(name=FONT, bold=True, color="FFFFFF", size=10)
BODY_FONT = Font(name=FONT, size=9)
LINK_FONT = Font(name=FONT, size=9, color="0563C1", underline="single")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WIDE = {"Definition", "Core_Offering", "Official_Claim", "Observed_Result", "Limitations", "Research_Notes",
        "Description", "Pain_Point", "Original_Feedback", "Rationale", "Key_Content", "Steps",
        "Expected_Result", "Action_Required", "Research_Purpose", "AI_Agent_Positioning", "Shortlist_Reason",
        "License_Notes", "Strength", "Weakness", "Objective", "Actual_Result", "Notes", "Pass_Criteria",
        "Candidate_Solutions", "Existing_Product_Gap", "Current_Workaround", "Input_Data", "Preconditions",
        "Verification_Hint", "Status_Note", "Free_Trial_Or_Sandbox", "Pricing_Model", "Title"}


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def new_wb():
    wb = Workbook()
    wb.remove(wb.active)
    return wb


def add_lists_sheet(wb):
    """Hidden sheet holding every enum, referenced by data validation."""
    ws = wb.create_sheet("Lists")
    refs = {}
    for i, (k, vals) in enumerate(ENUMS.items(), start=1):
        col = get_column_letter(i)
        ws.cell(row=1, column=i, value=k).font = Font(name=FONT, bold=True)
        for r, v in enumerate(vals, start=2):
            ws.cell(row=r, column=i, value=v).font = BODY_FONT
        refs[k] = f"Lists!${col}$2:${col}${len(vals)+1}"
    ws.sheet_state = "hidden"
    return refs


def write_table(wb, title, schema, rows, refs=None, extra_cols=None, min_rows=500):
    """schema: list of (col, desc, enum). rows: list of dicts. Returns ws."""
    ws = wb.create_sheet(title)
    cols = [c for c, _, _ in schema] + (extra_cols or [])
    for j, c in enumerate(cols, start=1):
        cell = ws.cell(row=1, column=j, value=c)
        cell.font, cell.fill, cell.border = HDR_FONT, HDR_FILL, BORDER
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    for i, r in enumerate(rows, start=2):
        for j, c in enumerate(cols, start=1):
            v = r.get(c, "")
            if v is None:
                v = ""
            if isinstance(v, str) and v.lstrip().startswith("="):
                pass  # formula
            elif isinstance(v, str) and v.isdigit() and c in ("Stars", "Forks", "Open_Issues"):
                v = int(v)
            cell = ws.cell(row=i, column=j, value=v)
            cell.border = BORDER
            cell.alignment = Alignment(wrap_text=c in WIDE, vertical="top")
            if isinstance(v, str) and v.startswith("http") and " " not in v and ";" not in v:
                cell.hyperlink = v
                cell.font = LINK_FONT
            else:
                cell.font = BODY_FONT
    last = max(len(rows) + 1, 2)
    ws.freeze_panes = "B2" if len(cols) > 6 else "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{last}"
    for j, c in enumerate(cols, start=1):
        ws.column_dimensions[get_column_letter(j)].width = 48 if c in WIDE else max(12, min(30, len(c) + 4))
    ws.row_dimensions[1].height = 30
    if refs:
        for j, (c, _, enum) in enumerate(schema, start=1):
            if enum and enum in refs:
                dv = DataValidation(type="list", formula1=f"={refs[enum]}", allow_blank=False,
                                    showErrorMessage=True, errorTitle="Invalid value",
                                    error=f"Use a value from the {enum} list")
                L = get_column_letter(j)
                dv.add(f"{L}2:{L}{max(last, min_rows)}")
                ws.add_data_validation(dv)
    return ws


def write_dictionary(wb, schema_map):
    """Field dictionary sheet."""
    ws = wb.create_sheet("Data_Dictionary")
    hdr = ["Table", "Field", "Description", "Allowed_Values"]
    for j, h in enumerate(hdr, 1):
        c = ws.cell(row=1, column=j, value=h); c.font, c.fill = HDR_FONT, HDR_FILL
    r = 2
    for t, schema in schema_map.items():
        for col, desc, enum in schema:
            vals = " | ".join(ENUMS[enum]) if enum else "Free text"
            for j, v in enumerate([t, col, desc, vals], 1):
                c = ws.cell(row=r, column=j, value=v); c.font = BODY_FONT
                c.alignment = Alignment(wrap_text=True, vertical="top")
            r += 1
    for L, w in zip("ABCD", (22, 26, 50, 70)):
        ws.column_dimensions[L].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:D{r-1}"
    return ws


def write_notes(wb, title, lines):
    ws = wb.create_sheet(title, 0)
    for i, line in enumerate(lines, 1):
        c = ws.cell(row=i, column=1, value=line)
        c.font = Font(name=FONT, size=10, bold=(i == 1))
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 140
    return ws


def style_block(ws, top_left_row, ncols):
    for j in range(1, ncols + 1):
        c = ws.cell(row=top_left_row, column=j)
        c.font, c.fill = HDR_FONT, HDR_FILL
