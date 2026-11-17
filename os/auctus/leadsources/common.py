"""Shared plumbing for the lead-source adapters (os/auctus/leadsources).

Class C: no model anywhere. Each adapter turns one PUBLIC, structured source (a
regulator's bulk file or a government API) into rows of bmw's 35-column CSV, so
the existing intake (jarvis-ui lib/bmwIngest.ts) takes them unchanged.

Why structured sources: on 2026-11-16 a bmw pass that fetched firm websites one
at a time examined ~54 California firms and shipped 7, because most small-firm
sites block or return empty. The SEC adviser roster + Form ADV Schedule A
shipped 18 in a fraction of the time, every name and phone from a filing.

Downloads are untrusted data: cached OUTSIDE the repo under
%LOCALAPPDATA%/jarvis/leadsources/<source>/ (the auto-commit hook would
otherwise commit 40 MB zips) and only ever parsed as CSV/TSV/JSON, never run.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import os
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
BMW = REPO / "JARVIS" / "wiki" / "raw" / "agents" / "bmw"
CACHE = Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "jarvis" / "leadsources"

# Generic client name. Never Kenneth's name or address (privacy rule): the SEC
# asks automated clients for a contact, and this is the honest generic answer.
UA = "research-client/1.0 (contact: research@example.org)"
BROWSER_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"

# bmw's CSV contract, in order (.claude/agents/bmw.md + the 11-15 extension).
HEADER = [
    "company", "industry", "hq_city", "hq_state", "revenue_band", "headcount",
    "decision_maker_name", "title", "phone", "phone_confidence", "linkedin_url",
    "twitter", "instagram", "referral_intro_path", "referral_mutuals",
    "email_pattern", "email_confidence", "sms_consent", "signal", "signal_source",
    "fit", "signal_score", "reachability", "notes", "market_tier", "niche",
    "backer", "backer_source_url", "platform_or_addon", "sponsor_captive",
    "problems", "ask_first", "gate_status", "phone_source_url", "signal_date",
]

TOLL_FREE = {"800", "833", "844", "855", "866", "877", "888"}
FOCUS = {"CA"}  # mirrors jarvis-ui lib/market.mjs FOCUS_STATES
PRIMARY = {"NJ", "NY", "CT"}


def today() -> dt.date:
    return dt.date.today()


def market_tier(state: str) -> str:
    return "focus" if state in FOCUS else "primary" if state in PRIMARY else "secondary"


def _cache_dir(source: str) -> Path:
    p = CACHE / source
    p.mkdir(parents=True, exist_ok=True)
    return p


def fetch(url: str, source: str, name: str, max_age_h: float = 24, ua: str = UA, timeout: int = 120) -> Path:
    """Download once into the source's own cache dir; reuse while fresh."""
    dest = _cache_dir(source) / name
    if dest.exists() and (time.time() - dest.stat().st_mtime) < max_age_h * 3600 and dest.stat().st_size > 0:
        return dest
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(req, timeout=timeout) as r, open(tmp, "wb") as f:
        while True:
            chunk = r.read(1 << 16)
            if not chunk:
                break
            f.write(chunk)
    tmp.replace(dest)
    return dest


def get_json(url: str, params: dict | None = None, ua: str = UA, timeout: int = 60, retries: int = 2):
    if params:
        url = url + ("&" if "?" in url else "?") + urllib.parse.urlencode(params, safe="*$(),'")
    last = None
    for i in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except Exception as e:  # transient network errors: back off and retry
            last = e
            time.sleep(1.5 * (i + 1))
    raise last  # type: ignore[misc]


