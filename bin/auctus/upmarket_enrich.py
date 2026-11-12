#!/usr/bin/env python3
"""
Enrich $10MM+ PPP candidates (bin/auctus/ppp_filter.py output) into BMW-shaped leads.
Class C, deterministic, no LLM, no search engine.

Per company: prove its own site (bin/enrich/discover.py domain guess + belongs_to check), read the
homepage and up to 6 leadership/about/team/contact pages, then extract
  - the main phone (bin/enrich/phones.py extractor + area-code pick),
  - a NAMED decision-maker: a person's name sitting right next to an owner/president/CEO/founder/
    managing-partner/COO/CFO title (bin/enrich/crawlee/titled.py title rules),
  - that person's email, only when the address is printed on the page AND its local part ties to
    their name (bin/enrich/crawlee/match.py rule_for).
Writes one JSON line per company (resumable). Nothing is shipped from here: a human reviews the
rows and bin/auctus/upmarket_ship.py writes the BMW CSV the board ingests.

USAGE  python bin/auctus/upmarket_enrich.py PPP.csv OUT.jsonl [--tier 0] [--limit 300] [--threads 12]
"""
from __future__ import annotations

import csv
import json
import re
import sys
import threading
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests
import urllib3

urllib3.disable_warnings()
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "bin" / "enrich"))
sys.path.insert(0, str(ROOT / "bin" / "enrich" / "crawlee"))
import discover  # noqa: E402
import phones as ph  # noqa: E402
import match as M  # noqa: E402
import profile_hunt as PH  # noqa: E402
from titled import NAME, TITLE, NOT_DM, RANK, NOT_NAMES  # noqa: E402

LINK = re.compile(r"about|team|leader|management|people|staff|our-company|who-we-are|executive|founder|"
                  r"principal|partners|contact|meet|company|history|owner", re.I)
LEGAL = re.compile(r"[,.]?\s+\b(llc|l\.l\.c\.|inc|incorporated|corp|corporation|co|company|ltd|lp|llp|pllc|pc|p\.c\.|"
                   r"dba|d/b/a)\b\.?", re.I)
NAICS2 = {"11": "agriculture", "21": "mining", "22": "utilities", "23": "construction", "31": "manufacturing",
          "32": "manufacturing", "33": "manufacturing", "42": "wholesale distribution", "44": "retail", "45": "retail",
          "48": "transportation & logistics", "49": "transportation & logistics", "51": "media & information",
          "52": "finance & insurance", "53": "real estate", "54": "professional services", "55": "holding company",
          "56": "business services", "61": "education services", "62": "healthcare", "71": "arts & recreation",
          "72": "hospitality & food service", "81": "other services"}
LEAD_SECS = 60


def clean_name(n: str) -> str:
    n = re.sub(r"\s+", " ", n).strip()
    n = LEGAL.sub("", n).strip(" ,.")
    if n.isupper() or n.islower():
        n = " ".join(w if (len(w) <= 3 and w.isalpha() and w not in ("THE", "AND", "OF")) else w.capitalize()
                     for w in n.split())
        n = re.sub(r"\b(The|And|Of)\b", lambda m: m.group(0).lower(), n)
        n = n[0].upper() + n[1:]
    return n


def key(n: str) -> str:
    return re.sub(r"[^a-z0-9]", "", LEGAL.sub("", n.lower()))[:30]


def dms_on(text: str):
    """(name, title, rank) pairs where a DM title sits within a few chars of a person's name."""
    out = []
    for t in TITLE.finditer(text):
        ttxt = text[max(0, t.start() - 30):t.end() + 30]
        if NOT_DM.search(ttxt) or re.search(r"vice\s*-?\s*president", text[max(0, t.start() - 8):t.end()], re.I):
            continue
        before = text[max(0, t.start() - 45):t.start()]
        after = text[t.end():t.end() + 45]
        cands = [(m, "b") for m in NAME.finditer(before)] + [(m, "a") for m in NAME.finditer(after)]
        best = None
        for m, side in cands:
            nm = m.group(1).strip()
            toks = [w.lower().strip(".") for w in nm.split()]
            if any(w in NOT_NAMES for w in toks) or len(toks) < 2:
                continue
            gap = (len(before) - m.end()) if side == "b" else m.start()
            if gap > 12:
                continue
            if best is None or gap < best[1]:
                best = (nm, gap)
        if best:
            rank = next(r for rx, r in RANK if rx.search(t.group(0)))
            out.append((best[0], t.group(0), rank))
    return out


def text_of(html: str) -> str:
    html = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1>", " ", html)
    return re.sub(r"\s+", " ", PH.htmlmod.unescape(PH.TAG.sub(" ", html)))


