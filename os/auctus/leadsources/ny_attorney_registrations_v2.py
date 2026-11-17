"""NYS Attorney Registrations, v2: independent law firms sized office by office, a derived
decision-maker, the phone the court system holds for that attorney, and (from the second run
on) a DATED headcount-growth signal.

Source: the NY Unified Court System's attorney registration database, published on
data.ny.gov as "NYS Attorney Registrations" (eqw2-r5nb, Socrata, free, no key, replaced in
full every day). Every attorney admitted in New York registers every two years. Each record
has the attorney's name, office name (company_name), business address, business phone,
year admitted to the NY bar and status. The dataset says it is the part of the database that
is public under 22 NYCRR 118.

What it gives: law firms, an explicit ICP segment, SIZED by counting the active registered
attorneys at each firm + office. It also gives a NAMED attorney and the business phone that
attorney registered, with no website scraping. Coverage is anyone admitted in NY. That covers
NY offices fully. NJ, CT and CA offices are covered only partly, because only their
NY-admitted attorneys appear, so outside NY the count is a floor.

What it does NOT give, and how each gap is handled:
- No role or partner field. The decision-maker is DERIVED. It is an attorney whose name is in
  the firm name (title "Attorney (name partner by firm-name match)"), else, in NY only, the
  senior-most NY admit at the office. Never "Managing Partner". Outside NY, the earliest NY
  admit is not a seniority proxy: lawyers there are often admitted in NY late, or as juniors.
  So a non-NY office ships only with a name match.
- No per-row date. Socrata's :created_at/:updated_at are the time of the daily full replace,
  identical on all 435k rows (checked 2026-11-17). The only dated field is year_admitted, a
  YEAR. So there are two signals:
  (a) Recent admits at a small office (year only). signal_date stays blank.
  (b) Office headcount growth between two of this adapter's own dated pulls. Each run saves
      the per-office counts for each state, keyed by the dataset's rowsUpdatedAt date, under
      %LOCALAPPDATA% (outside the repo). A later run (21+ days on, inside `days`) compares
      against the oldest snapshot in that window. Both counts come from the source, so the
      signal is dated with the newer pull's date, the same method sec_advisers uses for its
      monthly rosters. Snapshots carry a counting-method tag (METHOD), and only same-method
      snapshots are compared, so a change in how offices are counted can never read as
      hiring. The first run only seeds the snapshot and says so in the funnel.
- The phone is the attorney's registered business number. At a small firm that is usually
  the firm's main line. At a larger office it is often a direct dial. It is always labeled
  main-line. The notes say whether other attorneys at the office registered the same number
  (then it is the switchboard) and give the office's shared line when it differs.
- Registration is biennial, so a record can be up to two years stale. The notes quote the
  DM's status and next registration month.

How v2 differs from ny_attorney_registrations.py (built 2026-11-16, left untouched):
1. Active = 'Currently registered' + 'Due to reregister within 30 days of birthday'. The
   second status is about 14% of active attorneys. They are not delinquent or suspended, but
   the court leaves the status in place after the window closes: on 2026-11-17 about a quarter
   of them were 2+ months past their registration month. v1 counted only the first status,
   which undercounts every office and can drop the senior partner from the roster. A DM whose
   registration is 2+ months overdue is flagged in the notes.
2. The dated snapshot-diff growth signal described above.
3. The phone is read structurally: the office's shared line versus the DM's own number.
   One-off spellings are kept too ('MILLER MAYER,  LLP' with two spaces is one of that firm's
   nine attorneys). v1 grouped with HAVING n >= 2, which dropped them before the merge.
4. More false firms are caught: US arms of international firms ("... US LLP"), one-word
   spellings ("BakerHostetler") merged with spaced ones for the firm-wide cap, legal
   recruiters, and captive insurer staff-counsel offices. A captive office rarely says so in
   its own name ("LAW OFFICES OF KEVIN P. WESTERMAN"), but one of its attorneys usually
   registered the full name somewhere ("NATIONWIDE TRIAL DIVISION - LAW OFFICES OF KEVIN P.
   WESTERMAN"). One query collects those self-identified names, and every office whose name
   appears inside one is dropped.

Why the filters exist: the registry covers every NY-admitted lawyer, so most "offices" in it
are not buyers. They include in-house legal departments of corporates and funds, government
at every level (DAs, courts, agencies), nonprofits and legal-services groups, law schools,
and branch offices of national firms. A 12-lawyer NY office of a 900-lawyer firm looks small
by office count, so the firm-wide cap and the state spread exist for those. Each regex below
says what it drops.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import time
import urllib.parse
from collections import Counter, defaultdict

from common import (CACHE, company_name, fetch, is_toll_free, known_names, market_tier,
                    norm_key, person, phone10, today)

API = "https://data.ny.gov/resource/eqw2-r5nb.json"
META = "https://data.ny.gov/api/views/eqw2-r5nb.json"
PAGE = "https://data.ny.gov/Transparency/NYS-Attorney-Registrations/eqw2-r5nb"
SOURCE = "ny-attorney-registrations-v2"
SNAP = CACHE / SOURCE / "snapshots"

# Both statuses are attorneys in good standing; delinquent, suspended, retired, resigned and
# deceased registrations never count toward a size or a DM.
ACTIVE = ("Currently registered", "Due to reregister within 30 days of birthday")
LIVE = "status in (" + ",".join("'" + s + "'" for s in ACTIVE) + ")"

# Office size, in active registered attorneys at one firm + city.
# NY: the count IS the office's attorney headcount; 5-40 lawyers is roughly 10-120 staff (the ICP).
# NJ/CT: commuter-belt firms are heavily NY-admitted (often half the bench or more), so 3 NY admits
#   already means a real office and 25 already means a 40-60 lawyer one.
# Elsewhere (CA...): NY admits are a small minority, so 2 already means a multi-lawyer office and
#   9+ means a large one (Keker Van Nest & Peters SF shows 15 NY admits of ~100 lawyers). Floors.
BANDS = {"NY": (5, 40), "NJ": (3, 25), "CT": (3, 25)}
BAND_OTHER = (2, 8)
# Firm-wide cap across every office, state and spelling. Above ~75 NY-registered attorneys a firm
# is mid/big law with its own ops staff, not an independent firm running on manual operations.
FIRM_CAP = 75
NP_MIN_YEARS = 5     # a surname match with less time at the NY bar may be a relative or a junior
SENIOR_YEARS = 10    # NY-only fallback DM must be at least this senior to be a plausible partner
MIN_GAP_DAYS = 21    # snapshots closer together than this are noise, not hiring

# A law-firm suffix or word. P.C./APC/APLC also cover CA professional corporations; P.A. is NJ/FL.
LAWMARK = re.compile(r"\b(L\.?\s?L\.?\s?P|P\.?\s?L\.?\s?L\.?\s?C|P\.\s?C\.?|PC|A\.?\s?P\.?\s?C|A\.?\s?P\.?\s?L\.?\s?C|P\.\s?A\.|"
                     r"LAW|LAWS|LAWYERS?|ATTORNEYS?|ESQS?|ESQUIRES?|COUNSELORS|LEGAL GROUP|"
                     r"PROFESSIONAL (LAW )?CORPORATION)\b")
# In-house legal departments, captive staff counsel, law schools and law-school clinics.
INHOUSE = re.compile(r"\b(LAW|LEGAL) (DEPARTMENT|DEPT|DIVISION)\b|GENERAL COUNSEL|CORPORATION COUNSEL|STAFF COUNSEL|"
                     r"HOUSE COUNSEL|TRIAL DIVISION|CLIENT LEGAL SERVICES|"
                     r"EMPLOYEES OF|\bCOUNSEL'?S OFFICE|\bIN-?HOUSE\b|"
                     r"\bLAW (SCHOOL|LIBRARY|REVIEW|JOURNAL|CLINIC|CENTER|CENTRE)\b|\b(SCHOOL|COLLEGE|FACULTY) OF LAW\b|"
                     r"\b(BERKELEY|STANFORD|UCLA|USC|UC|HASTINGS|LOYOLA|PEPPERDINE|SOUTHWESTERN|MCGEORGE|SANTA CLARA|"
                     r"CHAPMAN|COLUMBIA|NYU|FORDHAM|CARDOZO|BROOKLYN|ST\.? JOHN'?S|HOFSTRA|PACE|TOURO|ALBANY|SYRACUSE|"
                     r"CORNELL|BUFFALO|CUNY|RUTGERS|SETON HALL|YALE|UCONN|QUINNIPIAC|HARVARD|GEORGETOWN) LAW\b")
# Government at every level: not a buyer of AI-ops consulting.
GOV = re.compile(r"\b(COUNTY|STATE OF|CITY OF|TOWN OF|VILLAGE OF|NYC|NYS|N\.Y\.S|NEW YORK STATE|NEW YORK CITY|DEPARTMENT|"
                 r"DEPT|OFFICE OF THE|AGENCY|AUTHORITY|COMMISSION|BUREAU|ADMINISTRATION|COURTS?|JUDICIA\w*|SUPREME|"
                 r"SURROGATE|TRIBUNAL|UNITED STATES|U\.? ?S\.? (ATTORNEY|DEPARTMENT|GOVERNMENT|ARMY|NAVY|SECURITIES)|"
                 r"FEDERAL|GOVERNMENT|GOVERNOR|SENATE|ASSEMBLY|CONGRESS|COUNCIL|BOARD OF|POLICE|SHERIFF|PUBLIC|"
                 r"DISTRICT ATTORNEY|ATTORNEY GENERAL|PROSECUTOR|SCHOOLS?|UNIVERSITY|COLLEGE|HOSPITAL|MEDICAL CENTER|"
                 r"HEALTH SYSTEM|ARMY|NAVY|MILITARY|UNITED NATIONS|CONSULATE|EMBASSY|MISSION TO|MTA|PORT AUTHORITY)\b")
# Nonprofits and legal-services organizations: grant-funded, not an SMB ops buyer.
NONPROFIT = re.compile(r"\b(LEGAL AID|AID SOCIETY|LEGAL SERVICES|DEFENDERS?|ADVOCATES|ADVOCACY|FOUNDATION|INSTITUTE|SOCIETY|"
                       r"ASSOCIATION|COALITION|CENTERS?|CENTRE|CLINIC|PROJECT|INITIATIVE|ACLU|CIVIL LIBERTIES|NAACP|"
                       r"UNION|CHARITIES|CATHOLIC|ARCHDIOCESE|DIOCESE|CHURCH|COMMUNITY|NEIGHBORHOOD|VOLUNTEERS?|"
                       r"LAWYERS FOR|JUSTICE)\b")
# Words that make a name a corporate, a fund, an accountant or a recruiter whatever else it says.
CORP_HARD = re.compile(r"\b(BANK|BANKS|BANCORP|BANKING|CAPITAL|INVESTMENTS?|INVESTORS|SECURITIES|INSURANCE|ASSURANCE|"
                       r"REINSURANCE|UNDERWRITERS|HOLDINGS|ASSET MANAGEMENT|PHARMA\w*|THERAPEUTICS|BIOSCIENCES?|CPAS?|"
                       r"ACCOUNTANTS?|ACCOUNTING|STAFFING|RECRUIT\w*|SEARCH|PLACEMENT|PLC|GMBH|S\.?A\.?R\.?L)\b"
                       r"|&\s*CO\b|& COMPANY\b")
# Corporate words a law firm almost never uses: dropped unless a law mark is present
# ("Loeb Block & Partners LLP" stays; "Fox Media Group" with an attorney named Fox goes).
CORP_SOFT = re.compile(r"\b(INC|INCORPORATED|CORP|CORPORATION|COMPANY|CO|LTD|LIMITED|GROUP|PARTNERS|MANAGEMENT|ADVISORS|"
                       r"ADVISERS|ADVISORY|FINANCIAL|FINANCE|TRUST|EQUITY|FUNDS?|VENTURES|GLOBAL|INTERNATIONAL|WORLDWIDE|"
                       r"AMERICAS?|USA|TECHNOLOG(Y|IES)|SOFTWARE|DIGITAL|MEDIA|ENTERTAINMENT|STUDIOS|MUSIC|RECORDS|"
                       r"PICTURES|NETWORKS?|COMMUNICATIONS|TELECOM|SYSTEMS|SOLUTIONS|SERVICES|CONSULTING|CONSULTANTS|"
                       r"HEALTH\w*|MEDICAL|HOSPITALITY|HOTELS?|REALTY|PROPERT(Y|IES)|DEVELOPMENT|CONSTRUCTION|RETAIL|"
                       r"BRANDS|FASHION|FOODS?|ENERGY|AVIATION|AIRLINES|MOTORS|INDUSTRIES|MANUFACTURING|LABS?|EXCHANGE|"
                       r"MARKETS|ENTERPRISES?|COLLECTIVE|PRESS|PUBLISHING|TAX)\b")
# US arms of international firms ("Hogan Lovells US LLP", "Clyde & Co US LLP"): a branch of a
# 500+ lawyer platform whose NY count looks small because the rest of the firm is abroad.
FOREIGN_ARM = re.compile(r"(?:\bUS|\bU\.S\.|\(US\)|\bUSA|\bAMERICAS?|\bNORTH AMERICA)\s*,?\s*(?:LLP|L\.L\.P\.|PLLC|LLC|P\.C\.)")
# Global firms whose New York office passes every size test because most of the firm is abroad or
# re-registered under a new name. The first four sat in the 2026-11-17 NY candidate pool and would
# have shipped through the senior-most-admit fallback (Shearman's oldest active registrant: 1958).
KNOWN_INTL = re.compile(r"\b(KENNEDYS|DAC BEACHCROFT|WATSON,? FARLEY|SHEARMAN (&|AND) STERLING|A&O SHEARMAN|"
                        r"HOLMAN FENWICK|HFW|STEPHENSON HARWOOD|HILL DICKINSON|MISHCON|WITHERS ?BERGMAN|"
                        r"BIRD (&|AND) BIRD|TAYLOR WESSING|FIELDFISHER|OSBORNE CLARKE|GOWLING)\b")
# "X & Y" corporates and professional-services LLPs with no corporate word in the name, so a
# same-surname attorney or the LLP suffix would make them look like a law firm.
KNOWN_NONLAW = re.compile(r"\b(JOHNSON & JOHNSON|PROCTER & GAMBLE|MARSH & MCLENNAN|ERNST & YOUNG|BARNES & NOBLE|"
                          r"DUN & BRADSTREET|BLACK & DECKER|BOOZ ALLEN|BROWN BROTHERS HARRIMAN|AT&T|M&T|S&P|"
                          r"MORGAN STANLEY|GOLDMAN SACHS|LAZARD|EVERCORE|MOELIS|PERELLA WEINBERG|JEFFERIES|"
                          r"ACCENTURE|DELOITTE|KPMG|PWC|PRICEWATERHOUSE\w*|GRANT THORNTON|BDO|RSM US|CROWE|BAKER TILLY|"
                          r"COHNREZNICK|MARCUM|EISNERAMPER|CBIZ|MOSS ADAMS|CLIFTONLARSONALLEN|PLANTE MORAN|WITHUM\w*|"
                          r"CITRIN COOPERMAN|MAZARS|FORVIS|ANDERSEN|ALVAREZ & MARSAL|FTI CONSULTING|MCKINSEY|"
                          r"BAIN & COMPANY|BOSTON CONSULTING)\b")
# Firm-name words that are never a surname match (legal words and place words common in firm
# names: "Long Island Law Group" is not a Mr. Long; "Hudson Valley Law" is not a Ms. Hudson).
STOP = set("""LAW LAWS LAWYER LAWYERS ATTORNEY ATTORNEYS OFFICE OFFICES FIRM GROUP LEGAL ASSOCIATES ASSOCIATE
PARTNERS PARTNER AND THE OF AT FOR LLP PLLC PC APC APLC LLC L P C A ESQ ESQS ESQUIRE COUNSEL COUNSELORS JUSTICE
STREET AVENUE PLAZA SQUARE WALL BROAD MAIN CITY NEW YORK LONG ISLAND JERSEY HUDSON VALLEY WESTCHESTER
BROOKLYN MANHATTAN QUEENS BRONX STATEN ATLANTIC PACIFIC UNITED AMERICAN NATIONAL FIRST TRIAL INJURY ACCIDENT
IMMIGRATION FAMILY ESTATE ESTATES TRUSTS ELDER BUSINESS DEFENSE CRIMINAL GLOBAL INTERNATIONAL US USA
CALIFORNIA CONNECTICUT EMPIRE GOLDEN WEST EAST NORTH SOUTH""".split())
# Leading words stripped before comparing firm-name prefixes for the firm-wide cap.
LEAD = re.compile(r"^(the )?(law (offices?|firm|group) of |law offices? |offices? of )")
# A registration that names its office as an insurer's captive staff counsel. Word-bounded, so
# "CRAIG" or "VALERIE" never read as AIG or Erie. Used on the names the CAPTIVE_Q query returns.
CAPTIVE = re.compile(r"STAFF COUNSEL|HOUSE COUNSEL|EMPLOYEES? OF|TRIAL DIVISION|CLIENT LEGAL SERVICES|"
                     r"\b(GEICO|ALLSTATE|STATE FARM|LIBERTY MUTUAL|TRAVELERS|PROGRESSIVE|NATIONWIDE|HARTFORD|"
                     r"CHUBB|ZURICH|AMTRUST|INSURANCE|INS\.? CO)\b")
CAPTIVE_Q = ("(" + " OR ".join(f"upper(company_name) like '%{w}%'" for w in (
    "STAFF COUNSEL", "HOUSE COUNSEL", "EMPLOYEES OF", "EMPLOYEE OF", "TRIAL DIVISION", "CLIENT LEGAL SERVICES"))
    + " OR (upper(company_name) like '%LAW OFFICE%' AND (" + " OR ".join(f"upper(company_name) like '%{w}%'" for w in (
        "INSURANCE", "GEICO", "ALLSTATE", "STATE FARM", "LIBERTY MUTUAL", "TRAVELERS", "PROGRESSIVE",
        "NATIONWIDE", "HARTFORD", "CHUBB", "ZURICH", "AMTRUST", "INS CO", "INS. CO")) + ")))")


# ---------------------------------------------------------------- fetch (untrusted JSON, data only)

def _q(s: str) -> str:
    """SoQL string literal: single quotes doubled, never interpolated raw."""
    return "'" + s.replace("'", "''") + "'"


def _get(params: dict, label: str, max_age_h: float = 24) -> list:
    """One SoQL GET, cached under %LOCALAPPDATA% by URL hash, parsed as JSON only."""
    url = API + "?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    name = f"{label}-{hashlib.sha1(url.encode()).hexdigest()[:16]}.json"
    last: Exception | None = None
    for i in range(3):
        try:
            data = json.loads(fetch(url, SOURCE, name, max_age_h=max_age_h, timeout=180).read_text("utf-8", "replace"))
            break
        except Exception as e:  # transient Socrata timeouts: back off and retry
            last = e
            time.sleep(2 * (i + 1))
    else:
        raise RuntimeError(f"data.ny.gov query failed: {last}")
    if not isinstance(data, list):
        raise RuntimeError(f"data.ny.gov answered with a non-list: {str(data)[:200]}")
    return data


def _get_all(params: dict, label: str, page: int = 50000) -> list:
    out, off = [], 0
    while True:
        chunk = _get({**params, "$limit": page, "$offset": off}, f"{label}-{off}")
        out += chunk
        if len(chunk) < page:
            return out
        off += page


def _data_date() -> dt.date | None:
    """The date the source last replaced its rows (rowsUpdatedAt), from the dataset metadata."""
    try:
        m = json.loads(fetch(META, SOURCE, "meta.json", max_age_h=6).read_text("utf-8", "replace"))
        return dt.datetime.fromtimestamp(int(m["rowsUpdatedAt"]), dt.timezone.utc).date()
    except Exception:
        return None  # undated: no snapshot is written or compared (a guessed date would be fabrication)


# ---------------------------------------------------------------- names and keys

def _fkey(name: str) -> str:
    """Firm key: norm_key plus this registry's spelling variants ('&' vs 'AND', 'P.C.' vs 'PC',
    'LLP (US)', 'ATTORNEYS AT LAW')."""
    k = norm_key(name)
    k = re.sub(r"\b(and|us|usa|ny|nj|p c|l l p|p l l c|l l c|pllc|apc|a p c|aplc|p a|esqs?|attorneys at law|"
               r"a professional (law )?corporation|professional (law )?corporation)\b", " ", k)
    return re.sub(r"\s+", " ", k).strip()


def _city(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^A-Z ]", " ", (s or "").upper())).strip()


def _tok(s: str) -> list[str]:
    return re.findall(r"[A-Z]+", re.sub(r"['’`]", "", (s or "").upper()))


def _pretty(s: str) -> str:
    """Casing fixes after title-casing: McX, and law suffixes common_name() does not upper."""
    s = re.sub(r"\bMc([a-z])", lambda m: "Mc" + m.group(1).upper(), s)
    return re.sub(r"\b(Apc|Aplc|Llp|Pllc|Ip)\b", lambda m: m.group(0).upper(), s)


def _pname(r: dict) -> str:
    first = (r.get("first_name") or "").strip()
    mid = (r.get("middle_name") or "").strip()
    if len(first.rstrip(".")) == 1 and len(mid) > 1:  # "R" + "JAMES" -> "R. James": the name they go by
        first = f"{first.rstrip('.')}. {mid.title() if mid.isupper() else mid}"
    n = person(first, r.get("last_name", ""))
    sfx = (r.get("suffix") or "").strip().upper().rstrip(".")
    if n and sfx:
        n += " " + (sfx if re.fullmatch(r"[IVX]+", sfx) else sfx.title() + ".")
    return _pretty(n)


def _year(r: dict) -> int:
    try:
        return int(float(r.get("year_admitted") or 0)) or 9999
    except ValueError:
        return 9999


def _regno(r: dict) -> int:
    try:
        return int(r.get("registration_number") or 0)
    except ValueError:
        return 0


def _match(ftoks: list[str], first: str, last: str) -> int:
    """2 = first + last name both in the firm name; 1 = the surname is a whole-word run in it; 0 = no."""
    lt = _tok(last)
    if not lt or all(t in STOP for t in lt) or len("".join(lt)) < 2:
        return 0
    f0 = (_tok(first) or [""])[0]
    best = 0
    for i in range(len(ftoks) - len(lt) + 1):
        if ftoks[i:i + len(lt)] != lt:
            continue
        best = 1
        before = ftoks[max(0, i - 2):i]
        # "JASON ELTER" or "JASON J ELTER" (a middle initial between)
        if f0 and (before[-1:] == [f0] or (len(before) == 2 and before[0] == f0 and len(before[1]) == 1)):
            return 2
    return best


class _Firms:
    """Firm-wide NY-registered attorney counts and state spread, merged over spelling variants:
    exact key, the key with spaces removed ('BakerHostetler'), its first two words, and for a
    one-word key its first word ('Cooley' = 'Cooley LLP')."""

    def __init__(self, groups: list[dict]):
        self.n: Counter = Counter()
        self.ns: Counter = Counter()
        for g in groups:
            k = _fkey(g.get("co") or "")
            if not k:
                continue
            n, ns = int(float(g.get("n") or 0)), int(float(g.get("ns") or 0))
            for kk in self._keys(k):
                self.n[kk] += n
                self.ns[kk] = max(self.ns[kk], ns)

    @staticmethod
    def _keys(k: str) -> list[str]:
        w = LEAD.sub("", k).split()
        ks = ["k:" + k, "z:" + k.replace(" ", "")]
        if w:
            ks += ["p:" + " ".join(w[:2]), "f:" + w[0]]
        return ks

    def size(self, k: str) -> tuple[int, int]:
        w = LEAD.sub("", k).split()
        keys = ["k:" + k, "z:" + k.replace(" ", "")]
        if w:
            keys.append("p:" + " ".join(w[:2]))
            if len(w) == 1:
                keys.append("f:" + w[0])
        return max(self.n[x] for x in keys), max(self.ns[x] for x in keys)

    def too_big(self, k: str) -> bool:
        n, ns = self.size(k)
        # Over the cap, or a multi-state platform: outside NY a national firm's office shows only
        # its few NY-admitted lawyers, so spread is the tell. 5+ states, or 4+ with 10+ NY admits.
        return n > FIRM_CAP or ns >= 5 or (ns >= 4 and n >= 10)


def _captives(dd: str) -> list[str]:
    """Self-identified captive staff-counsel names anywhere in the registry, as padded firm keys."""
    rows = _get_all({"$select": "upper(company_name) as co, count(*) as n",
                     "$where": f"{LIVE} AND company_name IS NOT NULL AND {CAPTIVE_Q}",
                     "$group": "co", "$order": "co"}, f"captive-{dd}")
    return [f" {_fkey(r['co'])} " for r in rows if CAPTIVE.search(r.get("co") or "")]


def _is_captive(variants, captives: list[str]) -> bool:
    """True when an office's own name (2+ words once 'Law Offices of' is stripped) sits inside a
    self-identified captive name: 'LAW OFFICES OF JENNIFER S. ADAMS' inside 'PROGRESSIVE INSURANCE -
    HOUSE COUNSEL (LAW OFFICES OF JENNIFER S. ADAMS)'. Errs toward dropping."""
    for v in variants:
        core = LEAD.sub("", _fkey(v))
        if len(core.split()) >= 2 and any(f" {core} " in c for c in captives):
            return True
    return False


