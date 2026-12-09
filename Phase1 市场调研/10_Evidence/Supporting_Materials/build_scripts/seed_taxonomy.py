"""Assign frozen Feature IDs from taxonomy_data.py. Refuses to renumber an existing taxonomy CSV."""
import csv, os, sys
from schemas import TABLES
from taxonomy_data import L1, ADDED, TESTS
OUT = os.path.join(os.path.dirname(__file__), "..", "source_data", "feature_taxonomy.csv")
if os.path.exists(OUT) and "--force" not in sys.argv:
    sys.exit("feature_taxonomy.csv exists; IDs are frozen. Append new rows manually with a new Added_Version.")
rows = []
for fid, en, zh, prio, l2s in L1:
    base = dict(Feature_L1=en, Priority_Domain="Yes" if prio else "No", Added_Version="v1.0")
    rows.append(dict(base, Feature_ID=fid, Level="L1", Parent_ID="", Feature_L2="", Feature_L3="", Name_ZH=zh,
                     Definition=f"Level-1 domain: {en}", Verification_Hint="See child features", Related_Test_IDs="",
                     Added_Reason="Initial framework (brief)", Added_Source="Phase 1 brief"))
    for i, (l2en, l2zh, l3s) in enumerate(l2s, 1):
        l2id = f"{fid}.{i:02d}"
        tcs2 = sorted({t for (n, _, _) in l3s for t in TESTS.get(n, "").split(";") if t})
        rows.append(dict(base, Feature_ID=l2id, Level="L2", Parent_ID=fid, Feature_L2=l2en, Feature_L3="", Name_ZH=l2zh,
                         Definition=f"Module grouping {len(l3s)} L3 features", Verification_Hint="See child features",
                         Related_Test_IDs=";".join(tcs2) or "None", Added_Reason="Grouping defined in taxonomy v1.0",
                         Added_Source="Researcher structuring of brief items"))
        for j, (l3en, l3zh, d) in enumerate(l3s, 1):
            vl = d if d.startswith("V") and len(d) <= 6 else ""
            definition = d if d and not vl else f"The product supports: {l3en.lower()}" + (f" (verification ladder {vl})" if vl else "")
            rows.append(dict(base, Feature_ID=f"{l2id}.{j:03d}", Level="L3", Parent_ID=l2id, Feature_L2=l2en, Feature_L3=l3en,
                             Name_ZH=l3zh, Definition=definition,
                             Verification_Hint=("Run " + TESTS[l3en]) if l3en in TESTS else "Docs/API evidence or demo; test if hands-on access",
                             Related_Test_IDs=TESTS.get(l3en, "None"),
                             Added_Reason=("Added during taxonomy v1.0: " + ADDED[l3en]) if l3en in ADDED else "Initial framework (brief)",
                             Added_Source="Researcher (see reason)" if l3en in ADDED else "Phase 1 brief"))
cols = [c for c, _, _ in TABLES["Feature_Taxonomy"]]
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(r["Level"] for r in rows)); print(Counter(r["Feature_ID"][:3] for r in rows if r["Level"]=="L3"))
missing=[k for k in list(TESTS)+list(ADDED) if k not in {r["Feature_L3"] for r in rows}]; print("unmatched:",missing)
