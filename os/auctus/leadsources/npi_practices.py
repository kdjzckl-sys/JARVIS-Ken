"""CMS NPPES (the national provider registry): independent healthcare practices.

Source: the public NPI Registry API (npiregistry.cms.hhs.gov/api, v2.1, no key).
Every organization NPI names an AUTHORIZED OFFICIAL (usually the owner, with
title) and the practice location's phone. That is a named decision-maker and a
number, from a federal registration the practice files itself.

Signal: a new organization NPI in the last N days = a new practice, a new
location, or a new legal entity for an existing one (a re-org or acquisition).
All three are moments when front-office workflow gets set up from scratch. Say
which one on the call; the registry cannot tell them apart.

Limits: the API returns at most 200 per page and 1,200 per query, in no date
order, so the adapter slices by ZIP prefix x specialty. No headcount, so fit is
a flat 3. The practice phone is the front desk: expect a gatekeeper.
"""
from __future__ import annotations

import datetime as dt
import re
import time

from common import company_name, get_json, is_toll_free, known_names, market_tier, norm_key, person, phone10, today

API = "https://npiregistry.cms.hhs.gov/api/?version=2.1"
SPECIALTIES = ["Dentist", "Orthodontics", "Physical Therapist", "Chiropractor", "Optometrist", "Psychologist",
               "Dermatology", "Podiatrist"]
# Metro ZIP prefixes per state (3 digits). Kept to where Kenneth's markets are.
ZIPS = {
    "CA": ["900", "902", "903", "904", "906", "908", "910", "911", "913", "914", "917", "918", "919", "920", "921",
           "923", "925", "926", "927", "928", "940", "941", "943", "945", "946", "949", "950", "951", "956", "958"],
    "NJ": ["070", "071", "072", "073", "074", "075", "076", "077", "078", "079", "080", "081", "082", "085", "086", "088"],
    "NY": ["100", "101", "102", "103", "104", "105", "106", "107", "108", "109", "110", "111", "112", "113", "114",
           "115", "117", "118"],
}
BIG = re.compile(r"\b(hospital|health system|medical center|kaiser|sutter|dignity|providence|cedars|ucla|ucsf|"
                 r"university|county of|state of|department|clinic network|northwell|nyu|hackensack|rwjbarnabas|"
                 r"atlantic health|aspen dental|western dental|smile brands|heartland|pacific dental|"
                 r"select physical|athletico|ivy rehab|upstream|bay area surgical|concentra|walgreens|cvs|target)\b", re.I)


def _addr(r: dict, purpose: str) -> dict:
    return next((a for a in r.get("addresses", []) if a.get("address_purpose") == purpose), {})


def run(states: set[str], days: int = 365, limit: int = 60, pages: int = 1, specialties: list[str] | None = None):
    cutoff = today() - dt.timedelta(days=days)
    known = known_names()
    seen: dict[str, dict] = {}
    calls = scanned = recent = 0
    for st in sorted(states):
        for z in ZIPS.get(st, []):
            for sp in specialties or SPECIALTIES:
                for page in range(pages):
                    try:
                        data = get_json(API, {"enumeration_type": "NPI-2", "state": st, "postal_code": f"{z}*",
                                              "taxonomy_description": sp, "limit": 200, "skip": page * 200})
                    except Exception:
                        break
                    calls += 1
                    res = data.get("results") or []
                    scanned += len(res)
                    for r in res:
                        b = r.get("basic", {})
                        try:
                            enum = dt.date.fromisoformat(b.get("enumeration_date", "")[:10])
                        except ValueError:
                            continue
                        if enum < cutoff:
                            continue
                        recent += 1
                        npi = str(r.get("number"))
                        name = (b.get("organization_name") or "").strip()
                        if not name or BIG.search(name) or npi in seen or norm_key(name) in known:
                            continue
                        loc = _addr(r, "LOCATION")
                        if (loc.get("state") or "").upper() != st:
                            continue
                        ph = phone10(loc.get("telephone_number", "")) or phone10(b.get("authorized_official_telephone_number", ""))
                        dm = person(b.get("authorized_official_first_name", ""), b.get("authorized_official_last_name", ""))
                        if not ph or is_toll_free(ph) or not dm:
                            continue
                        off_ph = phone10(b.get("authorized_official_telephone_number", ""))
                        tax = next((t.get("desc", "") for t in r.get("taxonomies", []) if t.get("primary")), sp)
                        src = f"https://npiregistry.cms.hhs.gov/provider-view/{npi}"
                        seen[npi] = {
                            "company": company_name(name), "industry": f"Healthcare practice ({tax})",
                            "hq_city": (loc.get("city") or "").title(), "hq_state": st,
                            "decision_maker_name": dm,
                            "title": (b.get("authorized_official_title_or_position") or "Authorized official").strip().title(),
                            "phone": ph, "phone_confidence": "main-line",
                            "signal": f"New organization NPI registered {enum.isoformat()} (new practice, new location, or a new entity for an existing one)",
                            "signal_source": src, "signal_date": enum.isoformat(),
                            "fit": "3", "signal_score": "4" if (today() - enum).days <= 120 else "3", "reachability": "2",
                            "notes": (f"CMS NPPES organization NPI {npi}, primary taxonomy '{tax}'. DM = the registry's authorized official. "
                                      f"Phone = practice location line (front desk)."
                                      + (f" Authorized official's own listed phone: {off_ph}." if off_ph and off_ph != ph else "")
                                      + " Not called yet."),
                            "market_tier": market_tier(st), "gate_status": "shipped", "phone_source_url": src,
                        }
                    if len(res) < 200:
                        break
                    time.sleep(0.3)
    rows = sorted(seen.values(), key=lambda r: r["signal_date"], reverse=True)
    funnel = [f"{calls} registry queries ({len(ZIPS.get(next(iter(states)), [])) if len(states) == 1 else 'metro'} ZIP prefixes x {len(specialties or SPECIALTIES)} specialties)",
              f"{scanned:,} organization records scanned; {recent:,} registered in the last {days} days",
              f"{len(rows)} independent practices with a named authorized official and a dialable phone, not already worked"]
    return rows[:limit] if limit else rows, funnel, ["CMS NPPES NPI Registry API v2.1"]
