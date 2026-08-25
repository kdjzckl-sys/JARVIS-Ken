"""Collector 3 of 3 -- hiring signals from each company's own careers page.

Why not an ATS API. Greenhouse/Lever/Ashby all publish free public job boards, and
every "build your own intent data" guide points at them -- but they are the wrong
tool for THIS ICP. Boutique NJ/NY brokerages with 5-100 staff do not run
Greenhouse. They put "Join Our Team" on their own site. So this collector goes to
the domain Auctus already has on file for the lead.

An open ops req is the single highest-value cheap signal Auctus can buy for free:
the whole pitch is that the req should not need to exist.

CITIZENSHIP. robots.txt is honoured per host (stdlib urllib.robotparser), one
request per path with a real User-Agent, a rate limit between hosts, and a 14-day
cache. A disallowed path is skipped and reported, never fetched anyway.

DOMAIN SOURCING. The domain comes from channels.email -- which sometimes holds a
STATUS WORD rather than a mailbox (a known shape bug in this store), so the value
is validated as an address before its domain is trusted.

Usage:
  python bin/intent/collect_jobs.py --limit 20              # dry run
  python bin/intent/collect_jobs.py --limit 20 --apply
  python bin/intent/collect_jobs.py --all --apply           # full sweep
"""
import argparse
import html
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (CACHE_DIR, TODAY, append_signals, load_deals,  # noqa: E402
                  load_taxonomy, read_json, write_json_atomic)
from collect_notes import classify  # noqa: E402

UA = "JARVIS-intent/1.0 (personal sales research; contact via auctussystems.com)"
PATHS = ["/careers", "/careers/", "/jobs", "/join-us", "/join", "/about/careers", "/company/careers"]
CACHE_DAYS = 14
EMAIL_RX = re.compile(r"^[^@\s]+@([a-z0-9][a-z0-9.-]*\.[a-z]{2,})$", re.I)
# Free mailboxes carry no company site.
FREEMAIL = {"gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "aol.com",
            "icloud.com", "me.com", "comcast.net", "verizon.net", "msn.com"}

TAG_RX = re.compile(r"<(script|style)[^>]*>.*?</\1>", re.I | re.S)
STRIP_RX = re.compile(r"<[^>]+>")
WS_RX = re.compile(r"\s+")
# A line that reads like a job listing rather than prose.
ROLE_RX = re.compile(
    r"\b(manager|coordinator|assistant|associate|director|specialist|analyst|administrator|"
    r"receptionist|bookkeeper|controller|operations|marketing|leasing|transaction|"
    r"full[- ]time|part[- ]time|now hiring|we are hiring|open position|apply now)\b", re.I)


def domain_of(deal):
    """Trusted domain for this lead, or None."""
    email = ((deal.get("channels") or {}).get("email") or "").strip()
    m = EMAIL_RX.match(email)
    if not m:
        return None  # a status word, a blank, or a malformed address
    # NOT lstrip("www.") -- that strips a CHARACTER SET, so "wework.com" would
    # come back as "ework.com".
    dom = re.sub(r"^www\.", "", m.group(1).lower())
    return None if dom in FREEMAIL else dom


_robots = {}


def allowed(dom, path):
    """robots.txt verdict for this path. Unreachable robots.txt -> allow (the
    convention), a parse failure -> allow, an explicit Disallow -> refuse."""
    if dom not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        rp.set_url("https://%s/robots.txt" % dom)
        try:
            rp.read()
        except Exception:
            rp = None
        _robots[dom] = rp
    rp = _robots[dom]
    if rp is None:
        return True
    try:
        return rp.can_fetch(UA, "https://%s%s" % (dom, path))
    except Exception:
        return True


def cache_path(dom):
    return os.path.join(CACHE_DIR, "jobs-%s.json" % re.sub(r"[^a-z0-9]+", "-", dom))


