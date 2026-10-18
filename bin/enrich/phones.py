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
  3. reject fax lines, toll-free-only, and area codes not local to the lead's
     market (see MARKET GATE below)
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
import os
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

# MARKET GATE (pivot 2026-10-16, Kenneth: whole US, Tri-State primary).
# The footprint used to be NJ/NY only. It is now the whole US, but the area code
# still has to be LOCAL TO THE LEAD, because that is what catches a national
# franchise's HQ line or a directory site's own number:
#   - lead in a known non-Tri-State state -> only that state's area codes
#   - lead in NJ/NY/CT, or state unknown  -> only Tri-State area codes
# Unknown stays Tri-State on purpose: blank-state was how a national directory
# batch leaked in on 2026-07-31, and a blank lead with a Texas number is far more
# often a wrong match than a Texas firm.
_CODES_DOC = json.loads((Path(__file__).with_name("us_area_codes.json")).read_text(encoding="utf-8"))
US_AREA: dict = _CODES_DOC["codes"]          # "201" -> "NJ"
US_STATES = set(US_AREA.values())            # 50 states + DC
TRI_STATE_STATES = {"NJ", "NY", "CT"}
TRI_STATE = {c for c, s in US_AREA.items() if s in TRI_STATE_STATES}
NJ_NY = TRI_STATE  # legacy name kept for older callers; it now includes CT
TOLL_FREE = {"800", "833", "844", "855", "866", "877", "888"}

_STATE_TAG = re.compile(r",\s*([A-Za-z]{2})\b")


def lead_state(lead: dict) -> str:
    """The lead's US state, or "" when it can't be read positively.

    Order: a structured hq_state/state field, then the last ", ST" tag in the
    subtitle. Free-text notes are NOT scanned (same rule as the cockpit ingest
    gate): "vs the Austin, TX market" in a note must not re-home an NJ firm.
    """
    for key in ("hq_state", "state"):
        v = str(lead.get(key) or "").strip().upper()
        if v in US_STATES:
            return v
    for m in reversed(_STATE_TAG.findall(str(lead.get("subtitle") or ""))):
        if m.upper() in US_STATES:
            return m.upper()
    return ""


def market_tier(state: str) -> str:
    """'primary' for NJ/NY/CT, 'secondary' for any other US state, 'unknown' if blank."""
    if not state:
        return "unknown"
    return "primary" if state in TRI_STATE_STATES else "secondary"


def allowed_codes(state: str = "") -> set:
    """Area codes a number may carry for a lead in `state` (see MARKET GATE)."""
    if state and state in US_STATES and state not in TRI_STATE_STATES:
        return {c for c, s in US_AREA.items() if s == state}
    return TRI_STATE

