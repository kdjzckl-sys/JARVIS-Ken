"""Collector 2 of 3 -- dated company events from Google News RSS.

Free, no key, no account, no scraping-terms problem: news.google.com/rss/search is
a public feed. One request per lead, cached, rate-limited.

This is the collector that makes the layer actually work. Signals mined from BMW's
notes are mostly undated and mostly segment-wide; this one returns events with a
real pubDate attached, which is what decay and surge need to mean anything.

PRECISION OVER RECALL. Google News matches loosely. Two guards:
  1. the query is the quoted company name, and
  2. the returned headline must still contain that name (case-insensitive)
A brokerage called "Real New York" would otherwise collect every NYC story
published. Leads whose name is too generic to disambiguate are SKIPPED and
reported, not guessed at.

Usage:
  python bin/intent/collect_news.py --limit 25              # dry run on 25 leads
  python bin/intent/collect_news.py --limit 25 --apply
  python bin/intent/collect_news.py --all --apply           # full sweep (~15 min)
  python bin/intent/collect_news.py --stage contacted --apply
"""
import argparse
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (CACHE_DIR, append_signals, days_since, load_deals,  # noqa: E402
                  load_taxonomy, read_json, write_json_atomic)
from collect_notes import classify  # one classifier, one taxonomy  # noqa: E402

FEED = ("https://news.google.com/rss/search?q=%s&hl=en-US&gl=US&ceid=US:en")
UA = "JARVIS-intent/1.0 (personal sales research; contact via auctussystems.com)"
CACHE_DAYS = 7

# Names too generic to disambiguate in a news index. Matching on these produces
# a feed of the city, not the company.
GENERIC = re.compile(
    r"^(real|the)? ?(new york|nyc|manhattan|brooklyn|queens|bronx|jersey city|hoboken|newark)"
    r"( real estate| realty| properties| group| llc)?$", re.I)

# Headlines about a PUBLICLY TRADED security. Auctus's ICP is private boutique
# firms with 5-100 staff -- none of them have a ticker, so any headline in this
# shape is a name collision, not news about the lead.
#
# This guard exists because of a real miss: the lead "EXR" (a Brooklyn brokerage)
# collected 81 signals and scored 49/50 -- top of the whole pipeline -- off
# headlines about EXR the NYSE ticker for Extra Space Storage. An intent layer
# that confidently ranks the wrong company first is worse than no intent layer.
TICKER_NEWS = re.compile(
    r"\b(nyse|nasdaq|asx|tsx|otc|lse)\s*:|\(\s*(?:nyse|nasdaq|asx|tsx)\s*:|"
    r"\bprice target\b|\bdividend\b|\bearnings (call|report|per share)\b|\bq[1-4] (results|earnings)\b|"
    r"\b(shares?|stock|shareholders?|analysts?|zacks|gurufocus|motley fool)\b|"
    r"\b(buy|sell|hold|overweight|underweight|outperform) rating\b|\bmarket cap\b|\breit\b",
    re.I)

# A name short or single-token enough to collide with a ticker, an acronym, or a
# common word. Two tokens, or one long token, is the floor for trusting a match.
def too_ambiguous(name):
    toks = [t for t in re.split(r"[^A-Za-z0-9]+", name) if t]
    if len(toks) >= 2:
        return False
    return len(name.replace(" ", "")) < 9


# One lead returning this many matched headlines is a name collision, not a
# company having a busy month.
COLLISION_LIMIT = 20


def cache_path(key):
    safe = re.sub(r"[^a-z0-9]+", "-", key.lower())[:80]
    return os.path.join(CACHE_DIR, "news-%s.json" % safe)