def _kind(names: str, has_law: bool) -> str:
    """Why an office is not an independent law firm, or '' if it may be one."""
    if INHOUSE.search(names):
        return "inhouse"
    if GOV.search(names):
        return "gov"
    if NONPROFIT.search(names):
        return "nonprofit"
    if FOREIGN_ARM.search(names) or KNOWN_INTL.search(names):
        return "intl"
    if CORP_HARD.search(names) or KNOWN_NONLAW.search(names) or (CORP_SOFT.search(names) and not has_law):
        return "corporate"
    return ""


# ---------------------------------------------------------------- dated snapshots (derived counts)

# How an office count is made. Two snapshots are compared ONLY when this matches: a change in the
# counting (statuses, spelling merge, office key) would otherwise read as hiring that never happened.
METHOD = "v2.1 active=currently+due; all spellings incl. singletons; key=_fkey|_city"


def _snap_read(p) -> dict:
    try:
        return json.loads(p.read_text("utf-8"))
    except Exception:
        return {}


def _snap_save(st: str, d: dt.date, counts: dict) -> None:
    SNAP.mkdir(parents=True, exist_ok=True)
    p = SNAP / f"offices-{st}-{d.isoformat()}.json"
    if p.exists() and _snap_read(p).get("method") == METHOD:
        return  # one snapshot per source data date and method
    p.write_text(json.dumps({"state": st, "data_date": d.isoformat(), "saved": today().isoformat(),
                             "method": METHOD, "offices": counts}), encoding="utf-8")


