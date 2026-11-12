#!/usr/bin/env python3
"""
Buying-signal scan for upmarket leads. Class C, deterministic, no LLM, no search engine.

Kenneth, 2026-11-12: "make sure for the leads there is a strong signal". This reads each firm's OWN
careers and news pages (robots-respecting; a 403/429 is taken as a no, never worked around) and
the public job-board APIs those pages link to (Greenhouse, Lever, Workable, BambooHR, Breezy,
SmartRecruiters), and returns dated, cited signals.

STRONG (ships):
  - hiring    an OPEN posting for a role whose work AI takes off the desk (AP/AR, billing, bookkeeping,
              dispatch, scheduling, customer service, order entry, office/ops admin, coordinators,
              paralegal/intake, estimating, purchasing)
  - acquired  the firm acquired or merged with another firm, dated 2025-05 or later
  - expanded  a new location / facility / office / relocation, dated 2025-05 or later
  - leader    a new CEO / president / COO / CFO / managing partner, dated 2025-05 or later
WEAK (kept as context, does not ship alone): any other dated 2025-26 company news, or a careers page
whose open roles are all non-ops.

USAGE  python bin/auctus/signal_scan.py LEADS.json OUT.jsonl [--threads 10]
       LEADS.json = [{"id","firm","site"}]
"""
from __future__ import annotations

import json
import re
import sys
import threading
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "enrich" / "crawlee"))
import profile_hunt as PH  # noqa: E402  (fetch with robots + gzip, no block circumvention)

CAREERS = re.compile(r"career|jobs?\b|join[- ]?(us|our|the)|employment|opportunit|work[- ]with[- ]us|hiring|open[- ]positions", re.I)
NEWS = re.compile(r"news|press|media|announcement|updates|blog|insights|in-the-news", re.I)
OPS_ROLE = re.compile(
    r"accounts? payable|accounts? receivable|\bA/?P\b|\bA/?R\b|billing|bookkeep|accounting (clerk|assistant|specialist)|"
    r"payroll|dispatch|schedul|customer (service|care|support)|client (service|services|care)|order entry|"
    r"inside sales|office (manager|admin|assistant|coordinator)|operations (coordinator|assistant|associate|manager|specialist)|"
    r"administrative|admin assistant|executive assistant|receptionist|front desk|data entry|purchasing|procurement|"
    r"project coordinator|project administrator|estimator|paralegal|legal assistant|legal secretary|intake|"
    r"logistics coordinator|transportation coordinator|collections|credit analyst|controller|staff accountant|"
    r"recruit(er|ing) coordinator|hr (coordinator|assistant|generalist)", re.I)
ACQ = re.compile(r"\b(acquir\w*|acquisition|merg\w*|joins forces|combin\w+ with)\b", re.I)
EXP = re.compile(r"\b(new (office|location|facility|warehouse|headquarters|hq|plant|showroom|branch|yard)|"
                 r"grand opening|opens? (a |its )?(new|second|third)|expan\w+ (into|to|its)|relocat\w+|moves? (its )?headquarters)\b", re.I)
LEAD = re.compile(r"\b(names?|named|appoint\w*|promot\w*|welcomes?|announces?)\b.{0,80}\b(ceo|president|chief operating|coo|"
                  r"chief financial|cfo|managing partner|chief executive)\b", re.I)
MONTHS = "jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec"
DATE = re.compile(rf"\b(({MONTHS})[a-z]*\.?\s+\d{{1,2}},?\s+(20\d\d)|({MONTHS})[a-z]*\.?\s+(20\d\d)|(20\d\d)-(\d\d)-(\d\d)|"
                  rf"(\d{{1,2}})/(\d{{1,2}})/(20\d\d))", re.I)
MIDX = {m: i + 1 for i, m in enumerate(MONTHS.split("|")) if m != "sept"}
MIDX["sept"] = 9
CUTOFF = (2025, 5)
LEAD_SECS = 75


