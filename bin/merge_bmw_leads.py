"""Merge all BMW real-estate lead CSVs into one deduped master list.
Newest-run-first so the richest record (with phone data) becomes the base;
older runs fill empty fields. Dedup key = normalized company name.
Healthcare file excluded (different vertical)."""
import csv, re, glob, os, sys

BMW_DIR = "JARVIS/wiki/raw/agents/bmw"
OUT_CSV = os.path.join(BMW_DIR, "2026-06-02-master-re-leads.csv")

# newest -> oldest so the base record prefers the latest/richest schema
FILES = [
    "2026-06-02-hudson-manhattan-brokers.csv",
    "2026-06-02-nj-nymetro-re-200-expansion.csv",
    "2026-06-02-real-estate.csv",
    "2026-06-02-hudson-county-re-brokerages-netnew.csv",
    "2026-05-26-hudson-county-re-brokerages-200.csv",
    "2026-05-26-nj-nymetro-landlord-ops-title-expansion.csv",
    "2026-05-22-hudson-county-re-brokers-full.csv",
    "2026-05-21-hudson-county-real-estate-call-ready.csv",
    "2026-05-20-hudson-county-real-estate.csv",
]
# 2026-05-19-healthcare-front-office.csv intentionally EXCLUDED (healthcare).

UNIFIED = ["company","industry","hq_city","hq_state","sub_vertical","wedge","address",
           "revenue_band","headcount","decision_maker_name","title","phone","phone_confidence",
           "linkedin_url","email","email_confidence","signal","signal_date","signal_source",
           "fit","signal_score","reachability","source_runs","times_seen","notes"]

# source column name -> unified column name
COLMAP = {
    "company":"company","industry":"industry","hq_city":"hq_city","city":"hq_city",
    "hq_state":"hq_state","sub_vertical":"sub_vertical","wedge":"wedge","address":"address",
    "revenue_band":"revenue_band","headcount":"headcount","company_size_signal":"headcount",
    "decision_maker_name":"decision_maker_name","title":"title","phone":"phone",
    "phone_confidence":"phone_confidence","linkedin_url":"linkedin_url",
    "email_pattern":"email","email_if_public":"email","email_confidence":"email_confidence",
    "signal":"signal","buying_signals":"signal","signal_date":"signal_date",
    "signal_source":"signal_source","source_url":"signal_source","fit":"fit",
    "signal_score":"signal_score","reachability":"reachability","notes":"notes",
}

def norm(name):
    n = (name or "").lower().strip()
    n = re.sub(r"[^a-z0-9 ]", " ", n)
    n = re.sub(r"\s+", " ", n).strip()
    return n

records = {}   # normkey -> unified dict
order = []      # preserve first-seen order
per_file = {}

for fn in FILES:
    path = os.path.join(BMW_DIR, fn)
    slug = fn[:-4]
    cnt = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            comp = (row.get("company") or "").strip()
            if not comp:
                continue
            cnt += 1
            key = norm(comp)
            if not key:
                continue
            # build unified view of this row
            u = {}
            for src, val in row.items():
                if src is None: continue
                tgt = COLMAP.get(src.strip())
                if not tgt: continue
                val = (val or "").strip()
                if val and not u.get(tgt):
                    u[tgt] = val
            # phone_source -> fold into notes
            if row.get("phone_source"):
                ps = "phone_source: " + row["phone_source"].strip()
                u["notes"] = (u.get("notes","") + (" | " if u.get("notes") else "") + ps)
            # Hudson files are NJ
            if not u.get("hq_state") and "hudson-county" in fn:
                u["hq_state"] = "NJ"
            if key in records:
                base = records[key]
                for col in UNIFIED:
                    if col in ("source_runs","times_seen"): continue
                    if not base.get(col) and u.get(col):
                        base[col] = u[col]
                base["_runs"].append(slug)
            else:
                u["_runs"] = [slug]
                records[key] = u
                order.append(key)
    per_file[fn] = cnt

with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(UNIFIED)
    for key in order:
        r = records[key]
        runs = r["_runs"]
        r["source_runs"] = ";".join(dict.fromkeys(runs))
        r["times_seen"] = str(len(dict.fromkeys(runs)))
        w.writerow([r.get(c,"") for c in UNIFIED])

total_in = sum(per_file.values())
uniq = len(order)
dups = total_in - uniq
with_phone = sum(1 for k in order if records[k].get("phone"))
with_dm = sum(1 for k in order if records[k].get("decision_maker_name"))
multi = sum(1 for k in order if len(dict.fromkeys(records[k]["_runs"])) > 1)

print("=== per-file input rows ===")
for fn in FILES: print(f"  {per_file[fn]:>4}  {fn}")
print(f"\nTotal RE input rows: {total_in}")
print(f"Unique companies (deduped): {uniq}")
print(f"Duplicate rows collapsed: {dups}")
print(f"Companies appearing in >1 run: {multi}")
print(f"Unique companies with a named DM: {with_dm}")
print(f"Unique companies with a phone: {with_phone}")
print(f"\nMaster written: {OUT_CSV}")
