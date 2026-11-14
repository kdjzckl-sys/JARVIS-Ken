"""Business hours for Auctus pipeline leads -> sidecar areas/auctus/enrich/hours.json. Deterministic, no LLM, Class C.

Kenneth, 2026-11-14: "all the leads in the pipeline where the business is open today put them at the top of the list
and keep this as a loop for the agents to do everyday".

Source: the lead's OWN public website only, read logged-out.
  1. schema.org JSON-LD (openingHoursSpecification / openingHours): confidence "high"
  2. posted hours in the page text ("Mon-Fri 9am-5pm", "Saturday: 10:00 AM - 2:00 PM", "Sunday: Closed"): "medium"
The homepage plus up to 2 contact/about/location pages. robots.txt is honored; a 403/429/timeout is a skip, never retried
around. No Google Maps or Yelp scraping. A day the site doesn't mention is UNKNOWN, never assumed closed.

  py -3.14 bin/enrich/hours.py                 # refresh missing/stale (>30 d) entries for active leads, cap 150 sites
  py -3.14 bin/enrich/hours.py --max 1500      # bigger pass
  py -3.14 bin/enrich/hours.py --only <deal-id> --verbose
Sidecar entry: {"site", "weekly": {"mon": [["09:00","17:00"]] | [] (closed) | null (unknown), ...}, "method", "confidence",
                "source", "checked_at", "status": "ok" | "no-hours" | "no-site" | "blocked" | "error"}
"""
import argparse
import datetime as dt
import html as htmlmod
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEALS = ROOT / "areas/auctus/lambo/deals.json"
OUT = ROOT / "areas/auctus/enrich/hours.json"
UA = "auctus-hours-check/1.0 (+https://auctussystemsops.com)"
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
FREE_MAIL = {"gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "aol.com", "icloud.com", "comcast.net", "verizon.net",
             "optonline.net", "msn.com", "live.com", "me.com", "att.net", "earthlink.net", "protonmail.com", "shu.edu"}
NOT_SITES = re.compile(r"linkedin|zoominfo|rocketreach|apollo\.io|crunchbase|bloomberg|google\.|facebook|instagram|yelp|bbb\.org|"
                       r"sec\.gov|opencorporates|bizapedia|dnb\.com|manta|indeed|glassdoor|wikipedia|twitter|x\.com|youtube|"
                       r"calendly|forms\.gle|nmlsconsumeraccess|realtor\.com|zillow|loopnet|costar|prnewswire|businesswire|"
                       r"\.gov$|ecode360|patch\.com|nj\.com|bizjournals|crains|therealdeal|law360", re.I)
STALE_DAYS = 30


# ---------------------------------------------------------------- site resolution
def site_for(deal):
    ch = deal.get("channels") or {}
    if isinstance(ch, dict):
        w = ch.get("website") or ch.get("site")
        if isinstance(w, dict):
            w = w.get("value")
        if w:
            return norm_site(w)
    text = json.dumps(deal, ensure_ascii=False)
    for m in re.finditer(r"https?://([a-z0-9.-]+\.[a-z]{2,})", text, re.I):
        host = m.group(1).lower()
        if not NOT_SITES.search(host):
            return "https://" + host
    email = ch.get("email") if isinstance(ch, dict) else None
    if isinstance(email, dict):
        email = email.get("value")
    if isinstance(email, str) and "@" in email:
        dom = email.split("@")[-1].strip().lower()
        if dom and dom not in FREE_MAIL and "." in dom and not NOT_SITES.search(dom):
            return "https://" + dom
    return None


def norm_site(w):
    w = w.strip()
    if not w.startswith("http"):
        w = "https://" + w
    u = urllib.parse.urlparse(w)
    return f"{u.scheme}://{u.netloc.lower()}"


# ---------------------------------------------------------------- fetching
_robots = {}


def allowed(url):
    u = urllib.parse.urlparse(url)
    base = f"{u.scheme}://{u.netloc}"
    if base not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(base + "/robots.txt", headers={"User-Agent": UA})
            body = urllib.request.urlopen(req, timeout=8).read(200_000).decode("utf-8", "replace")
            rp.parse(body.splitlines())
        except Exception:
            rp = None                      # no readable robots.txt: allowed
        _robots[base] = rp
    rp = _robots[base]
    return True if rp is None else rp.can_fetch(UA, url)


class Blocked(Exception):
    pass


