#!/usr/bin/env python3
"""
Deterministic phone harvester for the Auctus pipeline. No LLM, no API key.

WHY DETERMINISTIC AND NOT A MODEL
---------------------------------
The one unacceptable outcome here is a fabricated phone number: bmw's own gate
says "never fabricate a number -- a wrong number is a wasted call", and a model
asked to "find the phone" will happily produce a plausible one. This script can
only ever emit digits it literally read on a page, and it records the exact URL
it read them from. It cannot invent, because it never generates.

WHAT IT DOES
------------
For each pipeline lead that has NO phone but DOES have a reachable domain (from
its email) or a URL in its bmw notes:
  1. fetch the firm's own site -- contact/about pages first, they carry the number
  2. extract candidate NANP numbers from the visible text
  3. reject fax lines, toll-free-only, and out-of-footprint area codes
  4. write the best candidate to the bosch SIDECAR with its source URL

It never writes deals.json (that store is lambo's), never touches a lead that
already has a phone, and never guesses when a page yields nothing.

USAGE
  python bin/enrich/phones.py --dry-run          # show what it WOULD fetch
  python bin/enrich/phones.py --limit 25         # harvest 25 leads
  python bin/enrich/phones.py --limit 200        # the full reachable set
  python bin/enrich/phones.py --report           # coverage, no network
"""
from __future__ import annotations

import argparse
import io
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests

REPO = Path(__file__).resolve().parents[2]
DEALS = REPO / "areas/auctus/lambo/deals.json"
SIDECAR = REPO / "areas/auctus/enrich/channels.json"

UA = "AuctusPipelineBot/1.0 (+contact enrichment; small-volume; business listings only)"
TIMEOUT = 12

# NJ + NY area codes. The NJ/NY footprint is a standing hard gate, so a number
# outside these is either a wrong match (a national franchise's HQ line, a
# directory site's own number) or an out-of-footprint lead. Either way: not ours.
NJ_NY = {
    # NJ
    "201", "551", "609", "640", "732", "848", "856", "862", "908", "973",
    # NY
    "212", "315", "332", "347", "363", "516", "518", "585", "607", "631",
    "646", "680", "716", "718", "838", "845", "914", "917", "929", "934",
}
TOLL_FREE = {"800", "833", "844", "855", "866", "877", "888"}

PHONE_RE = re.compile(
    r"(?:\+?1[\s.\-]?)?\(?([2-9]\d{2})\)?[\s.\-]?([2-9]\d{2})[\s.\-]?(\d{4})(?!\d)"
)
TAG_RE = re.compile(r"<(script|style)[^>]*>.*?</\1>", re.S | re.I)
STRIP_RE = re.compile(r"<[^>]+>")
# A number sitting next to these words is not the line you want to dial.
FAX_NEAR = re.compile(r"(fax|facsimile|efax)", re.I)

CONTACT_PATHS = ["/contact", "/contact-us", "/contactus", "/about", "/about-us", "/our-team", "/team"]


def load_json(p: Path, default):
    try:
        with p.open(encoding="utf-8-sig") as fh:
            return json.load(fh)
    except (OSError, json.JSONDecodeError):
        return default


