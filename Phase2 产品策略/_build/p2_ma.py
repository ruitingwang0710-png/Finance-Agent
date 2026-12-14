"""Append Phase 2A manual actions (idempotent; never renumber existing IDs)."""
from p2_common import *
MA = rd("manual_actions.csv"); have = {r["Action_ID"] for r in MA}
NEW = [
("MA017","—","Australian banks (CBA, Westpac, NAB, ANZ) + Airwallex","Unknown","Using the sponsor's own business banking (no real supplier data shared with researcher), export a sample payment receipt / bulk payment report and note which fields appear (destination BSB/account, payee name, authoriser, CoP result). Redact before sharing.","Requires authenticated bank access","Determine whether bank-issued evidence can prove destination account (V5) – AP-F03, BR-35, H-A5","AP-F03;BR-35;H-A5","High","Open","Phase 2A Task 3"),
("MA019","—","Xero Developer (demo company)","https://developer.xero.com/","Create a free Xero developer account and app (Starter tier) and connect the Xero Demo Company; share credentials securely only if the sponsor wants the researcher to run synthetic API tests (draft bill create + read-back, rate-limit behaviour). No real business data.","Registration","Test RQ-07 (DRAFT bill create, idempotency, read-back V5) and Xero terms constraints","RQ-07;CT-19;CT-27","High","Open","Phase 2A Task 6"),
("MA018","—","ABN Lookup web services","https://abr.business.gov.au/Tools/WebServices","Register for an ABN Lookup web services GUID (requires registration with contact details) and confirm usage terms","Registration","Enable automated ABN/GST status checks (AP-B01, BR-11/13) in later tests","AP-B01;BR-11;BR-13","Medium","Open","Phase 2A Task 3"),
]
for a in NEW:
    if a[0] in have: continue
    MA.append(dict(Action_ID=a[0], Product_ID=a[1], Product_Name=a[2], URL=a[3], Action_Required=a[4], Blocker_Type=a[5],
                   Research_Purpose=a[6], Features_To_Test=a[7], Priority=a[8], Status=a[9], Logged_Date="2026-12-09", Notes=a[10]))
for r in MA:
    if r["Action_ID"] == "MA015" and "Xero" not in r["Notes"]:
        r["Notes"] += " | Phase 2A: add Xero Developer Platform Terms cl.7(b)(i) (no use of API data to train/fine-tune/adapt/enhance AI models, S0299) – does inference-time LLM processing count as 'enhance'?"
wr("manual_actions.csv", MA)
print([r["Action_ID"] for r in MA][-4:])