def fetch(url):
    if not allowed(url):
        raise Blocked("robots.txt disallows")
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        r = urllib.request.urlopen(req, timeout=12)
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 429, 451, 503):
            raise Blocked(f"HTTP {e.code}")
        raise
    ctype = r.headers.get("Content-Type", "")
    if "html" not in ctype and ctype:
        return "", r.geturl()
    return r.read(800_000).decode("utf-8", "replace"), r.geturl()


# ---------------------------------------------------------------- parsing
DAY_RX = (r"(mon(?:day)?|tue(?:s(?:day)?)?|wed(?:nesday)?|thu(?:r(?:s(?:day)?)?)?|fri(?:day)?|sat(?:urday)?|sun(?:day)?"
          r"|weekdays|weekends|daily|every\s*day|7\s*days(?:\s*a\s*week)?)")
TIME_RX = r"(noon|midnight|\d{1,2}(?::\d{2})?\s*(?:a\.?m\.?|p\.?m\.?)?)"
SEP = r"\s*(?:-|–|—|to|through|thru|&|and)\s*"


def day_list(a, b=None):
    def idx(tok):
        t = tok.lower().replace(" ", "")
        for i, d in enumerate(DAYS):
            if t.startswith(d) or (d == "thu" and t.startswith("thur")):
                return i
        return None
    t = a.lower()
    if t.startswith("weekday"):
        return DAYS[:5]
    if t.startswith("weekend"):
        return DAYS[5:]
    if t.startswith("daily") or t.startswith("every") or t.startswith("7"):
        return DAYS[:]
    i = idx(a)
    if i is None:
        return []
    if not b:
        return [DAYS[i]]
    j = idx(b)
    if j is None:
        return [DAYS[i]]
    return [DAYS[k % 7] for k in range(i, i + ((j - i) % 7) + 1)]


def to24(t, hint_pm=False):
    t = t.lower().replace(".", "").strip()
    if t == "noon":
        return "12:00"
    if t == "midnight":
        return "24:00"
    m = re.match(r"(\d{1,2})(?::(\d{2}))?\s*(am|pm)?", t)
    if not m:
        return None
    h, mi, ap = int(m.group(1)), int(m.group(2) or 0), m.group(3)
    if h > 24 or mi > 59:
        return None
    if ap == "pm" and h < 12:
        h += 12
    if ap == "am" and h == 12:
        h = 0
    if not ap and hint_pm and h < 12:
        h += 12
    return f"{h:02d}:{mi:02d}"


def schema_day(v):
    v = str(v).split("/")[-1].lower()
    for d in DAYS:
        if v.startswith(d):
            return d
    if v.startswith("thur"):
        return "thu"
    return None


def from_jsonld(page):
    weekly, found = {d: None for d in DAYS}, False
    for block in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', page, re.S | re.I):
        try:
            data = json.loads(htmlmod.unescape(block.strip()))
        except Exception:
            continue
        stack = [data]
        while stack:
            o = stack.pop()
            if isinstance(o, list):
                stack.extend(o)
                continue
            if not isinstance(o, dict):
                continue
            stack.extend(v for v in o.values() if isinstance(v, (list, dict)))
            spec = o.get("openingHoursSpecification")
            if spec:
                for s in (spec if isinstance(spec, list) else [spec]):
                    if not isinstance(s, dict):
                        continue
                    days = s.get("dayOfWeek")
                    days = days if isinstance(days, list) else [days]
                    opens, closes = s.get("opens"), s.get("closes")
                    for dname in days:
                        d = schema_day(dname)
                        if not d:
                            continue
                        found = True
                        if opens and closes and str(opens)[:5] != str(closes)[:5]:
                            weekly[d] = (weekly[d] or []) + [[str(opens)[:5], str(closes)[:5]]]
                        elif weekly[d] is None:
                            weekly[d] = []          # listed with no hours = closed
            oh = o.get("openingHours")
            if oh:
                for item in (oh if isinstance(oh, list) else [oh]):
                    for m in re.finditer(r"([A-Za-z]{2})(?:-([A-Za-z]{2}))?\s+(\d{1,2}:\d{2})-(\d{1,2}:\d{2})", str(item)):
                        for d in day_list(m.group(1), m.group(2)):
                            found = True
                            weekly[d] = (weekly[d] or []) + [[m.group(3).zfill(5), m.group(4).zfill(5)]]
    return weekly if found else None


def page_text(page):
    page = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", page)
    page = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h\d|dt|dd)>", "\n", page)
    t = htmlmod.unescape(re.sub(r"<[^>]+>", " ", page))
    return re.sub(r"[ \t\xa0]+", " ", t)


