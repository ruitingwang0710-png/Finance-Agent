"""Phase 1.6 post-processing of open_source_projects.csv (idempotent):
- appends OS088 obsigna (Agent Receipts) and OS089 traceseal-verify (found during 1.5 OP05 research)
- fills Language from code inspection (inspect.json snapshot) for shortlisted repos
- sets Research_Status: Hands-on Done where a test ran; Desk Research Done where code was inspected only."""
import csv, json, os
SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
p = os.path.join(SD, "open_source_projects.csv")
rows = list(csv.DictReader(open(p, encoding="utf-8"))); cols = list(rows[0].keys())
insp = json.load(open(os.path.join(SD, "code_inspection_2026-12-09.json")))
REPO = lambda u: u.rstrip("/").split("github.com/")[-1].replace("/", "_")
NEW = [
 dict(Project_ID="OS088", Project_Name="obsigna (Agent Receipts)", Repo_URL="https://github.com/agent-receipts/obsigna", Owner_Org="agent-receipts (individual maintainer)",
      Category="Agent execution receipts", Classification="Reference Implementation",
      Description="Signed, hash-chained 'agent receipts' (W3C VC-style) for AI agent actions; Go/Python/TS SDKs and spec",
      Primary_Domains="F12", License_SPDX="Apache-2.0", License_Notes="Apache-2.0 (LICENSE and spec/LICENSE); pre-1.0 alpha tags",
      Head_Commit="ebe907259b19de0be688311a2e95cb77e1f23ae8", Last_Commit_Date="2026-12-05", Commits_12m="1384", Commit_Authors_12m="5 emails (1 human + dependabot)",
      Latest_Release="v0.8.0-alpha.2 (git tag)", Shortlist_Reason="Closest OSS to OP05 receipts layer; tested TC019-TC022",
      Research_Notes="Repo first commit 2026-04-02; single human maintainer. PyPI obsigna 0.17.0 used in test."),
 dict(Project_ID="OS089", Project_Name="traceseal-verify", Repo_URL="https://github.com/traceseal/traceseal-verify", Owner_Org="Traceseal",
      Category="Agent trace verification", Classification="Reference Implementation",
      Description="Open verifier for Traceseal sealed agent traces (commercial Traceseal service); offline verification CLI/library",
      Primary_Domains="F12", License_SPDX="Apache-2.0", License_Notes="Apache-2.0 verifier only; sealing service is commercial",
      Head_Commit="7819b466bacfdd66e2ed6b0e7b27bb34dbbaf9e3", Last_Commit_Date="2026-11-01", Commits_12m="18", Commit_Authors_12m="4 emails (1 human + 2 bot/AI identities)",
      Latest_Release="v1.2.0 (git tag)", Shortlist_Reason="Independent verifier pattern for OP05",
      Research_Notes="~1 kLOC Python; vendor tests 39/39 passed. Commercial counterpart in commercial DB."),
]
have = {r["Project_ID"] for r in rows}
for n in NEW:
    if n["Project_ID"] not in have:
        r = {c: "Not collected (Q001)" if c in ("Stars", "Forks", "Open_Issues") else "Unknown" for c in cols}
        r.update(Archived="No", Metadata_Collected="2026-12-09 (git)", Research_Status="Shortlisted", Key_Source_IDs="See Source_Register",
                 Latest_Release_Date="Unknown", Language="Unknown")
        r.update(n); rows.append(r)
HANDS = {"OS058", "OS033", "OS075", "OS088", "OS089", "OS050", "OS042"}
EE = {"OS066": "MIT core; ee/ directory under separate commercial licence (inspected 2026-12-09)",
      "OS040": "Sustainable Use License; LICENSE_EE + *.ee.* files commercial (inspected)",
      "OS082": "AGPL-3.0 community; enterprise/ dir under Intuitem Commercial License (inspected)"}
for r in rows:
    if r["Research_Status"] in ("Shortlisted", "Desk Research Done", "Hands-on Done"):
        k = REPO(r["Repo_URL"])
        if k in insp:
            r["Language"] = insp[k]["langs"]
            note = f"Code inspection 2026-12-09: ~{insp[k]['kloc']} kLOC, {insp[k]['test_files']} test files, {insp[k]['licence_files']} licence files"
            if note not in r["Research_Notes"]:
                r["Research_Notes"] = (r["Research_Notes"] + " | " if r["Research_Notes"] not in ("", "None") else "") + note
        r["Research_Status"] = "Hands-on Done" if r["Project_ID"] in HANDS else "Desk Research Done"
        if r["Project_ID"] == "OS023":
            r["Research_Notes"] += " | TC001-TC004 Blocked: HF model download refused by sandbox proxy (MA014)"
    if r["Project_ID"] in EE and EE[r["Project_ID"]] not in r["License_Notes"]:
        r["License_Notes"] = EE[r["Project_ID"]]
with open(p, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
print(len(rows), sum(r["Research_Status"] == "Hands-on Done" for r in rows))
