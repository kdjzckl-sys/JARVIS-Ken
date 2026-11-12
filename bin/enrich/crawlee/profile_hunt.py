#!/usr/bin/env python3
"""
Profile hunt: find the decision-maker's OWN page on the firm's site, then read the address off it.
Class C, no LLM, no search engine. Stdlib only (light on RAM, unlike a Crawlee process).

The Crawlee pass read <=10 pages per firm (homepage + contact/team/about links). Agent and staff
profile subpages (/team/jane-doe, /agents/jane-doe) usually sit past that budget. This finds them
two ways, both same-site and robots-respecting:
  1. the site's sitemaps (robots.txt Sitemap: lines, /sitemap.xml, /sitemap_index.xml, /wp-sitemap.xml),
     keeping URLs whose path carries the DM's surname;
  2. links on the root / given page whose href or anchor text carries the surname.
Each candidate page is fetched and every address on it extracted (mailto, Cloudflare data-cfemail and
/cdn-cgi/l/email-protection, JSON "email"/"emailAddress" fields, escaped @, (at)/(dot) text), then
scored with match.py's rule_for. It only REPORTS hits with the page they were read on; a human (or
record_email.py with a cited source) decides what gets recorded.

USAGE  python bin/enrich/crawlee/profile_hunt.py QUEUE.json [QUEUE2.json ...] --out HITS.json [--threads 8]
"""
from __future__ import annotations

import gzip
import html as htmlmod
import zlib
import json
import re
import ssl
import sys
import threading
import time
import urllib.parse
import urllib.request
import urllib.robotparser
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import match as M  # noqa: E402
import seeds as S  # noqa: E402

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,24}")
JUNK = re.compile(r"\.(png|jpe?g|gif|svg|webp|css|js)$|sentry|wixpress|example\.|@domain\.|@email\.|yourname|"
                  r"youremail|@2x|godaddy|squarespace|schema\.org|placeholder|noreply|no-reply|@mysite|@company\.com", re.I)
DIRECTORY = re.compile(r"opengovny|alta\.org|licenseesearch|njlta\.org|idxbroker|zillow|realtor\.com|yelp|"
                       r"linkedin|facebook|instagram|bbb\.org|google\.|bing\.|loopnet|homes\.com|trulia|redfin", re.I)
SKIP_EXT = re.compile(r"\.(pdf|jpe?g|png|gif|svg|webp|docx?|xlsx?|zip|mp4|mp3|ics)$", re.I)
TAG = re.compile(r"<[^>]+>")


