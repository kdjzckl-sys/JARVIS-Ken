"""Forward-only headline collector. Starts a point-in-time clock for news sentiment.

News sentiment cannot be honestly backtested here: there is no point-in-time headline
archive, and an LLM scoring old headlines leaks through its training data. So this
script only records what the feeds say NOW, stamped with when we saw it. No scoring.

  python news/collect.py      (from lab/)

Appends {fetched_at_utc, published, source, title, link} to news/headlines.jsonl,
deduplicated on link. Raw feed bodies go to lab/.cache/news/ only. A failing feed is
logged and skipped; the script always exits 0.
"""
import datetime as dt
import email.utils
import json
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(HERE)
CACHE = os.path.join(LAB, ".cache", "news")
OUT = os.path.join(HERE, "headlines.jsonl")
UA = {"User-Agent": "Mozilla/5.0"}
MAX_BYTES = 5 * 1024 * 1024
ATOM = "{http://www.w3.org/2005/Atom}"

FEEDS = [
    ("federalreserve_press_all", "https://www.federalreserve.gov/feeds/press_all.xml"),
    ("yahoo_finance_SPY_TLT_GLD",
     "https://feeds.finance.yahoo.com/rss/2.0/headline?s=SPY,TLT,GLD&region=US&lang=en-US"),
]


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise ValueError("feed body over %d bytes" % MAX_BYTES)
    if b"<!ENTITY" in body[:4096].upper():
        raise ValueError("feed declares XML entities; refusing to parse")
    return body


def _iso(s):
    if not s:
        return None
    s = s.strip()
    try:
        d = email.utils.parsedate_to_datetime(s)
    except (TypeError, ValueError):
        try:
            d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        except ValueError:
            return s
    if d.tzinfo is None:
        return d.strftime("%Y-%m-%dT%H:%M:%S")
    return d.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _text(el, *tags):
    for t in tags:
        x = el.find(t)
        if x is not None and (x.text or "").strip():
            return x.text.strip()
    return None


def parse(body):
    root = ET.fromstring(body)
    items = []
    for it in root.iter("item"):
        items.append({"title": _text(it, "title"), "link": _text(it, "link", "guid"),
                      "published": _iso(_text(it, "pubDate", "{http://purl.org/dc/elements/1.1/}date"))})
    for en in root.iter(ATOM + "entry"):
        link = None
        for ln in en.findall(ATOM + "link"):
            if ln.get("rel", "alternate") == "alternate" and ln.get("href"):
                link = ln.get("href")
                break
        items.append({"title": _text(en, ATOM + "title"), "link": link,
                      "published": _iso(_text(en, ATOM + "published", ATOM + "updated"))})
    return [i for i in items if i["link"]]


def seen_links():
    out = set()
    if os.path.exists(OUT):
        with open(OUT, "r", encoding="utf-8") as f:
            for ln in f:
                ln = ln.strip()
                if ln:
                    try:
                        out.add(json.loads(ln)["link"])
                    except (ValueError, KeyError):
                        continue
    return out


def main():
    os.makedirs(CACHE, exist_ok=True)
    seen = seen_links()
    added = 0
    for name, url in FEEDS:
        fetched_at = dt.datetime.utcnow().replace(microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ")
        try:
            body = fetch(url)
            with open(os.path.join(CACHE, name + ".xml"), "wb") as f:
                f.write(body)
            items = parse(body)
        except Exception as e:
            print("WARN feed %s failed: %s: %s" % (name, type(e).__name__, e), file=sys.stderr)
            continue
        new = 0
        with open(OUT, "a", encoding="utf-8", newline="\n") as f:
            for it in items:
                if it["link"] in seen:
                    continue
                rec = {"fetched_at_utc": fetched_at, "published": it["published"], "source": name,
                       "title": it["title"], "link": it["link"]}
                f.write(json.dumps(rec, ensure_ascii=True, sort_keys=True) + "\n")
                seen.add(it["link"])
                new += 1
        added += new
        print("%s: %d items in feed, %d new" % (name, len(items), new))
    print("headlines.jsonl: %d new, %d total links" % (added, len(seen)))
    return 0


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never fail the caller; log and exit 0
        print("WARN collector error: %s: %s" % (type(e).__name__, e), file=sys.stderr)
    sys.exit(0)
