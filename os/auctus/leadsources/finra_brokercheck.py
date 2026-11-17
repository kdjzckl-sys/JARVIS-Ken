"""FINRA BrokerCheck: independent broker-dealers with a named owner, the firm line and a dated signal.

Source: the free, keyless endpoints behind brokercheck.finra.org, read as data only:
  1. Firm search  api.brokercheck.finra.org/search/firm?state=XX&filter=active=true,broker=true
     returns every ACTIVE broker-dealer registered in a state, with its CRD, main office
     address, business phone, branch count and FINRA approval date.
  2. Firm detail  api.brokercheck.finra.org/search/firm/<CRD> gives FINRA's size class,
     the formed date, dual (IA) registration and the LIVE list of direct owners and
     executive officers (Form BD Schedule A), each with a position.
  3. Firm report  files.brokercheck.finra.org/firm/firm_<CRD>.pdf (parsed with pdftotext only)
     gives each person's Position Start Date and ownership band, the indirect owner chain
     (Schedule B), Types of Business, clearing arrangements and organization affiliates.
  4. Individual search  search/individual?firm=<CRD> gives the count of registered people
     at the firm, used as a headcount floor.

What it gives: a named principal (the owning CEO / President / Managing Member, from the
firm's own Form BD), the firm's registered business phone, and dated signals:
  - FINRA membership approved in the last `days` (a new broker-dealer building out);
  - a new CEO / President / COO / managing seat in the last `exec_days` at an established firm;
  - a new 25%+ owner in the last `exec_days` (a change of control).
Best for boutique M&A / investment-banking / capital-raising shops and independent retail
broker-dealers, i.e. the PE/IB boutiques and RIA-adjacent firms in the ICP.

What it does NOT give: direct dials (the phone is the firm's registered business line), email,
revenue, or total staff. The headcount is registered individuals only: admin staff are not
registered, while outsourced FINOP/CCO contractors are counted. The PDF is a snapshot that
FINRA regenerates when the record changes; the live JSON decides who holds a seat today, and
the PDF only dates people the JSON still lists.

Why the filters exist (each is commented where it runs):
  - state= matches REGISTRATION state, not HQ: a CA query returns 816 firms, 290 of them HQ'd in CA.
  - More than 5 branches means a national network or an independent-contractor BD with hundreds
    of 1099 reps, not a boutique with one ops team.
  - Captive and wholesale BDs (fund distributors, clearing firms, a single issuer's or sponsor's
    own BD, bank programs, fintech app arms such as Gusto Brokerage or Airwallex Capital) have no
    independent owner to sell to. They are cut by Types of Business, clearing status and the
    ownership chain: no individual owning 25%+, a foreign parent, or 3+ entity layers (the
    Clearlake Capital Markets pattern: a PE sponsor's capital-markets arm).
  - Fewer than 3 registered people is a solo shell (often the owner plus an outsourced FINOP).
First proven 2026-11-16 (CA, NJ, NY).
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import shutil
import subprocess
import time

from common import (BMW, CACHE, OUT, company_name, fetch, is_toll_free, known_names, market_tier,
                    norm_key, person, phone10, today)

SOURCE = "finra-brokercheck"
API = "https://api.brokercheck.finra.org/search"
PDF_URL = "https://files.brokercheck.finra.org/firm/firm_{crd}.pdf"
SUMMARY = "https://brokercheck.finra.org/firm/summary/{crd}"
# The ONLY filter token the API accepts for "active broker-dealers". filter=bd=true and
# filter=active=true,brokers=true both come back as HTTP 200 with errorMessage "Search
# unavailable" (2026-11-16), and without a filter the state results mix in IA-only firms.
FILTER = "active=true,broker=true"
MAX_BRANCHES = 5
PAUSE = 0.25  # seconds between live requests: polite to FINRA, which sits behind Cloudflare

# National brands, banks, insurers and captive names. Most never reach this point (HQ + branch
# filters), but a 2-branch "XYZ Insurance Securities" or "ABC Fund Distributors" would.
CAPTIVE_NAME = re.compile(
    r"\b(bank|banc|bancorp|insurance|assurance|life|annuit\w*|distribut\w*|clearing|funds?|trust company|"
    r"retirement|payroll|morgan stanley|merrill|ubs|wells fargo|edward jones|ameriprise|lpl|raymond james|"
    r"schwab|fidelity|vanguard|blackrock|pimco|goldman|jpmorgan|j\.?p\.? morgan|citigroup|barclays|nomura|"
    r"mizuho|natixis|jefferies|stifel|robinhood|interactive brokers|northwestern mutual|primerica|"
    r"transamerica|prudential|massmutual|new york life|nationwide|allstate|state farm)\b", re.I)

# Form BD Item 12 types that mark a captive or non-client business. A firm doing any of these is
# a sponsor's / issuer's / fund family's / bank's selling arm or market infrastructure, not an
# owner-run firm with an ops team to sell to.
CAPTIVE_TYPES = re.compile(
    r"only one issuer or associate issuers|Mutual fund underwriter or sponsor|networking, kiosk|"
    r"ALTERNATIVE TRADING SYSTEM|\bATS\b|CARRYING CUSTOMER ACCOUNTS|WHOLESAL|FUNDING PORTAL", re.I)
# Prop-trading / market-making only: no clients, so no client operations to automate.
TRADING_ONLY = re.compile(r"^(Exchange member engaged in floor activities|Exchange member engaged in exchange commission"
                          r"|Broker or dealer making inter-dealer markets|Trading securities for own account|Put and call)", re.I)
MA_IB = re.compile(r"MERGER|ACQUISITION|\bM&A\b|INVESTMENT BANKING|CORPORATE FINANCE|FINANCIAL ADVISORY|"
                   r"RESTRUCTUR|FAIRNESS OPINION|CAPITAL RAIS|PLACEMENT AGENT|FINDER", re.I)
RETAIL = re.compile(r"Mutual fund retailer|retailing corporate equity|variable life insurance or annuities|"
                    r"selling corporate debt|Municipal securities broker|government securities broker", re.I)
STD_TYPES = ("Exchange member", "Broker or dealer", "Underwriter or selling group", "Mutual fund", "U S. government",
             "U.S. government", "Municipal securities", "Solicitor of time deposits", "Real estate syndicator",
             "Put and call", "Investment advisory services", "Non-exchange member", "Trading securities for own account",
             "Private placements of securities", "Other")

# Seats that are compliance / finance plumbing (often outsourced to a contractor who sits on a
# dozen BDs), never the buyer. Removed from a position string before ranking it.
COMPLIANCE = re.compile(
    r"\b(OUTSOURCED\b.*|CHIEF COMPLIANCE( OFFICER)?|COMPLIANCE( OFFICER)?|CCO|FINOP|FINANCIAL (AND )?OPERATIONS? "
    r"PRINCIPAL|PRINCIPAL (FINANCIAL|OPERATIONS|OPERATING) OFFICER|PFO|POO|CHIEF FINANCIAL OFFICER|CFO|AMLCO|"
    r"AML( COMPLIANCE)?( OFFICER)?|ANTI-MONEY LAUNDERING\w*( OFFICER)?|SECRETARY|TREASURER|GSP|CONTROLLER|"
    r"INVESTMENT BANKING REPRESENTATIVE|REGISTERED REPRESENTATIVE)\b")
RANK = [(re.compile(r"CHIEF EXECUTIVE|\bCO-?CEO\b|\bCEO\b"), 0), (re.compile(r"\bPRESIDENT\b"), 1),
        (re.compile(r"MANAGING (PARTNER|MEMBER|DIRECTOR|PRINCIPAL)|FOUNDER|CHAIRMAN|\bCHAIR\b"), 2),
        (re.compile(r"CHIEF OPERATING|\bCOO\b"), 3),
        (re.compile(r"OWNER|\bPRINCIPAL\b|GENERAL PARTNER|SOLE MEMBER|SOLE PROPRIETOR|SHAREHOLDER"), 4),
        (re.compile(r"\bPARTNER\b|\bMEMBER\b|\bDIRECTOR\b|\bMANAGER\b|EXECUTIVE"), 6)]
OPS_SEAT = re.compile(r"CHIEF EXECUTIVE|\bCEO\b|\bPRESIDENT\b|CHIEF OPERATING|\bCOO\b")
ACRONYM = {"CEO", "COO", "CFO", "CCO", "CTO", "CIO", "AMLCO", "AML", "FINOP", "PFO", "POO", "GSP", "LLC", "M&A", "II", "III", "IV"}

PCT = re.compile(r"(Less than 5%|\d+% but less than \d+%|75% or more|N/A)")
PCT_LEVEL = {"Less than 5%": 0, "5% but less than 10%": 1, "10% but less than 25%": 2, "25% but less than 50%": 3,
             "50% but less than 75%": 4, "75% or more": 5, "N/A": 0}
KIND = re.compile(r"\b(Individual|Domestic Entity|Foreign Entity)\b(?!\s*:)")  # case-sensitive: labels are lower-case
MONTH = re.compile(r"\b(0[1-9]|1[0-2])/(\d{4})\b")
NOISE = re.compile(r"FINRA\. All rights reserved|www\.finra\.org/brokercheck|^\s*User Guidance\s*$|^\s*Firm Profile\s*$"
                   r"|\(continued\)|^\s*\d{1,3}\s*$")
ENTITY_WORD = re.compile(r"\b(LLC|L\.?L\.?C|INC|CORP|CORPORATION|COMPANY|TRUST|HOLDINGS?|L\.?P\.?|LTD|GROUP|PARTNERS|"
                         r"CAPITAL|FUND|FOUNDATION|ESTATE|PTE)\b", re.I)

# Area codes for the markets this lane cares about. A firm line outside its HQ state is real
# (the number on Form BD) but flagged: it can be a parent's or the owner's out-of-state line.
AREA = {
    "CA": set("209 213 279 310 323 341 350 369 408 415 424 442 510 530 559 562 619 626 628 650 657 661 669 707 714 "
              "747 760 805 818 820 831 840 858 909 916 925 949 951".split()),
    "NY": set("212 315 329 332 347 363 516 518 585 607 624 631 646 680 716 718 838 845 914 917 929 934".split()),
    "NJ": set("201 551 609 640 732 848 856 862 908 973".split()),
    "CT": set("203 475 860 959".split()),
}


# ---------------------------------------------------------------- fetching (cache-first, polite)

def _get(url: str, name: str, max_age_h: float) -> "tuple[object, bool]":
    """fetch() into this source's cache; returns (path, downloaded_now) so we only pause on live hits."""
    dest = CACHE / SOURCE / name
    fresh = dest.exists() and dest.stat().st_size > 0 and (time.time() - dest.stat().st_mtime) < max_age_h * 3600
    p = fetch(url, SOURCE, name, max_age_h=max_age_h)
    if not fresh:
        time.sleep(PAUSE)
    return p, not fresh


