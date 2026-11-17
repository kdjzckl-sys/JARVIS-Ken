"""New York real-estate brokerages: broker of record + licensed headcount.

Source: NY Department of State open data on data.ny.gov (Socrata, no key),
refreshed daily: "Active Real Estate Salespersons and Brokers" (yg7h-zjbf) and
"Active Real Estate Brokers" (9twf-9yig).

What it gives that nothing else does: the SIZE of every NY brokerage (count its
active licensees) and the broker of record BY NAME. Real estate is 61% of the
pipeline, and "is this a 12-agent boutique or a 900-agent franchise office" is
the first qualification question.

What it does NOT give: a phone. Every row stages as gate_status=needs-phone and
is never promoted into the pipeline by itself; it is a target list for bmw or
bosch to finish. Independent boutiques only: national franchise brands and
company-owned offices are dropped (same rule as lib/segment.ts).
"""
from __future__ import annotations

import re

from common import company_name, get_json, known_names, market_tier, norm_key, person

BASE = "https://data.ny.gov/resource"
FRANCHISE = re.compile(r"\b(coldwell|compass|douglas elliman|elliman|keller williams|re/?max|century 21|howard hanna|"
                       r"corcoran|sotheby|exp realty|redfin|berkshire hathaway|better homes|weichert|era |"
                       r"realty one|fathom|real broker|houlihan|william raveis|brown harris|halstead|nest seekers|"
                       r"serhant|engel|christie'?s?|united real estate|homesmart|innovate|signature premier|"
                       r"marcus & millichap|exit realty|cushman|jll|cbre|newmark|ripco|eastern union|colliers|"
                       r"avison young|savills|kw |lamacchia|realty executives|lpt realty|epique)\b", re.I)
METRO_COUNTIES = {"NEW YORK", "KINGS", "QUEENS", "BRONX", "RICHMOND", "NASSAU", "SUFFOLK", "WESTCHESTER",
                  "ROCKLAND", "PUTNAM", "ORANGE", "DUTCHESS"}


def run(states: set[str], days: int = 0, limit: int = 100, agents=(10, 150)):
    if "NY" not in states:
        return [], ["NY brokers: skipped (NY not in --states)"], []
    counts = get_json(f"{BASE}/yg7h-zjbf.json", {
        "$select": "business_name,business_city,county,count(license_number) as n",
        "$where": "business_state='NY'",
        "$group": "business_name,business_city,county",
        "$having": f"count(license_number) >= {agents[0]} AND count(license_number) <= {agents[1]}",
        "$limit": 50000,
    }, timeout=120)
    known = known_names()
    targets = {}
    for c in counts:
        name = (c.get("business_name") or "").strip()
        county = (c.get("county") or "").strip().upper()
        if not name or FRANCHISE.search(name) or norm_key(name) in known:
            continue
        if county not in METRO_COUNTIES and county != "NONE":
            continue
        targets[(name.upper(), (c.get("business_city") or "").upper())] = {"name": name, "city": c.get("business_city", ""),
                                                                          "county": county, "n": int(float(c.get("n", 0)))}
    brokers = get_json(f"{BASE}/9twf-9yig.json", {
        "$select": "business_name,business_city,license_holder_name,license_type",
        "$where": "business_state='NY'", "$limit": 100000}, timeout=180)
    by_biz: dict[tuple, list] = {}
    for b in brokers:
        by_biz.setdefault(((b.get("business_name") or "").upper(), (b.get("business_city") or "").upper()), []).append(b)
    rows = []
    for k, t in sorted(targets.items(), key=lambda kv: -kv[1]["n"]):
        # The principal broker, never an associate broker (that is a salesperson-level license).
        bs = [b for b in by_biz.get(k, []) if not (b.get("license_type") or "").upper().startswith("ASSOCIATE")]
        if not bs:
            continue
        # LICENSE HOLDER is "LAST FIRST M"; the broker of record for the office.
        lh = (bs[0].get("license_holder_name") or "").split()
        dm = person(" ".join(lh[1:2]), lh[0]) if len(lh) >= 2 else (bs[0].get("license_holder_name") or "").title()
        src = "https://data.ny.gov/Government-Finance/Active-Real-Estate-Salespersons-and-Brokers/yg7h-zjbf"
        rows.append({
            "company": company_name(t["name"]), "industry": "Real estate brokerage", "hq_city": t["city"].title(),
            "hq_state": "NY", "headcount": str(t["n"]), "decision_maker_name": dm,
            "title": f"Broker of record ({(bs[0].get('license_type') or '').title()})",
            "phone": "", "phone_confidence": "",
            "signal": "", "signal_source": src, "signal_date": "",
            "fit": "4" if t["n"] <= 60 else "3", "signal_score": "0", "reachability": "1",
            "notes": f"NY DOS licensing data: {t['n']} active licensees at this office ({t['county'].title()} County). "
                     "Broker of record from the Active Real Estate Brokers file. NO PHONE: needs bmw/bosch before it can route.",
            "market_tier": market_tier("NY"), "gate_status": "needs-phone", "phone_source_url": "",
        })
        if limit and len(rows) >= limit:
            break
    funnel = [f"{len(counts):,} NY offices with {agents[0]}-{agents[1]} active licensees",
              f"{len(targets):,} independent (franchise brands dropped), in the NY metro, not already worked",
              f"{len(rows)} with a named broker of record; all need a phone"]
    return rows, funnel, ["NY DOS Active Real Estate Salespersons and Brokers (data.ny.gov yg7h-zjbf)",
                          "NY DOS Active Real Estate Brokers (data.ny.gov 9twf-9yig)"]
