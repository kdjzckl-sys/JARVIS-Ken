#!/usr/bin/env python3
"""
Site discovery + deep contact crawl for the Auctus phone gap. Class C -- no LLM,
no key, no search-engine scraping, no cost.

WHY THIS EXISTS
---------------
bin/enrich/phones.py can only harvest a lead whose record already hands it a
firm-owned URL (from the email domain, or a link in the bmw notes). Its own
--report showed where that ceiling sits on 2026-09-11:

    gap leads (no phone, worth working) : 230
      already harvested                 :  34
      reachable (OWN firm domain or url):  28   <- phones.py can work these
      directory URL only -> needs search:  37   <- it cannot
      NO url at all      -> needs search: 131   <- it cannot

168 of 230 leads -- 73% of the remaining gap -- fail before the fetch, on a
missing URL rather than a missing number. And of the 28 it COULD reach, a run
returned 1 number: most small-firm sites put the phone on a /contact page that
is linked from the homepage under a path phones.py never guesses (/contact-me,
/get-in-touch, /offices, /agents/...).

Two deterministic passes, neither of which needs a search engine:

  PASS A -- deep crawl. For a lead with a reachable firm domain that yielded
            nothing: read the homepage, follow the links whose href or anchor
            text looks like a contact surface, and extract from those.

  PASS B -- domain discovery. For a lead with no URL at all: construct candidate
            domains from the firm's own name, fetch them, and VERIFY the page
            is actually that firm before believing a word of it.

WHY NOT A SEARCH ENGINE
-----------------------
The obvious fix is to search the firm name. Bing's RSS endpoint answers 200 and
parses cleanly -- and its own copyright notice restricts the results to "personal,
non-commercial use". This is a commercial lead pipeline. DuckDuckGo's lite and
html endpoints both answer 202 (a bot challenge), so scraping them means
defeating an anti-bot measure. Neither is a lane this repo should be on by
default, so the residual after these two passes goes to the bosch AGENT with
WebSearch -- a licensed search surface -- not to a scraper.

THE VERIFICATION GATE (pass B's whole safety story)
---------------------------------------------------
Guessing a domain is guessing. On the very first sample, "Realty One Group
Hudson LLC" -> realtyonegrouphudsonllc.com resolved 200 and redirected to
smart-realty.com, an unrelated brokerage. Harvesting that page would have put a
competitor's switchboard on Kenneth's dial queue under this lead's name -- the
exact failure bmw's gate exists to prevent, arriving through a side door.

So a guessed domain is believed only if the page it serves proves it belongs to
the firm: enough of the firm's own distinctive name tokens must appear in the
page's own text or its final host. Everything else is discarded silently. A lead
left blank is honest; a lead completed with a stranger's number is expensive.

WHAT IT DOES NOT DO
-------------------
Never writes deals.json (lambo's store). Never invents digits -- extraction and
the market gate are phones.py's, imported rather than re-implemented so
the two can never drift. Never marks anything `verified`: a number read off a
firm's published contact page is `main-line`, same as phones.py.

USAGE
  python bin/enrich/discover.py --report            # what each pass would work
  python bin/enrich/discover.py --pass a --limit 40 # deep-crawl reachable sites
  python bin/enrich/discover.py --pass b --limit 60 # discover + harvest domains
  python bin/enrich/discover.py --pass both --limit 200
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

REPO = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

# Import phones.py as a module rather than copying its regexes. Extraction, the
# market gate, the fax guard and the directory blocklist are the parts that must
# behave identically in both scripts; a second copy is a second thing to fix.
_spec = importlib.util.spec_from_file_location("phones", HERE / "phones.py")
ph = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ph)

DEALS = ph.DEALS
SIDECAR = ph.SIDECAR
UA = ph.UA
TIMEOUT = ph.TIMEOUT
ROUTES = {"verified", "main-line"}

# ---------------------------------------------------------------------------
# Pass A -- deep crawl
# ---------------------------------------------------------------------------

# Anchor hrefs / link text that lead to a page carrying a phone number. Kept
# deliberately wider than phones.py's CONTACT_PATHS: this list is applied to
# links the site itself published, so a bad guess costs nothing but a fetch,
# whereas CONTACT_PATHS is applied blind to a bare domain.
CONTACT_LINK = re.compile(
    r"contact|about|team|agents?|offices?|locations?|reach|connect|staff|"
    r"our-people|directory|find-us|get-in-touch",
    re.I,
)
MAX_CRAWL = 5  # pages beyond the homepage, per lead

# A bot challenge served with a 2xx status. phones.py's fetch() deliberately
# accepts 202 because six real sites answer 202 behind a CDN -- but eight of the
# 27 reachable leads answer 202 with a CAPTCHA interstitial instead, and the
# harvester read those 170-byte challenge pages as content and reported "no
# phone pattern on page". That is a false negative wearing the costume of a
# finding: it says the firm publishes no number when the truth is we were never
# shown the page. Detected and labelled, never defeated -- solving the challenge
# is evading a bot measure, and the answer to a site refusing this bot is to
# route the lead to a human, not to disguise the bot.
CHALLENGE = re.compile(
    r"sgcaptcha|cf-browser-verification|cf_chl|just a moment|checking your browser|"
    r"enable javascript and cookies to continue|captcha-delivery|_Incapsula_|"
    r"attention required|request unsuccessful|ddos-guard|perimeterx",
    re.I,
)


def is_challenge(html: str) -> bool:
    if CHALLENGE.search(html[:20000]):
        return True
    # A sub-1.2KB body whose only content is a meta refresh is an interstitial.
    return len(html) < 1200 and 'http-equiv="refresh"' in html[:1200].lower()


def internal_links(html: str, base: str, limit: int = MAX_CRAWL) -> list:
    """Contact-shaped links on this page, same host only, best first."""
    host = (urlparse(base).netloc or "").lower()
    scored: list = []
    seen = set()
    for m in re.finditer(
        r'<a\b[^>]*href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', html, re.S | re.I
    ):
        href, text = m.group(1), ph.STRIP_RE.sub(" ", m.group(2))
        if href.lower().startswith(("mailto:", "tel:", "javascript:")):
            continue
        full = urljoin(base, href)
        p = urlparse(full)
        if p.scheme not in ("http", "https"):
            continue
        if (p.netloc or "").lower() != host:
            continue  # off-site: that is a directory or a vendor, not this firm
        if full in seen:
            continue
        seen.add(full)
        hay = f"{href} {text}"
        if not CONTACT_LINK.search(hay):
            continue
        # A link literally saying "contact" beats one that merely says "about".
        rank = 0 if re.search(r"contact|get-in-touch|reach", hay, re.I) else 1
        scored.append((rank, len(full), full))
    scored.sort()
    return [u for _, _, u in scored[:limit]]


def harvest_pages(urls: list, session: requests.Session, delay: float, state: str = "") -> tuple:
    """Fetch each URL in order, return (digits, note, url) at the first hit."""
    last_note = None
    for url in urls:
        try:
            html = ph.fetch(url, session)
        except Exception:
            continue
        if is_challenge(html):
            last_note = "site blocks automated reads (bot challenge)"
            time.sleep(delay)
            continue
        struct_t, tel_t, body_t = ph.split_html(html)
        digits, note = ph.pick(ph.extract_phones(struct_t, tel_t, body_t), state)
        if digits:
            return digits, note, url, html
        last_note = note
        time.sleep(delay)
    return None, last_note, "", ""


# ---------------------------------------------------------------------------
# Pass B -- domain discovery
# ---------------------------------------------------------------------------

# Legal-entity noise. Only these come off when building a domain stem. The
# first version of this function stripped every industry word too, and the
# result was not a shorter guess but a DIFFERENT FIRM: "New Jersey Mortgage
# Services" reduced to the single token 'mortgage' and guessed mortgage.com,
# which resolves, is obviously not the lead, and would have passed a token
# check because 'mortgage' is in its host. A domain stem must keep the brand.
LEGAL = {"llc", "l", "c", "inc", "corp", "corporation", "co", "company", "ltd", "lp", "pllc"}

# Words that carry no identifying information. Used ONLY when scoring whether a
# page belongs to a firm -- "group" or "realty" matching is not evidence of
# anything in a pipeline that is 61% real-estate brokerages. Never used to
# shorten a domain guess; see LEGAL above for why.
GENERIC = LEGAL | {
    "the", "group", "realty", "realtors", "realtor", "real", "estate",
    "properties", "property", "management", "managers", "mgmt", "partners",
    "associates", "team", "holdings", "capital", "services", "solutions",
    "advisors", "development", "developers", "enterprises", "and", "of", "at",
    "nj", "ny", "new", "jersey", "york", "office", "offices", "agency",
}
TLDS = (".com", ".net", ".realty", ".us")

# A firm named in parentheses is the reachable entity. Roughly a fifth of the
# no-URL set is a BUILDING -- "35 Cottage Street (Namdar)" -- where the address
# is unsearchable and the owner in the parens is the only thing that has a phone.
PAREN = re.compile(r"\(([^)]+)\)")
# Sites that answer for a guessed domain but are never the firm: parking pages,
# registrars, and the website vendors small brokerages buy from.
PARKED = re.compile(
    r"godaddy|sedo|hugedomains|afternic|dan\.com|namecheap|domain\s*(is\s*)?for\s*sale|"
    r"buy\s+this\s+domain|squarespace\.com/expired|wix\.com/expired",
    re.I,
)


def name_tokens(text: str) -> list:
    """Distinctive lowercase tokens of a firm name, generics removed."""
    words = re.findall(r"[A-Za-z][A-Za-z0-9]+", text.lower())
    return [w for w in words if w not in GENERIC and len(w) > 2]


def searchable_names(lead: dict) -> list:
    """Names worth guessing a domain for, best first."""
    title = str(lead.get("title") or "").strip()
    out = []
    inner = PAREN.findall(title)
    outer = PAREN.sub(" ", title).strip(" -–·,")
    # An address-shaped title ("1200 Madison Street") is not a brand; the owner
    # in the parens is. Put the owner first in that case.
    if inner and re.match(r"^\d", outer):
        out += [i.strip() for i in inner] + [outer]
    else:
        out += [outer] + [i.strip() for i in inner]
    return [n for n in dict.fromkeys(out) if n and len(n) > 2]


def domain_guesses(name: str) -> list:
    """
    Candidate hosts for a firm name, most likely first.

    Built from the WHOLE name with only legal-entity noise removed, plus one
    variant that drops a single trailing descriptor ("... Services", "... Real
    Estate") because firms routinely shorten exactly that word in their domain.
    Nothing else is dropped: every word removed is a word that could have been
    the brand, and a stem short enough to belong to someone else is worse than
    no guess at all.
    """
    words = [w for w in re.findall(r"[A-Za-z0-9]+", name.lower()) if w not in LEGAL]
    if not words or not name_tokens(name):
        return []
    stems = ["".join(words), "-".join(words)]
    # One trailing descriptor off, but never down to a single word and never
    # down to something with no distinctive token left.
    if len(words) > 2 and words[-1] in GENERIC:
        short = words[:-1]
        if any(w not in GENERIC for w in short):
            stems += ["".join(short), "-".join(short)]
    out = []
    for stem in dict.fromkeys(stems):
        if not (5 < len(stem) < 40):
            continue
        for tld in TLDS[:2]:
            out.append(f"https://{stem}{tld}")
    return out[:6]


def belongs_to(html: str, final_url: str, name: str) -> bool:
    """
    Does this page prove it is the firm's own site?

    Two independent conditions, BOTH required.

    1. The final host still belongs to the guess. A redirect off the guessed
       stem is the loud failure case: realtyonegrouphudsonllc.com answered 200
       and landed on smart-realty.com, an unrelated brokerage whose switchboard
       would then have entered the dial queue under this lead's name.
    2. Every distinctive token of the firm's name appears in the page's own
       TEXT. Not "half" -- half is how "Hoboken Realty Partners" accepts a page
       belonging to "Hoboken Property Group". And not "text or host": the host
       was CONSTRUCTED from the name, so a token-in-host check is vacuous here
       and reduces the gate to condition 1 alone. The body is the only
       independent evidence a guessed domain ever offers.

    A firm whose site spells its name only inside a logo image is refused. That
    is the intended trade: this pass guesses, and a guess needs corroboration.
    """
    if PARKED.search(html[:20000]):
        return False
    toks = name_tokens(name)
    if not toks:
        return False
    host = (urlparse(final_url).netloc or "").lower()
    stem = re.sub(r"[^a-z0-9]", "", host.split(":")[0].replace("www.", "").rsplit(".", 1)[0])
    guess_stem = "".join(w for w in re.findall(r"[a-z0-9]+", name.lower()) if w not in LEGAL)
    # The host must still be the thing we asked for, or a shortening of it --
    # not a third party we were redirected to.
    if not (stem and (stem in guess_stem or guess_stem.startswith(stem) or stem.startswith(guess_stem))):
        return False
    body = ph.STRIP_RE.sub(" ", ph.TAG_RE.sub(" ", html)).lower()
    return all(t in body for t in toks)


def discover_site(lead: dict, session: requests.Session, delay: float) -> tuple:
    """-> (url, html, name) of a VERIFIED firm site, or (None, '', '')."""
    for name in searchable_names(lead)[:2]:
        for url in domain_guesses(name):
            try:
                r = session.get(url, timeout=TIMEOUT, verify=False, allow_redirects=True)
            except Exception:
                continue
            finally:
                time.sleep(delay)
            ctype = r.headers.get("content-type", "").lower()
            if not (200 <= r.status_code < 300) or "html" not in ctype:
                continue
            host = (urlparse(r.url).netloc or "").lower()
            if ph.BAD_HOSTS.search(host) or ph.NEVER_FIRM.search(host):
                continue
            html = r.text[:400_000]
            if belongs_to(html, r.url, name):
                return r.url, html, name
    return None, "", ""


# ---------------------------------------------------------------------------

def load_side() -> dict:
    side = ph.load_json(SIDECAR, {"engine": "bosch-v1", "leads": {}})
    side.setdefault("leads", {})
    return side


def save_merged(side: dict) -> None:
    """
    Re-read, merge, write. Never blind-write the whole document.

    This pass holds an in-memory copy of the sidecar for its entire run, which
    can be twenty minutes over 170 leads, and the naive save rewrote the whole
    file from that stale copy after every lead. There is now more than one
    writer -- bosch records findings through bin/enrich/record.py while a sweep
    is running -- and the sweep silently ate one: a number recorded by hand
    during the run was gone on the next save, with no error anywhere. Merging on
    the way out means the last writer adds to the file instead of replacing it.

    Per-lead entries are the merge unit. That is safe here because no two
    writers work the same lead: the sweep works its own queue and skips anything
    already carrying a routing number.
    """
    on_disk = ph.load_json(SIDECAR, {"engine": "bosch-v1", "leads": {}})
    on_disk.setdefault("leads", {})
    merged = dict(on_disk["leads"])
    merged.update(side["leads"])
    # Anything that gained a routing number on disk while we were running wins:
    # a real finding outranks this pass's record of having missed.
    for lid, disk_rec in on_disk["leads"].items():
        disk_phone = ((disk_rec.get("channels") or {}).get("phone") or {})
        mine = ((side["leads"].get(lid) or {}).get("channels") or {}).get("phone") or {}
        if disk_phone.get("confidence") in ROUTES and mine.get("confidence") not in ROUTES:
            merged[lid] = disk_rec
    out = dict(on_disk)
    out["leads"] = merged
    out["updated"] = time.strftime("%Y-%m-%d")
    ph.save_sidecar(out)
    side["leads"] = merged


def record(side: dict, lead: dict, digits: str, note: str, url: str, tag: str) -> None:
    fmt = f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    entry = side["leads"].setdefault(lead["id"], {"attempts": 0, "channels": {}})
    entry["attempts"] = int(entry.get("attempts", 0)) + 1
    entry["last_run"] = time.strftime("%Y-%m-%d")
    entry.setdefault("channels", {})["phone"] = {
        "value": fmt,
        # Same call phones.py makes, for the same reason: this is a published
        # firm line, not a confirmed direct dial to the decision-maker.
        "confidence": "main-line",
        "method": f"{tag} — {note}",
        "sources": [url],
        "harvested_by": "bin/enrich/discover.py",
    }


def note_attempt(side: dict, lead: dict, why: str, site: str = "") -> None:
    """Log a miss so the next run can see what was already tried."""
    entry = side["leads"].setdefault(lead["id"], {"attempts": 0, "channels": {}})
    entry["attempts"] = int(entry.get("attempts", 0)) + 1
    entry["last_run"] = time.strftime("%Y-%m-%d")
    entry["last_miss"] = why
    if site:
        # Stored OUTSIDE `channels` on purpose: a discovered site is a lead for
        # bosch to work, not a contact channel, and lib/enrichment.ts must never
        # be able to mistake it for one.
        entry["site"] = site


WORKLIST = REPO / "areas/auctus/enrich/phone-gap.md"

# Each residual reason gets ONE route, because "still missing a number" is not a
# task -- it is four different tasks wearing one label, and three of them take
# under a minute per lead. Reporting a single count hides that: it makes 100%
# coverage look like one impossible job instead of a short manual list, a
# directory lookup, and a genuine search problem.
ROUTES_FOR = [
    ("site blocks automated reads", "OPEN IN A BROWSER",
     "The firm's own site is known and it publishes a number — it just refuses "
     "this bot. Ten seconds each in a normal browser. Do NOT automate past the "
     "challenge."),
    ("no verifiable firm domain", "NEEDS A WEB SEARCH",
     "No URL on the record and the name does not resolve to a guessable domain. "
     "This is bosch's queue — a licensed search, then the firm's own contact page."),
    ("site carries no reachable number", "OPEN IN A BROWSER",
     "Site found and confirmed, but the number is painted by JavaScript and is "
     "not in the markup. A browser renders it; this fetcher cannot."),
    ("site found, no number on it", "OPEN IN A BROWSER",
     "Site found and confirmed, but no number in the served HTML."),
    ("only a toll-free number", "CHECK BY HAND",
     "Only an 800-series number was published, which is usually the website "
     "vendor's line rather than the firm's. Worth one look before dialing it."),
    ("none local to the lead's market", "PROBABLY NOT OURS",
     "Numbers were found but none carry an area code local to the lead's market "
     "(Tri-State when the lead's state is unknown). Usually the number is a franchise "
     "HQ or vendor line, or the lead's state is missing — add hq_state and re-run."),
]


EXT_RE = re.compile(r"(?:\s*(?:,|;|#|ext\.?|extension|x)\s*)(\d{1,6})\s*$", re.I)


def undialable_values(deals: list) -> list:
    """
    Leads holding a phone VALUE the dialer cannot use.

    These are invisible to gap_leads() -- it skips anything with a non-empty
    phone string -- and invisible in the dial queue, which drops a number that
    does not normalize. So they are covered in the store, absent from the
    console, and in no work queue anywhere: the worst place a lead can be. One
    of them turned out not to be a phone number at all ("253-3346" was the
    firm's street number and an MLS office id, welded together by whatever
    scraped it).
    """
    out = []
    for d in deals:
        raw = str((d.get("channels") or {}).get("phone") or "").strip()
        if not raw:
            continue
        digits = re.sub(r"\D", "", EXT_RE.sub("", raw))
        if digits.startswith("1") and len(digits) == 11:
            digits = digits[1:]
        if len(digits) != 10:
            out.append((d, raw))
    return out


def write_worklist(open_gaps: list, side: dict, blocked: set, deals: list) -> int:
    """Group the residual by WHY it is still missing, and route each group."""
    buckets: dict = {}
    for lead in open_gaps:
        rec = side["leads"].get(lead["id"]) or {}
        why = str(rec.get("last_miss") or "")
        if why:
            # A reason recorded by bosch that matches none of the known
            # fragments is still a REASON, and printing it as "not yet
            # attempted" throws away the only thing the last pass learned --
            # and quietly re-queues work someone already decided against.
            route = ("ALREADY RULED OUT — RE-CHECK ONLY IF YOU DISAGREE", why)
            key = why[:60]
        else:
            route = ("NEEDS A WEB SEARCH", "Not yet attempted by either pass.")
            key = "not yet attempted"
        for frag, title, blurb in ROUTES_FOR:
            if frag in why:
                route, key = (title, blurb), frag
                break
        if not why and ph.candidate_urls(lead, blocked):
            key, route = "has a URL, not yet crawled", ("RUN PASS A", "python bin/enrich/discover.py --pass a")
        buckets.setdefault((key, route), []).append((lead, rec))

    # The MLS cluster is a bucket of its own: 31 leads whose only recorded URL
    # is the SAME generic office-finder form. That is not 31 broken lookups, it
    # is one directory to query 31 times, and naming it that way is the
    # difference between an afternoon and a dead end.
    lines = [
        "# Auctus phone gap — the residual, routed",
        "",
        f"Generated {time.strftime('%Y-%m-%d')} by `bin/enrich/discover.py --worklist`. "
        "Deterministic; regenerate any time.",
        "",
        f"**{len(open_gaps)} leads in the outbound window still have no dialable number.** "
        "They are not one problem. Grouped by what each actually needs:",
        "",
    ]
    for (key, (title, blurb)), rows in sorted(buckets.items(), key=lambda kv: -len(kv[1])):
        lines += [f"## {title} — {len(rows)} leads", "", f"_{blurb}_", "", f"<sub>reason recorded: {key}</sub>", ""]
        for lead, rec in sorted(rows, key=lambda r: r[0]["title"]):
            site = rec.get("site") or (ph.candidate_urls(lead, blocked) or [""])[0]
            where = f" — {site}" if site else ""
            lines.append(f"- **{lead['title']}** ({lead.get('stage')}){where}")
        lines.append("")
    broken = undialable_values(deals)
    if broken:
        lines += [
            f"## BAD VALUE IN deals.json — {len(broken)} leads",
            "",
            "_These hold a phone value that is not a dialable number, so they read as "
            "covered in the store and never enter the dial queue. Fixing one means "
            "correcting `deals.json` by hand — enrichment deliberately does not write "
            "that store._",
            "",
        ]
        for d, raw in sorted(broken, key=lambda r: r[0]["title"]):
            lines.append(f"- **{d['title']}** — stored as `{raw}`")
        lines.append("")

    lines += [
        "---",
        "",
        "Nothing here is written to `deals.json`. Numbers found land in "
        "`areas/auctus/enrich/channels.json` and reach the dial queue through the "
        "sidecar join in `lib/enrichment.ts`.",
        "",
    ]
    WORKLIST.parent.mkdir(parents=True, exist_ok=True)
    WORKLIST.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"wrote {WORKLIST.relative_to(REPO)} — {len(open_gaps)} leads in {len(buckets)} routes")
    for (key, (title, _)), rows in sorted(buckets.items(), key=lambda kv: -len(kv[1])):
        print(f"  {len(rows):4}  {title:22} {key}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Site discovery + deep contact crawl")
    # Pass C exists because extraction improves faster than discovery does. Once
    # a firm's own site has been found and recorded, re-finding it costs six DNS
    # lookups; re-READING it with a better extractor costs one fetch. When
    # structured-data parsing landed, every site already sitting in the sidecar
    # became worth another look, and this is the cheap way to take it.
    ap.add_argument("--pass", dest="which", choices=["a", "b", "c", "both"], default="both")
    ap.add_argument("--limit", type=int, default=40)
    ap.add_argument("--delay", type=float, default=1.0)
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--worklist", action="store_true",
                    help="write the residual as a routed worklist, no network")
    args = ap.parse_args()

    deals = (ph.load_json(DEALS, {}) or {}).get("deals", [])
    gaps = ph.gap_leads(deals)
    side = load_side()
    already = {
        k for k, v in side["leads"].items()
        if ((v.get("channels") or {}).get("phone") or {}).get("value")
        and ((v.get("channels") or {}).get("phone") or {}).get("confidence") in ROUTES
    }
    blocked = ph.shared_hosts(gaps)
    open_gaps = [g for g in gaps if g["id"] not in already]

    pass_a = [g for g in open_gaps if ph.candidate_urls(g, blocked)]
    pass_b = [g for g in open_gaps if not ph.candidate_urls(g, blocked)]
    guessable = [g for g in pass_b if any(domain_guesses(n) for n in searchable_names(g)[:2])]

    if args.worklist:
        return write_worklist(open_gaps, side, blocked, deals)

    if args.report:
        print(f"open phone gap                 : {len(open_gaps)}")
        print(f"  pass A (has a firm URL)      : {len(pass_a)}")
        print(f"  pass B (no URL)              : {len(pass_b)}")
        print(f"    of which name is guessable : {len(guessable)}")
        print(f"    no guessable name -> bosch : {len(pass_b) - len(guessable)}")
        return 0

    session = requests.Session()
    session.headers.update({"User-Agent": UA, "Accept": "text/html"})
    found = 0
    budget = args.limit

    if args.which == "c":
        known = [
            (g, side["leads"][g["id"]]["site"])
            for g in open_gaps
            if (side["leads"].get(g["id"]) or {}).get("site")
        ]
        print(f"== pass C: re-read {min(budget, len(known))} already-discovered sites")
        for lead, site in known[:budget]:
            st = ph.lead_state(lead)
            digits, note, used, html = harvest_pages([site], session, args.delay, st)
            if not digits and html:
                digits, note, used, _ = harvest_pages(
                    internal_links(html, site), session, args.delay, st
                )
            if digits:
                found += 1
                record(side, lead, digits, note, used, f"re-read of {urlparse(site).netloc}")
                print(f"  ok  {lead['title'][:38]:38} ({digits[:3]}) {digits[3:6]}-{digits[6:]}")
            else:
                note_attempt(side, lead, note or "site carries no reachable number", site=site)
                print(f"  --  {lead['title'][:38]:38} {note or 'no number'}")
            save_merged(side)
        print(f"\nfound {found} | sidecar: {SIDECAR.relative_to(REPO)}")
        return 0

    if args.which in ("a", "both"):
        print(f"== pass A: deep contact crawl ({min(budget, len(pass_a))} leads)")
        for lead in pass_a[:budget]:
            # HOMEPAGE FIRST. candidate_urls() returns guessed contact paths
            # before the roots, which is right for phones.py (it tries all of
            # them) and wrong here: the first version of this loop took
            # `urls[:2]`, so it only ever fetched /contact and /contact-us --
            # two paths that 404 on most small-firm sites -- and never saw the
            # homepage. It reported 0 found across 27 leads while five of those
            # 27 homepages had a phone number sitting in the markup. The
            # homepage is also the only page that can hand us the site's REAL
            # contact link, which is the whole point of this pass.
            urls = ph.candidate_urls(lead, blocked)
            roots = [u for u in urls if urlparse(u).path in ("", "/")]
            ordered = roots + [u for u in urls if u not in roots]
            digits = note = None
            used = ""
            for root in ordered[:3]:
                try:
                    html = ph.fetch(root, session)
                except Exception:
                    continue
                if is_challenge(html):
                    note = "site blocks automated reads (bot challenge)"
                    time.sleep(args.delay)
                    continue
                struct_t, tel_t, body_t = ph.split_html(html)
                digits, note = ph.pick(ph.extract_phones(struct_t, tel_t, body_t), ph.lead_state(lead))
                if digits:
                    used = root
                    break
                links = internal_links(html, root)
                digits, note2, used, _ = harvest_pages(links, session, args.delay, ph.lead_state(lead))
                note = note2 or note
                if digits:
                    break
                time.sleep(args.delay)
            if digits:
                found += 1
                record(side, lead, digits, note, used, "deep crawl of the firm's own site")
                print(f"  ok  {lead['title'][:38]:38} ({digits[:3]}) {digits[3:6]}-{digits[6:]}")
            else:
                note_attempt(side, lead, note or "no contact page carried a number")
                print(f"  --  {lead['title'][:38]:38} {note or 'no contact page carried a number'}")
            save_merged(side)
        budget = max(0, budget - len(pass_a[:budget]))

    if args.which in ("b", "both") and budget:
        print(f"== pass B: domain discovery ({min(budget, len(guessable))} leads)")
        for lead in guessable[:budget]:
            url, html, name = discover_site(lead, session, args.delay)
            if not url:
                note_attempt(side, lead, "no verifiable firm domain")
                print(f"  --  {lead['title'][:38]:38} no verifiable domain")
                save_merged(side)
                continue
            struct_t, tel_t, body_t = ph.split_html(html)
            digits, note = ph.pick(ph.extract_phones(struct_t, tel_t, body_t), ph.lead_state(lead))
            used = url
            if not digits:
                digits, note, used, _ = harvest_pages(
                    internal_links(html, url), session, args.delay, ph.lead_state(lead)
                )
            if digits:
                found += 1
                record(side, lead, digits, note, used, f"discovered site {urlparse(url).netloc}")
                print(f"  ok  {lead['title'][:38]:38} ({digits[:3]}) {digits[3:6]}-{digits[6:]}  {urlparse(url).netloc}")
            else:
                note_attempt(side, lead, note or "site found, no number on it", site=url)
                print(f"  --  {lead['title'][:38]:38} site {urlparse(url).netloc} but {note or 'no number'}")
            save_merged(side)

    print(f"\nfound {found} | sidecar: {SIDECAR.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