def fetch_careers(dom, sleep, refresh=False):
    """Return {'text':..., 'url':...} for the first careers path that answers 200,
    or {} if none do. Never raises."""
    cp = cache_path(dom)
    if not refresh and os.path.exists(cp):
        if (time.time() - os.path.getmtime(cp)) / 86400.0 < CACHE_DAYS:
            return read_json(cp, {}) or {}
    found, blocked = {}, 0
    for p in PATHS:
        if not allowed(dom, p):
            blocked += 1
            continue
        url = "https://%s%s" % (dom, p)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=15) as r:
                if r.status != 200:
                    continue
                ctype = (r.headers.get("Content-Type") or "")
                if "html" not in ctype.lower():
                    continue
                raw = r.read(400_000).decode("utf-8", "replace")
        except Exception:
            time.sleep(sleep)
            continue
        text = TAG_RX.sub(" ", raw)
        text = STRIP_RX.sub("\n", text)
        text = WS_RX.sub(" ", html.unescape(text)).strip()
        if len(text) > 200:
            found = {"url": url, "text": text[:20000], "fetched": TODAY}
            break
        time.sleep(sleep)
    found.setdefault("blocked_paths", blocked)
    write_json_atomic(cp, found)
    return found


def role_lines(text):
    """Candidate job-listing fragments out of careers-page prose."""
    out = []
    for chunk in re.split(r"(?<=[.!?;|])\s+|\s{2,}", text):
        c = chunk.strip()
        if 8 <= len(c) <= 160 and ROLE_RX.search(c):
            out.append(c)
    return out[:40]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--stage", default="")
    ap.add_argument("--sleep", type=float, default=1.0)
    ap.add_argument("--refresh", action="store_true")
    args = ap.parse_args()

    tax = load_taxonomy()["signals"]
    deals = load_deals()["deals"]
    if args.stage:
        deals = [d for d in deals if d.get("stage") == args.stage]
    deals.sort(key=lambda d: -((d.get("qual") or {}).get("fit") or 0))

    targets = []
    no_domain = 0
    for d in deals:
        dom = domain_of(d)
        if not dom:
            no_domain += 1
            continue
        targets.append((d, dom))
    if not args.all:
        targets = targets[:args.limit]

    os.makedirs(CACHE_DIR, exist_ok=True)
    out, hist = [], Counter()
    with_page, with_signal, blocked_hosts = 0, 0, 0

    for i, (d, dom) in enumerate(targets, 1):
        page = fetch_careers(dom, args.sleep, refresh=args.refresh)
        if page.get("blocked_paths"):
            blocked_hosts += 1
        if not page.get("text"):
            continue
        with_page += 1
        got = 0
        for line in role_lines(page["text"]):
            types = [t for t in classify(line) if t.startswith("hiring_")]
            for t in types:
                if t not in tax:
                    continue
                hist[t] += 1
                got += 1
                out.append({
                    "lead_id": d["id"], "type": t, "source": "careers-page",
                    "tier": tax[t]["tier"],
                    # A careers page is undated: the listing is live NOW, which is
                    # the honest reading, but it is an observation date not an
                    # event date -- so `dated` stays false and surge ignores it.
                    "observed": page.get("fetched") or TODAY, "dated": False,
                    "evidence": line[:240], "provenance": page["url"], "magnitude": 1.0,
                })
        if got:
            with_signal += 1
        if i % 20 == 0:
            print("  ... %d/%d hosts, %d signals" % (i, len(targets), len(out)))

    print("careers sweep: %d leads had a usable domain (%d did not), %d served a "
          "careers page, %d showed a hiring signal"
          % (len(targets), no_domain, with_page, with_signal))
    if blocked_hosts:
        print("  %d hosts disallowed at least one path in robots.txt (skipped, not fetched)"
              % blocked_hosts)
    for t, n in hist.most_common():
        print("  %-20s %5d" % (t, n))

    if not args.apply:
        print("\nDRY RUN -- nothing written.")
        return
    added, dupes = append_signals(out)
    print("\nwrote %d new signals (%d already in store)" % (added, dupes))


if __name__ == "__main__":
    main()
