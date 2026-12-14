from p2_common import *
import subprocess
TAXN = {r["Feature_ID"]: r["Feature_L3"] for r in rd("feature_taxonomy.csv")}
rows = p2rd("automation.csv")
bad = [f for r in rows for f in r["Feature ID"].split(";") if f not in TAXN and f != "—"]
assert not bad, bad
for r in rows: r["Feature Names (Phase 1)"] = "; ".join(TAXN.get(f, "—") for f in r["Feature ID"].split(";"))
cols = list(rows[0].keys())
wb = Workbook(); readme(wb, "Automation_Decision_Matrix (Phase 2A Task 4)", [
 "One row per Task 3 process step (Business_Process_Database.xlsx). Feature IDs are Phase 1 L3 IDs (feature_taxonomy.csv).",
 "Recommended Implementation Type uses the brief's list: Manual, Deterministic Rules, Traditional Automation, OCR, Machine Learning, LLM, RAG, AI Agent, Human-in-the-loop, External System Integration, Independent Verification.",
 "Principle: use the least complex method that meets the need. AI is recommended only where input is unstructured or judgement-like and errors can be caught. Every recommendation is a research judgement (Hypothesis), not a tested design.",
 "Agent Autonomy Level: Prohibited / Suggest (agent proposes, human decides) / Act within authorisation (agent may act inside deterministic limits; result verified) / Not Applicable.",
 "Potential Loss Severity is a qualitative judgement (Critical/High/Medium/Low) – no loss data from customers.",
 "Evidence Confidence: how well the recommendation is supported by Phase 1/2 evidence or tests. Docling/OCR accuracy is Unknown (TR0019–22 Blocked).",
 "Source of truth: source_data/p2_automation.csv."])
plain_table(wb, "Matrix", cols, rows, wrap={"Task Description","Alternative Implementation","Decision Constraints","Allowed Autonomous Actions","Prohibited Autonomous Actions","Error Detection","Failure Recovery","Independent Verification Requirement","Rationale","Feature Names (Phase 1)","AI Input","AI Output","Human Approval Requirement"})
n = len(rows) + 1; L = {c: get_column_letter(i) for i, c in enumerate(cols, 1)}
ws = wb.create_sheet("Summary"); r0 = 1
def block(title, col, vals, wild=False):
    global r0
    hdr(ws, r0, [title, "Count"]); 
    for v in vals:
        r0 += 1; ws.cell(row=r0, column=1, value=v)
        crit = f'"{v}*"' if wild else f'"{v}"'
        ws.cell(row=r0, column=2, value=f'=COUNTIF(Matrix!{L[col]}2:{L[col]}{n},{crit})')
    r0 += 1; ws.cell(row=r0, column=1, value="Total"); ws.cell(row=r0, column=2, value=f"=SUM(B{r0-len(vals)}:B{r0-1})"); r0 += 2
block("Recommended Implementation Type", "Recommended Implementation Type", ["Manual","Deterministic Rules","Traditional Automation","OCR","Machine Learning","LLM","RAG","AI Agent","Human-in-the-loop","External System Integration","Independent Verification"])
block("Whether AI Is Necessary (prefix)", "Whether AI Is Necessary", ["Yes","Optional","No"], wild=True)
block("Agent Autonomy Level (prefix)", "Agent Autonomy Level", ["Prohibited","Suggest","Act within authorisation","Not Applicable"], wild=True)
block("Potential Loss Severity", "Potential Loss Severity", ["Critical","High","Medium","Low"])
ws.cell(row=r0, column=1, value="Check: rows = process steps"); ws.cell(row=r0, column=2, value=f'=IF(COUNTA(Matrix!A2:A{n})={len(rows)},"OK","MISMATCH")')
ws.column_dimensions["A"].width = 42; ws.freeze_panes = "A2"
Q = [
("1","Where is traditional automation / deterministic logic enough?","Intake, ABN lookup, tax-invoice element checks, GST arithmetic, no-ABN withholding, DoA routing, SoD scan, payment file generation and comparison, bank match on exact keys, retention, evidence assembly. See rows where Whether AI Is Necessary = No."),
("2","Where is machine learning genuinely needed?","Account/tax-code suggestion for repeat patterns (history), near-duplicate detection and fuzzy bank-reference matching – each optional on top of deterministic first pass."),
("3","Where is an LLM needed?","Understanding unstructured invoices (layout variation, free-text descriptions), mapping free-text lines to PO lines, reviewer-facing explanations/summaries. Never for arithmetic, thresholds, approval or verification verdicts."),
("4","Where is a multi-step agent needed?","Only for orchestrating the exception-handling path of a single invoice (collect missing info, re-run checks, prepare draft request). No step in v1 strictly requires agent planning; a deterministic workflow (Temporal-style) covers the happy path. Agent value = Hypothesis, to validate."),
("5","Which tasks must not be given to AI?","Approval (AP-D02), DoA maintenance (AP-D03), supplier bank-detail verification (AP-B02), payment release (AP-E03), final tax/capitalisation judgements, verification verdicts on the agent's own actions."),
("6","Which tasks need human approval?","Bill approval, payment run approval, supplier/bank master changes, non-standard GST/withholding exemptions/capitalisation (qualified person), release of any hold (duplicate, bank change, ABN mismatch), Insufficient Evidence follow-up."),
("7","What can the agent do autonomously within authorisation?","Capture, extract, create DRAFT bills, query ABR, run controls, place holds, route approvals, generate payment files for human upload, match bank lines on exact keys, mark verified-paid from matched bank evidence, assemble evidence. Every such action is logged and independently checked."),
("8","Which errors could cause material financial loss?","Paying a redirected bank account (Critical), payment-file alteration after approval (Critical), self-/unauthorised approval (Critical), duplicate payment (High), payment of held/unapproved bills (High), false 'payment verified' when evidence insufficient (Critical for trust). See Potential Loss Severity column."),
]
plain_table(wb, "Key_Questions", ["#","Question (brief Task 4)","Answer (research judgement – Hypothesis)"], [list(q) for q in Q], wrap={"Question (brief Task 4)","Answer (research judgement – Hypothesis)"})
save_wb(wb, ROOT + "/03_Automation/Automation_Decision_Matrix.xlsx")
print(subprocess.run(["python3", RECALC, ROOT + "/03_Automation/Automation_Decision_Matrix.xlsx", "60"], capture_output=True, text=True).stdout.replace("\n"," ")[:120])
from openpyxl import load_workbook
w = load_workbook(ROOT + "/03_Automation/Automation_Decision_Matrix.xlsx", data_only=True)
for r in w["Summary"].iter_rows(values_only=True):
    if r[0]: print(r)
