import csv, json, re, glob, os, sys
D = "JARVIS/wiki/raw/agents/bmw"
HDR = "company,industry,hq_city,hq_state,revenue_band,headcount,decision_maker_name,title,phone,phone_confidence,linkedin_url,twitter,instagram,referral_intro_path,referral_mutuals,email_pattern,email_confidence,sms_consent,signal,signal_source,fit,signal_score,reachability,notes,signal_date".split(",")
def rd(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f); assert r.fieldnames == HDR, (p, r.fieldnames); return list(r)
base = rd(f"{D}/2026-10-08-njny-ib-pe.csv")
li = {r["company"]: r for r in csv.DictReader(open("runtime/bmw-r1/A-linkedin.csv", encoding="utf-8-sig"))}
for r in base:
    a = li.get(r["company"])
    if a and a["linkedin_url"].strip():
        r["linkedin_url"] = a["linkedin_url"].strip()
        r["notes"] = r["notes"].replace("(no email found)", "").rstrip(" .") + ". li: team-page (linked from the firm's own bio, added 2026-10-09). (no email found)"
B = [r for r in rd("runtime/bmw-r1/B.csv") if not r["company"].startswith("Cartesian")]
C = rd("runtime/bmw-r1/C.csv")
new = B + C
# dedupe new rows against corpus (all CSVs + deals.json), exact + stem; DMs too
def stem(s, hard=False):
    s = re.sub(r"[^a-z0-9 ]", " ", s.lower())
    drop = {"llc","lp","l","p","inc","management","advisors","advisers","group","holdings","us","the","company","co","fund"}
    if hard: drop |= {"capital","partners","equity","investment","investments"}
    return " ".join(w for w in s.split() if w not in drop)
corp, dms = set(), set()
for p in glob.glob(f"{D}/*.csv"):
    try:
        for r in csv.DictReader(open(p, encoding="utf-8-sig", errors="replace")):
            if r.get("company"): corp.add(r["company"].strip())
            if r.get("decision_maker_name"): dms.add(r["decision_maker_name"].strip().lower())
    except Exception as e: print("skip", p, e)
dj = json.load(open("areas/auctus/lambo/deals.json", encoding="utf-8-sig"))
deals = dj if isinstance(dj, list) else next(v for v in dj.values() if isinstance(v, list))
for d in deals:
    for k in ("title","company","name"):
        if isinstance(d.get(k), str): corp.add(d[k].strip())
S = {stem(c) for c in corp}; SH = {stem(c, True) for c in corp if stem(c, True)}
print("corpus names", len(corp))
for r in new:
    c = r["company"]
    flags = []
    if c in corp: flags.append("EXACT")
    if stem(c) in S: flags.append("STEM")
    if stem(c, True) in SH: flags.append("HARDSTEM:" + stem(c, True))
    if r["decision_maker_name"].strip().lower() in dms: flags.append("DM-IN-CORPUS")
    print(f"  {c:40s} {flags}")
rows = base + new
names = [r["company"] for r in rows]; assert len(names) == len(set(names)), "dup company"
dmn = [r["decision_maker_name"] for r in rows]; assert len(dmn) == len(set(dmn)), "dup DM"
bad = [(r["company"], k) for r in rows for k, v in r.items() if any(ord(ch) > 127 for ch in v)]
print("non-ascii cells:", bad)
for r in rows: assert r["hq_state"] in ("NY", "NJ") and r["decision_maker_name"] and r["phone"], r["company"]
rows.sort(key=lambda r: (-(int(r["fit"]) * int(r["signal_score"]) * int(r["reachability"])), r["signal_date"]), reverse=False)
rows.sort(key=lambda r: (-(int(r["fit"]) * int(r["signal_score"]) * int(r["reachability"])), -int(r["signal_date"].replace("-", "") or 0)))
out = f"{D}/2026-10-08-njny-ib-pe-r1.csv"
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=HDR, quoting=csv.QUOTE_MINIMAL); w.writeheader(); w.writerows(rows)
print("wrote", out, len(rows), "rows; linkedin:", sum(1 for r in rows if r["linkedin_url"]))
for i, r in enumerate(rows, 1):
    print(f"{i:2d}|{r['company']}|{r['hq_city']}|{r['headcount'][:3].strip()}|{r['revenue_band'][:40]}|{r['decision_maker_name']}|{r['title']}|{r['phone']}|{r['phone_confidence']}|{r['linkedin_url']}|{r['signal_date']}|{r['fit']}/{r['signal_score']}/{r['reachability']}")