def _snap_prior(st: str, d: dt.date, days: int) -> tuple[dt.date | None, dict]:
    """Oldest same-method snapshot for this state that is 21+ days older than d and inside the window."""
    found: list[tuple[dt.date, dict]] = []
    for p in SNAP.glob(f"offices-{st}-*.json"):
        try:
            sd = dt.date.fromisoformat(p.stem[len(f"offices-{st}-"):])
        except ValueError:
            continue
        if d - dt.timedelta(days=days) <= sd <= d - dt.timedelta(days=MIN_GAP_DAYS):
            data = _snap_read(p)
            if data.get("method") == METHOD and isinstance(data.get("offices"), dict):
                found.append((sd, data["offices"]))
    if not found:
        return None, {}
    sd, offices = min(found, key=lambda x: x[0])
    try:
        return sd, {k: int(v) for k, v in offices.items()}
    except (TypeError, ValueError):
        return None, {}


# ---------------------------------------------------------------- run

def run(states: set[str], limit: int = 60, days: int = 365) -> tuple[list[dict], list[str], list[str]]:
    states = {s.strip().upper() for s in states if s and s.strip()}
    if not states:
        return [], ["no states requested"], []
    data_d = _data_date()
    dd = data_d.isoformat() if data_d else "undated"
    recent_year = (today() - dt.timedelta(days=days)).year  # admits in this year or later = recent hiring
    known = known_names()
    in_states = ",".join(_q(s) for s in sorted(states))

    # 1. Firm-wide size and spread across every office and state (merged over spellings).
    firms = _Firms(_get_all({"$select": "upper(company_name) as co, count(*) as n, count(distinct state) as ns",
                             "$where": f"{LIVE} AND company_name IS NOT NULL", "$group": "co",
                             "$having": "n >= 3", "$order": "co"}, f"national-{dd}"))
    captives = _captives(dd)

    # 2. Offices (firm + city) in the requested states. Socrata groups on the exact string, so
    #    spellings are merged here on the firm key and a cleaned city ('Garden City' = 'GARDEN CITY').
    #    No HAVING: a one-off spelling is a group of 1 ('MILLER MAYER,  LLP' with two spaces holds one
    #    of that firm's nine attorneys), and dropping it undercounts the office or loses its partner.
    groups = _get_all({"$select": "upper(company_name) as co, upper(city) as ci, state, count(*) as n, "
                                  f"sum(case(year_admitted >= {recent_year}, 1, true, 0)) as nr, "
                                  "count(distinct phone_number) as np",
                       "$where": f"{LIVE} AND company_name IS NOT NULL AND state in ({in_states})",
                       "$group": "co, ci, state", "$order": "co, ci, state"}, f"offices-{dd}")
    offices: dict[tuple, dict] = {}
    for g in groups:
        co = g.get("co") or ""  # kept byte-exact: matched back with upper(company_name) in (...)
        k = _fkey(co)
        if not k:
            continue
        key = (k, _city(g.get("ci", "")), (g.get("state") or "").upper())
        o = offices.setdefault(key, {"n": 0, "nr": 0, "np": 0, "variants": Counter()})
        n = int(float(g.get("n") or 0))
        o["n"] += n
        o["nr"] += int(float(g.get("nr") or 0))
        o["np"] += int(float(g.get("np") or 0))
        o["variants"][co] += n

    # 3. Dated snapshot: save today's counts per state; compare against the oldest usable prior one.
    prior: dict[str, tuple[dt.date | None, dict]] = {}
    if data_d:
        for st in sorted(states):
            _snap_save(st, data_d, {f"{k}|{ci}": o["n"] for (k, ci, s), o in offices.items() if s == st and o["n"] >= 2})
            prior[st] = _snap_prior(st, data_d, days)

    def growth(key) -> tuple[int, int, dt.date] | None:
        k, ci, st = key
        pd, counts = prior.get(st, (None, {}))
        was = counts.get(f"{k}|{ci}")
        now = offices[key]["n"]
        return (was, now, pd) if pd and was and now > was else None

    f: Counter = Counter()
    cands = []
    for key, o in offices.items():
        k, _, st = key
        if o["n"] < 2:
            continue  # a solo office (after merging spellings) is never in any band
        f["offices"] += 1
        lo, hi = BANDS.get(st, BAND_OTHER)
        if not (lo <= o["n"] <= hi):
            continue
        f["band"] += 1
        if firms.too_big(k):
            continue
        f["cap"] += 1
        names = " | ".join(o["variants"])
        has_law = bool(LAWMARK.search(names))
        why = _kind(names, has_law) or ("captive" if _is_captive(o["variants"], captives) else "")
        if why:
            f["x_" + why] += 1
            continue
        f["kind"] += 1
        if any(norm_key(v) in known or _fkey(v) in known for v in o["variants"]):
            continue
        f["new"] += 1
        cands.append((key, o, has_law, growth(key)))

    # Read rosters for the most promising offices first: dated growth, then a recent admit, then a
    # shared switchboard (most attorneys on one number: a small firm, not a direct-dial platform),
    # then the 5-25 lawyer NY sweet spot.
    def pri(c):
        (k, _, st), o, _, gr = c
        shared = o["n"] >= 3 and o["np"] * 2 <= o["n"]
        return (gr is None, o["nr"] == 0, not shared, st != "NY", not (5 <= o["n"] <= 25), -o["n"], k)
    cands.sort(key=pri)
    want = limit * 2 if limit else 0  # read past the limit so the final sort has room to choose

    rows: list[dict] = []
    seen: set[str] = set()
    batch: list[tuple] = []

    def shipped() -> int:
        return sum(1 for r in rows if r["gate_status"] == "shipped")

    def flush() -> None:
        variants = sorted({v for _, o, _, _ in batch for v in o["variants"]})
        sts = ",".join(_q(s) for s in sorted({c[0][2] for c in batch}))
        recs = _get_all({"$select": "registration_number, first_name, middle_name, last_name, suffix, company_name, "
                                    "street_1, city, state, zip, phone_number, year_admitted, status, next_registration",
                         "$where": f"{LIVE} AND state in ({sts}) AND upper(company_name) in "
                                   f"({','.join(_q(v) for v in variants)})",
                         "$order": "registration_number"}, f"roster-{dd}")
        by_off: dict[tuple, list] = defaultdict(list)
        for r in recs:
            by_off[(_fkey(r.get("company_name") or ""), _city(r.get("city", "")), (r.get("state") or "").upper())].append(r)
        for key, o, has_law, gr in batch:
            f["read"] += 1
            people = by_off.get(key, [])
            if not people or key[0] in seen:
                continue
            row = _row(key, o, has_law, people, recent_year, firms.size(key[0]), gr, data_d, f)
            if row:
                seen.add(key[0])
                rows.append(row)
        batch.clear()

    size = 0
    for c in cands:
        if want and shipped() >= want:
            break
        batch.append(c)
        size += sum(len(v) + 4 for v in c[1]["variants"])
        if size > 3000 or len(batch) >= 40:
            flush()
            size = 0
    if batch and not (want and shipped() >= want):
        flush()

    # Callable first, then a name-partner DM, then a DATED signal, then signal strength and size fit.
    rows.sort(key=lambda r: (r["gate_status"] != "shipped", r["_dm_rank"], not r["signal_date"],
                             -int(r["signal_score"]), -int(r["fit"]), -int(r["reachability"]), r["company"]))
    for r in rows:
        r.pop("_dm_rank", None)
    out = rows[:limit] if limit else rows

    sts = ", ".join(sorted(states))
    snap_line = []
    for st in sorted(states):
        pd = prior.get(st, (None, {}))[0]
        snap_line.append(f"{st}: vs {pd.isoformat()}" if pd else f"{st}: none yet")
    funnel = [
        f"{f['offices']:,} firm offices in {sts} with 2+ active registered NY attorneys (data as of {dd}; "
        "'Currently registered' + 'Due to reregister'; spelling variants merged)",
        f"{f['band']:,} in the size band (NY {BANDS['NY'][0]}-{BANDS['NY'][1]} attorneys at the office; NJ/CT "
        f"{BANDS['NJ'][0]}-{BANDS['NJ'][1]} and elsewhere {BAND_OTHER[0]}-{BAND_OTHER[1]} NY-admitted attorneys, a floor)",
        f"{f['cap']:,} at firms with no more than {FIRM_CAP} NY-registered attorneys firm-wide and not spread over "
        "4-5+ states (mid/big law, national platforms and their branch offices dropped)",
        f"{f['kind']:,} after dropping {f['x_corporate']:,} corporate/fund/accounting/recruiter, {f['x_gov']:,} government, "
        f"{f['x_nonprofit']:,} nonprofit, {f['x_inhouse']:,} in-house/law-school, {f['x_captive']:,} insurer staff-counsel "
        f"(the firm name is registered elsewhere as an insurer's staff counsel) and {f['x_intl']:,} international-firm offices",
        f"{f['new']:,} not already in the pipeline or a prior bmw CSV",
        f"{f['read']:,} rosters read (dated growth first, then a {recent_year}+ admit, then a shared switchboard, "
        f"then 5-25 lawyer NY offices)" + ("" if not want or f["read"] >= f["new"] else f"; stopped once {want} callable rows were in hand"),
        f"{f['notlaw']:,} dropped as not identifiably a law firm (no law suffix and no attorney named in the firm name); "
        f"{f['nodm']:,} dropped with no credible DM (no name match, and in NY no attorney {SENIOR_YEARS}+ years at the bar)",
        f"{len(rows)} firms built: {f['np']} name-partner DMs, {f['senior']} senior-most-admit DMs (NY only), "
        f"{f['np_recent']} recently admitted surname matches; {f['dm_overdue']} DMs 2+ months past their registration "
        f"month (flagged in notes); {f['ph_own_shared']} on the DM's number that is also the "
        f"office line, {f['ph_own']} on the DM's own number, {f['ph_office']} on the office line, {f['noph']} need a phone",
        f"Signals: {f['sig_growth']} dated office-growth signals (snapshot diff {'; '.join(snap_line)}; a snapshot for "
        f"{dd} was saved for the next run), {f['sig_recent']} with a {recent_year}+ admit (year only)",
        f"{len(out)} returned (callable first, then name-partner DM, then dated signal); "
        f"{sum(1 for r in out if r['gate_status'] == 'shipped')} pass the gate (named DM + dialable phone)",
    ]
    return out, funnel, [f"NYS Attorney Registrations, NY Unified Court System via data.ny.gov (eqw2-r5nb), data as of {dd}"]