def ym(m) -> tuple | None:
    g = m.groups()
    try:
        if g[1]:
            return int(g[2]), MIDX[g[1][:4].lower() if g[1].lower().startswith("sept") else g[1][:3].lower()]
        if g[3]:
            return int(g[4]), MIDX[g[3][:3].lower()]
        if g[5]:
            return int(g[5]), int(g[6])
        if g[8]:
            return int(g[10]), int(g[8])
    except Exception:
        return None
    return None


def text(html: str) -> str:
    html = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1>", " ", html)
    return re.sub(r"\s+", " ", PH.htmlmod.unescape(PH.TAG.sub(" ", html)))


def links(html: str, base: str, rx) -> list:
    out = []
    for m in re.finditer(r"<a\b[^>]*href=[\"']([^\"'#]+)[\"'][^>]*>(.*?)</a>", html, re.I | re.S):
        u = urllib.parse.urljoin(base, m.group(1))
        if rx.search(urllib.parse.urlparse(u).path) or rx.search(PH.TAG.sub(" ", m.group(2))[:60]):
            out.append(u.split("#")[0])
    return list(dict.fromkeys(out))


def ats_jobs(html: str) -> tuple[list, str]:
    """-> ([(title, date-or-'')], ats_url) from a public job-board API linked on the page."""
    def get(u):
        t = PH.fetch(u)
        try:
            return json.loads(t) if t else None
        except Exception:
            return None
    m = re.search(r"(?:boards|job-boards)\.greenhouse\.io/(?:embed/job_board\?for=)?([A-Za-z0-9_-]+)", html)
    if m:
        u = f"https://boards-api.greenhouse.io/v1/boards/{m.group(1)}/jobs"
        d = get(u) or {}
        return [(j.get("title", ""), (j.get("updated_at") or "")[:10]) for j in d.get("jobs", [])], u
    m = re.search(r"jobs\.lever\.co/([A-Za-z0-9_-]+)", html)
    if m:
        u = f"https://api.lever.co/v0/postings/{m.group(1)}?mode=json"
        d = get(u) or []
        return [(j.get("text", ""), time.strftime("%Y-%m-%d", time.gmtime((j.get("createdAt") or 0) / 1000)) if j.get("createdAt") else "") for j in d], u
    m = re.search(r"apply\.workable\.com/([A-Za-z0-9_-]+)", html)
    if m:
        u = f"https://apply.workable.com/api/v1/widget/accounts/{m.group(1)}"
        d = get(u) or {}
        return [(j.get("title", ""), j.get("published_on", "")) for j in d.get("jobs", [])], u
    m = re.search(r"([A-Za-z0-9_-]+)\.bamboohr\.com", html)
    if m and m.group(1) not in ("www", "api"):
        u = f"https://{m.group(1)}.bamboohr.com/careers/list"
        d = get(u) or {}
        return [(j.get("jobOpeningName", ""), "") for j in d.get("result", [])], u
    m = re.search(r"([A-Za-z0-9_-]+)\.breezy\.hr", html)
    if m:
        u = f"https://{m.group(1)}.breezy.hr/json"
        d = get(u) or []
        return [(j.get("name", ""), (j.get("published_date") or "")[:10]) for j in d], u
    m = re.search(r"(?:jobs|careers)\.smartrecruiters\.com/([A-Za-z0-9_-]+)", html)
    if m:
        u = f"https://api.smartrecruiters.com/v1/companies/{m.group(1)}/postings"
        d = get(u) or {}
        return [(j.get("name", ""), (j.get("releasedDate") or "")[:10]) for j in d.get("content", [])], u
    return [], ""