# The leading (?<![\d\-.]) is not decoration. Without it the pattern matches
# INSIDE a long digit run -- a 2.5MB page of listing ids yielded "(296) 556-8130"
# and "(250) 851-7181", neither of which is a phone number, both carved out of
# the middle of an identifier. The NJ/NY gate happened to reject those two, but
# only by luck: an id containing 201 or 973 would have produced a plausible,
# dialable, entirely fabricated number attributed to a real firm.
PHONE_RE = re.compile(
    r"(?<![\d\-.])(?:\+?1[\s.\-]?)?\(?([2-9]\d{2})\)?[\s.\-]?([2-9]\d{2})[\s.\-]?(\d{4})(?!\d)"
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
    """
    Atomic, lock-guarded write. UTF-8, no BOM, LF.

    A BOM in this pipeline's JSON has emptied a store before, hence the explicit
    encoding. The lock and the atomic replace are newer: this file now has more
    than one writer -- the sweeps in discover.py and bosch recording findings
    through record.py -- and the previous version truncated the file in place,
    so a reader arriving mid-write saw invalid JSON. lib/enrichment.ts swallows a
    parse error and returns an empty map, which means that reader would show a
    dial queue with every enriched number silently missing and no error anywhere.
    Writing to a temp file and renaming means a reader sees either the old
    document or the new one, never a half-written one.
    """
    lock = SIDECAR.with_suffix(".lock")
    for attempt in range(60):
        try:
            fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.close(fd)
            break
        except FileExistsError:
            # A lock older than 30s is a crashed writer, not a live one.
            try:
                if time.time() - lock.stat().st_mtime > 30:
                    lock.unlink(missing_ok=True)
                    continue
            except OSError:
                pass
            time.sleep(0.1)
    else:
        raise RuntimeError(f"could not acquire {lock} after 6s")

    tmp = SIDECAR.with_suffix(".tmp")
    try:
        with io.open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(doc, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp, SIDECAR)
    finally:
        lock.unlink(missing_ok=True)


# Company-owned brands. A branch of one of these does not choose its own ops
# software and is not an Auctus buyer — the board hides them from the dial view
# and boutique-filter.py drops them. Harvesting a number for one is wasted work,
# and worse, the number you find is usually the brand's corporate HQ line (this
# happened: a NJ Douglas Elliman office resolved to Elliman's Manhattan HQ).
# Mirror of lib/segment.ts CORPORATE_OWNED — keep the two in sync.
#
# The CRE names on the second line are NOT yet in lib/segment.ts, which only
# knows the residential brands. They belong to the same failure class: three
# leads here resolved to cushwake.com, and a global brokerage's site returns a
# corporate contact page, not the local office's line. Added here because this
# script's job is to not harvest garbage; NOT added to segment.ts, because that
# would silently reclassify leads already sitting in Kenneth's dial queue --
# that reclassification is his call, not this script's.
CORPORATE_BRANDS = re.compile(
    r"\b(compass|corcoran|howard\s+hanna|nest\s+seekers|douglas\s+elliman|"
    r"cushman|cushwake|cbre|\bjll\b|colliers|newmark|marcus\s*&?\s*millichap|"
    r"avison\s+young|savills)\b",
    re.I,
)


def is_directory(host: str) -> bool:
    """
    True when this host is a directory / aggregator / franchisor, not a firm.

    The franchise brands need one carve-out that a bare regex cannot express:
    the FRANCHISOR's own site is useless (nexthome.com has no local number),
    but an agent's personal subdomain on that brand IS the local contact --
    lisatroyano-ascolese.evrealestate.com is one named agent's page carrying one
    named agent's phone. Blocking the brand outright refused it along with the
    national site, which throws away the best number on the record to avoid the
    worst one. Block the apex and www; allow a named subdomain.
    """
    host = (host or "").lower().lstrip(".")
    if NEVER_FIRM.search(host):
        return True
    if not BAD_HOSTS.search(host):
        return False
    bare = host[4:] if host.startswith("www.") else host
    if FRANCHISE_BRANDS.search(bare) and bare.count(".") >= 2:
        return False  # a named agent's subdomain on the brand, not the brand
    return True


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
#
# The regional MLS and trade-press entries were added after a near miss: 31 of
# the 79 "reachable" leads had NO email, so their only candidate URL came from
# a bmw note -- and that note cited the NJ MLS office finder. The harvester was
# fetching www.rmlsnj.com/FindOffice as if it were 31 different firms' own
# sites. It wrote nothing only because that page happens not to publish a
# matching number; one redesign and it would have stamped the MLS switchboard
# onto 31 leads at `main-line` confidence. Named entries are the belt; the
# frequency guard below is the braces.
# The franchisor brands, named separately so is_directory() can tell the
# national site apart from an agent's own subdomain on it.
FRANCHISE_BRANDS = re.compile(
    r"(nexthome|remax|evrealestate|engelvoelkers|c21|century21|coldwellbanker|"
    r"kw\.com|kwrealty|weichert|corcoran|elliman|sothebysrealty|compass\.com|"
    r"berkshirehathawayhs|exprealty|serhant)",
    re.I,
)

BAD_HOSTS = re.compile(
    # NOTE the word boundaries on the short/generic entries. Unanchored, they
    # eat real firm domains as substrings: `homes\.com` matched vrihomes.com
    # (a genuine NJ independent, refused as a directory), and `x\.com` would
    # have taken matrix.com or phoenix.com the same way. A guard that silently
    # deletes real leads is worse than the miss it prevents.
    r"(zoominfo|rocketreach|linkedin|facebook|instagram|twitter|\bx\.com|yelp|"
    r"bbb\.org|mapquest|yellowpages|\bmanta\b|crunchbase|indeed|glassdoor|"
    r"realtor\.com|zillow|trulia|redfin|\bhomes\.com|"
    # regional MLS / association office finders -- a shared roster, not a firm
    r"rmlsnj|njmls|garden\s*state\smls|gsmls|hgar\.com|onekey|ridgewoodmls|"
    r"nystatemls|jerseydigs|\brealty\.com|"
    # National franchise brand sites. A liveness sweep on 2026-09-11 found six
    # leads whose only "firm URL" was the FRANCHISOR's national site --
    # nexthome.com for a North Bergen office, remax.net for a Hoboken one. The
    # page fetches fine and carries no local number, so the lead was reported
    # "no number on the firm's site" when the truth is that its site was never
    # fetched. The local office has its own domain; finding it is a search.
    r"nexthome\.com|remax\.(net|com)|evrealestate|engelvoelkers\.com|"
    r"c21\.com|century21\.com|coldwellbanker(homes)?\.com|kw\.com|kwrealty|"
    r"weichert\.com|corcoran\.com|elliman\.com|sothebysrealty\.com|compass\.com|"
    r"berkshirehathawayhs\.com|exprealty\.com|serhant\.com|"
    # trade press: an article ABOUT the firm is not the firm's contact page
    r"re-nj\.com|multihousingnews|globest|bisnow|therealdeal|commercialobserver)",
    re.I,
)

# A firm's own domain is unique to that firm by construction. So a host that
# turns up as the candidate URL for several DIFFERENT leads is, definitionally,
# a directory / aggregator / franchise roster -- whatever its name. This guard
# is name-independent, which is the point: it catches the NEXT regional MLS
# without anyone having to know it exists. Threshold is 3, not 2, because one
# legitimate two-agent team site (teamfrancesco.com) legitimately serves two
# leads and should not be blocked.
SHARED_HOST_MIN = 3

# Hosts that structurally CANNOT be a private firm's own contact page, however
# few leads cite them. The frequency guard above cannot see these -- they are
# one-off citations, not shared rosters -- so they need naming.
#
# This exists because of a live miss: a bmw note for Skye Management cited a
# City of Newark page, and the harvester dutifully returned (973) 733-4311, the
# city's main switchboard, as the firm's line at `main-line` confidence. A
# government, university, or newsroom number is never the number you want to
# dial, and the lead is more damaging than a blank: blank is honest.
# NOTE: `.us` is deliberately NOT here. It is an ordinary commercial TLD -- an
# early version of this pattern blocked it and threw away towntitle.us, a real
# NJ title agency's own website, along with a good number.
# Government, education, and news. NOT a firm, ever -- fetching one gets you a
# newsroom switchboard or a municipal clerk.
#
# EVERY publisher entry is anchored to a domain boundary, and that is not
# pedantry. Unanchored, `nj\.com` matched any host ENDING in those characters,
# so it silently refused eight real New Jersey firms' own websites --
# dwellrealtynj.com, monarchtitlenj.com, harrisonrealtynj.com,
# realestatenj.com, accessrealtynj.com, platinumtitlenj.com,
# hometowntitlenj.com, lsrnj.com. "nj.com" is close to the most common way a
# New Jersey business ends its domain name, so of all the strings to leave
# unanchored this was the worst one. The BAD_HOSTS comment above already tells
# this exact story about `homes\.com` eating vrihomes.com; the guard grew back
# in a different list. Anchor the short ones or they eat the pipeline.
def _domains(*names: str) -> str:
    """Match a host that IS one of these domains, or a subdomain of one."""
    return "|".join(rf"(?:^|\.){re.escape(n)}$" for n in names)


NEVER_FIRM = re.compile(
    r"(\.gov$|\.gov\.|\.mil$|\.edu$|\.edu\.|"
    r"nj\.gov|ny\.gov|state\.nj|state\.ny|"
    + _domains(
        "patch.com", "nj.com", "silive.com", "northjersey.com", "lohud.com",
        "amny.com", "nytimes.com", "wsj.com", "bloomberg.com", "reuters.com",
        "prnewswire.com", "businesswire.com",
    )
    + r")",
    re.I,
)


def host_of(url: str) -> str:
    return (urlparse(url).netloc or "").lower().removeprefix("www.")


def shared_hosts(leads: list) -> set:
    """Hosts serving >= SHARED_HOST_MIN distinct leads -> treat as aggregators."""
    seen = {}
    for x in leads:
        for u in candidate_urls(x):
            seen.setdefault(host_of(u), set()).add(x.get("id"))
    return {h for h, ids in seen.items() if len(ids) >= SHARED_HOST_MIN}


def candidate_urls(lead: dict, blocked: set | None = None,
                   filter_hosts: bool = True) -> list:
    """
    Firm-owned URLs to try, best first. Never a directory/aggregator.

    `filter_hosts=False` returns the UNFILTERED candidates. That exists purely
    so the report can attribute a lead to the guard that dropped it -- without
    it, a lead killed by the named BAD_HOSTS list is indistinguishable from one
    that never had a URL at all, and the coverage numbers lie about which
    problem you actually have.
    """
    urls, seen = [], set()

    def push(u: str):
        if not u:
            return
        host = (urlparse(u).netloc or "").lower()
        if not host:
            return
        if filter_hosts:
            if is_directory(host):
                return
            if blocked and host_of(u) in blocked:
                return
        if u not in seen:
            seen.add(u)
            urls.append(u)

    # Roots are collected separately from contact paths and ALWAYS appended
    # after the slice. They used to be pushed onto the same list and then cut
    # off by it: CONTACT_PATHS is 7 entries long and the cap was 6, so on every
    # lead whose URL came from an email domain the homepage was silently
    # dropped -- and the homepage is where a small brokerage usually puts its
    # number. That one off-by-one is what produced 19 leads reported
    # "unreachable" whose root was serving HTTP 200 the whole time.
    roots = []

    def push_root(u: str):
        if u and u not in seen and u not in roots:
            host = (urlparse(u).netloc or "").lower()
            if not host:
                return
            if filter_hosts and (
                is_directory(host) or (blocked and host_of(u) in blocked)
            ):
                return
            roots.append(u)

    ch = lead.get("channels") or {}
    email = str(ch.get("email") or "")
    dom = email.split("@")[-1].strip().lower() if "@" in email else ""
    if dom and "." in dom and not BAD_HOSTS.search(dom):
        base = f"https://{dom}"
        for p in CONTACT_PATHS:
            push(urljoin(base, p))
        push_root(base)

    for u in URL_IN_NOTES.findall(lead.get("notes") or ""):
        push(u.rstrip(".,);"))
        parsed = urlparse(u)
        if parsed.scheme and parsed.netloc:
            root = f"{parsed.scheme}://{parsed.netloc}"
            for p in CONTACT_PATHS[:3]:
                push(urljoin(root, p))
            push_root(root)
    # Contact/about pages first (higher precision -- pick() stops at the first
    # hit), then the homepage as the guaranteed fallback.
    return urls[:6] + roots


# Structured data: the business's own machine-readable declaration of its phone
# number, in a <script type="application/ld+json"> block (schema.org
# LocalBusiness / RealEstateAgent / Organization) or an equivalent inline config.
#
# This is the single highest-precision source on the modern web, and TAG_RE was
# throwing it in the bin: script blocks are stripped BEFORE extraction, so every
# JSON-LD telephone was discarded unread. A spot check of six sites the harvester
# had already given up on found two publishing a correct NJ number this way --
# Alliance Community Healthcare (201) 451-6300 and TLC Loans (973) 453-5692 --
# both reported "no phone pattern on page" while the number sat in their markup.
# That is the JS-rendering wall being lower than it looks: a site whose visible
# phone is painted by React usually still ships the number in its SEO metadata.
LD_BLOCK = re.compile(r"<script[^>]*application/ld\+json[^>]*>(.*?)</script>", re.S | re.I)
TEL_KEY = re.compile(r'"(?:telephone|contact:phone|phoneNumber)"\s*:\s*"([^"]{7,32})"', re.I)


def split_html(html: str) -> tuple:
    """
    -> (structured_text, tel_href_text, body_text), best-precision first.

    Kept as three separate streams so provenance survives all the way to the
    note written on the lead: "declared in the site's own structured data" and
    "a number that appears somewhere in the body copy" are very different
    claims, and the record should not blur them.
    """
    structured = " ".join(TEL_KEY.findall(" ".join(LD_BLOCK.findall(html))))
    stripped = TAG_RE.sub(" ", html)
    tels = " ".join(re.findall(r'href=["\']tel:([^"\']+)', stripped, re.I))
    return structured, tels, STRIP_RE.sub(" ", stripped)


def extract_phones(structured_text: str, tel_text: str, body_text: str = "") -> list:
    """Return [(digits, is_fax, precision)] deduped, highest precision first."""
    out, seen = [], set()
    for text, from_tel in ((structured_text, 2), (tel_text, 1), (body_text, 0)):
        prev_end = 0
        for m in PHONE_RE.finditer(text):
            digits = "".join(m.groups())
            # The fax label belongs to the NEAREST preceding text, and the
            # window must not reach back across another number to find it. A
            # fixed 60-char lookback did: on "Fax (201) 960-9835 Phone (201)
            # 960-9836" the word 'Fax' sat inside the voice line's window, so
            # BOTH numbers were marked fax and the lead was reported as having
            # only a fax -- a firm with a published voice line, dropped.
            window = text[max(prev_end, m.start() - 60) : m.start()]
            prev_end = m.end()
            if digits in seen:
                continue
            seen.add(digits)
            out.append((digits, bool(FAX_NEAR.search(window)), from_tel))
    return out


def pick(phones: list, state: str = "") -> tuple:
    """
    -> (digits, note) or (None, reason). `state` is the lead's US state from
    lead_state(); blank means Tri-State codes only (see MARKET GATE).

    Precision beats recall here, and the first version of this function proved
    why. It fell back to toll-free and returned (800) 821-4989 for a small Hudson
    County brokerage — almost certainly the IDX/website vendor's number, not the
    firm's. On the same run it returned Douglas Elliman's Manhattan HQ line for a
    NJ office. Both would have been a wasted call and a confused prospect.

    So: area codes local to the lead's market ONLY, no toll-free fallback, no
    fax. A lead we cannot complete is reported as not-found; a lead completed
    with the wrong number is worse than one left blank, because blank is honest
    and wrong is expensive.
    """
    if not phones:
        return None, "no phone pattern on page"
    ok = allowed_codes(state)
    local = [(d, f, tel) for d, f, tel in phones if d[:3] in ok and not f]
    if not local:
        if any(d[:3] in TOLL_FREE for d, _, _ in phones):
            return None, "only a toll-free number (likely the site vendor's, not the firm's)"
        if all(f for _, f, _ in phones):
            return None, "only fax numbers found"
        return None, f"found {len(phones)} number(s), none local to the lead's market"
    # Structured data beats a tel: href beats body copy. Each step down is a
    # weaker claim that this number is the firm's main line rather than a
    # number that merely appears on the firm's page.
    for level, why in (
        (2, "declared in the site's own structured data (schema.org telephone)"),
        (1, "tel: link on the firm's own page"),
        (0, "local number on the firm's contact page"),
    ):
        at_level = [x for x in local if x[2] == level]
        if at_level:
            return at_level[0][0], why
    return local[0][0], "local number on the firm's contact page"


def fetch(url: str, session: requests.Session) -> str:
    """
    Fetch a page, tolerating the three ways a small firm's site is broken.

    The strict version accepted only `status_code == 200` over the URL's own
    scheme, and a liveness sweep showed what that cost: 6 leads answering 202
    (a CDN interstitial), 2 whose TLS cert is misconfigured but whose site is
    fine, and 2 that serve only over http. All were reported "unreachable"
    while being perfectly readable.

    `verify=False` is used ONLY as a retry, and only ever to READ a public
    contact page -- this script sends nothing and authenticates to nothing, so
    a bad cert costs no confidentiality here. A 403 is left as a failure on
    purpose: that is a site refusing this bot by name, and the answer to that
    is to not come back, not to put on a browser's User-Agent.
    """
    attempts = [(url, True)]
    parsed = urlparse(url)
    if parsed.scheme == "https":
        attempts.append((url, False))                                  # bad cert
        attempts.append((url.replace("https://", "http://", 1), True))  # http only

    last = ""
    for target, verify in attempts:
        try:
            r = session.get(target, timeout=TIMEOUT, allow_redirects=True, verify=verify)
        except Exception as exc:
            last = type(exc).__name__
            continue
        ctype = r.headers.get("content-type", "")
        if not (200 <= r.status_code < 300) or "html" not in ctype.lower():
            last = f"HTTP {r.status_code} {ctype[:30]}"
            continue
        return r.text[:400_000]
    raise RuntimeError(last or "unreachable")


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

    # "Already harvested" must mean "already has a number that can actually be
    # dialed" -- i.e. one the sidecar join in lib/enrichment.ts will accept.
    # Counting a `guessed` number here is a trap: it is non-routing, so the
    # lead stays uncontactable, yet it is skipped on every future run. The lead
    # would be stuck holding a number it can never call. Mirror of ACCEPTED in
    # lib/enrichment.ts -- keep the two in sync.
    ROUTES = {"verified", "main-line"}
    already = {
        k for k, v in side["leads"].items()
        if ((v.get("channels") or {}).get("phone") or {}).get("value")
        and ((v.get("channels") or {}).get("phone") or {}).get("confidence") in ROUTES
    }
    # Compute the aggregator set ONCE, over the unfiltered candidates, then use
    # it for every lookup below. Order matters: shared_hosts() must see the raw
    # candidates to count them, so it is called with no `blocked` set.
    blocked = shared_hosts(gaps)
    todo = [g for g in gaps if g["id"] not in already and candidate_urls(g, blocked)]
    unreachable = [g for g in gaps if not candidate_urls(g, blocked)]
    # Attribute each unreachable lead to the reason it is unreachable. A lead
    # whose only URL was a directory page is NOT a fetch problem -- it needs a
    # search step -- and counting it as "reachable" is what overstated coverage
    # as 79 when the true figure was 37.
    aggregator_only = [
        g for g in unreachable if candidate_urls(g, filter_hosts=False)
    ]
    no_url = [g for g in unreachable if not candidate_urls(g, filter_hosts=False)]

    if args.report or args.dry_run:
        print(f"gap leads (no phone, worth working) : {len(gaps)}")
        print(f"  already harvested                 : {len(already & {g['id'] for g in gaps})}")
        print(f"  reachable (OWN firm domain or url): {len(todo)}")
        print(f"  directory URL only -> needs search: {len(aggregator_only)}")
        print(f"  NO url at all      -> needs search: {len(no_url)}")
        # Show what each guard caught, and which leads it saved from a bad
        # harvest. The frequency guard earns its place only if it catches hosts
        # the named list does not -- print it so that stays checkable.
        by_host = {}
        for g in gaps:
            for u in candidate_urls(g, filter_hosts=False):
                h = host_of(u)
                if h in blocked or BAD_HOSTS.search(h):
                    by_host.setdefault(h, set()).add(g["id"])
        if by_host:
            print("\n  hosts refused as directories/aggregators:")
            for h, ids in sorted(by_host.items(), key=lambda kv: -len(kv[1])):
                why = "named" if BAD_HOSTS.search(h) else f">={SHARED_HOST_MIN} leads"
                print(f"    {len(ids):4} leads   {h:32} ({why})")
        if args.dry_run:
            print("\nwould fetch:")
            for g in todo[: args.limit]:
                print(f"  {g['id'][:40]:40} {candidate_urls(g, blocked)[0][:60]}")
        return 0

    session = requests.Session()
    session.headers.update({"User-Agent": UA, "Accept": "text/html"})

    found = failed = 0
    hosts_hit = set()
    for lead in todo[: args.limit]:
        digits = note = None
        used_url = ""
        for url in candidate_urls(lead, blocked):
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
            struct_t, tel_t, body_t = split_html(html)
            digits, note = pick(extract_phones(struct_t, tel_t, body_t), lead_state(lead))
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
