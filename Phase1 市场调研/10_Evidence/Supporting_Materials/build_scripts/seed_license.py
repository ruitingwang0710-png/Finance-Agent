"""Derive License_Assessment rows from open_source_projects.csv (rule-based on the licence actually read)."""
import csv, os
SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
rows = list(csv.DictReader(open(os.path.join(SD, "open_source_projects.csv"), encoding="utf-8")))
def classify(lic, notes):
    l = lic.upper(); n = notes.lower()
    ee = "Yes" if any(k in n for k in ("ee ", "ee)", "ee folders", "enterprise", "commercial licence", "premium", "proprietary")) else "No"
    if any(k in l for k in ("BUSL", "ELASTIC", "SUSTAINABLE", "CAMUNDA", "ADDITIONAL")) or "additional terms" in n:
        return ("Source-available (not OSI)", "Restricted", "Partial", "No", "No", ee,
                "Read the use grant: typically bans offering as a hosted/competing service or caps production use")
    if "AGPL" in l:
        return ("Strong network copyleft", "High", "Yes", "Yes", "Yes", ee,
                "Modifying and offering over a network requires releasing source of the combined work; use as separate unmodified service or obtain commercial licence")
    if "GPL" in l and "LGPL" not in l:
        return ("Strong copyleft", "High", "Yes", "Yes", "No", ee,
                "Distribution of derived works must be GPL; pure SaaS use generally not 'distribution' but on-prem delivery is")
    if "LGPL" in l or "MPL" in l:
        return ("Weak copyleft", "Medium", "Yes", "Yes", "No", ee, "Modifications to the library itself must be shared; linking allowed")
    if any(k in l for k in ("MIT", "APACHE", "BSD", "POSTGRES")):
        return ("Permissive", "Low" if ee == "No" else "Medium", "Yes", "No", "No", ee,
                "Keep notices (Apache-2.0: NOTICE file + patent grant). Check model weights / ee folders separately" if ee == "Yes" else "Keep copyright/licence notices")
    return ("Unknown", "Unknown", "Unknown", "Unknown", "Unknown", ee, "Licence not determined")
COMP = {  # Phase 1.6 component checks (licence files counted by code inspection; see 04_Open_Source_Projects/Repositories/README.md)
 "OS023": "Code MIT; layout/table models are separate HF artefacts with their own licences — not downloadable here (MA014), so model licences NOT verified",
 "OS024": "Code Apache-2.0; 4 licence files incl. third-party (Clipper, TensorRT_Pro) in deploy/; pretrained model licences not verified",
 "OS033": "BSD-2-Clause; runtime deps numpy/scipy/scikit-learn (BSD); pandas used only in test",
 "OS040": "SUL core + LICENSE_EE; *.ee.* source files under n8n Enterprise License — embedding as product backbone not permitted without agreement",
 "OS042": "Server MIT; CLI binary v1.10.4 MIT (LICENSE in tarball, checksum verified); Python SDK MIT",
 "OS050": "LangGraph MIT; langchain-core MIT; LangGraph Platform/Studio commercial (not used)",
 "OS058": "OPA Apache-2.0 single binary v1.23.1; Rego policy written by researcher (ours)",
 "OS066": "MIT except ee/ (commercial); web/ee and worker/ee paths must be excluded or licensed",
 "OS075": "in-toto Apache-2.0; securesystemslib Apache/MIT; test layout/keys generated locally (private keys excluded from archive)",
 "OS082": "AGPL-3.0 community + enterprise/ under Intuitem Commercial License",
 "OS088": "Apache-2.0 for code and spec/; PyPI obsigna 0.17.0 Apache-2.0",
 "OS089": "Apache-2.0 verifier only; hosted sealing service is a commercial product",
}
out = []
for r in rows:
    fam, risk, ok, copy, net, ee, oblig = classify(r["License_SPDX"], r["License_Notes"])
    out.append({"Project_ID": r["Project_ID"], "Project_Name": r["Project_Name"], "Repo_URL": r["Repo_URL"],
                "Head_Commit": r["Head_Commit"], "Core_License": r["License_SPDX"], "License_Family": fam,
                "Risk_For_SaaS_Embedding": risk, "Commercial_Use_OK": ok, "Copyleft": copy, "Network_Disclosure": net,
                "Enterprise_Edition_Exists": ee, "Key_Obligations": oblig, "License_Notes": r["License_Notes"],
                "Components_Checked": COMP.get(r["Project_ID"], "Core repository licence file only (models/plugins/datasets pending for shortlist)" if r["Research_Status"] == "Shortlisted" else "Core repository licence file only"),
                "Evidence": f"{r['Repo_URL']} licence file at {r['Head_Commit'][:12]}", "Assessed_Date": "2026-12-09"})
with open(os.path.join(SD, "license_assessment.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
from collections import Counter; print(Counter(o["Risk_For_SaaS_Embedding"] for o in out))
