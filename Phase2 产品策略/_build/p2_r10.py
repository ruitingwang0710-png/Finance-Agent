"""R10: annotate the two 'contradictory' evidence pairs (no deletion, no renumbering)."""
from p2_common import *
EV = rd("feature_evidence.csv")
NOTE = {
 "EV00022": "R10 (2026-12-09): Not a contradiction. Earlier source (S0083) describes close task prioritisation (Partial, GA). EV00190 (S0235, 2026-09-29) describes a newer Exception Management Agent (Native, Announced, no GA date). Current best = Native/Announced/E1; GA status Unknown.",
 "EV00190": "R10 (2026-12-09): Supersedes EV00022 for the newer agent capability only; maturity Announced, not GA. Both rows kept.",
 "EV00050": "R10 (2026-12-09): Absence of description in a 2025 news article (E0) – not evidence of absence. Superseded by EV00186 (E1). Kept for audit trail.",
 "EV00186": "R10 (2026-12-09): Current best evidence for CP056 F11.03.002 (vendor claim E1, not tested). EV00050 is E0 absence-of-description, not a contradiction.",
}
for r in EV:
    if r["Evidence_ID"] in NOTE and "R10" not in r["Research_Notes"]:
        r["Research_Notes"] = (r["Research_Notes"] + " | " if r["Research_Notes"] not in ("", "None") else "") + NOTE[r["Evidence_ID"]]
wr("feature_evidence.csv", EV)
print("annotated", sum("R10" in r["Research_Notes"] for r in EV))