def _json(url: str, name: str, max_age_h: float) -> dict | None:
    """Cached JSON. An API error (HTTP 200 + errorMessage) is never left in the cache."""
    p, _ = _get(url, name, max_age_h)
    try:
        d = json.loads(p.read_text("utf-8", "replace"))
    except ValueError:
        p.unlink(missing_ok=True)
        return None
    if d.get("errorMessage") or d.get("hits") is None:
        p.unlink(missing_ok=True)
        return {"_error": d.get("errorMessage") or "no hits"}
    return d


def _search(st: str) -> tuple[int, list[dict]]:
    out, start, total = [], 0, 0
    while True:
        u = f"{API}/firm?state={st}&filter={FILTER}&nrows=100&start={start}&wt=json"
        d = _json(u, f"search-{st}-{start}.json", 24)
        if d is None or "_error" in d:
            raise RuntimeError(f"BrokerCheck firm search failed for {st}: {(d or {}).get('_error', 'unreadable JSON')} "
                               f"('Search unavailable' is what the API says about an unrecognized filter token)")
        total = int(d["hits"].get("total") or 0)
        hits = d["hits"].get("hits") or []
        out += [h.get("_source", {}) for h in hits]
        start += 100
        if not hits or start >= total:
            return total, out


def _detail(crd: str) -> dict | None:
    d = _json(f"{API}/firm/{crd}?hl=true&nrows=12&start=0&r=25&wt=json", f"detail-{crd}.json", 24 * 7)
    try:
        return json.loads(d["hits"]["hits"][0]["_source"]["content"])
    except Exception:
        return None


