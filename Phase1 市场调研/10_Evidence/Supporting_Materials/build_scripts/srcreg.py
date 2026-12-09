"""Source register helper: dedupe by URL, assign S#### IDs, persist to source_data/sources.csv."""
import csv, os
from schemas import TABLES

BASE = os.path.join(os.path.dirname(__file__), "..", "source_data")
PATH = os.path.join(BASE, "sources.csv")
COLS = [c for c, _, _ in TABLES["Sources"]]


class SourceRegister:
    def __init__(self):
        self.rows, self.by_url = [], {}
        if os.path.exists(PATH):
            with open(PATH, newline="", encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    self.rows.append(r)
                    self.by_url[r["URL"]] = r

    def add(self, url, title, publisher, stype, published="Unknown", related="", key="", accessed="2026-12-09",
            cred=None, notes=""):
        if url in self.by_url:
            r = self.by_url[url]
            if related:
                ids = [x for x in r["Related_IDs"].split(";") if x]
                for x in related.split(";"):
                    if x and x not in ids:
                        ids.append(x)
                r["Related_IDs"] = ";".join(ids)
            if key and key not in r["Key_Content"]:
                r["Key_Content"] = (r["Key_Content"] + " | " + key).strip(" |")
            return r["Source_ID"]
        sid = f"S{len(self.rows)+1:04d}"
        if cred is None:
            cred = {"Official Website": "Medium", "Product Docs": "High", "API Docs": "High", "Source Code": "High",
                    "Pricing Page": "High", "Release Notes": "High", "Regulatory Filing": "High",
                    "Press Release": "Medium", "News Article": "Medium", "Analyst Report": "Medium",
                    "Review Site": "Medium", "Forum": "Low", "GitHub Issue": "Medium",
                    "Academic Paper": "Medium", "Job Posting": "Medium"}.get(stype, "Low")
        r = dict(Source_ID=sid, Title=title, URL=url, Publisher=publisher, Source_Type=stype, Related_IDs=related,
                 Published_Date=published, Accessed_Date=accessed, Credibility=cred, Key_Content=key, Notes=notes)
        self.rows.append(r)
        self.by_url[url] = r
        return sid

    def save(self):
        os.makedirs(BASE, exist_ok=True)
        with open(PATH, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLS)
            w.writeheader()
            w.writerows(self.rows)