def norm_key(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", " ", (name or "").lower())
    s = re.sub(r"\b(llc|inc|incorporated|corp|corporation|co|company|ltd|lp|llp|pllc|pc|pa|the)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()


GENERIC = set("""american atlantic pacific first capital global national united new north south east west premier
summit pinnacle alpha blue green golden liberty eagle park river bay coastal metro city royal elite prime advanced
integrated strategic smart wealth financial investment investments asset management partners group advisors advisory
realty real estate properties ventures holdings health medical dental care family community""".split())


class Known(set):
    """Normalized names already worked, plus their DISTINCTIVE first words.

    "GenNx360 Management Company" and "GenNx360 Capital Partners" are one firm;
    exact matching let it through on 2026-11-16. A first word counts only when it
    is >= 5 chars and not a generic business word, so "Atlantic ..." or
    "Capital ..." never collide.
    """

    def __init__(self, names):
        super().__init__(n for n in names if n)
        self.heads = {n.split()[0] for n in self if n.split() and _distinct(n.split()[0])}

    def __contains__(self, key) -> bool:  # type: ignore[override]
        if set.__contains__(self, key):
            return True
        parts = str(key).split()
        return bool(parts) and _distinct(parts[0]) and parts[0] in self.heads


def _distinct(w: str) -> bool:
    return len(w) >= 5 and w not in GENERIC


def known_names() -> "Known":
    """Every company already in the pipeline or any prior bmw CSV (dedupe set)."""
    out: set[str] = set()
    try:
        deals = json.load(open(REPO / "areas/auctus/lambo/deals.json", encoding="utf-8-sig"))["deals"]
        out.update(norm_key(d.get("title", "")) for d in deals)
    except Exception:
        pass
    for p in BMW.glob("*.csv"):
        try:
            with open(p, encoding="utf-8-sig", newline="") as f:
                for r in csv.DictReader(f):
                    if r.get("company"):
                        out.add(norm_key(r["company"]))
        except Exception:
            continue
    out.discard("")
    return Known(out)


def phone10(raw: str) -> str:
    """'(949) 644-4444' -> '949-644-4444'; '' if not a dialable US number."""
    d = re.sub(r"\D", "", raw or "")
    if len(d) == 11 and d.startswith("1"):
        d = d[1:]
    if len(d) != 10 or d[0] in "01":
        return ""
    return f"{d[:3]}-{d[3:6]}-{d[6:]}"


def is_toll_free(p: str) -> bool:
    return bool(p) and p[:3] in TOLL_FREE


def person(first: str, last: str) -> str:
    def cap(s: str) -> str:
        s = (s or "").strip()
        return s.title() if s.isupper() or s.islower() else s
    return " ".join(x for x in (cap(first), cap(last)) if x)


def company_name(s: str) -> str:
    s = re.sub(r"\s+", " ", (s or "").strip())
    if s.isupper():
        s = s.title()
        s = re.sub(r"\b(Llc|Lp|Llp|Pllc|Pc|Inc|Ii|Iii|Iv|Usa|Us|Ai|Ny|Nj|Ca)\b", lambda m: m.group(0).upper(), s)
    return s


def write(rows: list[dict], slug: str, funnel: list[str], sources: list[str], promote: int = 0,
          title: str = "", limits: list[str] | None = None) -> dict:
    """Stage every row; optionally promote the top N gate-passing rows into bmw's folder.

    Staging (os/auctus/leadsources/out/) is the default. Promotion is what
    ENTERS THE PIPELINE: bmwIngest reads every CSV in bmw's folder on the next
    board load. A row promotes only with a named DM and a dialable phone,
    the same gate bmw holds itself to.
    """
    OUT.mkdir(parents=True, exist_ok=True)
    stamp = today().isoformat()
    staged = OUT / f"{stamp}-{slug}.csv"
    _write_csv(staged, rows)
    res = {"staged": str(staged), "staged_rows": len(rows), "promoted": 0, "bmw_csv": ""}
    if promote > 0:
        ok = [r for r in rows if r.get("decision_maker_name") and r.get("phone") and r.get("gate_status") == "shipped"]
        top = ok[:promote]
        if top:
            dest = BMW / f"{stamp}-{slug}.csv"
            _write_csv(dest, top)
            _write_brief(dest.with_suffix(".md"), top, slug, funnel, sources, title, limits or [])
            res.update(promoted=len(top), bmw_csv=str(dest))
    return res


def _write_csv(path: Path, rows: list[dict]) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=HEADER, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in HEADER})


def _write_brief(path: Path, rows: list[dict], slug: str, funnel: list[str], sources: list[str],
                 title: str, limits: list[str]) -> None:
    lines = [
        "---",
        "agent: bmw (os/auctus/leadsources, deterministic adapter run by JARVIS)",
        f"run: {today().isoformat()}",
        f"slug: {slug}",
        f"delivered: {len(rows)} verified",
        f"csv: {path.with_suffix('.csv').name}",
        "---",
        "",
        f"# {title or slug}",
        "",
        "**Funnel.**",
        *[f"- {x}" for x in funnel],
        "",
        "**Top of the list.**",
    ]
    for r in rows[:5]:
        lines.append(f"- **{r['company']}**, {r['hq_city']}, {r['hq_state']}: {r['decision_maker_name']} "
                     f"({r['title']}), {r['phone']}. {r['signal']}")
    if limits:
        lines += ["", "**Honest limits.**", *[f"- {x}" for x in limits]]
    lines += ["", "Sources: " + "; ".join(sources), ""]
    path.write_text("\n".join(lines), encoding="utf-8")
