"""NYS Attorney Registrations: independent law firms, a named attorney and a phone.

Source: the NY Unified Court System's attorney registration database, published
on data.ny.gov as "NYS Attorney Registrations" (eqw2-r5nb, Socrata, no key,
refreshed daily). Every attorney admitted in New York must re-register every two
years, and each record carries the attorney's name, firm (company_name), office
address, a phone number the attorney registered, the year admitted to the NY bar,
and status. That is public information under 22 NYCRR 118.

What it gives: law firms (an explicit ICP segment) SIZED by counting the
currently registered attorneys at each firm + office, a NAMED attorney, and that
attorney's own registered phone, with no website scraping. Coverage is anyone
admitted in NY, so it reaches NY firms fully and NJ/CT/CA firms partially (only
their NY-admitted attorneys appear; outside NY the count is a lower bound).

What it does NOT give, and how each gap is handled honestly:
- No role or partner field. The decision-maker is DERIVED: an attorney whose last
  name appears in the firm name (a name partner), else the senior-most NY admit
  at that office. The title says exactly which ("Attorney (name partner by
  firm-name match)"), never "Managing Partner".
- No firm-level date. The only dated field is year_admitted, a YEAR. A small firm
  with a recent admit is hiring (a weak signal), so the signal says so and quotes
  the year; signal_date stays blank because the source carries no month or day.
- The phone is whatever that attorney registered: often a direct dial, sometimes
  the firm switchboard or a cell. It is labeled main-line, and the notes say
  whether other attorneys at the office registered the same number.
- Registration is biennial, so a record can be up to two years stale; the notes
  quote the attorney's next registration month from the record.

Why the filters exist: the registry covers every NY-admitted lawyer, so most
"firms" in it are not buyers: in-house legal departments (Apple, Societe
Generale), government (DA, Corporation Counsel, courts, agencies), nonprofits
(Legal Aid, defenders), and branch offices of national firms (a 13-attorney NY
office of a 500-lawyer firm looks small by office count). Each filter below says
what it drops.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import urllib.parse
from collections import Counter, defaultdict

from common import (company_name, fetch, is_toll_free, known_names, market_tier,
                    norm_key, person, phone10, today)

API = "https://data.ny.gov/resource/eqw2-r5nb.json"
PAGE = "https://data.ny.gov/Transparency/NYS-Attorney-Registrations/eqw2-r5nb"
SOURCE = "ny-attorney-registrations"
LIVE = "status='Currently registered'"  # retired, delinquent and deceased registrations never count

# Office size bands, counted in currently registered attorneys at one firm + city.
# In NY the count is the office's real attorney headcount: 5-40 lawyers is roughly
# 10-120 staff, the ICP. Outside NY only NY-admitted attorneys appear, so 2+ already
# means a multi-lawyer office and the count is a floor, not a size.
BAND_NY = (5, 40)
BAND_OUT = (2, 40)
# Firm-wide cap across every office and spelling variant in the registry. Above ~75
# NY-registered attorneys a firm is mid/big law (a regional or national platform with
# its own ops staff), not an independent firm with manual operations.
FIRM_CAP = 75
# With no name partner, the fallback DM (senior-most admit at the office) must have at least
# this many years at the bar to be a plausible partner rather than a senior associate.
SENIOR_YEARS = 10

# A real law-firm suffix or word. "P.C." alone also covers CA professional corporations.
LAWMARK = re.compile(r"\b(L\.?\s?L\.?\s?P|P\.?\s?L\.?\s?L\.?\s?C|P\.?\s?C|A\.?\s?P\.?\s?C|A\.?\s?P\.?\s?L\.?\s?C|LAW|LAWS|"
                     r"LAWYERS?|ATTORNEYS?|ESQS?|ESQUIRES?|PROFESSIONAL (LAW )?CORPORATION)\b")
# In-house legal departments, staff-counsel offices of insurers, and law schools: they
# carry a law word but are a department of a corporate or a university.
INHOUSE = re.compile(r"\b(LAW|LEGAL) (DEPARTMENT|DEPT|DIVISION)\b|GENERAL COUNSEL|CORPORATION COUNSEL|STAFF COUNSEL|"
                     r"\bCOUNSEL'?S OFFICE|\bLAW (SCHOOL|LIBRARY|REVIEW|JOURNAL|CLINIC|CENTER|CENTRE)\b|"
                     r"\b(SCHOOL|COLLEGE|FACULTY) OF LAW\b|\bIN-?HOUSE\b|"
                     # law schools that brand as "<School> Law" ("Berkeley Law" is UC Berkeley, not a firm)
                     r"\b(BERKELEY|STANFORD|UCLA|USC|UC|LOYOLA|COLUMBIA|FORDHAM|CARDOZO|HOFSTRA|PACE|TOURO|ALBANY|"
                     r"SYRACUSE|CORNELL|NYU|HARVARD|YALE|GEORGETOWN|RUTGERS|SETON HALL|ST\.? JOHN'?S|BROOKLYN|CUNY|"
                     r"BUFFALO|HASTINGS|PEPPERDINE|SOUTHWESTERN|MCGEORGE|SANTA CLARA|CHAPMAN|WHITTIER|QUINNIPIAC|"
                     r"UCONN|NEW YORK LAW SCHOOL|STETSON|TULANE|DUKE|PENN|EMORY|VANDERBILT|BOSTON) LAW\b")
# Government at every level: not a buyer of AI ops consulting from Auctus.
GOV = re.compile(r"\b(COUNTY|STATE OF|CITY OF|TOWN OF|VILLAGE OF|NYC|NYS|N\.Y\.S|NEW YORK STATE|NEW YORK CITY|DEPARTMENT|"
                 r"DEPT|OFFICE OF|AGENCY|AUTHORITY|COMMISSION|BUREAU|ADMINISTRATION|COURTS?|JUDICIA\w*|SUPREME|SURROGATE|"
                 r"TRIBUNAL|UNITED STATES|U\.? ?S\.? (ATTORNEY|DEPARTMENT|GOVERNMENT|ARMY|NAVY|AIR FORCE|SECURITIES)|FEDERAL|"
                 r"GOVERNMENT|GOVERNOR|SENATE|ASSEMBLY|CONGRESS|COUNCIL|BOARD OF|POLICE|SHERIFF|PUBLIC|DISTRICT ATTORNEY|"
                 r"ATTORNEY GENERAL|PROSECUTOR|SCHOOLS?|UNIVERSITY|COLLEGE|HOSPITAL|MEDICAL CENTER|HEALTH SYSTEM|ARMY|NAVY|"
                 r"MILITARY|UNITED NATIONS|CONSULATE|EMBASSY|MISSION TO|MTA|PORT AUTHORITY)\b")
# Nonprofits and legal-services organizations: grant-funded, not an SMB ops buyer.
NONPROFIT = re.compile(r"\b(LEGAL AID|AID SOCIETY|LEGAL SERVICES|DEFENDERS?|ADVOCATES|ADVOCACY|FOUNDATION|INSTITUTE|SOCIETY|"
                       r"ASSOCIATION|COALITION|CENTERS?|CENTRE|CLINIC|PROJECT|INITIATIVE|ACLU|CIVIL LIBERTIES|NAACP|"
                       r"EARTHJUSTICE|UNION|CHARITIES|CATHOLIC|ARCHDIOCESE|DIOCESE|CHURCH|COMMUNITY|NEIGHBORHOOD|"
                       r"VOLUNTEERS?|LAWYERS FOR|FAMILY LEGAL CARE|JUSTICE)\b")
# Words that make a name a corporate or a financial firm whatever else it says: dropped always.
CORP_HARD = re.compile(r"\b(BANK|BANKS|BANCORP|BANKING|CAPITAL|INVESTMENTS?|INVESTORS|SECURITIES|INSURANCE|ASSURANCE|"
                       r"REINSURANCE|UNDERWRITERS|HOLDINGS|ASSET MANAGEMENT|PHARMA\w*|THERAPEUTICS|BIOSCIENCES?|CPAS?|"
                       r"ACCOUNTANTS?|ACCOUNTING|STAFFING|RECRUIT\w*|PLC|GMBH)\b|&\s*CO\b|& COMPANY\b")
# Corporate words a law firm almost never uses: dropped unless a law suffix is present
# ("Loeb Block & Partners LLP" stays; "Fox Corp" with an attorney named Fox goes).
CORP_SOFT = re.compile(r"\b(INC|INCORPORATED|CORP|CORPORATION|COMPANY|CO|LTD|LIMITED|GROUP|PARTNERS|MANAGEMENT|ADVISORS|"
                       r"ADVISERS|ADVISORY|FINANCIAL|FINANCE|TRUST|EQUITY|FUNDS?|VENTURES|GLOBAL|INTERNATIONAL|WORLDWIDE|"
                       r"AMERICAS?|USA|TECHNOLOG(Y|IES)|SOFTWARE|DIGITAL|MEDIA|ENTERTAINMENT|STUDIOS|MUSIC|RECORDS|"
                       r"PICTURES|NETWORKS?|COMMUNICATIONS|TELECOM|SYSTEMS|SOLUTIONS|SERVICES|CONSULTING|CONSULTANTS|"
                       r"HEALTH\w*|MEDICAL|HOSPITALITY|HOTELS?|REALTY|PROPERT(Y|IES)|DEVELOPMENT|CONSTRUCTION|RETAIL|"
                       r"BRANDS|FASHION|FOODS?|ENERGY|AIRLINES|MOTORS|INDUSTRIES|MANUFACTURING|LABS?|EXCHANGE|MARKETS|"
                       r"ENTERPRISES?|TAX)\b")
# "X & Y" corporates whose name carries no corporate word at all, so a same-surname
# attorney could make them look like a name-partner firm.
KNOWN_CORP = re.compile(r"\b(JOHNSON & JOHNSON|PROCTER & GAMBLE|MARSH & MCLENNAN|ERNST & YOUNG|BARNES & NOBLE|"
                        r"DUN & BRADSTREET|BLACK & DECKER|BOOZ ALLEN|BROWN BROTHERS HARRIMAN|AT&T|M&T|S&P|"
                        # consulting and accounting firms organized as LLPs (the LLP would read as a law firm)
                        r"ACCENTURE|DELOITTE|KPMG|PWC|PRICEWATERHOUSE\w*|GRANT THORNTON|BDO|RSM US|CROWE LLP|BAKER TILLY|"
                        r"COHNREZNICK|MARCUM LLP|EISNERAMPER|CBIZ|MOSS ADAMS|CLIFTONLARSONALLEN|PLANTE MORAN|WITHUM\w*|"
                        r"CITRIN COOPERMAN|MAZARS|FORVIS|ANDERSEN TAX|ALVAREZ & MARSAL|FTI CONSULTING|MCKINSEY|BAIN & COMPANY)\b")
# Firm-name words that are never a person's surname match (generic legal words and
# place words common in firm names: "Long Island Law Group" is not a Mr. Long).
STOP_TOK = set("""LAW LAWS LAWYER LAWYERS ATTORNEY ATTORNEYS OFFICE OFFICES FIRM GROUP LEGAL ASSOCIATES ASSOCIATE
PARTNERS PARTNER AND THE OF AT FOR LLP PLLC PC APC APLC LLC L P C A ESQ ESQS ESQUIRE COUNSEL COUNSELORS JUSTICE
STREET PARK AVENUE PLAZA SQUARE WALL BROAD MAIN CITY NEW YORK LONG ISLAND JERSEY HUDSON VALLEY WESTCHESTER
BROOKLYN MANHATTAN QUEENS BRONX STATEN ATLANTIC PACIFIC UNITED AMERICAN NATIONAL FIRST TRIAL INJURY ACCIDENT
IMMIGRATION FAMILY ESTATE ESTATES TRUSTS ELDER BUSINESS DEFENSE CRIMINAL GLOBAL INTERNATIONAL""".split())
# Leading words stripped before comparing firm-name prefixes for the firm-wide cap.
LEAD = re.compile(r"^(the )?(law (offices?|firm|group) of |law offices? |offices? of )")


def _q(s: str) -> str:
    """SoQL string literal: single quotes doubled, never interpolated raw."""
    return "'" + s.replace("'", "''") + "'"


def _soql(params: dict, label: str, max_age_h: float = 24) -> list:
    """One SoQL GET, cached under %LOCALAPPDATA% by URL hash; parsed as JSON data only."""
    url = API + "?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    name = f"{label}-{hashlib.sha1(url.encode()).hexdigest()[:16]}.json"
    data = json.loads(fetch(url, SOURCE, name, max_age_h=max_age_h, timeout=180).read_text("utf-8", "replace"))
    if not isinstance(data, list):
        raise RuntimeError(f"data.ny.gov answered with a non-list: {str(data)[:200]}")
    return data


def _soql_all(params: dict, label: str, page: int = 50000) -> list:
    out, off = [], 0
    while True:
        chunk = _soql({**params, "$limit": page, "$offset": off}, f"{label}-{off}")
        out += chunk
        if len(chunk) < page:
            return out
        off += page


def _fkey(name: str) -> str:
    """Firm key: norm_key plus the spelling variants this registry is full of
    ('& ' vs 'AND', 'P.C.' vs 'PC', 'LLP (US)', 'ATTORNEYS AT LAW')."""
    k = norm_key(name)
    k = re.sub(r"\b(and|us|usa|ny|nj|p c|l l p|p l l c|pllc|apc|a p c|esqs?|attorneys at law|"
               r"a professional (law )?corporation|professional (law )?corporation)\b", " ", k)
    return re.sub(r"\s+", " ", k).strip()


def _city(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^A-Z ]", " ", (s or "").upper())).strip()


def _tok(s: str) -> list[str]:
    return re.findall(r"[A-Z]+", re.sub(r"['’`]", "", (s or "").upper()))


def _name_match(firm_tokens: list[str], first: str, last: str) -> int:
    """2 = first + last name both in the firm name; 1 = last name is a whole-word run in it; 0 = no match."""
    lt = _tok(last)
    if not lt or all(t in STOP_TOK for t in lt) or len("".join(lt)) < 2:
        return 0
    ft0 = (_tok(first) or [""])[0]
    best = 0
    for i in range(len(firm_tokens) - len(lt) + 1):
        if firm_tokens[i:i + len(lt)] != lt:
            continue
        best = max(best, 1)
        before = firm_tokens[max(0, i - 2):i]
        if ft0 and (before[-1:] == [ft0] or (len(before) == 2 and before[0] == ft0 and len(before[1]) == 1)):
            return 2
    return best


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


def _rec_url(reg: str) -> str:
    return f"{API}?registration_number={reg}"


def run(states: set[str], limit: int = 60, days: int = 365) -> tuple[list[dict], list[str], list[str]]:
    states = {s.strip().upper() for s in states if s.strip()}
    recent_year = (today() - dt.timedelta(days=days)).year  # admits in this year or later count as recent hiring
    known = known_names()
    in_states = ",".join(_q(s) for s in sorted(states))

    # 1. Firm-wide size and spread, across every office and state, merged over spelling variants.
    nat = _soql_all({"$select": "upper(company_name) as co, count(*) as n, count(distinct state) as ns",
                     "$where": f"{LIVE} AND company_name IS NOT NULL", "$group": "co", "$having": "n >= 3",
                     "$order": "co"}, "national")
    by_key: Counter = Counter()
    by_prefix: Counter = Counter()
    by_first: Counter = Counter()
    spread: Counter = Counter()  # most states any one spelling of the firm appears in
    for g in nat:
        k, n, ns = _fkey(g.get("co") or ""), int(float(g.get("n") or 0)), int(float(g.get("ns") or 0))
        if not k:
            continue
        by_key[k] += n
        spread[k] = max(spread[k], ns)
        w = LEAD.sub("", k).split()
        if w:
            by_prefix[" ".join(w[:2])] += n
            by_first[w[0]] += n
            spread["p:" + " ".join(w[:2])] = max(spread["p:" + " ".join(w[:2])], ns)
            spread["f:" + w[0]] = max(spread["f:" + w[0]], ns)

    def firm_size(k: str) -> tuple[int, int]:
        """(NY-registered attorneys firm-wide, states the firm appears in)."""
        w = LEAD.sub("", k).split()
        if not w:
            return by_key[k], spread[k]
        # A one-word key ("VEDDER") is a short form of a longer name ("VEDDER PRICE"): compare on its first word.
        one = len(w) == 1
        return (max(by_key[k], by_prefix[" ".join(w[:2])], by_first[w[0]] if one else 0),
                max(spread[k], spread["p:" + " ".join(w[:2])], spread["f:" + w[0]] if one else 0))

    def too_big(k: str) -> bool:
        n, ns = firm_size(k)
        # Over the cap, or a multi-state platform: outside NY a national firm's office shows only its few
        # NY-admitted lawyers (Buchalter SF: 3), so spread is the tell. 4+ states with 10+ NY admits, or 5+ states.
        return n > FIRM_CAP or ns >= 5 or (ns >= 4 and n >= 10)

    # 2. Offices (firm + city) in the requested states. Socrata groups on the exact string, so
    #    pieces are merged here on the firm key and a cleaned city ('Garden City' = 'GARDEN CITY').
    groups = _soql_all({"$select": "upper(company_name) as co, upper(city) as ci, state, count(*) as n, "
                                   "max(year_admitted) as y1",
                        "$where": f"{LIVE} AND company_name IS NOT NULL AND state in ({in_states})",
                        "$group": "co, ci, state", "$having": "n >= 2", "$order": "co, ci, state"}, "offices")
    offices: dict[tuple, dict] = {}
    for g in groups:
        co = g.get("co") or ""  # kept byte-exact: it is matched back with upper(company_name) in (...)
        k = _fkey(co)
        if not k:
            continue
        key = (k, _city(g.get("ci", "")), (g.get("state") or "").upper())
        o = offices.setdefault(key, {"n": 0, "y1": 0, "variants": Counter(), "cities": Counter()})
        n = int(float(g.get("n") or 0))
        o["n"] += n
        o["y1"] = max(o["y1"], int(float(g.get("y1") or 0)))
        o["variants"][co] += n
        o["cities"][(g.get("ci") or "").strip()] += n

    f = Counter()
    cands = []
    for key, o in offices.items():
        k, _, st = key
        f["offices"] += 1
        lo, hi = BAND_NY if st == "NY" else BAND_OUT
        if not (lo <= o["n"] <= hi):
            continue
        f["band"] += 1
        if too_big(k):
            continue
        f["cap"] += 1
        rep = o["variants"].most_common(1)[0][0]
        names = " | ".join(o["variants"])
        has_law = bool(LAWMARK.search(names))
        # Order matters only for the funnel; every one of these drops the office.
        if INHOUSE.search(names) or GOV.search(names) or NONPROFIT.search(names):
            continue
        if CORP_HARD.search(names) or KNOWN_CORP.search(names) or (CORP_SOFT.search(names) and not has_law):
            continue
        f["kind"] += 1
        if any(norm_key(v) in known or _fkey(v) in known for v in o["variants"]):
            continue
        f["new"] += 1
        cands.append((key, o, rep, has_law))

    # Read rosters for the most promising offices first: a recent admit, then a 5-25 lawyer NY office.
    def pri(c):
        (k, _, st), o, _, _ = c
        return (o["y1"] < recent_year, st != "NY", not (5 <= o["n"] <= 25), -o["n"], k)
    cands.sort(key=pri)
    # Read well past the limit so the final sort (name partners first) has room to choose; limit=0 reads all.
    want = (limit * 3) if limit else 0

    rows: list[dict] = []
    seen_firms: set[str] = set()
    batch: list[tuple] = []

    def flush():
        variants = sorted({v for _, o, _, _ in batch for v in o["variants"]})
        recs = _soql_all({"$select": "registration_number, first_name, last_name, company_name, city, state, "
                                     "phone_number, year_admitted, next_registration",
                          "$where": f"{LIVE} AND state in ({in_states}) AND upper(company_name) in "
                                    f"({','.join(_q(v) for v in variants)})",
                          "$order": "registration_number"}, "roster")
        by_off: dict[tuple, list] = defaultdict(list)
        for r in recs:
            by_off[(_fkey(r.get("company_name") or ""), _city(r.get("city", "")), (r.get("state") or "").upper())].append(r)
        for key, o, rep, has_law in batch:
            f["read"] += 1
            people = by_off.get(key, [])
            if not people or key[0] in seen_firms:
                continue
            row = _row(key, o, rep, has_law, people, recent_year, firm_size(key[0])[0], f)
            if row:
                seen_firms.add(key[0])
                rows.append(row)
        batch.clear()

    size = 0
    for c in cands:
        if want and sum(1 for r in rows if r["gate_status"] == "shipped") >= want:
            break
        batch.append(c)
        size += sum(len(v) + 4 for v in c[1]["variants"])
        if size > 3000 or len(batch) >= 40:
            flush()
            size = 0
    if batch and not (want and sum(1 for r in rows if r["gate_status"] == "shipped") >= want):
        flush()

    # Callable first, then a name-partner DM, then the (weak) hiring signal, then size fit.
    rows.sort(key=lambda r: (r["gate_status"] != "shipped", r["_dm_rank"], -int(r["signal_score"]),
                             -int(r["fit"]), -int(r["reachability"]), r["company"]))
    for r in rows:
        r.pop("_dm_rank", None)
    sts = ", ".join(sorted(states))
    funnel = [
        f"{f['offices']:,} firm offices in {sts} with 2+ currently registered NY attorneys (spelling variants merged)",
        f"{f['band']:,} in the size band (NY {BAND_NY[0]}-{BAND_NY[1]} attorneys at the office; elsewhere "
        f"{BAND_OUT[0]}-{BAND_OUT[1]} NY-admitted attorneys, a floor)",
        f"{f['cap']:,} at firms with no more than {FIRM_CAP} NY-registered attorneys firm-wide and in fewer than 4-5 states "
        "(mid/big law, national platforms and their branch offices dropped)",
        f"{f['kind']:,} after dropping government, nonprofits, in-house legal departments and corporates",
        f"{f['new']:,} not already in the pipeline or a prior bmw CSV",
        f"{f['read']:,} rosters read (highest-priority first: a {recent_year}+ admit, then 5-25 lawyer NY offices)"
        + ("" if not want or f['read'] >= f['new'] else f"; stopped once {want} callable rows were in hand"),
        f"{f['notlaw']:,} dropped as not identifiably a law firm (no law suffix and no attorney whose surname is in the name); "
        f"{f['junior']:,} dropped with no name partner and no attorney {SENIOR_YEARS}+ years at the bar to call",
        f"{len(rows)} firms built: {f['np']} with a name-partner DM, {f['senior']} senior-most-admit DM, "
        f"{f['recent_np']} with only a recently admitted surname match; "
        f"{f['ph_own']} on the DM's own registered phone, {f['ph_office']} on the office's shared line, "
        f"{f['noph']} need a phone; {f['sig']} with a {recent_year}+ admit (year-only signal)",
    ]
    out = rows[:limit] if limit else rows
    funnel.append(f"{len(out)} returned (callable first, then name-partner DM, then signal and size fit); "
                  f"{sum(1 for r in out if r['gate_status'] == 'shipped')} pass the gate (named DM + dialable phone)")
    return out, funnel, [f"NYS Attorney Registrations, NY Unified Court System via data.ny.gov (eqw2-r5nb), pulled {today().isoformat()}"]


def _row(key, o, rep, has_law, people, recent_year, firm_n, f) -> dict | None:
    k, _, st = key
    firm_tokens = _tok(rep)
    # Decision-maker: a name partner (surname in the firm name), most senior first; full-name match outranks.
    scored = [(_name_match(firm_tokens, p.get("first_name", ""), p.get("last_name", "")), p) for p in people]
    # "Jae Lee Law, P.C." is one person's full name. An Eui Chul Lee there shares the surname, not the seat,
    # unless "Jae" is itself someone's surname at the office (then it is a two-surname firm, "Parra Klein").
    core = [t for t in firm_tokens if t not in STOP_TOK]
    surnames = {t for p in people for t in _tok(p.get("last_name", ""))}
    if len(core) == 2 and core[0] not in surnames:
        scored = [(m, p) for m, p in scored if m == 2 or _tok(p.get("last_name", "")) != core[1:]]
    partners = sorted([(m, p) for m, p in scored if m], key=lambda mp: (-mp[0], _year(mp[1]), _regno(mp[1])))
    if not partners and not has_law:
        f["notlaw"] += 1  # e.g. an in-house team at a company with no corporate word in its name
        return None
    yr = today().year
    full = [p for m, p in partners if m == 2]
    # A surname match only counts as the name partner with 5+ years at the NY bar: a 2026 admit who shares
    # the firm's name is as likely a relative or a junior as the founder newly admitted in NY.
    named = [p for m, p in partners if m == 1 and _year(p) <= yr - 5]
    eldest = min(people, key=lambda p: (_year(p), _regno(p)))
    if full or named:
        dm = (full or named)[0]
        title = "Attorney (named in the firm name)" if full else "Attorney (name partner by firm-name match)"
        how = "the attorney whose full name is in the firm name" if full else \
            "the most senior attorney here whose surname is in the firm name (name partner by firm-name match)"
        dm_rank = 0
        f["np"] += 1
    elif _year(eldest) <= yr - SENIOR_YEARS:
        dm = eldest
        title = f"Attorney (senior-most NY admit at this office, {_year(dm)})"
        how = ("the senior-most NY admit at this office (no attorney with 5+ years at the bar has a surname in "
               "the firm name)")
        dm_rank = 1
        f["senior"] += 1
    elif partners:
        dm = partners[0][1]
        title = f"Attorney (surname in firm name, NY admit {_year(dm)}; may be a relative or a junior)"
        how = (f"an attorney whose surname is in the firm name but who was admitted to the NY bar only in {_year(dm)}, "
               "so possibly a relative or junior rather than the name partner; ask for the principal")
        dm_rank = 2
        f["recent_np"] += 1
    else:
        # No name partner and the senior-most is under 10 years at the bar (or undated): an associate-level
        # office, or outside NY a branch where only the junior NY admits show. No credible decision-maker.
        f["junior"] += 1
        return None
    dm_name = person(dm.get("first_name", ""), dm.get("last_name", ""))
    if not dm_name:
        return None

    phones = Counter(p for p in (phone10(x.get("phone_number", "")) for x in people) if p and not is_toll_free(p))
    own = phone10(dm.get("phone_number", ""))
    if own and not is_toll_free(own):
        ph, ph_src = own, dm
        shared = phones[own]
        ph_note = (f"Phone = the number {dm_name} registered with the court system; {shared} of the {len(people)} attorneys "
                   "at this office registered the same number, so it is likely the firm's main line." if shared >= 2 else
                   f"Phone = the number {dm_name} registered with the court system; no other attorney at this office "
                   "registered it, so it may be a direct dial or a personal line.")
        reach = "3" if shared >= 2 else "4"
        f["ph_own"] += 1
    else:
        top = phones.most_common(1)
        if top and top[0][1] >= 2:
            ph = top[0][0]
            ph_src = next(x for x in people if phone10(x.get("phone_number", "")) == ph)
            ph_note = (f"{dm_name}'s own registration has no dialable number. Phone = the office line that "
                       f"{top[0][1]} attorneys at this office registered (from their records), not the DM's own.")
            reach = "3"
            f["ph_office"] += 1
        else:
            ph, ph_src, reach = "", None, "1"
            ph_note = "NO PHONE: no dialable number on the DM's registration or shared at this office. Needs bmw/bosch."
            f["noph"] += 1
    if dm_rank >= 1 and reach != "1":
        reach = str(int(reach) - 1)  # a derived senior attorney is a less certain seat than a name partner

    new_admits = [p for p in people if _year(p) != 9999 and _year(p) >= recent_year]
    newest = max((_year(p) for p in new_admits), default=0)
    n = len(people)
    city = Counter(p.get("city", "").strip() for p in people).most_common(1)[0][0] or next(iter(o["cities"]))
    if new_admits:
        f["sig"] += 1
        signal = (f"{len(new_admits)} attorney{'s' if len(new_admits) > 1 else ''} admitted to the NY bar in "
                  f"{recent_year}{'-' + str(newest) if newest > recent_year else ''} registered at this "
                  f"{n}-attorney office (recent hiring; the registry dates admission by year only)")
        sig_score = "3" if newest >= today().year else "2"
    else:
        signal, sig_score = "", "0"
    office_q = API + "?" + urllib.parse.urlencode(
        {"$where": f"{LIVE} AND upper(company_name)={_q(rep)} AND upper(city)={_q(city.upper())}"},
        quote_via=urllib.parse.quote)
    if st == "NY":
        fit = "5" if n <= 25 else "4"
        headcount = f"{n} attorneys"
        size_note = f"{n} currently registered attorneys at this office"
    else:
        fit = "3"
        headcount = f"{n}+ attorneys"
        size_note = (f"{n} currently registered NY-admitted attorneys at this {st} office (a floor: attorneys admitted "
                     f"only in {st} are not in this registry)")
    variants = list(o["variants"])
    notes = (f"NY attorney registration data (data.ny.gov eqw2-r5nb): {size_note}; {firm_n or n} NY-registered "
             f"firm-wide. DM = {how}: {dm_name}, admitted {_year(dm) if _year(dm) != 9999 else 'year n/a'}, "
             f"registration #{dm.get('registration_number', '')}, next registration due {dm.get('next_registration') or 'n/a'}. "
             "The registry has no role field: partner status is inferred from the name, not stated. "
             + ph_note + " Records are re-filed every two years, so confirm the DM is still there. "
             + (f"Name variants merged: {'; '.join(variants[:3])}. " if len(variants) > 1 else "")
             + "Not called yet.")
    return {
        "_dm_rank": dm_rank,
        "company": company_name(rep), "industry": "Law firm",
        "hq_city": city.title(), "hq_state": st, "headcount": headcount,
        "decision_maker_name": dm_name, "title": title,
        "phone": ph, "phone_confidence": "main-line" if ph else "",
        "signal": signal, "signal_source": office_q if signal else PAGE, "signal_date": "",
        "fit": fit, "signal_score": sig_score, "reachability": reach,
        "notes": notes, "market_tier": market_tier(st),
        "gate_status": "shipped" if ph else "needs-phone",
        "phone_source_url": _rec_url(ph_src.get("registration_number", "")) if ph_src else "",
    }
