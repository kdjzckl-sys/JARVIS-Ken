"""FINRA BrokerCheck (v2): owner-run broker-dealers with a named principal, the firm line and a dated signal.

Source: the free, keyless endpoints behind brokercheck.finra.org, read as data only.
  1. Firm search   api.brokercheck.finra.org/search/firm?state=XX&filter=active=true,broker=true
     Every ACTIVE broker-dealer registered in a state: CRD, name and former names, main office,
     business phone, branch count and the FINRA approval date. That date is a free first signal.
  2. Firm detail   api.brokercheck.finra.org/search/firm/<CRD>
     FINRA's size class, formed date, IA dual registration, and the LIVE Form BD Schedule A
     (direct owners and executive officers, each with a position).
  3. Firm report   files.brokercheck.finra.org/firm/firm_<CRD>.pdf, through pdftotext only.
     Each owner's Position Start Date (MM/YYYY), ownership band, whether they control the
     firm, whether the owner is a public company, plus the indirect owner chain (Schedule B),
     Types of Business, clearing status, suspension status and affiliated firms.
  4. Individual search   search/individual?firm=<CRD>
     How many registered people BrokerCheck lists at the firm (the headcount floor), and which
     other broker-dealers each one is registered with right now. A Schedule A officer registered
     at several BDs is a contract CEO/CCO/FINOP, not the owner-operator, so the owner is asked for.

What it gives: the principal named on the firm's own Form BD (CEO, President, managing member
or the owner), the registered business phone, and dated signals:
  - FINRA approved the broker-dealer in the last `days` (a new firm, or one newly registered);
  - a new CEO / President / COO / managing seat in the last `exec_days` at a firm already running;
  - a new 25%+ owner in the last `exec_days` (a change of control).
Best for boutique M&A / investment-banking / capital-raising shops and independent retail
broker-dealers: the PE/IB boutiques in the ICP.

What it does NOT give: direct dials (the phone is the firm line on Form BD), email, revenue or
total staff. Registered individuals undercount staff (admin is not registered) and count
outsourced FINOP/CCO contractors. Start dates are month-precision; signal_date is the 1st of
that month. The PDF is a snapshot FINRA regenerates on its own schedule (footers read
(c)2025 or (c)2026). The live JSON decides who holds a seat today; the PDF only dates people.

Why the filters exist (each one is commented where it runs):
  - state= matches REGISTRATION state, not HQ. A CA query returned 814 firms on 2026-11-17,
    282 of them headquartered in CA, so rows are kept only when the main office is in `states`.
  - More than 5 branches is a national or independent-contractor network, not a boutique.
  - Captive and wholesale broker-dealers (a sponsor's or issuer's selling arm, fund
    distributors, clearing firms, ATSs, funding portals, bank programs, trading desks, and a BD
    whose only business is a revenue share with an affiliate) have no owner running client
    operations, so there is nobody to sell AI ops to.
  - A phone registered to several BDs is a shared or outsourced office: kept (it is the line
    on Form BD), flagged in the notes, and reachability drops to 2.
  - A public-company or foreign parent, or 3+ entity layers above the BD (the pattern of a PE
    sponsor's capital-markets arm), means a corporate decides, not an owner.
  - Fewer than 3 registered people is a one-person shell (the owner plus a contract FINOP),
    except at a firm FINRA approved in the last 12 months, which is still registering its people.

v2 next to finra_brokercheck.py (the first cut, which stopped mid-scan on 2026-11-16 and never
staged): the free approval-date signal ranks the scan, live downloads have a per-run budget
(the cache makes the next run pick up where this one stopped), the public-parent and
suspension answers are read from the report, the owner-run test takes a 10%+ individual
so a five-partner boutique isn't dropped, and contract officers (one CEO/CCO was registered
at 6 BDs) are recognized, so the owner is named instead. The two modules share one download
cache (same URLs, same bytes), so neither downloads a firm twice.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import shutil
import subprocess
import time

from common import (BMW, CACHE, OUT, REPO, company_name, fetch, is_toll_free, known_names,
                    market_tier, norm_key, person, phone10, today)

SOURCE = "finra-brokercheck"  # cache dir shared with the first cut on purpose (see docstring)
API = "https://api.brokercheck.finra.org/search"
PDF_URL = "https://files.brokercheck.finra.org/firm/firm_{crd}.pdf"
SUMMARY = "https://brokercheck.finra.org/firm/summary/{crd}"
# The ONLY filter token the API accepts for "active broker-dealers". filter=bd=true and
# filter=active=true,brokers=true come back HTTP 200 with errorMessage "Search unavailable"
# (2026-11-16); with no filter the state results mix in ~8,000 IA-only firms.
FILTER = "active=true,broker=true"
MAX_BRANCHES = 5
REPS = (3, 200)       # registered people: <3 is a shell, >200 is past the ICP (FINRA "Small" is <150 reps)
PAUSE = 0.3           # seconds after each LIVE request; FINRA sits behind Cloudflare
PDFTOTEXT = shutil.which("pdftotext") or r"C:\Program Files\Git\mingw64\bin\pdftotext.exe"

# Name-level cut before any per-firm request: banks, insurers, fund families, clearing houses,
# retirement-plan and payroll arms, and national brands. The HQ + branch filters remove most of
# these already; this catches a 2-branch "XYZ Insurance Securities" or "ABC Funds Distributor".
CAPTIVE_NAME = re.compile(
    r"\b(bank|banc|bancorp|bancshares|insurance|assurance|life|annuit\w*|distribut\w*|clearing|funds?|"
    r"trust company|retirement|payroll|morgan stanley|merrill|ubs|wells fargo|edward jones|ameriprise|lpl|"
    r"raymond james|schwab|fidelity|vanguard|blackrock|pimco|goldman|jpmorgan|j\.?\s?p\.? morgan|citigroup|"
    r"barclays|nomura|mizuho|natixis|jefferies|stifel|robinhood|interactive brokers|northwestern mutual|"
    r"primerica|transamerica|prudential|massmutual|new york life|nationwide|allstate|state farm|"
    r"oppenheimer|cantor|piper sandler|baird|janney|d\.? ?a\.? davidson)\b", re.I)

# Form BD Item 12 types (and "Other -" text) that mark a captive, wholesale or infrastructure
# business: one issuer's selling arm, a fund family's underwriter, an ATS, a funding portal, a
# bank-kiosk program, a dealer-manager or a wholesaler. None has an owner running client ops.
CAPTIVE_TYPES = re.compile(
    r"only one issuer or associate issuers|Mutual fund underwriter or sponsor|networking, kiosk|"
    r"ALTERNATIVE TRADING SYSTEM|\bATS\b|FUNDING PORTAL|WHOLESAL|DEALER[- ]MANAGER|CARRYING CUSTOMER", re.I)
# A BD whose ONLY business is a revenue share with an affiliate (Solara Wealth: "Other - REVENUE SHARING";
# Wolfpack Brokerage: revenue sharing with its affiliate "in regards to certain technology usage") is a
# captive pass-through with no clients. Dropped only when every type is revenue sharing.
REV_SHARE = re.compile(r"REVENUE[- ]SHAR", re.I)
# Prop trading / floor / market-making only: no clients, so no client operations to automate.
TRADING_ONLY = re.compile(r"^(Exchange member engaged in floor activities|Exchange member engaged in exchange "
                          r"commission|Broker or dealer making inter-dealer markets|Trading securities for own "
                          r"account|Put and call)", re.I)
MA_IB = re.compile(r"MERGER|ACQUISITION|\bM ?& ?A\b|INVESTMENT BANKING|CORPORATE FINANCE|FINANCIAL ADVISORY|"
                   r"RESTRUCTUR|FAIRNESS OPINION|CAPITAL RAIS|PLACEMENT AGENT|FINDER", re.I)
RETAIL = re.compile(r"Mutual fund retailer|retailing corporate equity|variable life insurance or annuities|"
                    r"selling corporate debt|Municipal securities broker|government securities broker", re.I)
# A line that opens a new Item 12 type; anything else continues the type above it ("Other -" wraps).
TYPE_START = re.compile(
    r"^(Exchange member|Broker or dealer|Underwriter or selling group|Mutual fund|U ?\.?S\.? government|"
    r"Municipal securities|Solicitor of time deposits|Real estate syndicator|Put and call|Investment advisory "
    r"services|Non-exchange member|Trading securities for own account|Private placements of securities|"
    r"Issuer of|Internet|Funding portal|Alternative trading|Commodit|Other\b)", re.I)

# Compliance and finance plumbing seats (often a contractor sitting on a dozen BDs): never the
# buyer, so they are removed from a position before it is ranked.
COMPLIANCE = re.compile(
    r"\b(OUTSOURCED\b.*|CHIEF COMPLIANCE( OFFICER)?|COMPLIANCE( OFFICER)?|CCO|FINOP|FINANCIAL (AND )?OPERATIONS? "
    r"PRINCIPAL|PRINCIPAL (FINANCIAL|OPERATIONS) OFFICER|PFO|POO|SROP|CROP|CHIEF FINANCIAL OFFICER|CFO|AMLCO|"
    r"AML( COMPLIANCE)?( OFFICER)?|ANTI-MONEY LAUNDERING\w*( OFFICER)?|SECRETARY|TREASURER|GSP|CONTROLLER|"
    r"CHIEF TECHNOLOGY OFFICER|CTO|CHIEF INFORMATION( SECURITY)? OFFICER|CISO|CIO|"
    r"INVESTMENT BANKING REPRESENTATIVE|REGISTERED REPRESENTATIVE|GENERAL COUNSEL|CHIEF LEGAL OFFICER)\b")
RANK = [(re.compile(r"CHIEF EXECUTIVE|\bCO-?CEO\b|\bCEO\b"), 0), (re.compile(r"\bPRESIDENT\b"), 1),
        (re.compile(r"MANAGING (PARTNER|MEMBER|DIRECTOR|PRINCIPAL)|FOUNDER|CHAIRMAN|\bCHAIR\b"), 2),
        (re.compile(r"CHIEF OPERAT(ING|IONS)|\bCOO\b"), 3),
        (re.compile(r"OWNER|\bPRINCIPAL\b|GENERAL PARTNER|SOLE MEMBER|SOLE PROPRIETOR|SHAREHOLDER"), 4),
        (re.compile(r"\bPARTNER\b|\bMEMBER\b|\bDIRECTOR\b|\bMANAGER\b|EXECUTIVE"), 6)]
TOP_SEAT = re.compile(r"CHIEF EXECUTIVE|\bCEO\b|\bPRESIDENT\b|CHIEF OPERAT(ING|IONS)|\bCOO\b")
OPS_SEAT = re.compile(r"CHIEF OPERAT(ING|IONS)|\bCOO\b")
ACRONYM = {"CEO", "COO", "CFO", "CCO", "CTO", "CIO", "AMLCO", "AML", "FINOP", "PFO", "POO", "GSP", "LLC", "M&A",
           "II", "III", "IV", "SROP", "CROP", "ROP", "OSJ", "BD", "IA", "US", "LP", "EVP", "SVP"}
ENTITY_WORD = re.compile(r"\b(LLC|L\.?L\.?C|INC|CORP|CORPORATION|COMPANY|TRUST|HOLDINGS?|L\.?P\.?|LTD|GROUP|PARTNERS|"
                         r"CAPITAL|FUND|FOUNDATION|ESTATE|PTE|PLC|GMBH|AG|SA)\b", re.I)

# Report parsing. Layout mode keeps each owner's VALUES in order (name, CRD, kind, position,
# start month, ownership band, control Yes/No, public-company Yes/No) but shifts them against
# their labels, so values are picked by shape, never by the label on the same line.
LEGAL = "Legal Name & CRD# (if any):"
KIND = re.compile(r"\b(Individual|Domestic Entity|Foreign Entity)\b")  # values are capitalized, labels are not
PCT = re.compile(r"(Less than 5%|\d+% but less than \d+%|75% or more|N/A)")
PCT_LEVEL = {"Less than 5%": 0, "5% but less than 10%": 1, "10% but less than 25%": 2, "25% but less than 50%": 3,
             "50% but less than 75%": 4, "75% or more": 5, "N/A": 0}
MONTH = re.compile(r"\b(0[1-9]|1[0-2])/((?:19|20)\d{2})\b")
YESNO = re.compile(r"(?<![A-Za-z])(Yes|No)(?![A-Za-z])")  # case-sensitive: names and positions are upper-case
NOISE = re.compile(r"FINRA\. All rights reserved|Report about |www\.finra\.org/brokercheck|User Guidance|\(continued\)|"
                   r"^\s*\d{1,3}\s*$|^\s*(Firm Profile|Firm Operations|Firm History)\s*$|^\s*This section provides")

# Area codes for the markets this lane works. A firm line outside its HQ state is still the number
# on Form BD, but it can be a parent's or the owner's out-of-state line: flagged, reachability 2.
AREA = {
    "CA": set("209 213 279 310 323 341 350 369 408 415 424 442 510 530 559 562 619 626 628 650 657 661 669 707 714 "
              "747 760 805 818 820 831 840 858 909 916 925 949 951".split()),
    "NY": set("212 315 329 332 347 363 516 518 585 607 624 631 646 680 716 718 838 845 914 917 929 934".split()),
    "NJ": set("201 551 609 640 732 848 856 862 908 973".split()),
    "CT": set("203 475 860 959".split()),
}

_LIVE = {"n": 0, "fail_streak": 0}


# ---------------------------------------------------------------- fetching (cache-first, polite)

def _fresh(name: str, max_age_h: float) -> bool:
    p = CACHE / SOURCE / name
    return p.exists() and p.stat().st_size > 0 and (time.time() - p.stat().st_mtime) < max_age_h * 3600


def _download(url: str, name: str, max_age_h: float):
    """common.fetch, plus a pause and a count only when the bytes really come off the wire."""
    live = not _fresh(name, max_age_h)
    try:
        p = fetch(url, SOURCE, name, max_age_h=max_age_h)
    except Exception:
        if live:
            _LIVE["n"] += 1
            _LIVE["fail_streak"] += 1
            time.sleep(PAUSE * 3)
        raise
    if live:
        _LIVE["n"] += 1
        _LIVE["fail_streak"] = 0
        time.sleep(PAUSE)
    return p


def _json(url: str, name: str, max_age_h: float) -> dict | None:
    """Cached API JSON. An API error (HTTP 200 + errorMessage) is never left in the cache."""
    try:
        p = _download(url, name, max_age_h)
    except Exception as e:
        return {"_error": f"{type(e).__name__}: {str(e)[:120]}"}
    try:
        d = json.loads(p.read_text("utf-8", "replace"))
    except ValueError:
        p.unlink(missing_ok=True)
        return {"_error": "unreadable JSON"}
    if not isinstance(d, dict) or d.get("errorMessage") or not isinstance(d.get("hits"), dict):
        p.unlink(missing_ok=True)
        return {"_error": (d.get("errorMessage") if isinstance(d, dict) else "") or "no hits"}
    return d


def _search(st: str) -> tuple[int, list[dict]]:
    firms, start = [], 0
    while True:
        # 12h, not 24h: pages cached at different times can shift by a firm at the page edges.
        d = _json(f"{API}/firm?state={st}&filter={FILTER}&nrows=100&start={start}&wt=json",
                  f"search-{st}-{start}.json", 12)
        if not d or "_error" in d:
            raise RuntimeError(f"BrokerCheck firm search failed for {st}: {(d or {}).get('_error')} "
                               "('Search unavailable' is the API's answer to an unrecognized filter token)")
        total = int(d["hits"].get("total") or 0)
        hits = d["hits"].get("hits") or []
        firms += [h.get("_source") or {} for h in hits]
        start += 100
        if not hits or start >= total:
            return total, firms


def _detail(crd: str) -> dict | None:
    d = _json(f"{API}/firm/{crd}?hl=true&nrows=12&start=0&r=25&wt=json", f"detail-{crd}.json", 24 * 7)
    try:
        return json.loads(d["hits"]["hits"][0]["_source"]["content"])
    except Exception:
        return None


def _roster(crd: str) -> tuple[int | None, dict[str, set[str]]]:
    """Registered people at the firm: (BrokerCheck's count, {person CRD: CRDs of the broker-dealers they are
    registered with right now}). The count is the headcount floor; the CRDs expose contract officers.
    One request (the first 100 people; a Small firm rarely has more)."""
    d = _json(f"{API}/individual?firm={crd}&nrows=100&start=0&wt=json", f"people-{crd}.json", 24 * 7)
    try:
        total = int(d["hits"]["total"])
    except Exception:
        return None, {}
    bds: dict[str, set[str]] = {}
    for h in d["hits"].get("hits") or []:
        s = h.get("_source") or {}
        emp = s.get("ind_current_employments") or []
        bds[str(s.get("ind_source_id") or "")] = {str(e.get("firm_id")) for e in emp if (e.get("ia_only") or "N") == "N"}
    return total, bds


def _report(crd: str) -> list[str] | None:
    """The firm report as layout text lines. pdftotext is the only thing that touches the PDF."""
    try:
        pdf = _download(PDF_URL.format(crd=crd), f"firm-{crd}.pdf", 24 * 14)
        with open(pdf, "rb") as fh:
            if fh.read(5) != b"%PDF-":  # an HTML error page saved as .pdf: drop it from the cache
                pdf.unlink(missing_ok=True)
                return None
        txt = pdf.with_name(f"firm-{crd}.v2.txt")
        if not txt.exists() or txt.stat().st_mtime < pdf.stat().st_mtime:
            subprocess.run([PDFTOTEXT, "-layout", "-enc", "UTF-8", str(pdf), str(txt)], check=True, timeout=90,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return txt.read_text("utf-8", "replace").splitlines()
    except Exception:
        return None


# ---------------------------------------------------------------- parsing the report

def _section(lines: list[str], head: str, stops: tuple[str, ...]) -> list[str]:
    a = next((i for i, l in enumerate(lines) if l.strip() == head), None)
    if a is None:
        return []
    b = next((i for i in range(a + 1, len(lines)) if lines[i].strip() in stops), len(lines))
    return [l for l in lines[a + 1:b] if not NOISE.search(l)]


def _blocks(sec: list[str]) -> list[dict]:
    """Owner blocks of Schedule A (direct) or B (indirect), values picked by shape."""
    raw, cur = [], None
    for l in sec:
        if LEGAL in l:
            cur = {"name": l.split(LEGAL, 1)[1].strip(), "lines": []}
            raw.append(cur)
        elif cur is not None:
            cur["lines"].append(l)
    out = []
    for b in raw:
        t = "\n".join(b["lines"])
        head = [s for s in b["lines"] if s.strip()][:3]  # a page break can put blank lines before the CRD
        crd = next((m.group(1) for s in head for m in [re.match(r"^\s*(\d{4,8})\s*$", s)] if m), "")
        k, p, m, yn = KIND.search(t), PCT.search(t), MONTH.search(t), YESNO.findall(t)
        out.append({"name": b["name"], "crd": crd, "kind": k.group(1) if k else "", "text": re.sub(r"\s+", " ", t),
                    "pct": p.group(1) if p else "", "level": PCT_LEVEL.get(p.group(1), 0) if p else 0,
                    "since": dt.date(int(m.group(2)), int(m.group(1)), 1) if m else None,
                    # Control is the first answer and public-company the LAST: a page break repeats the
                    # control line ("Yes", "Yes", "No" in the Voleon report), so position 2 is not safe.
                    "control": bool(yn) and yn[0] == "Yes", "public": len(yn) > 1 and yn[-1] == "Yes"})
    return out


def _types(lines: list[str]) -> list[str]:
    """Form BD Item 12 'Types of Business', one string per type, page breaks and wraps re-joined."""
    # "conducts 9 types of businesses." and, for a one-line firm, "conducts 1 type of business."
    a = next((i for i, l in enumerate(lines) if re.search(r"currently conducts \d+ types? of business", l)), None)
    if a is None:
        return []
    a = next((i for i in range(a + 1, min(a + 6, len(lines))) if lines[i].strip() == "Types of Business"), None)
    if a is None:
        return []
    items: list[str] = []
    for l in lines[a + 1:]:
        s = l.strip()
        if not s or NOISE.search(l):
            continue
        if s.startswith(("Other Types of Business", "Clearing Arrangements", "Introducing Arrangements", "This firm")):
            break
        if TYPE_START.match(s) or not items:
            items.append(s)
        else:
            items[-1] += " " + s
    return items


def _non_securities(lines: list[str]) -> str:
    i = next((i for i, l in enumerate(lines) if "Non-Securities Business Description:" in l), None)
    if i is None:
        return ""
    out = [lines[i].split(":", 1)[1].strip()]
    for l in lines[i + 1:i + 12]:
        if NOISE.search(l) or l.strip().startswith(("Clearing Arrangements", "Firm Operations")):
            break
        out.append(l.strip())
    return " ".join(x for x in out if x)


def _affiliate_crds(lines: list[str]) -> set[str]:
    text = "\n".join(lines)
    i = text.find("Organization Affiliates")
    return set(re.findall(r"CRD #:\s*(\d{3,8})", text[i:])) if i >= 0 else set()


# ---------------------------------------------------------------- helpers

def _mdy(s: str) -> dt.date | None:
    s = (s or "").strip()
    try:
        if re.match(r"\d{4}-\d{2}-\d{2}", s):
            return dt.date.fromisoformat(s[:10])
        m, d, y = s.split("/")
        return dt.date(int(y), int(m), int(d))
    except Exception:
        return None


def _firm(name: str) -> str:
    """common.company_name, plus vowel-less initialisms kept upper-case ('Jcp Securities' -> 'JCP Securities')
    and the INC/CORP it upper-cases read as words."""
    s = re.sub(r"\b([B-DF-HJ-NP-TV-XZb-df-hj-np-tv-xz]{2,4})\b",  # no vowel and no y: "Dry" stays a word
               lambda m: m.group(1).upper() if m.group(1)[0].isupper() else m.group(1), company_name(name))
    return re.sub(r"\b(INC|CORP)\b", lambda m: m.group(1).title(), s)


def _seat(position: str) -> int:
    t = re.sub(r"\b(EXECUTIVE |SENIOR |ASSISTANT )?VICE[- ]PRESIDENT\b", " ", (position or "").upper())
    t = COMPLIANCE.sub(" ", t)
    return next((r for rx, r in RANK if rx.search(t)), 9)


def _nice_title(position: str) -> str:
    s = re.sub(r"\s+", " ", position or "").strip()
    s = re.sub(r"[A-Za-z&']+", lambda m: m.group(0).upper() if m.group(0).upper() in ACRONYM
               or re.fullmatch(r"[B-DF-HJ-NP-TV-XZb-df-hj-np-tv-xz]{2,5}", m.group(0))  # vowel-less = initialism
               else m.group(0).lower() if m.group(0).lower() in ("and", "of", "the", "for") else m.group(0).capitalize(), s)
    return s[:1].upper() + s[1:]


def _name(legal: str) -> str:
    """'PERRY, STEPHEN ROBERT' -> 'Stephen Perry'; 'MEYERS, CHRISTOPHER M JR' -> 'Christopher Meyers Jr'."""
    if "," not in legal:
        return company_name(legal)
    last, rest = legal.split(",", 1)
    parts = rest.replace(",", " ").split()
    suffix = [p.strip(".") for p in parts[1:] if p.upper().strip(".") in ("JR", "SR", "II", "III", "IV")]
    full = person(parts[0] if parts else "", last)
    full = re.sub(r"\b(Mc|Mac)([a-z])(?=[a-z]{2})", lambda m: m.group(1) + m.group(2).upper(), full)
    return " ".join([full, *[s.title() if s.upper() in ("JR", "SR") else s.upper() for s in suffix]])


def _name_mid(p: dict) -> str:
    """_name plus middle initials, only to tell two Schedule A legal names apart ('Paul J King')."""
    legal = p.get("raw", "")
    if "," not in legal:
        return p["name"]
    parts = [x.strip(".") for x in legal.split(",", 1)[1].replace(",", " ").split()]
    mids = [x[0].upper() for x in parts[1:] if x.upper() not in ("JR", "SR", "II", "III", "IV")]
    first, _, rest = p["name"].partition(" ")
    return " ".join([first, *mids, rest]).strip() if mids else p["name"]


def _match(owner: dict, blocks: list[dict]) -> list[dict]:
    """PDF blocks that are this live Schedule A person: by CRD, else the exact normalized legal name, else a
    prefix of it ("KING, PAUL" must not take "KING, PAUL J" when Paul King has a block of his own)."""
    crd = (owner.get("crdNumber") or "").strip()
    if crd:
        hit = [b for b in blocks if b["crd"] == crd]
        if hit:
            return hit
    nk = norm_key(owner.get("legalName", ""))
    if len(nk) < 6:
        return []
    exact = [b for b in blocks if norm_key(b["name"]) == nk]
    return exact or [b for b in blocks if norm_key(b["name"]) and
                     (norm_key(b["name"]).startswith(nk) or nk.startswith(norm_key(b["name"])))]


def _seat_block(position: str, blocks: list[dict]) -> dict | None:
    """One person can hold two Schedule A rows (MEMBER & DIRECTOR, then PRESIDENT): date the row whose
    block carries this position, not whichever block came first."""
    key = re.sub(r"\s+", " ", position or "").strip().upper()[:24]
    return next((b for b in blocks if key and key in b["text"].upper()), blocks[0] if blocks else None)


def _is_individual(owner: dict, blks: list[dict]) -> bool:
    kinds = {b["kind"] for b in blks if b["kind"]}
    if kinds:
        return kinds == {"Individual"}
    # Not in the report (newer than the snapshot): people are "LAST, FIRST" with no entity word.
    return "," in owner.get("legalName", "") and not ENTITY_WORD.search(owner["legalName"])


def _known_crds() -> set[str]:
    """CRDs already worked, READ-ONLY: deals.json, every bmw CSV, and the other adapters' staged CSVs
    (the SEC advisers adapter keys on the same CRD for dual registrants). This lane's own staged
    files are skipped, or a re-run would dedupe against itself."""
    pats = [r"adviserinfo\.sec\.gov/firm/summary/(\d+)", r"brokercheck\.finra\.org/firm/summary/(\d+)",
            r"firm_(\d+)\.pdf", r"\bCRD[ #:]*(\d{4,8})\b"]
    out: set[str] = set()
    try:
        blob = (REPO / "areas/auctus/lambo/deals.json").read_text("utf-8-sig", "replace")
        for pat in pats:
            out.update(re.findall(pat, blob))
    except Exception:
        pass
    files = list(BMW.glob("*.csv")) + [p for p in OUT.glob("*.csv") if "finra" not in p.name.lower()]
    for p in files:
        try:
            with open(p, encoding="utf-8-sig", newline="") as f:
                for r in csv.DictReader(f):
                    blob = " ".join(r.get(k) or "" for k in ("signal_source", "phone_source_url", "notes"))
                    for pat in pats:
                        out.update(re.findall(pat, blob))
        except Exception:
            continue
    return out


# ---------------------------------------------------------------- the adapter

def run(states: set[str], limit: int = 60, days: int = 730, exec_days: int = 365, name_only: bool = False,
        max_live: int = 500) -> tuple[list[dict], list[str], list[str]]:
    """Active broker-dealers HQ'd in `states` -> bmw rows.

    days       FINRA approval window for the new-firm signal.
    exec_days  window for a new top seat or a new 25%+ owner.
    name_only  also return owner-run firms with no dated signal, marked "name-only (no signal)"
               (bmw gate rule 7: a name, not a meeting; ranked last). Off by default.
    max_live   live downloads allowed for the per-firm scan this run. Cached firms are free, so a
               re-run continues where this one stopped; the funnel says how many are left.
    """
    _LIVE.update(n=0, fail_streak=0)
    now = today()
    cutoff, exec_cut = now - dt.timedelta(days=days), now - dt.timedelta(days=exec_days)
    known, known_crd = known_names(), _known_crds()
    f = {k: 0 for k in ("registered", "hq", "small", "phone", "new", "scanned", "unscanned", "unreadable", "sized",
                        "independent", "owned", "dm", "signal", "staffed", "folded")}
    stopped = ""

    # 1. Search: one pass per state, cheap filters only (no per-firm request yet).
    cands: dict[str, dict] = {}
    seen: set[str] = set()
    line_firms: dict[str, set[str]] = {}  # phone -> every BD in the searches registered on it
    for st in sorted(states):
        total, firms = _search(st)
        f["registered"] += total
        for s in firms:
            crd = str(s.get("firm_source_id") or "")
            try:
                addr = json.loads(s.get("firm_address_details") or "{}")
            except ValueError:
                continue
            if phone10(addr.get("businessPhoneNumber", "")):
                line_firms.setdefault(phone10(addr["businessPhoneNumber"]), set()).add(crd)
            office = addr.get("officeAddress") or {}
            hq = (office.get("state") or "").upper()
            # state= is the REGISTRATION state; the lead's market is where the firm is headquartered.
            # A firm registered in two of `states` comes back twice: counted once.
            if not crd or hq not in states or crd in seen:
                continue
            seen.add(crd)
            f["hq"] += 1
            name = (s.get("firm_name") or "").strip()
            # Boutiques only: >5 branches is a network; captive / national names never reach a detail call.
            if int(s.get("firm_branches_count") or 0) > MAX_BRANCHES or CAPTIVE_NAME.search(name):
                continue
            f["small"] += 1
            ph = phone10(addr.get("businessPhoneNumber", ""))
            if not ph or is_toll_free(ph):
                continue
            f["phone"] += 1
            # Already in the pipeline, a bmw CSV or the advisers output: by name, any former name, or CRD.
            names = {norm_key(name), *(norm_key(n) for n in (s.get("firm_other_names") or []))}
            if crd in known_crd or any(n and n in known for n in names):
                continue
            f["new"] += 1
            cands[crd] = {"crd": crd, "name": name, "hq": hq, "city": (office.get("city") or "").strip().title(),
                          "phone": ph, "branches": int(s.get("firm_branches_count") or 0),
                          "appr": _mdy(addr.get("finraLastApprovalDate", ""))}

    # 2. Scan newest approvals first: the free signal decides who gets the live budget first.
    order = sorted(cands.values(), key=lambda c: c["appr"] or dt.date.min, reverse=True)
    out: list[dict] = []
    dm_rows: dict[str, dict] = {}  # DM CRD (or name) -> the row that already names them
    for c in order:
        crd = c["crd"]
        if _LIVE["fail_streak"] >= 6 and not stopped:  # BrokerCheck stopped answering: stop asking
            stopped = f"live requests stopped after 6 failures in a row (at {_LIVE['n']})"
        cached = _fresh(f"detail-{crd}.json", 24 * 7) and _fresh(f"firm-{crd}.pdf", 24 * 14)
        if not cached and (_LIVE["n"] >= max_live or stopped):  # cached firms are still free to scan
            f["unscanned"] += 1
            continue
        det = _detail(crd)
        lines = _report(crd) if det else None
        if not det or not lines:
            f["unreadable"] += 1
            continue
        f["scanned"] += 1
        b = det.get("basicInformation") or {}
        text = "\n".join(lines)
        # FINRA's own size class (Medium/Large = 150+ registered reps) and suspension status.
        susp = re.search(r"regulator\?\s+(Yes|No)\b", text)
        if (b.get("firmSize") or "Small") != "Small" or (susp and susp.group(1) == "Yes"):
            continue
        f["sized"] += 1

        # Captive / wholesale / infrastructure (CAPTIVE_TYPES, clearing for other BDs), and trading desks:
        # half or more of the types are market-making / own-account / floor work with no private-placement,
        # advisory or fund-retail line beside them (a hedge fund's or prop shop's execution arm, e.g. the
        # 2025 Voleon Securities registration). No clients means no client operations to sell into.
        types = _types(lines)
        nonsec = _non_securities(lines)
        trading = sum(1 for t in types if TRADING_ONLY.search(t))
        client = any(t.startswith("Private placements") or MA_IB.search(t) or re.search(
            r"Mutual fund retailer|annuities|Investment advisory", t, re.I) for t in types)
        if (any(CAPTIVE_TYPES.search(t) for t in types) or CAPTIVE_TYPES.search(nonsec)
                or "This firm does hold or maintain funds or securities or provide clearing services" in text
                or (types and trading * 2 >= len(types) and not client)
                or (types and all(REV_SHARE.search(t) for t in types))):
            continue
        # An affiliated firm (often the owner's RIA) already worked = same owner, usually the same line.
        aff = _affiliate_crds(lines)
        if aff & known_crd:
            continue
        f["independent"] += 1

        direct = _blocks(_section(lines, "Direct Owners and Executive Officers", ("Indirect Owners",)))
        indirect = _blocks(_section(lines, "Indirect Owners", ("Firm History",)))
        chain = direct + indirect
        # Owner-run: an INDIVIDUAL holds 10%+ somewhere in the chain (10%, not 25%, so a five-partner
        # boutique stays in); no public-company parent; no 25%+ foreign parent (a foreign group's US
        # desk); fewer than 3 entity layers above the BD (a fund sponsor's structure).
        if (not chain or not any(x["kind"] == "Individual" and x["level"] >= 2 for x in chain)
                or any(x["public"] and x["kind"] != "Individual" for x in chain)  # people can't be public cos.
                or any(x["kind"] == "Foreign Entity" and x["level"] >= 3 for x in chain)
                or sum(1 for x in indirect if x["kind"] in ("Domestic Entity", "Foreign Entity")) >= 3):
            continue
        f["owned"] += 1

        # People on the LIVE Schedule A (individuals only). Compliance/finance seats are stripped before
        # ranking; a 25%+ owner ranks as "owner" whatever the position says; outsourced seats never count.
        people, unreported = [], []
        for o in det.get("directOwners") or []:
            pos = (o.get("position") or "").strip()
            mine_d, mine_i = _match(o, direct), _match(o, indirect)
            if not _is_individual(o, mine_d + mine_i) or "OUTSOURCED" in pos.upper():
                continue
            level = max([x["level"] for x in mine_d + mine_i] or [0])
            pct = max(mine_d + mine_i, key=lambda x: x["level"], default={"pct": ""})["pct"] if level else ""
            seat = _seat(pos)
            if level >= 3:
                seat = min(seat, 4)
            blk = _seat_block(pos, mine_d)
            p = {"name": _name(o.get("legalName", "")), "legal": norm_key(o.get("legalName", "")),
                 "raw": o.get("legalName", ""),
                 "pos": pos, "seat": seat, "level": level, "pct": pct,
                 "since": blk["since"] if blk else None, "crd": (o.get("crdNumber") or "").strip(),
                 "shared": False}
            people.append(p)
            if not mine_d:
                unreported.append(p)

        # Dated signals, every date from the record: (score, date, text, source url, person or None).
        appr = _mdy(b.get("finraLastApprovalDate", "")) or c["appr"]
        formed = _mdy(b.get("formedDate", ""))
        sigs: list[tuple] = []
        if appr and appr >= cutoff:
            young = formed and (appr - formed).days <= 3 * 365
            sigs.append((5 if appr >= now - dt.timedelta(days=365) else 4, appr,
                         (f"New broker-dealer: FINRA approved it {appr:%m/%d/%Y} (formed {formed:%m/%d/%Y})" if young
                          else f"FINRA approved the broker-dealer registration {appr:%m/%d/%Y}"
                          + (f" (entity formed {formed:%m/%d/%Y})" if formed else "")),
                         SUMMARY.format(crd=crd), None))

        def settled(d):  # a change AFTER the firm was up and running, not its founding roster
            return bool(d and exec_cut <= d <= now and (not appr or d > appr + dt.timedelta(days=90)))

        for p in people:  # CEO / President / COO score 5; a new managing partner / member / founder seat 4
            if p["seat"] <= 3 and settled(p["since"]):
                sigs.append((5 if TOP_SEAT.search(p["pos"].upper()) else 4, p["since"],
                             f"New {_nice_title(p['pos'])} ({p['name']}) since {p['since']:%m/%Y}",
                             PDF_URL.format(crd=crd), p))
        # A row's date is when that POSITION started, not the stake: a 75% owner who added a FINOPS row in
        # 01/2026 has owned since his 07/2024 CEO row (Blue Diamond Securities). So an owner is dated by
        # their earliest row anywhere in the chain.
        first: dict[str, dt.date] = {}
        for x in chain:
            k = x["crd"] or norm_key(x["name"])
            if x["since"] and (k not in first or x["since"] < first[k]):
                first[k] = x["since"]
        months = {z[1] for z in sigs}
        for x in chain:  # a new 25%+ owner after the firm was running = a change of control
            since = first.get(x["crd"] or norm_key(x["name"]))
            if x["level"] >= 3 and settled(since) and since not in months:
                months.add(since)  # one restructuring = one signal (an entity and its owner share a month)
                who = _name(x["name"]) if x["kind"] == "Individual" else _firm(x["name"])
                sigs.append((4, since, f"{who} became a {x['pct']} owner {since:%m/%Y}", PDF_URL.format(crd=crd), None))
        if not sigs and not name_only:
            continue

        # Registered people (one request): the headcount floor AND who else each person works for.
        # Someone also registered at a broker-dealer that is NOT this firm's affiliate, and who owns < 25%
        # here, is a contract officer (an outsourced CEO/CCO or FINOP; seen 2026-11-17: one CEO/CCO on 7
        # BDs, one principal on 5). Their line and attention belong to many firms, so they rank below the
        # owners and their arrival is no signal. A COO dual-hatted at the firm's own sister BD is not one.
        n_reps, bds = _roster(crd)
        for p in people:
            p["elsewhere"] = len(bds.get(p["crd"], set()) - {crd} - aff) if p["crd"] else 0
            p["shared"] = p["elsewhere"] >= 1 and p["level"] < 3
            if p["shared"]:
                p["seat"] = max(p["seat"], 7)
        sigs = [z for z in sigs if not (z[4] and z[4]["shared"])]
        sigs.sort(key=lambda z: (-z[0], -z[1].toordinal()))
        if not sigs and not name_only:
            continue
        f["signal"] += bool(sigs)
        # Registered-people band; an unknown count is kept, and the notes say so. A firm FINRA approved in
        # the last 12 months is still registering its people (founder + FINOP on day one), so its floor is 2:
        # that is the firm building a back office now, which is the signal.
        floor = 2 if appr and appr >= now - dt.timedelta(days=365) else REPS[0]
        if n_reps is not None and not (floor <= n_reps <= REPS[1]):
            continue
        f["staffed"] += 1

        # Decision-maker: best seat, then biggest stake, then newest in the seat.
        people.sort(key=lambda p: (p["seat"], -p["level"], -(p["since"] or dt.date.min).toordinal()))
        dm = next((p for p in people if p["seat"] < 9), None)
        if not dm:
            continue
        # A new COO is the operations buyer: ask for them (same rule as the advisers adapter).
        new_ops = next((z[4] for z in sigs if z[4] and OPS_SEAT.search(z[4]["pos"].upper())), None)
        if new_ops:
            dm = new_ops
        f["dm"] += 1

        ph = phone10((det.get("firmAddressDetails") or {}).get("businessPhoneNumber", "")) or c["phone"]
        if is_toll_free(ph):
            ph = c["phone"]
        # Fold by CRD. A principal with no CRD (not registered) folds only when the name AND the line or a
        # FINRA affiliation match: two unrelated "Paul King"s at two firms are two leads, not one.
        dm_key = dm["crd"] or dm["legal"]
        prev = dm_rows.get(dm_key)
        if prev and (dm["crd"] or prev["phone"] == ph
                     or prev["phone_source_url"].rsplit("/", 1)[-1] in aff):  # one principal, sister BDs: one lead
            prev["notes"] = prev["notes"].replace(
                " Not called yet.", f" {dm['name']} is also {_nice_title(dm['pos'])} of {_firm(c['name'])} "
                                    f"(CRD {crd}, line {ph}) on its Form BD. Not called yet.")
            f["folded"] += 1
            continue
        shared_line = len(line_firms.get(ph, ())) - 1  # other BDs in the searches registered on this number
        hq = c["hq"]
        off_area = hq in AREA and ph[:3] not in AREA[hq]
        ma = any(MA_IB.search(t) for t in types) or bool(MA_IB.search(nonsec))
        pp = any(t.startswith("Private placements") for t in types)
        retail = any(RETAIL.search(t) for t in types)
        industry = ("Investment banking / M&A advisory (broker-dealer)" if ma else
                    "Private placements / capital raising (broker-dealer)" if pp else
                    "Independent retail broker-dealer" if retail else "Broker-dealer")
        fit = 5 if ma else 4 if pp or (retail and (n_reps or 0) >= 5) else 3
        yr = re.search(r"((?:19|20)\d{2}) FINRA\. All rights reserved", text)
        report_year = yr.group(1) if yr else ""
        # One entry per LEGAL name, all their seats (a person can hold two rows). Two legal names that print
        # the same ("KING, PAUL" the Chairman and "KING, PAUL J" a Member & Director at Pacific Point) keep
        # their middle initial, so one person's seat is never shown as the other's.
        disp: dict[str, set[str]] = {}
        for p in people:
            disp.setdefault(p["name"], set()).add(p["legal"])
        label = lambda p: p["name"] if len(disp[p["name"]]) < 2 else _name_mid(p)  # noqa: E731
        named: dict[str, list[str]] = {}
        for p in people:
            if p["seat"] < 7 and p["legal"] != dm["legal"]:
                named.setdefault(label(p), []).append(_nice_title(p["pos"]))
        others = ", ".join(f"{n} ({'; '.join(v)})" for n, v in named.items())[:240]
        contract = ", ".join(f"{label(p)} ({_nice_title(p['pos'])}, also registered at {p['elsewhere']} "
                             f"unaffiliated BD{'s' if p['elsewhere'] > 1 else ''})"
                             for p in people if p["shared"] and p["legal"] != dm["legal"] and _seat(p["pos"]) <= 4)[:200]
        late = [p for p in unreported if p["seat"] <= 3 and p["legal"] != dm["legal"]]
        shown, budget = [], 330  # whole types only, then a count of the rest
        for t in (re.sub(r"\s+", " ", t)[:140] for t in types):
            if budget - len(t) < 0 and shown:
                break
            shown.append(t)
            budget -= len(t) + 2
        types_short = "; ".join(shown) + (f" (+{len(types) - len(shown)} more)" if len(types) > len(shown) else "")
        score, sdate, _, ssrc, _ = sigs[0] if sigs else (1, None, "", SUMMARY.format(crd=crd), None)
        out.append({
            "company": _firm(c["name"]), "industry": industry, "hq_city": c["city"], "hq_state": hq,
            "headcount": "" if n_reps is None else str(n_reps),
            # An owner whose listed seat is not an executive one ("Investment Banking Representative") is
            # titled by the stake the report gives them, then the seat, both from the record.
            "decision_maker_name": dm["name"],
            "title": (f"Owner ({dm['pct']}), {_nice_title(dm['pos'])}" if dm["level"] >= 3 and _seat(dm["pos"]) > 3
                      else _nice_title(dm["pos"])) or "Owner",
            "phone": ph, "phone_confidence": "main-line",
            "signal": "; ".join(z[2] for z in sigs) if sigs else "name-only (no signal)",
            "signal_source": ssrc, "signal_date": sdate.isoformat() if sdate else "",
            "fit": str(fit), "signal_score": str(score),
            "reachability": "2" if off_area or shared_line > 0 or dm["shared"] else "3",
            "niche": "M&A / IB boutique" if ma else "capital-raising boutique" if pp else "",
            "notes": (f"FINRA broker-dealer, CRD {crd}" + (f" (SEC# 8-{b['bdSECNumber']})" if b.get("bdSECNumber") else "")
                      + (f", {n_reps} registered individuals on BrokerCheck (a floor for staff; contract FINOP/CCO counted)"
                         if n_reps is not None else ", registered headcount unavailable")
                      + f", {c['branches']} branch(es)."
                      + (" Also a registered investment adviser." if (b.get("iaScope") or "").upper() == "ACTIVE" else "")
                      + f" Types of business: {types_short or 'n/a'}."
                      + f" DM from Form BD Schedule A (live BrokerCheck record): {_nice_title(dm['pos'])}"
                      + (f", owns {dm['pct']} (direct or through a holding entity)" if dm["level"] >= 3 else "")
                      + (f", in the seat since {dm['since']:%m/%Y} per the report" if dm["since"] else "") + "."
                      + (" The DM is also registered at other broker-dealers (contract officer); no owner-operator is on"
                         " Schedule A." if dm["shared"] else "")
                      + (f" Also on Schedule A: {others}." if others else "")
                      + (f" Contract officers, not used as DM: {contract}." if contract else "")
                      + ("".join(f" {p['name']} ({_nice_title(p['pos'])}) is on the live record but not in the "
                                 f"{report_year or 'current'} report, so joined after it (undated)." for p in late[:2]))
                      + " Phone = registered business line on Form BD"
                      + (f" (area code {ph[:3]} is outside {hq})" if off_area else "")
                      + (f"; the same number is registered to {shared_line} other broker-dealer(s) in this search"
                         f" (a shared or outsourced office): ask for {dm['name']} by name" if shared_line > 0 else "") + "."
                      + (" Signal months are month-precision (dated the 1st)." if sigs and sigs[0][3].endswith(".pdf") else "")
                      + (f" Report snapshot (c){report_year}." if report_year else "") + " Not called yet."),
            "market_tier": market_tier(hq), "gate_status": "shipped",
            "phone_source_url": SUMMARY.format(crd=crd),
        })
        dm_rows[dm_key] = out[-1]
    tier = {"focus": 0, "primary": 1, "secondary": 2}
    out.sort(key=lambda r: (-int(r["signal_score"]), -int(r["fit"]), tier.get(r["market_tier"], 3),
                            -(dt.date.fromisoformat(r["signal_date"]).toordinal() if r["signal_date"] else 0),
                            r["company"]))
    st_list = ", ".join(sorted(states))
    funnel = [
        f"{f['registered']:,} active broker-dealers registered in {st_list} (BrokerCheck firm search, filter {FILTER})",
        f"{f['hq']:,} headquartered in {st_list}; {f['small']:,} with <= {MAX_BRANCHES} branches and no bank/insurer/"
        f"fund/clearing/national-brand name; {f['phone']:,} with a dialable non-toll-free phone",
        f"{f['new']:,} not already in deals.json, a bmw CSV or the advisers output (by name, former name or CRD)",
        f"{f['scanned']:,} scanned (detail JSON + report PDF), newest FINRA approval first; {f['unreadable']:,} unreadable; "
        f"{f['unscanned']:,} left for the next run (live budget {max_live}, {_LIVE['n']} live requests used)"
        + (f"; {stopped}" if stopped else ""),
        f"{f['sized']:,} FINRA size 'Small' and not suspended; {f['independent']:,} after dropping captive, wholesale, "
        f"clearing, fund-distributor, ATS, revenue-share-only and trading-desk firms",
        f"{f['owned']:,} owner-run (an individual owns 10%+ directly or indirectly; no public or foreign parent; "
        f"< 3 entity layers above the BD)",
        f"{f['signal']:,} with a dated signal (FINRA approval in the last {days} days, or a new CEO/President/COO, "
        f"managing seat or 25%+ owner in the last {exec_days} days; a contract officer's arrival doesn't count)"
        + ("; name-only firms kept and ranked last" if name_only else ""),
        f"{f['staffed']:,} with {REPS[0]}-{REPS[1]} registered individuals (2+ for a firm approved in the last "
        f"12 months; or count unavailable); {f['dm']:,} with a named principal on the live Schedule A"
        + (f" ({f['folded']} folded into a sister firm's row: same principal)" if f["folded"] else "") + "; "
        f"{min(len(out), limit) if limit else len(out)} returned",
    ]
    srcs = ["FINRA BrokerCheck firm search (api.brokercheck.finra.org/search/firm)",
            "BrokerCheck firm detail JSON (live Form BD Schedule A)",
            "BrokerCheck firm report PDF (files.brokercheck.finra.org: start dates, ownership, Types of Business)",
            "BrokerCheck individual search (registered headcount; officers registered at other BDs)"]
    return (out[:limit] if limit else out), funnel, srcs