def fetch_feed(name, refresh=False):
    """Return a list of {title, date, link, source}. [] on any failure -- a dead
    feed must never take the sweep down with it."""
    cp = cache_path(name)
    if not refresh and os.path.exists(cp):
        age = (time.time() - os.path.getmtime(cp)) / 86400.0
        if age < CACHE_DAYS:
            return read_json(cp, []) or []
    url = FEED % urllib.parse.quote('"%s"' % name)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            xml = r.read()
    except Exception as e:
        print("  ! feed failed for %s: %s" % (name, type(e).__name__))
        return []
    items = []
    try:
        root = ET.fromstring(xml)
        for it in root.iter("item"):
            title = (it.findtext("title") or "").strip()
            pub = (it.findtext("pubDate") or "").strip()
            iso = ""
            for fmt in ("%a, %d %b %Y %H:%M:%S %Z", "%a, %d %b %Y %H:%M:%S %z"):
                try:
                    iso = datetime.strptime(pub, fmt).date().isoformat()
                    break
                except ValueError:
                    continue
            src = it.findtext("{http://news.google.com/rss}source") or ""
            if not src:
                se = it.find("source")
                src = (se.text or "") if se is not None else ""
            items.append({"title": title, "date": iso,
                          "link": (it.findtext("link") or "")[:300], "source": src.strip()})
    except ET.ParseError:
        return []
    write_json_atomic(cp, items)
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--all", action="store_true", help="every lead, ignore --limit")
    ap.add_argument("--stage", default="", help="restrict to one pipeline stage")
    ap.add_argument("--sleep", type=float, default=1.0, help="seconds between requests")
    ap.add_argument("--refresh", action="store_true", help="ignore the 7-day cache")
    ap.add_argument("--max-age-days", type=int, default=730,
                    help="drop headlines older than this (they have already decayed to zero)")
    args = ap.parse_args()

    tax = load_taxonomy()["signals"]
    deals = load_deals()["deals"]
    if args.stage:
        deals = [d for d in deals if d.get("stage") == args.stage]
    # Work the leads most likely to be called first: highest fit first.
    deals.sort(key=lambda d: -((d.get("qual") or {}).get("fit") or 0))
    if not args.all:
        deals = deals[:args.limit]

    os.makedirs(CACHE_DIR, exist_ok=True)
    out, hist = [], Counter()
    skipped_generic, hit_leads, no_news, collided = [], 0, 0, []

    for i, d in enumerate(deals, 1):
        name = (d.get("title") or "").strip()
        lead = d.get("id") or ""
        if not name or not lead:
            continue
        if GENERIC.match(name) or too_ambiguous(name):
            skipped_generic.append(name)
            continue
        fresh_fetch = not os.path.exists(cache_path(name))
        items = fetch_feed(name, refresh=args.refresh)
        if fresh_fetch or args.refresh:
            time.sleep(args.sleep)  # be a good citizen; cache hits do not sleep
        if not items:
            no_news += 1
            continue
        lead_rows = []
        for it in items:
            title = it["title"]
            # Guard 2: the headline must still name the company.
            if name.lower() not in title.lower():
                continue
            # Guard 3: an item older than the horizon has already decayed to
            # nothing at every half-life in the taxonomy. Storing it only makes
            # the ledger bigger and the prevalence counts wrong.
            if it["date"] and days_since(it["date"]) > args.max_age_days:
                continue
            # Guard 4: not a story about a listed security.
            if TICKER_NEWS.search(title):
                continue
            types = classify(title) or ["news_mention"]
            for t in types:
                if t not in tax:
                    continue
                lead_rows.append({
                    "lead_id": lead, "type": t, "source": "google-news",
                    "tier": tax[t]["tier"], "observed": it["date"], "dated": bool(it["date"]),
                    "evidence": title[:300],
                    "provenance": (it["source"] or "google-news") + " " + it["link"][:120],
                    "magnitude": 1.0,
                })
        # Guard 5: volume is a collision smell, not enthusiasm. A 12-person
        # brokerage does not generate 20 headlines a year; a shared name does.
        if len(lead_rows) > COLLISION_LIMIT:
            collided.append((name, len(lead_rows)))
            continue
        if lead_rows:
            hit_leads += 1
            for r in lead_rows:
                hist[r["type"]] += 1
            out.extend(lead_rows)
        if i % 25 == 0:
            print("  ... %d/%d leads, %d signals" % (i, len(deals), len(out)))

    print("news sweep: %d leads queried -> %d signals on %d leads"
          % (len(deals), len(out), hit_leads))
    print("  %d leads returned no usable headline; %d skipped as too-ambiguous a name"
          % (no_news, len(skipped_generic)))
    if collided:
        print("  %d leads REJECTED as name collisions (>%d matched headlines): %s"
              % (len(collided), COLLISION_LIMIT,
                 ", ".join("%s(%d)" % c for c in sorted(collided, key=lambda c: -c[1])[:6])))
    for t, n in hist.most_common():
        print("  %-20s %5d" % (t, n))
    if skipped_generic:
        print("  ambiguous-name skips: " + ", ".join(sorted(set(skipped_generic))[:8]))

    if not args.apply:
        print("\nDRY RUN -- nothing written.")
        return
    added, dupes = append_signals(out)
    print("\nwrote %d new signals (%d already in store)" % (added, dupes))


if __name__ == "__main__":
    main()