def enrich(row: dict) -> dict:
    t_end = time.time() + LEAD_SECS
    name = clean_name(row["BorrowerName"])
    res = {"company": name, "legal_name": row["BorrowerName"], "zip": row["BorrowerZip"], "city": row["BorrowerCity"].title(),
           "state": row["BorrowerState"], "address": row["BorrowerAddress"].title(), "naics": row["NAICSCode"],
           "industry": NAICS2.get(row["NAICSCode"][:2], "other"), "jobs": row["JobsReported"],
           "est_revenue": row["est_revenue"], "franchise": row["FranchiseName"], "site": "", "phone": "",
           "phone_src": "", "dm": "", "dm_title": "", "dm_src": "", "email": "", "email_src": "", "pages": 0}
    s = requests.Session()
    s.headers["User-Agent"] = ph.UA
    try:
        url, html, _ = discover.discover_site({"title": name}, s, 0.2)
    except Exception:
        url, html = None, ""
    if not url:
        return res
    res["site"] = url
    pages = [(url, html)]
    links = []
    for m in re.finditer(r"<a\b[^>]*href=[\"']([^\"'#]+)[\"'][^>]*>(.*?)</a>", html, re.I | re.S):
        u = urllib.parse.urljoin(url, m.group(1))
        if PH.bare(u) != PH.bare(url) or PH.SKIP_EXT.search(u):
            continue
        if LINK.search(urllib.parse.urlparse(u).path) or LINK.search(PH.TAG.sub(" ", m.group(2))):
            links.append(u.split("#")[0])
    # leadership/about pages first, contact last (contact pages carry the phone, rarely the people)
    links = sorted(dict.fromkeys(links), key=lambda u: (1 if "contact" in u.lower() else 0, len(u)))[:6]
    for u in links:
        if time.time() > t_end:
            break
        try:
            r = s.get(u, timeout=12, verify=False)
            if r.ok and "html" in r.headers.get("content-type", ""):
                pages.append((r.url, r.text[:600_000]))
        except Exception:
            pass
        time.sleep(0.4)
    res["pages"] = len(pages)
    # phone
    best_phone = None
    for u, h in pages:
        parts = ph.split_html(h)
        found = ph.extract_phones(*parts)
        if found:
            digits, why = ph.pick(found, row["BorrowerState"])
            if digits:
                # structured data / tel: link beat body copy; contact page beats others
                pri = (0 if "structured" in why else 1 if "tel:" in why else 2, 0 if "contact" in u.lower() else 1)
                if best_phone is None or pri < best_phone[0]:
                    best_phone = (pri, digits, u, why)
    if best_phone:
        res["phone"], res["phone_src"], res["phone_why"] = best_phone[1], best_phone[2], best_phone[3]
    # decision-maker
    dms = []
    for u, h in pages:
        for nm, title, rank in dms_on(text_of(h)):
            dms.append((rank, 0 if u != url else 1, nm, title, u))
    if dms:
        dms.sort(key=lambda d: (d[0], d[1]))
        _, _, nm, title, u = dms[0]
        res["dm"], res["dm_title"], res["dm_src"] = nm, title, u
        res["dm_alts"] = list(dict.fromkeys(f"{d[2]} ({d[3]})" for d in dms[1:6]))
        firsts, lasts = M.name_parts(nm)
        firm_tokens = [t for t in re.split(r"[^a-z]+", M.fold(name)) if len(t) >= 4 and t not in M.STOP]
        hosts = {PH.bare(url)}
        for u, h in pages:
            for e, via, ctx in PH.extract(h):
                dom = e.split("@")[-1]
                own = any(dom == x or dom.endswith("." + x) or x.endswith("." + dom) for x in hosts)
                if not own:
                    continue
                rule = M.rule_for(e, ctx, via, firsts, lasts, firm_tokens)
                if rule:
                    res["email"], res["email_src"], res["email_rule"] = e, u, rule
                    break
            if res["email"]:
                break
    return res


def main() -> int:
    a = sys.argv[1:]
    src, out = Path(a[0]), Path(a[1])
    tiers = {int(x) for x in a[a.index("--tier") + 1].split(",")} if "--tier" in a else {0}
    limit = int(a[a.index("--limit") + 1]) if "--limit" in a else 300
    threads = int(a[a.index("--threads") + 1]) if "--threads" in a else 12
    deals = json.loads((ROOT / "areas/auctus/lambo/deals.json").read_text(encoding="utf-8-sig"))["deals"]
    have = {key(d.get("title") or "") for d in deals}
    rows, seen = [], set()
    with src.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if int(r["tier"]) not in tiers:
                continue
            k = key(r["BorrowerName"])
            if not k or k in have or k in seen:
                continue
            seen.add(k)
            rows.append(r)
            if len(rows) >= limit:
                break
    done = set()
    if out.exists():
        for line in out.read_text(encoding="utf-8").splitlines():
            try:
                done.add(key(json.loads(line)["legal_name"]))
            except Exception:
                pass
    todo = [r for r in rows if key(r["BorrowerName"]) not in done]
    lock = threading.Lock()
    t0 = time.time()
    with ThreadPoolExecutor(threads) as ex, out.open("a", encoding="utf-8") as fh:
        for fut in as_completed([ex.submit(enrich, r) for r in todo]):
            try:
                r = fut.result()
            except Exception:
                continue
            with lock:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
                fh.flush()
    res = [json.loads(l) for l in out.read_text(encoding="utf-8").splitlines() if l.strip()]
    print(json.dumps({"candidates": len(rows), "done": len(res), "site": sum(1 for r in res if r["site"]),
                      "phone": sum(1 for r in res if r["phone"]), "dm": sum(1 for r in res if r["dm"]),
                      "dm+phone": sum(1 for r in res if r["dm"] and r["phone"]),
                      "email": sum(1 for r in res if r["email"]), "secs": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
