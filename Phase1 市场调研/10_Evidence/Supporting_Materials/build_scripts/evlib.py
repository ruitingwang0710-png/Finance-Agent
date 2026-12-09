"""Append feature-evidence rows (long table). Dedupe key: Product_ID + Feature_ID + Source_ID."""
import csv, os
from schemas import TABLES
from srcreg import SourceRegister

SD = os.path.join(os.path.dirname(__file__), "..", "source_data")
EV = os.path.join(SD, "feature_evidence.csv")
COLS = [c for c, _, _ in TABLES["Feature_Evidence"]]


def _load(name):
    p = os.path.join(SD, name)
    return list(csv.DictReader(open(p, encoding="utf-8"))) if os.path.exists(p) else []


class Evidence:
    def __init__(self):
        self.rows = _load("feature_evidence.csv")
        self.keys = {(r["Product_ID"], r["Feature_ID"], r["Source_ID"]) for r in self.rows}
        self.tax = {r["Feature_ID"]: r for r in _load("feature_taxonomy.csv")}
        self.prod = {r["Product_ID"]: (r["Product_Name"], r["Product_Type"]) for r in _load("commercial_products.csv")}
        self.prod.update({r["Project_ID"]: (r["Project_Name"], "Open Source") for r in _load("open_source_projects.csv")})
        self.sr = SourceRegister()

    def src(self, url, title, publisher, stype, date="Unknown", related="", key=""):
        return self.sr.add(url, title, publisher, stype, date, related=related, key=key)

    def add(self, pid, fid, avail, sid, claim, *, impl="Unknown", auto="Unknown", ai="Unknown", mat="Unknown",
            elevel="E1", observed="Not tested (desk research)", test="Not Tested", loc="Page body", shot="None",
            lim="Not stated in source", price="Not stated in source", conf="Not stated in source",
            integ="Not stated in source", strength="", weakness="", notes="", version="Current (2026-12)",
            plan="Not stated in source", verified="2026-12-09"):
        assert fid in self.tax, f"unknown feature {fid}"
        assert pid in self.prod, f"unknown product {pid}"
        if (pid, fid, sid) in self.keys:
            return
        t = self.tax[fid]
        src = self.sr.by_url and next((r for r in self.sr.rows if r["Source_ID"] == sid), None)
        name, ptype = self.prod[pid]
        self.rows.append(dict(Evidence_ID=f"EV{len(self.rows)+1:05d}", Product_ID=pid, Product_Name=name,
            Product_Type=ptype, Product_Version=version, Product_Plan=plan, Feature_ID=fid,
            Feature_L1=self.tax[fid[:3]]["Feature_L1"], Feature_L2=self.tax[fid[:6]]["Feature_L2"] if len(fid) >= 6 else "",
            Feature_L3=t["Feature_L3"] or "(L2 level)", Availability=avail, Implementation_Type=impl,
            Automation_Level=auto, AI_Involvement=ai, Maturity=mat, Evidence_Level=elevel, Official_Claim=claim,
            Observed_Result=observed, Test_ID=test, Evidence_URL=src["URL"] if src else "", Source_ID=sid,
            Evidence_Location=loc, Screenshot_Path=shot, Limitations=lim, Pricing_Restriction=price,
            Configuration_Required=conf, Integration_Required=integ, Strength=strength or "Not assessed",
            Weakness=weakness or "Not assessed", Research_Notes=notes or "None", Last_Verified=verified))
        self.keys.add((pid, fid, sid))

    def save(self):
        with open(EV, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(self.rows)
        self.sr.save()
        return len(self.rows)