def fetch(url: str, limit: int = 2_000_000) -> str:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/xml,*/*"})
        with urllib.request.urlopen(req, timeout=10, context=CTX) as r:
            raw = r.read(limit)
            # some servers gzip even when the request never asked for it (barrandbarr.com,
            # 2026-11-12); urllib does not decompress, so the page read as empty
            enc = (r.headers.get("Content-Encoding") or "").lower()
            if enc == "gzip" or raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
            elif enc == "deflate":
                raw = zlib.decompress(raw)
            cs = r.headers.get_content_charset() or "utf-8"
            return raw.decode(cs, "replace")
    except Exception:
        # A 403/429 is the site declining automated reads. Respect it: no retry with another client
        # to get past the block (a curl fallback was tried and removed 2026-11-12).
        return ""


_robots: dict[str, urllib.robotparser.RobotFileParser | None] = {}
_rlock = threading.Lock()


def robots(root: str):
    with _rlock:
        if root in _robots:
            return _robots[root]
    txt = fetch(root + "/robots.txt", 300_000)
    rp = None
    if txt:
        rp = urllib.robotparser.RobotFileParser()
        rp.parse(txt.splitlines())
    with _rlock:
        _robots[root] = (rp, txt)
    return _robots[root]


def allowed(root: str, url: str) -> bool:
    rp, _ = robots(root)
    return True if rp is None else rp.can_fetch(UA, url)


def cfdecode(h: str) -> str:
    try:
        k = int(h[:2], 16)
        return "".join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))
    except Exception:
        return ""


def extract(page: str):
    """-> list of (email, via, ctx)"""
    out = {}
    text = re.sub(r"\s+", " ", htmlmod.unescape(TAG.sub(" ", page)))

    def add(e, via, ctx):
        e = e.lower().strip().rstrip(".,;:")
        if "@" not in e or JUNK.search(e) or len(e) > 80:
            return
        out.setdefault(e, (via, ctx))

    for m in re.finditer(r"href=[\"']mailto:([^\"'?]+)", page, re.I):
        e = urllib.parse.unquote(m.group(1))
        i = m.start()
        add(e, "mailto", re.sub(r"\s+", " ", TAG.sub(" ", page[max(0, i - 600):i + 400])))
    for m in re.finditer(r"data-cfemail=[\"']([0-9a-f]+)[\"']|/cdn-cgi/l/email-protection#([0-9a-f]+)", page, re.I):
        i = m.start()
        add(cfdecode(m.group(1) or m.group(2)), "cloudflare", re.sub(r"\s+", " ", TAG.sub(" ", page[max(0, i - 600):i + 400])))
    raw = (page.replace("\\u0040", "@").replace("\\u002e", ".").replace("\\/", "/"))
    raw = re.sub(r"&#0*64;|&#x0*40;", "@", raw)
    raw = re.sub(r"&#0*46;", ".", raw)
    for m in re.finditer(r"[\"'](?:email|emailAddress|e-mail|mail)[\"']\s*:\s*[\"']([^\"']+@[^\"']+)[\"']", raw, re.I):
        i = m.start()
        add(m.group(1), "json", raw[max(0, i - 500):i + 200])
    norm = re.sub(r"\s*[\[(]\s*at\s*[\])]\s*", "@", text, flags=re.I)
    norm = re.sub(r"\s*[\[(]\s*dot\s*[\])]\s*", ".", norm, flags=re.I)
    for m in EMAIL_RE.finditer(norm):
        i = m.start()
        add(m.group(0), "text", norm[max(0, i - 250):i + 250])
    for m in EMAIL_RE.finditer(raw):
        add(m.group(0), "html", "")
    return [(e, v[0], v[1]) for e, v in out.items()]


def root_of(u: str) -> str:
    p = urllib.parse.urlparse(u if "://" in u else "https://" + u)
    return f"{p.scheme or 'https'}://{p.netloc.lower()}" if p.netloc else ""


def bare(h: str) -> str:
    return h.lower().split("://")[-1].split("/")[0].removeprefix("www.")


LEAD_SECS = 75  # per-lead wall clock; huge nested sitemaps once stalled a whole run


def hunt(lead: dict) -> dict:
    t_end = time.time() + LEAD_SECS
    firsts, lasts = M.name_parts(lead["dm"])
    res = {"id": lead["id"], "firm": lead["firm"], "dm": lead["dm"], "hits": [], "pages": 0, "cands": 0}
    if not lasts:
        res["skip"] = "no surname"
        return res
    sur = [l for l in lasts if len(l) >= 3]
    firm_tokens = [t for t in re.split(r"[^a-z]+", M.fold(lead["firm"])) if len(t) >= 4 and t not in M.STOP]
    roots = []
    site = lead.get("site") or ""
    if site and not DIRECTORY.search(site):
        r = root_of(site)
        if r:
            roots.append(r)
    em = str(lead.get("current_email") or "")
    if "@" in em:
        dom = em.split("@")[-1].strip().lower()
        if re.fullmatch(r"[a-z0-9.-]+\.[a-z]{2,24}", dom) and dom not in M.FREE and not DIRECTORY.search(dom):
            if not any(bare(r) == dom.removeprefix("www.") for r in roots):
                roots.append("https://" + dom)
    hosts = {bare(r) for r in roots}

    def has_name(s: str) -> bool:
        s = M.fold(urllib.parse.unquote(s))
        return any(l in s for l in sur)

    cands: list[str] = []
    for root in roots[:2]:
        rp, rtxt = robots(root)
        maps = re.findall(r"(?im)^sitemap:\s*(\S+)", rtxt or "") + [root + p for p in ("/sitemap.xml", "/sitemap_index.xml", "/wp-sitemap.xml")]
        seen, budget = set(), 12
        while maps and budget and time.time() < t_end - 30:
            sm = maps.pop(0)
            if sm in seen:
                continue
            seen.add(sm)
            budget -= 1
            x = fetch(sm, 3_000_000)
            time.sleep(0.5)
            for loc in re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", x or ""):
                loc = htmlmod.unescape(loc)
                if loc.endswith(".xml") or ".xml?" in loc:
                    if len(seen) + len(maps) < 40 and re.search(r"page|post|agent|team|staff|people|member|attorney|profile|sitemap\d*\.xml|index", loc, re.I):
                        maps.append(loc)
                elif has_name(urllib.parse.urlparse(loc).path) and not SKIP_EXT.search(loc):
                    cands.append(loc)
        for start in dict.fromkeys([root, site if site.startswith(root) else root]):
            if not allowed(root, start):
                continue
            pg = fetch(start)
            time.sleep(0.5)
            for m in re.finditer(r"<a\b[^>]*href=[\"']([^\"'#]+)[\"'][^>]*>(.*?)</a>", pg, re.I | re.S):
                href, txt = m.group(1), TAG.sub(" ", m.group(2))
                u = urllib.parse.urljoin(start, href)
                if bare(u) not in hosts or SKIP_EXT.search(u):
                    continue
                if has_name(urllib.parse.urlparse(u).path) or has_name(txt):
                    cands.append(u.split("#")[0])
            # the given page itself may carry structured data the crawler skipped
            if pg:
                for e, via, ctx in extract(pg):
                    rule = M.rule_for(e, ctx, via, firsts, lasts, firm_tokens)
                    if rule:
                        res["hits"].append(dict(email=e, via=via, rule=rule, page=start, ctx=ctx[-300:] if ctx else ""))
    cands = list(dict.fromkeys(c for c in cands if not DIRECTORY.search(c)))[:8]
    res["cands"] = len(cands)
    for u in cands:
        if time.time() > t_end:
            res["timed_out"] = True
            break
        r = root_of(u)
        if not allowed(r, u):
            continue
        pg = fetch(u)
        time.sleep(0.7)
        if not pg:
            continue
        res["pages"] += 1
        for e, via, ctx in extract(pg):
            rule = M.rule_for(e, ctx, via, firsts, lasts, firm_tokens)
            if rule:
                res["hits"].append(dict(email=e, via=via, rule=rule, page=u, ctx=(ctx or "")[-300:]))
    # one row per address, best evidence first
    best = {}
    for h in res["hits"]:
        dom = h["email"].split("@")[-1]
        h["own_domain"] = any(dom == x or dom.endswith("." + x) or x.endswith("." + dom) for x in hosts)
        k = h["email"]
        rank = ({"name": 0, "first+ctx": 1, "inbox+ctx": 2}[h["rule"]], 0 if h["via"] in ("mailto", "cloudflare", "json") else 1)
        if k not in best or rank < best[k][0]:
            best[k] = (rank, h)
    res["hits"] = [v[1] for v in sorted(best.values(), key=lambda t: t[0])]
    return res


def main() -> int:
    args = sys.argv[1:]
    out = Path(args[args.index("--out") + 1])
    threads = int(args[args.index("--threads") + 1]) if "--threads" in args else 8
    qs = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] not in ("--out", "--threads"))]
    leads, seen = [], set()
    for q in qs:
        for x in json.loads(Path(q).read_text(encoding="utf-8")):
            key = (M.fold(x["firm"]).split("(")[0].strip()[:20], M.fold(x["dm"]))
            if key in seen or not S.is_person(x["dm"]) or re.search(r"manager|officer|owner|broker of record", x["dm"], re.I):
                continue
            seen.add(key)
            leads.append(x)
    t0 = time.time()
    # Results stream to OUT.jsonl as each lead finishes, and a rerun skips ids already there, so a
    # tool timeout or a reaped shell loses only the leads in flight (2026-11-11: a 225-lead run timed
    # out at 570s and kept nothing when results were written only at the end).
    stream = out.with_suffix(".jsonl")
    done = set()
    if stream.exists():
        for line in stream.read_text(encoding="utf-8").splitlines():
            try:
                done.add(json.loads(line)["id"])
            except Exception:
                pass
    todo = [x for x in leads if x["id"] not in done]
    lock = threading.Lock()
    with ThreadPoolExecutor(threads) as ex, open(stream, "a", encoding="utf-8") as fh:
        for fut in as_completed([ex.submit(hunt, x) for x in todo]):
            try:
                r = fut.result()
            except Exception:
                continue
            with lock:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
                fh.flush()
    res = [json.loads(l) for l in stream.read_text(encoding="utf-8").splitlines() if l.strip()]
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    hit = [r for r in res if r["hits"]]
    print(json.dumps({"leads": len(leads), "with_hits": len(hit), "cands": sum(r["cands"] for r in res),
                      "pages": sum(r["pages"] for r in res), "secs": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