def scan(lead: dict) -> dict:
    t_end = time.time() + LEAD_SECS
    res = {"id": lead["id"], "firm": lead["firm"], "site": lead["site"], "strong": [], "weak": [], "careers": "", "news": [], "blocked": False}
    ok = bool(lead["site"]) and PH.allowed(PH.root_of(lead["site"]), lead["site"])
    home = PH.fetch(lead["site"]) if ok else ""
    if not home:
        res["blocked"] = True
        return res
    base = lead["site"]
    host = PH.bare(base)
    car = [u for u in links(home, base, CAREERS) if PH.bare(u) == host or re.search(r"greenhouse|lever|workable|bamboohr|breezy|smartrecruiters|applytojob|paylocity|adp|icims|ultipro|indeed", u)]
    nws = [u for u in links(home, base, NEWS) if PH.bare(u) == host][:3]
    # careers
    jobs, src = ats_jobs(home)
    for u in car[:2]:
        if jobs or time.time() > t_end:
            break
        pg = PH.fetch(u) if PH.bare(u) != host or PH.allowed(PH.root_of(u), u) else ""
        if not pg:
            continue
        res["careers"] = u
        jobs, src = ats_jobs(pg)
        if not jobs:
            # job titles listed directly on the careers page
            t = text(pg)
            for m in OPS_ROLE.finditer(t):
                frag = t[max(0, m.start() - 40):m.end() + 40]
                if not re.search(r"no (current )?(open|openings|positions)|not hiring|check back", t, re.I):
                    jobs.append((frag.strip(), ""))
            src = u
    ops = [(t, d) for t, d in jobs if OPS_ROLE.search(t)]
    if ops:
        res["strong"].append({"type": "hiring", "what": "; ".join(dict.fromkeys(t[:70] for t, _ in ops[:3])),
                              "date": max((d for _, d in ops if d), default=""), "src": src, "n_open": len(jobs)})
    elif jobs:
        res["weak"].append({"type": "hiring-other", "what": "; ".join(t[:50] for t, _ in jobs[:3]), "src": src, "n_open": len(jobs)})
    # news
    for u in nws:
        if time.time() > t_end:
            break
        pg = PH.fetch(u) if PH.allowed(PH.root_of(u), u) else ""
        if not pg:
            continue
        res["news"].append(u)
        t = text(pg)
        for dm in DATE.finditer(t):
            d = ym(dm)
            if not d or d < CUTOFF or d > (2026, 12):
                continue
            win = t[max(0, dm.start() - 220):dm.end() + 220]
            item = {"date": f"{d[0]}-{d[1]:02d}", "what": win.strip()[:300], "src": u}
            if ACQ.search(win):
                res["strong"].append(dict(item, type="acquired"))
            elif EXP.search(win):
                res["strong"].append(dict(item, type="expanded"))
            elif LEAD.search(win):
                res["strong"].append(dict(item, type="leader"))
            elif len(res["weak"]) < 4:
                res["weak"].append(dict(item, type="news"))
    # one row per type, newest first
    seen, strong = set(), []
    for s in sorted(res["strong"], key=lambda x: x.get("date", ""), reverse=True):
        if s["type"] not in seen:
            seen.add(s["type"])
            strong.append(s)
    res["strong"] = strong
    return res


def main() -> int:
    a = sys.argv[1:]
    leads = json.loads(Path(a[0]).read_text(encoding="utf-8"))
    out = Path(a[1])
    threads = int(a[a.index("--threads") + 1]) if "--threads" in a else 10
    done = set()
    if out.exists():
        done = {json.loads(l)["id"] for l in out.read_text(encoding="utf-8").splitlines() if l.strip()}
    todo = [x for x in leads if x["id"] not in done]
    lock = threading.Lock()
    with ThreadPoolExecutor(threads) as ex, out.open("a", encoding="utf-8") as fh:
        for fut in as_completed([ex.submit(scan, x) for x in todo]):
            try:
                r = fut.result()
            except Exception:
                continue
            with lock:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
                fh.flush()
    rows = [json.loads(l) for l in out.read_text(encoding="utf-8").splitlines() if l.strip()]
    print(json.dumps({"leads": len(rows), "strong": sum(1 for r in rows if r["strong"]),
                      "weak_only": sum(1 for r in rows if not r["strong"] and r["weak"]),
                      "none": sum(1 for r in rows if not r["strong"] and not r["weak"] and not r["blocked"]),
                      "blocked": sum(1 for r in rows if r["blocked"])}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