def from_text(page):
    text = page_text(page)
    # only look near an "hours" cue, so a "Mon-Fri" in a blog post doesn't count
    windows = [text[max(0, m.start() - 40): m.start() + 500] for m in re.finditer(r"(?i)\b(office\s+)?hours\b|open\s+(?:mon|daily|7)", text)]
    if not windows:
        return None
    weekly, hits = {d: None for d in DAYS}, 0
    rx_open = re.compile(DAY_RX + r"(?:" + SEP + DAY_RX + r")?\s*[:,.]?\s*" + TIME_RX + SEP + TIME_RX, re.I)
    rx_closed = re.compile(DAY_RX + r"(?:" + SEP + DAY_RX + r")?\s*[:,.\-–]?\s*closed", re.I)
    for w in windows:
        for m in rx_open.finditer(w):
            o, c = to24(m.group(3)), to24(m.group(4), hint_pm=True)
            if not o or not c or o >= c:
                continue
            for d in day_list(m.group(1), m.group(2)):
                if weekly[d] is None:
                    weekly[d] = [[o, c]]
                    hits += 1
        for m in rx_closed.finditer(w):
            for d in day_list(m.group(1), m.group(2)):
                if weekly[d] is None:
                    weekly[d] = []
                    hits += 1
    return weekly if hits >= 2 else None


def contact_links(page, base):
    out = []
    for href, label in re.findall(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', page, re.S | re.I):
        if re.search(r"contact|about|location|office|hours|visit|find[- ]us", href + " " + label, re.I):
            u = urllib.parse.urljoin(base, href)
            if urllib.parse.urlparse(u).netloc == urllib.parse.urlparse(base).netloc and u not in out:
                out.append(u)
    return out[:2]


def check(site, verbose=False):
    try:
        page, final = fetch(site + "/")
    except Blocked as e:
        return {"status": "blocked", "note": str(e)}
    except Exception as e:
        return {"status": "error", "note": str(e)[:120]}
    pages = [(final, page)]
    for link in contact_links(page, final):
        try:
            p2, f2 = fetch(link)
            pages.append((f2, p2))
        except Exception:
            continue
        time.sleep(0.5)
    for method, fn, conf in (("jsonld", from_jsonld, "high"), ("text", from_text, "medium")):
        for url, p in pages:
            w = fn(p)
            if w:
                if verbose:
                    print("   ", method, url, w)
                return {"status": "ok", "weekly": w, "method": method, "confidence": conf, "source": url}
    return {"status": "no-hours", "note": f"{len(pages)} page(s) read, no posted hours"}


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=150, help="max sites to fetch this run")
    ap.add_argument("--only", help="one deal id")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()
    raw = json.loads(DEALS.read_text(encoding="utf-8"))
    deals = [d for d in raw["deals"] if d.get("stage") not in ("lost", "won", "closed", "disqualified")]
    store = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    now = dt.datetime.now(dt.timezone.utc)
    by_site = {}
    todo = []
    for d in deals:
        if a.only and d.get("id") != a.only:
            continue
        prev = store.get(d["id"])
        if prev and not a.only:
            age = (now - dt.datetime.fromisoformat(prev["checked_at"])).days
            if age < STALE_DAYS:
                continue
        todo.append(d)
    # contacted before sourced, then the board's own order
    todo.sort(key=lambda d: (0 if d.get("stage") != "sourced" else 1))
    fetched = 0
    for d in todo:
        site = site_for(d)
        if not site:
            store[d["id"]] = {"status": "no-site", "checked_at": now.isoformat(timespec="seconds")}
            continue
        if site in by_site:                       # one fetch per site; several leads can share a firm
            res = by_site[site]
        else:
            if fetched >= a.max:
                break
            res = check(site, a.verbose)
            by_site[site] = res
            fetched += 1
            time.sleep(0.8)
        store[d["id"]] = {"site": site, **res, "checked_at": now.isoformat(timespec="seconds")}
        if a.verbose or fetched % 25 == 0:
            print(f"[{fetched}] {d.get('title', '')[:40]:40} {site:40} {res['status']}")
        if fetched % 20 == 0:
            OUT.parent.mkdir(parents=True, exist_ok=True)
            OUT.write_text(json.dumps(store, indent=1), encoding="utf-8")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(store, indent=1), encoding="utf-8")
    st = {}
    for v in store.values():
        st[v["status"]] = st.get(v["status"], 0) + 1
    print(f"fetched {fetched} site(s) this run; sidecar {len(store)} leads: {st}")


if __name__ == "__main__":
    main()