def _row(key, o, has_law, people, recent_year, firm, gr, data_d, f) -> dict | None:
    k, _, st = key
    rep = o["variants"].most_common(1)[0][0]
    ftoks = _tok(rep)
    scored = [(_match(ftoks, p.get("first_name", ""), p.get("last_name", "")), p) for p in people]
    # "Jae Lee Law, P.C." is one person's full name. An Eui Chul Lee at that office shares the surname,
    # not the seat, unless the first word is also a surname here ("Parra Klein") or the name is
    # written as two parties ("Mintz & Gold").
    core = [t for t in ftoks if t not in STOP]
    surnames = {t for p in people for t in _tok(p.get("last_name", ""))}
    if len(core) == 2 and core[0] not in surnames and not re.search(r"[&,]|\bAND\b", rep):
        scored = [(m, p) for m, p in scored if m == 2 or _tok(p.get("last_name", "")) != core[1:]]
    partners = sorted([(m, p) for m, p in scored if m], key=lambda mp: (-mp[0], _year(mp[1]), _regno(mp[1])))
    if not partners and not has_law:
        f["notlaw"] += 1  # e.g. a corporate with no corporate word in its name
        return None

    yr = today().year
    full = [p for m, p in partners if m == 2]
    named = [p for m, p in partners if m == 1 and _year(p) <= yr - NP_MIN_YEARS]
    eldest = min(people, key=lambda p: (_year(p), _regno(p)))
    if full or named:
        dm, rank = (full or named)[0], 0
        title = "Attorney (name partner by firm-name match)"
        how = ("the attorney whose first and last name are in the firm name" if full else
               "the most senior attorney at this office whose surname is in the firm name")
        f["np"] += 1
    elif st == "NY" and _year(eldest) <= yr - SENIOR_YEARS:
        dm, rank = eldest, 1
        title = f"Attorney (senior-most NY admit at this office, admitted {_year(dm)})"
        how = "the senior-most NY admit at this office (no attorney with 5+ years at the bar is named in the firm name)"
        f["senior"] += 1
    elif partners:
        dm, rank = partners[0][1], 2
        title = f"Attorney (surname in firm name, NY admit {_year(dm)}; may be a relative or junior)"
        how = (f"an attorney whose surname is in the firm name but who was admitted to the NY bar only in {_year(dm)}, "
               "so possibly a relative or junior rather than the name partner; ask for the principal")
        f["np_recent"] += 1
    else:
        f["nodm"] += 1  # no name match, and NY admission year is no seniority proxy outside NY
        return None
    dm_name = _pname(dm)
    if not dm_name:
        f["nodm"] += 1
        return None

    # Phone: the DM's own registered business number, read against the office's shared line.
    lines = Counter(p for p in (phone10(x.get("phone_number", "")) for x in people) if p and not is_toll_free(p))
    office_line, office_n = (lines.most_common(1)[0] if lines else ("", 0))
    if office_n < 2:
        office_line, office_n = "", 0
    own = phone10(dm.get("phone_number", ""))
    own = "" if is_toll_free(own) else own
    n = len(people)
    if own and own == office_line:
        ph, src, reach = own, dm, "3"
        ph_note = (f"Phone = the number {dm_name} registered with the court system; {office_n} of the {n} attorneys "
                   "here registered the same number, so it is the office's main line (expect a receptionist).")
        f["ph_own_shared"] += 1
    elif own:
        ph, src, reach = own, dm, "4"
        ph_note = (f"Phone = the number {dm_name} registered with the court system; no other attorney here registered "
                   "it, so it may be a direct dial (not confirmed)."
                   + (f" Office line, registered by {office_n} attorneys here: {office_line}." if office_line else ""))
        f["ph_own"] += 1
    elif office_line:
        ph, reach = office_line, "3"
        src = next(x for x in people if phone10(x.get("phone_number", "")) == office_line)
        ph_note = (f"{dm_name}'s own registration has no dialable number. Phone = the line {office_n} attorneys here "
                   "registered (from their records), not the DM's own.")
        f["ph_office"] += 1
    else:
        ph, src, reach = "", None, "1"
        ph_note = "NO PHONE: no dialable number on the DM's registration or shared at this office. Needs bmw/bosch."
        f["noph"] += 1
    if rank >= 1 and reach != "1":
        reach = str(int(reach) - 1)  # a derived senior attorney is a less certain seat than a name partner

    # Signals. Growth is dated (two dated pulls of the source); recent admits are year-only.
    city = Counter(p.get("city", "").strip() for p in people).most_common(1)[0][0]
    # Every spelling and city string that was merged into this office, so the link returns exactly the
    # roster the counts and the signal were made from (one spelling alone returned 8 of 15 at one firm).
    spellings = sorted(o["variants"])
    cities = sorted({(p.get("city") or "").upper() for p in people})
    office_q = API + "?" + urllib.parse.urlencode(
        {"$where": f"{LIVE} AND state={_q(st)} AND upper(company_name) in ({','.join(_q(v) for v in spellings)}) "
                   f"AND upper(city) in ({','.join(_q(c) for c in cities)})"},
        quote_via=urllib.parse.quote)
    sigs, score, sdate = [], 1, ""
    if gr:
        was, now, pd = gr
        sigs.append(f"office grew from {was} to {now} active registered attorneys between the {pd.isoformat()} and "
                    f"{data_d.isoformat()} pulls of the NY attorney registry")
        score, sdate = (4 if now - was >= 2 or now >= was * 1.2 else 3), data_d.isoformat()
        f["sig_growth"] += 1
    recent = [p for p in people if _year(p) != 9999 and _year(p) >= recent_year]
    if recent:
        newest = max(_year(p) for p in recent)
        span = f"{recent_year}" + (f"-{newest}" if newest > recent_year else "")
        # In NY a new NY admission is almost always a new lawyer. Outside NY it can just as well be someone
        # already at the firm adding NY (the same reason admission year is no seniority proxy there).
        sigs.append(f"{len(recent)} of the {n} attorneys at this office admitted to the NY bar in {span} "
                    + ("(likely recent hiring; the registry dates admission by year only)" if st == "NY" else
                       "(year only; outside NY this can also be an attorney already at the firm adding a NY "
                       "admission, so it is not proof of a hire)"))
        score = max(score, 3 if newest >= today().year else 2)
        f["sig_recent"] += 1
    signal = "; ".join(sigs)
    signal = signal[:1].upper() + signal[1:]

    if st == "NY":
        fit = "5" if n <= 25 else "4"
        headcount = f"{n} attorneys"
        size_note = f"{n} active registered attorneys at this office"
    else:
        # A floor either way, but a far better one in the NJ/CT commuter belt than in CA (see BANDS).
        fit = "4" if st in BANDS else "3"
        headcount = f"{n}+ attorneys"
        size_note = (f"{n} active NY-admitted attorneys at this {st} office (a floor: attorneys admitted only in "
                     f"{st} are not in this registry)")
    firm_n, firm_states = firm
    n_ph = len({phone10(x.get("phone_number", "")) for x in people} - {""})
    shared_note = (f" {n} attorneys here share {n_ph} phone number{'s' if n_ph != 1 else ''} (a central line, typical "
                   "of a small firm)." if n_ph and n_ph * 2 <= n else "")
    addr = ", ".join(re.sub(r"\s+", " ", x) for x in (
        (dm.get("street_1") or "").strip().title(), (dm.get("city") or "").strip().title(),
        f"{(dm.get('state') or '').strip()} {(dm.get('zip') or '').strip()}".strip()) if x)
    status = (dm.get("status") or "").strip()
    # 'Due to reregister' stays on the record after the window closes. 2+ months past the registration
    # month means the DM has not re-filed: still not delinquent, but a weaker sign they are still there.
    overdue = ""
    if status.startswith("Due") and data_d:
        try:
            nd = dt.datetime.strptime((dm.get("next_registration") or "").strip(), "%b %Y").date()
            if (data_d.year - nd.year) * 12 + data_d.month - nd.month >= 2:
                overdue = (f" That registration month has passed and {dm_name} has not re-filed yet "
                           "(not delinquent), so confirm they still practice there.")
                f["dm_overdue"] += 1
        except ValueError:
            pass
    variants = list(o["variants"])
    notes = (f"NY attorney registration data (data.ny.gov eqw2-r5nb, data as of {data_d.isoformat() if data_d else 'n/a'}): "
             f"{size_note}; at least {max(firm_n, n)} NY-registered firm-wide"
             + (f" across {firm_states} states" if firm_states > 1 else "") + "."
             + shared_note
             + f" DM = {how}: {dm_name}, admitted {_year(dm) if _year(dm) != 9999 else 'year n/a'}, registration "
             f"#{dm.get('registration_number', '')}, status '{status}', next registration due "
             f"{dm.get('next_registration') or 'n/a'}.{overdue} Registered business address: {addr or 'n/a'}. "
             "The registry has no role field: partner status is inferred from the firm name, not stated. "
             + ph_note + " Registrations are re-filed every two years, so confirm the DM is still there. "
             + (f"Name variants merged: {'; '.join(variants[:3])}. " if len(variants) > 1 else "")
             + "Not called yet.")
    return {
        "_dm_rank": rank,
        "company": _pretty(company_name(rep)), "industry": "Law firm",
        "hq_city": city.title(), "hq_state": st, "headcount": headcount,
        "decision_maker_name": dm_name, "title": title,
        "phone": ph, "phone_confidence": "main-line" if ph else "",
        "signal": signal, "signal_source": office_q if signal else PAGE, "signal_date": sdate,
        "fit": fit, "signal_score": str(score), "reachability": reach,
        "notes": notes, "market_tier": market_tier(st),
        "gate_status": "shipped" if ph else "needs-phone",
        "phone_source_url": f"{API}?registration_number={src.get('registration_number', '')}" if src else "",
    }