def save_sidecar(doc: dict) -> None:
    # UTF-8, no BOM, LF. A BOM in this pipeline's JSON has emptied a store before.
    with io.open(SIDECAR, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


# Company-owned brands. A branch of one of these does not choose its own ops
# software and is not an Auctus buyer — the board hides them from the dial view
# and boutique-filter.py drops them. Harvesting a number for one is wasted work,
# and worse, the number you find is usually the brand's corporate HQ line (this
# happened: a NJ Douglas Elliman office resolved to Elliman's Manhattan HQ).
# Mirror of lib/segment.ts CORPORATE_OWNED — keep the two in sync.
CORPORATE_BRANDS = re.compile(
    r"\b(compass|corcoran|howard\s+hanna|nest\s+seekers|douglas\s+elliman)\b", re.I
)


def gap_leads(deals: list) -> list:
    """Leads with no phone that are actually worth working."""
    out = []
    for x in deals:
        ch = x.get("channels") or {}
        if str(ch.get("phone") or "").strip():
            continue
        if str(x.get("source") or "").startswith("enterprise:"):
            continue
        if (x.get("qual") or {}).get("disqualified"):
            continue
        if x.get("stage") not in ("sourced", "contacted"):
            continue
        if CORPORATE_BRANDS.search(f"{x.get('title','')} {x.get('subtitle','')}"):
            continue
        out.append(x)
    return out


URL_IN_NOTES = re.compile(r"https?://[^\s,;)\]]+")
# Directory/aggregator hosts: their contact page yields THEIR number, not the
# firm's. Fetching them is how you end up dialing ZoomInfo.
BAD_HOSTS = re.compile(
    r"(zoominfo|rocketreach|linkedin|facebook|instagram|twitter|x\.com|yelp|"
    r"bbb\.org|mapquest|yellowpages|manta|crunchbase|indeed|glassdoor|"
    r"realtor\.com|zillow|trulia|redfin|homes\.com)",
    re.I,
)


def candidate_urls(lead: dict) -> list:
    """Firm-owned URLs to try, best first. Never a directory/aggregator."""
    urls, seen = [], set()

    def push(u: str):
        if not u:
            return
        host = (urlparse(u).netloc or "").lower()
        if not host or BAD_HOSTS.search(host):
            return
        if u not in seen:
            seen.add(u)
            urls.append(u)

    ch = lead.get("channels") or {}
    email = str(ch.get("email") or "")
    dom = email.split("@")[-1].strip().lower() if "@" in email else ""
    if dom and "." in dom and not BAD_HOSTS.search(dom):
        base = f"https://{dom}"
        for p in CONTACT_PATHS:
            push(urljoin(base, p))
        push(base)

    for u in URL_IN_NOTES.findall(lead.get("notes") or ""):
        push(u.rstrip(".,);"))
        parsed = urlparse(u)
        if parsed.scheme and parsed.netloc:
            root = f"{parsed.scheme}://{parsed.netloc}"
            for p in CONTACT_PATHS[:3]:
                push(urljoin(root, p))
    return urls[:6]


def split_html(html: str) -> tuple:
    """-> (tel_href_text, body_text). Kept separate so provenance survives."""
    html = TAG_RE.sub(" ", html)
    tels = " ".join(re.findall(r'href=["\']tel:([^"\']+)', html, re.I))
    return tels, STRIP_RE.sub(" ", html)


def extract_phones(tel_text: str, body_text: str) -> list:
    """Return [(digits, is_fax, from_tel_href)] deduped, tel: hrefs first."""
    out, seen = [], set()
    for text, from_tel in ((tel_text, True), (body_text, False)):
        for m in PHONE_RE.finditer(text):
            digits = "".join(m.groups())
            if digits in seen:
                continue
            seen.add(digits)
            window = text[max(0, m.start() - 60) : m.start()]
            out.append((digits, bool(FAX_NEAR.search(window)), from_tel))
    return out


def pick(phones: list) -> tuple:
    """
    -> (digits, note) or (None, reason).

    Precision beats recall here, and the first version of this function proved
    why. It fell back to toll-free and returned (800) 821-4989 for a small Hudson
    County brokerage — almost certainly the IDX/website vendor's number, not the
    firm's. On the same run it returned Douglas Elliman's Manhattan HQ line for a
    NJ office. Both would have been a wasted call and a confused prospect.

    So: NJ/NY area codes ONLY, no toll-free fallback, no fax. A lead we cannot
    complete is reported as not-found; a lead completed with the wrong number is
    worse than one left blank, because blank is honest and wrong is expensive.
    """
    if not phones:
        return None, "no phone pattern on page"
    local = [(d, f, tel) for d, f, tel in phones if d[:3] in NJ_NY and not f]
    if not local:
        if any(d[:3] in TOLL_FREE for d, _, _ in phones):
            return None, "only a toll-free number (likely the site vendor's, not the firm's)"
        if all(f for _, f, _ in phones):
            return None, "only fax numbers found"
        return None, f"found {len(phones)} number(s), none in the NJ/NY footprint"
    # A tel: href is a number the firm deliberately published as click-to-call.
    # Far higher precision than a regex hit somewhere in body copy.
    from_tel = [x for x in local if x[2]]
    if from_tel:
        return from_tel[0][0], "tel: link on the firm's own page"
    return local[0][0], "NJ/NY number on the firm's contact page"


def fetch(url: str, session: requests.Session) -> str:
    r = session.get(url, timeout=TIMEOUT, allow_redirects=True)
    ctype = r.headers.get("content-type", "")
    if r.status_code != 200 or "html" not in ctype.lower():
        raise RuntimeError(f"HTTP {r.status_code} {ctype[:30]}")
    return r.text[:400_000]


def main() -> int:
    ap = argparse.ArgumentParser(description="Deterministic phone harvester")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--delay", type=float, default=1.5, help="seconds between hosts")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()

    deals = (load_json(DEALS, {}) or {}).get("deals", [])
    gaps = gap_leads(deals)
    side = load_json(SIDECAR, {"engine": "bosch-v1", "leads": {}})
    side.setdefault("leads", {})

    already = {
        k for k, v in side["leads"].items()
        if ((v.get("channels") or {}).get("phone") or {}).get("value")
    }
    todo = [g for g in gaps if g["id"] not in already and candidate_urls(g)]
    unreachable = [g for g in gaps if not candidate_urls(g)]

    if args.report or args.dry_run:
        print(f"gap leads (no phone, worth working) : {len(gaps)}")
        print(f"  already harvested                 : {len(already & {g['id'] for g in gaps})}")
        print(f"  reachable (firm domain or url)    : {len(todo)}")
        print(f"  NO domain and NO url -> needs search: {len(unreachable)}")
        if args.dry_run:
            print("\nwould fetch:")
            for g in todo[: args.limit]:
                print(f"  {g['id'][:40]:40} {candidate_urls(g)[0][:60]}")
        return 0

    session = requests.Session()
    session.headers.update({"User-Agent": UA, "Accept": "text/html"})

    found = failed = 0
    hosts_hit = set()
    for lead in todo[: args.limit]:
        digits = note = None
        used_url = ""
        for url in candidate_urls(lead):
            host = urlparse(url).netloc
            if host in hosts_hit:
                pass  # already paused for this host this run
            else:
                time.sleep(args.delay)
                hosts_hit.add(host)
            try:
                html = fetch(url, session)
            except Exception:
                continue
            tel_t, body_t = split_html(html)
            digits, note = pick(extract_phones(tel_t, body_t))
            if digits:
                used_url = url
                break
        if not digits:
            failed += 1
            print(f"  --  {lead['title'][:38]:38} {note or 'unreachable'}", flush=True)
            continue

        found += 1
        fmt = f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        entry = side["leads"].setdefault(lead["id"], {"attempts": 0, "channels": {}})
        entry["attempts"] = int(entry.get("attempts", 0)) + 1
        entry["last_run"] = time.strftime("%Y-%m-%d")
        entry.setdefault("channels", {})["phone"] = {
            "value": fmt,
            # bmw's vocabulary: 'main-line' is a published firm number,
            # 'verified' is a DM direct dial. This is the former — it was read
            # off the firm's own contact page, not confirmed as the DM's line.
            # Calling it 'verified' would tell the console to expect the
            # decision-maker to pick up, and set Kenneth up for the wrong opener.
            "confidence": "main-line",
            "method": f"read from firm site — {note}",
            "sources": [used_url],
            "harvested_by": "bin/enrich/phones.py",
        }
        print(f"  OK  {lead['title'][:38]:38} {fmt}  <- {used_url[:52]}", flush=True)
        # Save after EVERY hit, not once at the end. A long harvest that dies on
        # lead 90 must not throw away the first 89 real numbers it found.
        side["updated"] = time.strftime("%Y-%m-%d")
        save_sidecar(side)

    side["updated"] = time.strftime("%Y-%m-%d")
    save_sidecar(side)
    print(f"\nfound {found} | no number {failed} | sidecar: {SIDECAR.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
