#!/usr/bin/env python3
"""
Seed builder for the Crawlee email harvest (bin/enrich/crawlee/harvest.mjs). Class C, no LLM.

Picks pipeline leads that have a NAMED decision-maker but no usable personal email
(none, a placeholder, a role inbox, or a guessed/pattern address), and resolves the
firm's OWN site roots from the same guards phones.py uses (never a directory,
franchisor apex or shared aggregator host). Writes seeds.json for the crawler.

USAGE
  python bin/enrich/crawlee/seeds.py OUT.json [--skip-drafted DRAFTS.json]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "bin" / "enrich"))
import phones  # noqa: E402

ROLE = re.compile(r"^(info|office|sales|contact|hello|admin|hiring|success|team|support|inquir\w*|mail|frontdesk|"
                  r"reception|service|services|leasing|rentals?|marketing|help|careers|jobs|hr|billing|accounts?|"
                  r"orders?|title|closings?|escrow|realestate|homes|properties|management|general|enquir\w*|"
                  r"appointments?|book|booking|schedule|customerservice|cs|leads|development|letsmeet)$", re.I)
EMAIL = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$")
TEMPLATE = re.compile(r"(firstname|lastname|first[._]?last|firstinitial|\{|\[|example\.com)", re.I)
NOT_A_PERSON = re.compile(r"^\(?no dm|^owner$|^office manager|^principal$|team$|^the |^\d|identified|"
                          r"^(vp|svp|evp|director|manager|head|chief|president|ceo|coo|cfo)\b", re.I)
AWARENESS = re.compile(r"AWARENESS", re.I)
HOST_OK = re.compile(r"https://[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)*\.[a-z]{2,24}")


def dm_name(subtitle: str) -> str:
    s = (subtitle or "").replace("Â", "")
    s = s.split("·")[0].split(";")[0].strip()
    s = re.sub(r"\s*[-,|]\s*(CEO|COO|CFO|President|Owner|Broker|Founder|Managing|Principal|Partner|VP|Director).*$", "", s, flags=re.I)
    return s.strip()


def is_person(name: str) -> bool:
    if not name or NOT_A_PERSON.search(name):
        return False
    toks = [t for t in re.split(r"\s+", name) if t]
    return len(toks) >= 2 and toks[0][:1].isupper()


def needs_email(lead: dict, side: dict) -> bool:
    s = ((side.get(lead["id"]) or {}).get("channels") or {}).get("email") or {}
    if s.get("confidence") == "verified" and s.get("value"):
        return False
    e = str(((lead.get("channels") or {}).get("email")) or "").strip()
    if not e or not EMAIL.match(e) or TEMPLATE.search(e):
        return True
    if ROLE.match(e.split("@")[0]):
        return True
    return s.get("confidence") in ("guessed", "pattern-matched")


def main() -> int:
    out = Path(sys.argv[1])
    skip = set()
    if "--skip-drafted" in sys.argv:
        p = Path(sys.argv[sys.argv.index("--skip-drafted") + 1])
        skip = {d["lead_id"] for d in json.loads(p.read_text(encoding="utf-8"))["drafts"]}
    deals = phones.load_json(ROOT / "areas/auctus/lambo/deals.json", {}).get("deals", [])
    side = phones.load_json(ROOT / "areas/auctus/enrich/channels.json", {}).get("leads", {})
    pool = [x for x in deals
            if x.get("stage") in ("sourced", "contacted")
            and not (x.get("qual") or {}).get("disqualified")
            and not str(x.get("source") or "").startswith("enterprise:")
            and x["id"] not in skip
            and not AWARENESS.search(x.get("notes") or "")]
    blocked = phones.shared_hosts(pool)
    seeds, stats = [], {"pool": len(pool), "no_person": 0, "has_email": 0, "no_site": 0}
    for x in pool:
        name = dm_name(x.get("subtitle", ""))
        if not is_person(name):
            stats["no_person"] += 1
            continue
        if not needs_email(x, side):
            stats["has_email"] += 1
            continue
        roots = []
        urls = phones.candidate_urls(x, blocked)
        for src in (((side.get(x["id"]) or {}).get("channels") or {}).get("phone") or {}).get("sources") or []:
            urls.append(src)
        for u in urls:
            p = urlparse(u)
            if not p.netloc or phones.is_directory(p.netloc) or phones.host_of(u) in blocked:
                continue
            r = f"https://{p.netloc.lower()}"
            # deals.json email fields sometimes carry prose ("x.com; address not published"),
            # which survives urlparse as a junk netloc. Only a clean hostname may seed.
            if not HOST_OK.fullmatch(r):
                continue
            if r not in roots:
                roots.append(r)
        if not roots:
            stats["no_site"] += 1
            continue
        seeds.append({"lead_id": x["id"], "title": x["title"], "dm": name, "roots": roots[:2]})
    out.write_text(json.dumps(seeds, indent=1, ensure_ascii=False), encoding="utf-8")
    stats["seeded"] = len(seeds)
    stats["hosts"] = len({r for s in seeds for r in s["roots"]})
    print(json.dumps(stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