def _reps(crd: str) -> int | None:
    """Registered individuals currently at the firm (the individual search's hit total)."""
    d = _json(f"{API}/individual?firm={crd}&filter=active=true&nrows=1&start=0&wt=json", f"reps-{crd}.json", 24 * 7)
    try:
        return int(d["hits"]["total"])
    except Exception:
        return None


def _report(crd: str) -> tuple[list[str], str]:
    """The firm PDF as layout text lines (pdftotext only, never anything else) + its footer year."""
    pdftotext = shutil.which("pdftotext") or r"C:\Program Files\Git\mingw64\bin\pdftotext.exe"
    try:
        pdf, _ = _get(PDF_URL.format(crd=crd), f"firm-{crd}.pdf", 24 * 14)
        txt = pdf.with_suffix(".txt")
        if not txt.exists() or txt.stat().st_mtime < pdf.stat().st_mtime:
            subprocess.run([pdftotext, "-layout", "-enc", "UTF-8", str(pdf), str(txt)], check=True, timeout=90,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        text = txt.read_text("utf-8", "replace")
    except Exception:
        return [], ""
    m = re.search(r"(\d{4}) FINRA\. All rights reserved", text)
    return text.splitlines(), (m.group(1) if m else "")


# ---------------------------------------------------------------- parsing the report

def _owner_blocks(lines: list[str], head: str, stops: tuple[str, ...]) -> list[dict]:
    """Schedule A (direct) or B (indirect) blocks: name, kind, ownership band, start month, raw text."""
    try:
        a = next(i for i, l in enumerate(lines) if l.strip().startswith(head))
    except StopIteration:
        return []
    b = next((i for i in range(a + 1, len(lines)) if lines[i].strip() in stops), len(lines))
    body = [l for l in lines[a + 1:b] if not NOISE.search(l)]
    blocks, cur = [], None
    for l in body:
        if "Legal Name & CRD# (if any):" in l:
            cur = {"name": l.split("(if any):", 1)[1].strip(), "lines": []}
            blocks.append(cur)
        elif cur is not None:
            if not cur["name"] and l.strip():
                cur["name"] = l.strip()
            cur["lines"].append(l)
    out = []
    for blk in blocks:
        t = "\n".join(blk["lines"])
        k, p, m = KIND.search(t), PCT.search(t), MONTH.search(t)
        out.append({"name": blk["name"], "text": t, "kind": k.group(1) if k else "",
                    "pct": p.group(1) if p else "", "level": PCT_LEVEL.get(p.group(1), 0) if p else 0,
                    "since": dt.date(int(m.group(2)), int(m.group(1)), 1) if m else None})
    return out


def _types(lines: list[str]) -> list[str]:
    """Form BD Item 12 'Types of Business', one string per type (wrapped 'Other -' text re-joined)."""
    try:
        a = next(i for i, l in enumerate(lines) if "currently conducts" in l and "type" in l)
        a = next(i for i in range(a + 1, min(a + 6, len(lines))) if lines[i].strip() == "Types of Business")
    except StopIteration:
        return []
    items: list[str] = []
    for l in lines[a + 1:]:
        s = l.strip()
        if not s:
            continue
        if s.startswith(("Other Types of Business", "Firm Operations", "Clearing Arrangements")) or NOISE.search(l):
            break
        if s.startswith(STD_TYPES) or not items:
            items.append(s)
        else:
            items[-1] += " " + s
    return items


def _affiliate_crds(lines: list[str]) -> set[str]:
    text = "\n".join(lines)
    i = text.find("Organization Affiliates")
    return set(re.findall(r"CRD #:\s*(\d{3,8})", text[i:])) if i >= 0 else set()


# ---------------------------------------------------------------- helpers

def _mdy(s: str) -> dt.date | None:
    try:
        m, d, y = (s or "").strip().split("/")
        return dt.date(int(y), int(m), int(d))
    except Exception:
        return None


def _seat(position: str) -> int:
    t = re.sub(r"\b(EXECUTIVE |SENIOR |ASSISTANT )?VICE[- ]PRESIDENT\b", " ", (position or "").upper())
    t = COMPLIANCE.sub(" ", t)
    return next((r for rx, r in RANK if rx.search(t)), 9)


def _nice_title(position: str) -> str:
    s = re.sub(r"\s+", " ", position or "").strip()
    s = re.sub(r"[A-Za-z&']+", lambda m: m.group(0).upper() if m.group(0).upper() in ACRONYM
               else m.group(0).lower() if m.group(0).lower() in ("and", "of", "the") else m.group(0).capitalize(), s)
    return s[:1].upper() + s[1:]


def _name(legal: str) -> str:
    """'PERRY, STEPHEN ROBERT' -> 'Stephen Perry'; 'MEYERS, CHRISTOPHER M JR' -> 'Christopher Meyers Jr'."""
    if "," not in legal:
        return company_name(legal)
    last, rest = legal.split(",", 1)
    parts = rest.replace(",", " ").split()
    suffix = [p for p in parts[1:] if p.upper().strip(".") in ("JR", "SR", "II", "III", "IV")]
    full = person(parts[0] if parts else "", last)
    return " ".join([full, *[s.title() if s.upper() not in ("II", "III", "IV") else s.upper() for s in suffix]])


def _individual(owner: dict, blk: dict | None) -> bool:
    if blk and blk["kind"]:
        return blk["kind"] == "Individual"
    # No PDF block for this person (the report predates them): registered people carry a CRD and are
    # in BrokerCheck scope; entities have neither and carry an entity word.
    return bool(owner.get("crdNumber")) and "," in owner.get("legalName", "") and not ENTITY_WORD.search(owner["legalName"])


def _match(owner: dict, blocks: list[dict]) -> dict | None:
    crd = (owner.get("crdNumber") or "").strip()
    if crd:
        for b in blocks:
            if re.search(rf"(?<!\d){crd}(?!\d)", b["text"] + " " + b["name"]):
                return b
    nk = norm_key(owner.get("legalName", ""))
    for b in blocks:
        bk = norm_key(b["name"])
        if len(bk) >= 6 and len(nk) >= 6 and (nk.startswith(bk) or bk.startswith(nk)):
            return b
    return None


def _known_crds() -> set[str]:
    """CRDs already worked: every bmw CSV, plus other adapters' staged CSVs (the SEC advisers adapter
    keys on the same CRD for dual registrants). READ-ONLY. This adapter's own staged files are skipped,
    or a re-run would dedupe against itself."""
    pats = [r"adviserinfo\.sec\.gov/firm/summary/(\d+)", r"brokercheck\.finra\.org/firm/summary/(\d+)",
            r"firm_(\d+)\.pdf", r"\bCRD[ #:]*(\d{4,8})\b"]
    out: set[str] = set()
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

def run(states: set[str], limit: int = 60, days: int = 730, exec_days: int = 365, reps=(3, 150),
        require_signal: bool = True) -> tuple[list[dict], list[str], list[str]]:
    now = today()
    cutoff, exec_cut = now - dt.timedelta(days=days), now - dt.timedelta(days=exec_days)
    known, known_crd = known_names(), _known_crds()
    f = {k: 0 for k in ("registered", "hq", "small", "phone", "new", "report", "independent", "owned",
                        "dm", "signal", "staffed")}
    seen: set[str] = set()
    rows: list[dict] = []
    for st in sorted(states):
        total, firms = _search(st)
        f["registered"] += total
        for s in firms:
            crd = str(s.get("firm_source_id") or "")
            try:
                addr = json.loads(s.get("firm_address_details") or "{}")
            except ValueError:
                continue
            office = addr.get("officeAddress") or {}
            hq = (office.get("state") or "").upper()
            # state= is the REGISTRATION state; the lead's market is where the firm is headquartered.
            if hq not in states or not crd or crd in seen:
                continue
            seen.add(crd)
            f["hq"] += 1
            name = (s.get("firm_name") or "").strip()
            # Boutiques only: >5 branches is a national / independent-contractor network; captive names out.
            if (s.get("firm_branches_count") or 0) > MAX_BRANCHES or CAPTIVE_NAME.search(name):
                continue
            f["small"] += 1
            ph = phone10(addr.get("businessPhoneNumber", ""))
            if not ph or is_toll_free(ph):
                continue
            f["phone"] += 1
            # Already in the pipeline / a prior bmw or advisers CSV, under its name, a former name, or its CRD.
            names = {norm_key(name), *(norm_key(n) for n in (s.get("firm_other_names") or []))}
            if crd in known_crd or any(n and n in known for n in names):
                continue
            f["new"] += 1

            c = _detail(crd)
            if not c:
                continue
            b = c.get("basicInformation") or {}
            # FINRA's own size class: Medium/Large firms (150+ registered reps) are not the ICP.
            if (b.get("firmSize") or "Small") != "Small":
                continue
            live_ph = phone10((c.get("firmAddressDetails") or {}).get("businessPhoneNumber", ""))
            if live_ph and not is_toll_free(live_ph):
                ph = live_ph
            lines, report_year = _report(crd)
            if not lines:
                continue  # no readable report = no way to check ownership or business type
            f["report"] += 1

            # Captive / wholesale / infrastructure BDs (see CAPTIVE_TYPES and TRADING_ONLY).
            types = _types(lines)
            joined = " ".join(lines)
            if (any(CAPTIVE_TYPES.search(t) for t in types)
                    or "This firm does hold or maintain funds or securities or provide clearing services" in joined
                    or (types and all(TRADING_ONLY.search(t) for t in types))):
                continue
            # An affiliated firm (e.g. the owner's RIA) already worked = the same owner and usually the same line.
            if _affiliate_crds(lines) & known_crd:
                continue
            f["independent"] += 1

            direct = _owner_blocks(lines, "Direct Owners and Executive Officers", ("Indirect Owners",))
            indirect = _owner_blocks(lines, "Indirect Owners", ("Firm History",))
            # Ownership chain: an owner-run firm has an INDIVIDUAL at 25%+ (direct or indirect). A chain of
            # only entities is a corporate / fintech / sponsor arm; a 25%+ foreign entity is a foreign group's
            # US desk; 3+ entity layers above the BD is a fund sponsor's structure (Clearlake pattern).
            if not any(x["kind"] == "Individual" and x["level"] >= 3 for x in direct + indirect):
                continue
            if any(x["kind"] == "Foreign Entity" and x["level"] >= 3 for x in direct + indirect):
                continue
            if sum(1 for x in indirect if x["kind"] in ("Domestic Entity", "Foreign Entity")) >= 3:
                continue
            f["owned"] += 1

            # Decision-maker: from the LIVE Schedule A. Owners (25%+, direct or indirect) first, so a
            # fractional CEO/CCO contractor never outranks the founder who owns the firm; then the seat.
            people = []
            for o in c.get("directOwners") or []:
                blk = _match(o, direct)
                if not _individual(o, blk):
                    continue
                pos = o.get("position") or ""
                if "OUTSOURCED" in pos.upper():
                    continue
                ind = [x for x in indirect if _match(o, [x])]
                level = max([blk["level"] if blk else 0, *(x["level"] for x in ind)])
                pct = max([x for x in [blk, *ind] if x and x["pct"]], key=lambda x: x["level"], default={"pct": ""})["pct"]
                people.append({"name": _name(o.get("legalName", "")), "pos": pos, "seat": _seat(pos), "level": level,
                               "pct": pct, "since": blk["since"] if blk else None, "crd": o.get("crdNumber") or ""})
            people.sort(key=lambda p: (0 if p["level"] >= 3 else 1, p["seat"], -p["level"]))
            dm = next((p for p in people if p["seat"] < 9 or p["level"] >= 3), None)
            if not dm:
                continue
            f["dm"] += 1

            # Dated signals, all from the record.
            appr, formed = _mdy(b.get("finraLastApprovalDate", "")), _mdy(b.get("formedDate", ""))
            sigs: list[tuple[int, dt.date, str]] = []
            if appr and appr >= cutoff:
                young = formed and (appr - formed).days <= 3 * 365
                sigs.append((5 if appr >= now - dt.timedelta(days=365) else 4, appr,
                             f"FINRA membership approved {appr:%m/%d/%Y}"
                             + (f" (new broker-dealer, formed {formed:%m/%d/%Y})" if young
                                else f" (entity formed {formed:%m/%d/%Y})" if formed else "")))
            settled = (lambda d: d and d >= exec_cut and (not appr or d > appr + dt.timedelta(days=90)))
            for p in people:  # a new top seat AFTER the firm was already up and running
                if p["seat"] <= 3 and settled(p["since"]):
                    sigs.append((5 if OPS_SEAT.search(p["pos"].upper()) else 4, p["since"],
                                 f"New {_nice_title(p['pos'])} ({p['name']}) since {p['since']:%m/%Y}"))
            months = {z[1] for z in sigs}
            for x in direct + indirect:  # a new 25%+ owner after the firm was up and running
                if x["level"] >= 3 and settled(x["since"]) and x["since"] not in months:
                    months.add(x["since"])  # one restructuring = one signal (entity + its owner share a month)
                    who = _name(x["name"]) if x["kind"] == "Individual" else company_name(x["name"])
                    sigs.append((4, x["since"], f"{who} became a {x['pct']} owner {x['since']:%m/%Y}"))
            sigs.sort(key=lambda z: (-z[0], -z[1].toordinal()))
            if require_signal and not sigs:
                continue
            f["signal"] += 1

            n_reps = _reps(crd)
            # Headcount floor/ceiling on registered people (unknown count is kept, and said so).
            if n_reps is not None and not (reps[0] <= n_reps <= reps[1]):
                continue
            f["staffed"] += 1

            ma = any(MA_IB.search(t) for t in types)
            pp = any(t.startswith("Private placements") for t in types)
            retail = any(RETAIL.search(t) for t in types)
            industry = ("Investment banking / M&A advisory (broker-dealer)" if ma else
                        "Private placements / capital raising (broker-dealer)" if pp else
                        "Independent retail broker-dealer" if retail else "Broker-dealer")
            fit = 5 if ma else 4 if pp or (retail and (n_reps or 0) >= 5) else 3
            city = (office.get("city") or "").strip().title()
            off_area = hq in AREA and ph[:3] not in AREA[hq]
            title = _nice_title(dm["pos"]) or "Owner"
            if dm["level"] >= 3 and dm["seat"] >= 4:
                title += f" (owner, {dm['pct']})"
            others = ", ".join(f"{p['name']} ({_nice_title(p['pos'])})" for p in people if p is not dm and p["seat"] < 9)[:240]
            types_short = "; ".join(re.sub(r"\s+", " ", t)[:110] for t in types)[:360]
            src = SUMMARY.format(crd=crd)
            score, sdate, _ = sigs[0] if sigs else (2, None, "")
            rows.append({
                "company": company_name(name), "industry": industry, "hq_city": city, "hq_state": hq,
                "headcount": "" if n_reps is None else str(n_reps),
                "decision_maker_name": dm["name"], "title": title,
                "phone": ph, "phone_confidence": "main-line",
                "signal": "; ".join(z[2] for z in sigs), "signal_source": src,
                "signal_date": sdate.isoformat() if sdate else "",
                "fit": str(fit), "signal_score": str(score), "reachability": "3",
                "niche": "M&A / IB boutique" if ma else "capital-raising boutique" if pp else "",
                "notes": (f"FINRA broker-dealer, CRD {crd}" + (f" (SEC# 8-{b['bdSECNumber']})" if b.get("bdSECNumber") else "")
                          + (f", {n_reps} registered individuals on BrokerCheck (floor for staff; outsourced FINOP/CCO counted)"
                             if n_reps is not None else ", registered headcount unavailable")
                          + f", {s.get('firm_branches_count') or 0} branch(es)."
                          + (" Also an investment adviser (dual registrant)." if (b.get("iaScope") or "").upper() == "ACTIVE" else "")
                          + f" Types of business: {types_short or 'n/a'}."
                          + f" DM from Form BD Schedule A: {_nice_title(dm['pos'])}"
                          + (f", owns {dm['pct']}" if dm["level"] >= 3 else "")
                          + (f", in the seat since {dm['since']:%m/%Y}" if dm["since"] else "") + "."
                          + (f" Also on Schedule A: {others}." if others else "")
                          + " Phone = registered business line on Form BD"
                          + (f" (area code {ph[:3]} is outside {hq})" if off_area else "") + "."
                          + (f" Report snapshot {report_year}." if report_year else "") + " Not called yet."),
                "market_tier": market_tier(hq), "gate_status": "shipped", "phone_source_url": src,
            })
    tier = {"focus": 0, "primary": 1, "secondary": 2}
    rows.sort(key=lambda r: (-int(r["signal_score"]), -int(r["fit"]), tier.get(r["market_tier"], 3),
                             r["signal_date"] and -dt.date.fromisoformat(r["signal_date"]).toordinal() or 0, r["company"]))
    st_list = ", ".join(sorted(states))
    funnel = [
        f"{f['registered']:,} active broker-dealers registered in {st_list} (BrokerCheck firm search)",
        f"{f['hq']:,} headquartered in {st_list}; {f['small']:,} with <= {MAX_BRANCHES} branches and no bank/insurer/"
        f"distributor/national-brand name; {f['phone']:,} with a dialable non-toll-free phone",
        f"{f['new']:,} not already in the pipeline, a bmw CSV or the advisers output (by name, former name or CRD)",
        f"{f['report']:,} FINRA 'Small' with a readable BrokerCheck report; {f['independent']:,} after dropping captive, "
        f"wholesale, clearing, fund-distributor and trading-only firms",
        f"{f['owned']:,} owner-run (an individual owns 25%+; no foreign parent; < 3 entity layers above the BD)",
        f"{f['dm']:,} with a named principal on Schedule A; {f['signal']:,} with a dated signal "
        f"(FINRA approval in {days} days, or a new top seat / 25%+ owner in {exec_days} days)"
        if require_signal else f"{f['dm']:,} with a named principal on Schedule A ({f['signal']:,} kept; signal not required)",
        f"{f['staffed']:,} with {reps[0]}-{reps[1]} registered individuals (or count unavailable); "
        f"{min(len(rows), limit) if limit else len(rows)} returned",
    ]
    srcs = ["FINRA BrokerCheck firm search (api.brokercheck.finra.org/search/firm)",
            "BrokerCheck firm detail JSON (Form BD Schedule A, live)",
            "BrokerCheck firm report PDF (files.brokercheck.finra.org: start dates, Schedule B, Types of Business)",
            "BrokerCheck individual search (registered headcount)"]
    return (rows[:limit] if limit else rows), funnel, srcs
