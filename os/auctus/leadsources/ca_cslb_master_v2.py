"""California CSLB: licensed contractor firms with employees, a named principal and a dated change (v2).

Source: the Contractors State License Board public data portal
(cslb.ca.gov/OnlineServices/DataPortal/ContractorList), two statewide CSV files,
free, no key, plain GET, no session:
  - License Master (fName=MasterLicenseData): license number, business name (and
    the legal name behind a DBA), mailing city/state/county, business phone of
    record, entity type, issue date, status, classifications, workers' comp
    coverage type and carrier.
  - Personnel (fName=PersonnelData): every principal tied to each license (sole
    owner, CEO/President, RMO, officers, LLC members/managers, partners, RMEs),
    with the title and the date each title was associated and disassociated.

A row is built only when all three gate fields come from these two files:
  - DM: a CURRENT owner-level principal on the personnel file (never an RME,
    never a disassociated person, never inferred from the business name).
  - Phone: the license's business phone of record (dialable, not toll-free).
  - Dated signal, one of:
      1. new license: IssueDate in the window (a new contractor business);
      2. ownership change: a company (holding co) newly associated as an LLC
         member/manager, partner or officer of an established license, which is
         usually an acquisition or a roll-up;
      3. new principal: a person first associated with an established license
         in the window as CEO/President, RMO, managing member/manager or partner,
         or a sole-owner license reissued to a successor (a family handover).

What it does NOT give: headcount (workers' comp on file proves employees, not how
many), revenue, email (withheld under B&P Code 27) or a direct dial. The phone is
the license's phone of record. At a small contractor it is often the owner's
cell, but the file does not attribute it to a person, so it ships as main-line.

The download is the hard part. The server (an F5/Volterra edge) cuts every
transfer at 150 s (curl exit 18 / http.client.IncompleteRead) and ignores Range.
Throughput swings between ~150 and ~600 KB/s, and www2.cslb.ca.gov (same files)
measured faster than www on 2026-11-17 (76 MB vs 26 MB in one 150 s window). So:
  - Each file is streamed with retries that alternate hosts (www2 first). A copy
    counts as COMPLETE only when the chunked transfer ended cleanly and the last
    line parses to the full column width. Otherwise the last partial line is cut
    off and the copy with the most rows is kept as a partial.
  - The License Master is in STRING order of license number ("1000002" .. "1164251"
    and then "200000" .. "979352"), so a cut master still holds every 7-digit
    (2015+) license and loses the oldest firms at the tail.
  - The Personnel file is in NUMERIC order, so a cut drops the NEWEST licenses. On
    2026-11-17 a 150 s window reached license #1,124,687 (issued Aug 2024). A
    license past the cut has no named principal in that run and is skipped, never
    guessed, so a partial run ships mostly signals 2 and 3; signal 1 needs a full
    copy. The funnel says which happened.
  Downloads are cached outside the repo under
  %LOCALAPPDATA%/jarvis/leadsources/ca-cslb-master-v2/ and parsed as CSV only.

Filters, and why (each one is counted in the funnel):
  - Mailing address in the requested states, PrimaryStatus CLEAR, not expired. A
    suspended or out-of-state licensee is not an SMB ops buyer to call this week.
  - Workers' comp insurance or a leasing firm/PEO on file means the firm has
    employees. "Exempt" means no employees (a one-person shop), so it is dropped.
    "Self-insured" is only open to large employers, so it is dropped as corporate.
  - Joint ventures are dropped: a JV license is a project vehicle, not a firm.
  - Government, schools, tribal enterprises, nonprofits/volunteer groups,
    utilities, national builders, national trade-service franchises and
    big-box/telecom installers are dropped by name: their operations are set by
    a headquarters, a board or a public budget.
  - A phone listed on 3 or more licenses is dropped: it belongs to a permit
    expediter, a license service or a parent office, not to the firm. A
    distinctive business name that also holds a live license mailed from another
    state is a multi-state operator, so it is dropped too.
  - Corporate size proxies, since the file has no headcount: more than 10 current
    people on one license (CA corporations list every officer), 4+ current RMEs
    (salaried trade qualifiers), or 15+ people ever on the license (decades of
    officer churn, the shape of Archkey, Penhall and Southland Industries).
  - The owner behind the license: a company holding a current seat on the personnel file
    (LLC member/manager, officer, partner) gets the same government/national/franchise/
    nonprofit name tests, plus a PE acquisition-vehicle test (holdco, buyer, acquisition,
    intermediate holdings, rollover blocker). The master file never names these parents
    (Discount Plumbing Rooter = Apex Pacific Region Holdco; Irvine Pacific = Irvine
    Community Development Co), so the name tests alone let them through.
  - RMEs (Responsible Managing Employees) are qualifying employees, not owners, so
    they are never the DM. A person who is a current RMO or LLC member on 3+
    licenses is a hired qualifier, so he is never the DM either.
"""
from __future__ import annotations

import csv
import datetime as dt
import http.client
import json
import re
import threading
import time
import urllib.request
from collections import Counter
from pathlib import Path

import common
from common import UA, company_name, is_toll_free, known_names, market_tier, norm_key, person, phone10, today

SOURCE = "ca-cslb-master"
CACHE_DIR = common.CACHE / "ca-cslb-master-v2"
PORTAL = "https://www.cslb.ca.gov/OnlineServices/DataPortal/ContractorList"
HOSTS = ("www2.cslb.ca.gov", "www.cslb.ca.gov")  # same files; www2 measured faster on 2026-11-17
DL = "https://{host}/OnlineServices/DataPortal/DownLoadFile.ashx?fName={fname}&type=C"
FILES = {  # key -> (portal file name, first bytes a real file starts with; anything else is an error page)
    "master": ("MasterLicenseData", b"LicenseNo,LastUpdate,BusinessName,"),
    "personnel": ("PersonnelData", b"LIC-NO,LastUpdated,REC-TP,"),
}
FRESH_FULL_H = 72   # the portal refreshes about weekly; a complete copy is good for 3 days
FRESH_PART_H = 12   # a partial copy is reused for half a day, then the next run tries again
MIN_ROWS = {"master": 100_000, "personnel": 100_000}  # a "clean" 2 MB response is an error, not the file

# Has employees. "Exempt" = no employees; "Self-Insured" = large employer (CA requires substantial net worth).
WC_EMPLOYER = {"Workers' Compensation Insurance", "Leasing Firm, Temp Agency, etc"}
ENTITY_TYPES = {"Corporation", "Limited Liability", "Partnership", "Sole Owner"}  # JointVenture = project vehicle
# Public bodies, schools, tribal enterprises: not a buyer of AI ops consulting.
GOV = re.compile(r"\b(city of|county of|state of|district|authority|university|college|school|tribe|tribal|"
                 r"rancheria|band of|nation|department|federal|government|regents|housing commission)\b", re.I)
# National builders, utilities/telecom, big-box installers and national trade-service franchises: the
# license is a branch of a corporate or a franchise unit whose ops stack is set by headquarters.
NATIONAL = re.compile(
    r"\b(pacific gas|southern california edison|sempra|san diego gas|comcast|at&t|verizon|t-mobile|charter comm|"
    r"spectrum|cox comm|frontier comm|crown castle|american tower|tesla|sunrun|sunpower|sunnova|vivint|adt\b|brinks|"
    r"home depot|lowe'?s|costco|walmart|target corp|best buy|amazon|google|apple inc|kiewit|granite construction|"
    r"bechtel|fluor|turner construction|skanska|mccarthy building|swinerton|dpr construction|webcor|hensel phelps|"
    r"balfour beatty|jacobs engineering|aecom|siemens|johnson controls|honeywell|carrier corp|trane|otis elevator|"
    r"schindler|kone inc|thyssenkrupp|tk elevator|emcor|comfort systems|quanta|mastec|dycom|rosendin|"
    r"cupertino electric|lennar|kb home|pulte|toll brothers|d\.?\s?r\.? horton|shea homes|tri pointe|taylor morrison|"
    r"brightview|davey tree|asplundh|bartlett tree|terminix|orkin|rollins|servicemaster|servpro|belfor|paul davis|"
    r"roto-?rooter|mr\.? rooter|benjamin franklin plumbing|mister sparky|one hour heating|aire serv|mr\.? electric|"
    r"mr\.? handyman|handyman connection|bath fitter|re-?bath|kitchen tune-?up|window world|renewal by andersen|"
    r"champion windows|power home remodeling|leaf ?filter|west shore home|five star bath|bath planet|budget blinds|"
    r"california closets|closets by design|floor coverings international|empire today|abm industries|cintas|"
    r"aramark|sodexo|cbre|jll|cushman|1-800|puroclean|rainbow restoration|dryer vent wizard|precision garage door|"
    r"overhead door corp|ars rescue rooter|horizon services|frontdoor|safelite|"
    # Corporate parents that shipped on 2026-11-17 because each license looks small (verifier pass): Ambius is a
    # DBA of Rentokil North America; Qcells Electrical = Qcells Service Solutions LLC owned by HES America (Hanwha);
    # Opterra (ENGIE), EFI Global (Sedgwick), Franklin Energy, SCS Engineers, Scenario Cockram (AU), Irvine Pacific
    # (managed by Irvine Community Development Co), Conserve Landcare (Sperber Landscape Companies), Discount
    # Plumbing Rooter (Apex Service Partners), Cabinets 2000 (ACProducts), Veev (Lennar's LEN X), Sukut.
    r"rentokil|ambius|q ?cells|hanwha|hes america|opterra|engie|efi global|franklin energy|"
    r"stearns,? conrad|scs engineers|scenario cockram|irvine company|irvine community development|sperber landscape|"
    r"apex service partners|apex pacific region|acproducts|cabinetworks|len x|sukut|"
    # National home-service franchises (the unit's ops stack is the franchisor's); same evidence run. Brands whose
    # words a local independent could also use ("Five Star Painting & Construction") match only in the franchise
    # unit form "<brand> of <territory>".
    r"glass doctor|five star painting of|mr\.? appliance|grounds guys|window genie|rainbow international|dreammaker|"
    r"miracle method|g-?force parking|garage force|that 1 painter|certapro|fresh coat painters of|"
    r"brothers that just do gutters|generator supercenter|archadeck|concrete craft of|kitchen solvers|bath tune-?up|"
    r"911 restoration|restoration 1|patch boys|men in kilts|precision door service|mosquito joe|lawn doctor|"
    r"weed man|of greater)\b", re.I)
# A private-equity acquisition vehicle holding an ownership seat (APEX PACIFIC REGION HOLDCO LLC, AC IRRIGATION
# BUYER LLC, BCDI AV ACQUISITION INC, BA INTERMEDIATE HOLDINGS 11 LLC, S2S ROLLOVER BLOCKER LLC): the license is
# now a platform add-on whose ops stack is set by the platform, not an independent firm.
PE_VEHICLE = re.compile(r"\b(holdco|hold co|acquisitions?|buyer|intermediate holdings|rollover|blocker|bidco|"
                        r"midco|topco)\b", re.I)
# phone10 accepts any NANP number. Canada, the non-US Caribbean and non-geographic/premium codes are not a
# dialable US line (Katalan Builders Co of Calabasas lists an 819 Quebec number), so they are treated as no phone.
NON_US_NPA = set("""204 226 236 249 250 257 263 289 306 343 354 365 367 368 382 387 403 416 418 428 431 437 438
450 460 468 474 506 514 519 548 579 581 584 587 604 613 639 647 672 683 705 709 742 753 778 780 782 807 819 825
867 873 879 902 905 942 242 246 264 268 284 345 441 473 649 658 664 721 758 767 784 809 829 849 868 869 876
456 500 521 522 523 524 525 526 527 528 529 532 533 535 538 542 543 544 545 546 547 549 566 569 577 588 600
700 710 900""".split())
SHARED_PHONE = 3     # a number on >= 3 licenses is an expediter / license service / parent office
MAX_PRINCIPALS = 10  # more current people (officers, qualifiers, RMEs) than this on one license = a corporate
MAX_RMES = 4         # this many salaried trade qualifiers (RMEs) = a large multi-trade employer
MAX_EVER = 15        # this many people ever on one license (current + departed) = a corporate's officer churn
# Nonprofits, associations and volunteer groups hold contractor licenses too; none is an ops-consulting buyer.
NONPROFIT = re.compile(r"\b(volunteers?|foundation|association|church|ministr(y|ies)|non-?profit|habitat for "
                       r"humanity|society|council|chamber of commerce|community development|ymca|boy scouts|"
                       r"economic development|reuse people)\b", re.I)
HIRED_QUALIFIER = 3  # an RMO/LLC member current on this many licenses is a qualifier for hire

# Personnel titles. Rank 0-1 is the person to call; 2-3 only when nobody ranked higher is on file.
TITLE_RANK = {
    "Sole Owner": 0,
    "Responsible Managing Officer/Chief Executive Officer/President": 0,
    "Chief Executive Officer/President": 0,
    "Responsible Managing Member": 1, "Responsible Managing Manager": 1, "LLC Manager": 1,
    "General Partner": 1, "Qualifying Partner": 1,
    "Responsible Managing Officer": 2, "LLC Member": 2,
    "Officer": 3, "LLC Director": 3,
}
# Never the DM: qualifying employees, the deceased, passive partners, JV member entities.
NOT_DM = {"Responsible Managing Employee", "Deceased", "Continuance Granted", "Limited Partner", "Entity (JV)"}
# A company newly holding one of these seats on an established license = an ownership change.
OWNER_SEATS = {"LLC Member", "LLC Manager", "General Partner", "Officer", "Responsible Managing Member",
               "Responsible Managing Manager", "Chief Executive Officer/President"}

# CSLB license classifications (cslb.ca.gov classification list). D-codes are C-61 limited specialties.
CLASS = {"A": "General Engineering", "B": "General Building", "B2": "Residential Remodeling", "C2": "Insulation",
         "C4": "Boiler/Steam Fitting", "C5": "Framing", "C6": "Cabinet & Finish Carpentry", "C7": "Low Voltage",
         "C8": "Concrete", "C9": "Drywall", "C10": "Electrical", "C11": "Elevator", "C12": "Earthwork & Paving",
         "C13": "Fencing", "C15": "Flooring", "C16": "Fire Protection", "C17": "Glazing", "C20": "HVAC",
         "C21": "Demolition", "C22": "Asbestos Abatement", "C23": "Ornamental Metal", "C27": "Landscaping",
         "C28": "Lock & Security", "C29": "Masonry", "C31": "Traffic Control", "C32": "Parking & Highway",
         "C33": "Painting", "C34": "Pipeline", "C35": "Lathing & Plastering", "C36": "Plumbing",
         "C38": "Refrigeration", "C39": "Roofing", "C42": "Sanitation", "C43": "Sheet Metal", "C45": "Signs",
         "C46": "Solar", "C47": "Manufactured Housing", "C49": "Tree & Palm", "C50": "Reinforcing Steel",
         "C51": "Structural Steel", "C53": "Swimming Pool", "C54": "Tile", "C55": "Water Conditioning",
         "C57": "Well Drilling", "C60": "Welding", "HAZ": "Hazardous Substance Removal", "ASB": "Asbestos cert"}
# Prime or multi-trade work runs the most crews, bids and subs: the heaviest manual ops load.
PRIME = {"A", "B"}


# ---------------------------------------------------------------- download (the server cuts at 150 s)

def _stream(url: str, dest: Path) -> tuple[bool, str]:
    """Stream url to dest. (clean_end, error). The 150 s cut surfaces as IncompleteRead."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/csv,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
            ctype = (r.headers.get("Content-Type") or "").lower()
            if "csv" not in ctype and "excel" not in ctype:
                return False, f"unexpected content type {ctype!r}"
            while True:
                chunk = r.read(1 << 16)
                if not chunk:
                    break
                f.write(chunk)
        return True, ""
    except (http.client.HTTPException, OSError, ValueError) as e:  # IncompleteRead, reset, timeout, URLError
        return False, type(e).__name__


def _inspect(path: Path, head: bytes, clean: bool) -> dict:
    """Validate a download as data. Trims a cut file to its last whole line, then counts rows.

    complete = the transfer ended cleanly AND the file ends on a newline AND its last
    line parses to the header's column count with a numeric license number.
    """
    info = {"ok": False, "complete": False, "rows": 0, "last_lic": 0, "bytes": 0}
    if not path.exists() or path.stat().st_size < len(head):
        return info
    with open(path, "rb") as f:
        if f.read(len(head)) != head:  # an error page or a login wall, not the file
            return info
    trimmed = False
    with open(path, "r+b") as f:  # cut off a partial last line (a cut file ends mid-row)
        f.seek(0, 2)
        size = pos = f.tell()
        while pos > 0:
            step = min(1 << 16, pos)
            pos -= step
            f.seek(pos)
            block = f.read(step)
            k = block.rfind(b"\n")
            if k >= 0:
                end = pos + k + 1
                if end < size:
                    f.truncate(end)
                    trimmed = True
                break
    with open(path, "rb") as f:
        header = f.readline().decode("utf-8", "replace")
        width = len(next(csv.reader([header])))
        rows = 0
        while True:
            block = f.read(1 << 20)
            if not block:
                break
            rows += block.count(b"\n")
        f.seek(max(0, f.tell() - 8192))
        tail = f.read().decode("utf-8", "replace").splitlines()
    last = next(csv.reader([tail[-1]])) if tail else []
    lic = (last[0].strip() if last else "")
    info.update(ok=rows > 0, rows=rows, bytes=path.stat().st_size,
                last_lic=int(lic) if lic.isdigit() else 0, last_lic_str=lic)
    info["complete"] = bool(clean and not trimmed and len(last) == width and lic.isdigit())
    return info


def _meta(p: Path) -> dict | None:
    try:
        return json.loads(p.read_text("utf-8"))
    except Exception:  # noqa: BLE001 - a missing or corrupt sidecar just means "no cache"
        return None


def _download(key: str, attempts: int, refresh: bool) -> dict:
    """Best copy of one portal file -> meta dict with 'path'. Complete beats partial; more rows beat fewer."""
    fname, head = FILES[key]
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    best, mp, tmp = CACHE_DIR / f"{fname}.csv", CACHE_DIR / f"{fname}.meta.json", CACHE_DIR / f"{fname}.download"
    cached = _meta(mp) if best.exists() else None
    if cached and not refresh:
        age_h = (time.time() - cached.get("t", 0)) / 3600
        if age_h < (FRESH_FULL_H if cached.get("complete") else FRESH_PART_H):
            return {**cached, "path": str(best), "cached": True, "tries": []}
    tries: list[dict] = []
    winner: dict | None = None
    for i in range(max(1, attempts)):
        host = HOSTS[i % len(HOSTS)]
        t0 = time.time()
        clean, err = _stream(DL.format(host=host, fname=fname), tmp)
        info = _inspect(tmp, head, clean)
        info.update(host=host, secs=round(time.time() - t0), err=err, t=time.time())
        if info["complete"] and info["rows"] < MIN_ROWS[key]:
            info["complete"] = False  # a short "clean" file is a truncated export, not the statewide list
        tries.append({k: info[k] for k in ("host", "secs", "rows", "last_lic", "complete", "err")})
        if info["ok"] and (winner is None or info["complete"] or info["rows"] > winner["rows"]):
            tmp.replace(CACHE_DIR / f"{fname}.run.csv")
            winner = info
        if info["complete"]:
            break
    tmp.unlink(missing_ok=True)
    run_copy = CACHE_DIR / f"{fname}.run.csv"
    if winner is not None:
        keep_old = (cached and best.exists() and not winner["complete"]
                    and (cached.get("complete") or cached.get("rows", 0) > winner["rows"])
                    and (time.time() - cached.get("t", 0)) / 3600 < 24 * 7)
        if keep_old:  # an older complete (or longer) copy from this week beats a shorter fresh one
            run_copy.unlink(missing_ok=True)
            return {**cached, "path": str(best), "cached": True, "tries": tries}
        run_copy.replace(best)
        meta = {k: winner[k] for k in ("complete", "rows", "last_lic", "last_lic_str", "bytes", "host", "t")}
        mp.write_text(json.dumps(meta), "utf-8")
        return {**meta, "path": str(best), "cached": False, "tries": tries}
    if cached and best.exists():  # every attempt failed: fall back to the last good copy, flagged as cached
        return {**cached, "path": str(best), "cached": True, "tries": tries}
    raise RuntimeError(f"CSLB {fname}: no usable download after {attempts} attempt(s): {tries}")


# ---------------------------------------------------------------- parsing helpers

def _date(s: str) -> dt.date | None:
    try:
        return dt.datetime.strptime((s or "").strip(), "%m/%d/%Y").date()
    except ValueError:
        return None


def _pipes(s: str) -> list[str]:
    return [x.strip() for x in (s or "").split("|")]


def _code(c: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", (c or "").upper())


def _labels(classes: list[str]) -> list[str]:
    out = []
    for c in classes:
        k = _code(c)
        if k.startswith("D") and k[1:].isdigit():
            out.append(f"Limited specialty ({k})")
        elif k in CLASS:
            out.append(f"{CLASS[k]} ({c.strip()})")
        elif k:
            out.append(k)
    return out


def _person_name(raw: str) -> tuple[str, str]:
    """Personnel 'Name' is fixed width: LAST (35) FIRST (15) MIDDLE, with an AKA after '|'. -> (first, last)."""
    s = raw.split("|", 1)[0]
    s = (s[1:] if s.startswith(" ") else s).rstrip()
    if len(s) > 35:
        last, first = s[:35].strip(), s[35:50].strip()
        parts = [p for p in re.split(r"\s{2,}", s.strip()) if p]
        if parts and parts[0] == last:  # the fixed-width read agrees with the padding: trust it
            return first, last
        if len(parts) >= 2:
            return parts[1].split(" ")[0], parts[0]
    return "", s.strip()  # no first name on file: not a named person


TRADE_WORDS = set("""construction constructors builders building general contractor contractors contracting
engineering engineers electric electrical plumbing roofing painting landscape landscaping concrete remodeling
design designs mechanical systems solutions services service enterprises enterprise industries company
heating cooling energy solar pools paving flooring cabinets windows doors glass fence fencing tile masonry
drywall framing steel iron welding demolition grading excavation trucking restoration interiors homes
development developers improvement improvements maintenance installation installations repair repairs
california socal norcal""".split())


def _distinctive(key: str) -> bool:
    """A normalized name with at least one word that is neither generic nor a trade word ("archkey")."""
    return any(len(w) >= 5 and w not in common.GENERIC and w not in TRADE_WORDS for w in key.split())


def _tidy(name: str) -> str:
    """str.title() artifacts on the all-caps register: "Ginno'S" -> "Ginno's", "Dba" -> "DBA"."""
    return re.sub(r"\bDba\b", "DBA", re.sub(r"(\w)'S\b", r"\1's", name))


def _rank(p: dict, seats: Counter) -> int:
    """Lowest TITLE_RANK among the person's current titles; 9 = never the DM."""
    r = min((TITLE_RANK.get(t, 9) for t in p["cur"] if t not in NOT_DM), default=9)
    if r >= 2 and seats[p["seq"]] >= HIRED_QUALIFIER:
        return 9  # an RMO / LLC member on several licenses is a qualifier for hire, not this firm's owner
    return r


def _best_title(p: dict) -> str:
    return min((t for t in p["cur"] if t not in NOT_DM), key=lambda t: TITLE_RANK.get(t, 9))


def _rows(path: Path):
    """(header, rows) with exactly the header's width; a malformed or cut line is skipped."""
    f = open(path, encoding="utf-8", errors="replace", newline="")
    r = csv.reader(f)
    header = [h.strip() for h in next(r)]
    w = len(header)

    def gen():
        with f:
            for row in r:
                if len(row) == w:
                    yield row
    return header, gen()


# ---------------------------------------------------------------- main

def run(states: set[str], limit: int = 60, days: int = 365, attempts: int = 3,
        refresh: bool = False) -> tuple[list[dict], list[str], list[str]]:
    if "CA" not in states:
        return [], ["CSLB: skipped (CA not in --states; CSLB licenses California contractors)"], []
    t0 = today()
    cutoff = t0 - dt.timedelta(days=days)

    # Both files at once: each transfer is cut at 150 s regardless, so running them side by side saves minutes.
    got: dict[str, dict | Exception] = {}

    def _get(key: str, n: int) -> None:
        try:
            got[key] = _download(key, n, refresh)
        except Exception as e:  # noqa: BLE001 - reported below
            got[key] = e

    th = [threading.Thread(target=_get, args=("master", max(1, attempts - 1))),
          threading.Thread(target=_get, args=("personnel", attempts))]
    for t in th:
        t.start()
    for t in th:
        t.join()
    for k in ("master", "personnel"):
        if not isinstance(got.get(k), dict):
            raise RuntimeError(f"CSLB {k} unavailable: {got.get(k)}")
    mm, pm = got["master"], got["personnel"]  # type: ignore[assignment]
    covered_to = 10 ** 9 if pm["complete"] else pm["last_lic"] - 1  # the cut license itself may be half-read

    # ---- License Master: one pass, keep only candidate firms (memory stays flat)
    known = known_names()
    fn: Counter = Counter()
    phones: Counter = Counter()
    bnames: dict[str, set[str]] = {}
    cand: dict[int, dict] = {}
    keep = ("LicenseNo", "BusinessName", "BUS-NAME-2", "FullBusinessName", "City", "State", "County",
            "BusinessType", "IssueDate", "ReissueDate", "Classifications(s)", "WorkersCompCoverageType",
            "WCInsuranceCompany")
    header, rows = _rows(Path(mm["path"]))
    ix = {h: i for i, h in enumerate(header)}
    for row in rows:
        g = lambda k: (row[ix[k]] or "").strip()  # noqa: E731
        lic_s = g("LicenseNo")
        if not lic_s.isdigit():
            continue
        fn["licenses"] += 1
        ph = phone10(g("BusinessPhone"))
        if ph:
            phones[ph] += 1  # counted over every license, before filters, to catch shared numbers
        exp = _date(g("ExpirationDate"))
        if g("PrimaryStatus") != "CLEAR" or (exp and exp < t0):
            continue
        bnames.setdefault(norm_key(g("BusinessName")), set()).add(g("State"))  # live licenses, every state
        if g("State") not in states:
            continue
        fn["active"] += 1
        if g("BusinessType") not in ENTITY_TYPES or g("WorkersCompCoverageType") not in WC_EMPLOYER:
            continue
        fn["employer"] += 1
        names = re.sub(r"\s+", " ", " ".join((g("BusinessName"), g("BUS-NAME-2"), g("FullBusinessName"))))
        if GOV.search(names) or NATIONAL.search(names) or NONPROFIT.search(names):
            continue
        fn["independent"] += 1
        if not ph or is_toll_free(ph) or ph[:3] in NON_US_NPA:
            continue
        fn["phone"] += 1
        if norm_key(g("BusinessName")) in known or (g("BUS-NAME-2") and norm_key(g("BUS-NAME-2")) in known):
            continue
        fn["new"] += 1
        d = {k: g(k) for k in keep}
        d["_phone"] = ph
        cand[int(lic_s)] = d
    for lic in [lic for lic, d in cand.items() if phones[d["_phone"]] >= SHARED_PHONE]:
        cand.pop(lic)
    fn["unshared"] = len(cand)
    # A distinctive business name that also holds a live license mailed from ANOTHER state is a multi-state
    # operator (Archkey Solutions: St. Louis #241506 + San Jose #296728, an acquired family firm). Same-name
    # pairs inside CA are left alone: on 2026-11-17 they were mostly unrelated surname shops ("Ulloa
    # Construction" x4) or a sole owner who incorporated (same phone), not branches.
    for lic in [lic for lic, d in cand.items()
                if len(bnames.get(norm_key(d["BusinessName"]), ())) >= 2 and _distinctive(norm_key(d["BusinessName"]))]:
        cand.pop(lic)
    fn["single"] = len(cand)

    # ---- Personnel: one pass. People on candidate licenses, plus every person's count of current qualifier seats.
    ppl: dict[int, list[dict]] = {}
    seats: Counter = Counter()  # SEQ-NO -> licenses where the person currently holds an RMO / LLC member seat
    header, rows = _rows(Path(pm["path"]))
    ix = {h: i for i, h in enumerate(header)}
    for row in rows:
        lic_s = row[ix["LIC-NO"]].strip()
        if not lic_s.isdigit():
            continue
        titles, assn, dis = _pipes(row[ix["EMP-Titl-CDE"]]), _pipes(row[ix["ASSN-DT"]]), _pipes(row[ix["DIS-ASSN-DT"]])
        cur = [t for i, t in enumerate(titles) if t and not (dis[i] if i < len(dis) else "")]
        seq = row[ix["SEQ-NO"]].strip()
        if any(t in ("Responsible Managing Officer", "LLC Member") for t in cur):
            seats[seq] += 1
        lic = int(lic_s)
        if lic not in cand:
            continue
        dates = [d for d in (_date(a) for a in assn) if d]
        cur_dates = [_date(assn[i]) for i, t in enumerate(titles)
                     if t and i < len(assn) and not (dis[i] if i < len(dis) else "")]
        is_entity = row[ix["Name-TP"]].strip().startswith("Business")
        # Entity names are fixed-width padded ("BA INTERMEDIATE      HOLDINGS 11 LLC"): collapse the padding so the
        # name tests below see "intermediate holdings".
        first, last = (("", re.sub(r"\s+", " ", row[ix["Name"]].split("|")[0]).strip()) if is_entity
                       else _person_name(row[ix["Name"]]))
        ppl.setdefault(lic, []).append({
            "seq": seq, "entity": is_entity, "first": first, "last": last, "cur": cur,
            "first_seen": min(dates) if dates else None,
            "cur_since": max((d for d in cur_dates if d), default=None),
        })

    # ---- One row per candidate with a named current principal AND a dated signal in the window
    stats: Counter = Counter()
    out_rows: list[dict] = []
    for lic, d in cand.items():
        issued = _date(d["IssueDate"])
        if not issued:
            continue
        if lic > covered_to:
            stats["no_dm_cut"] += 1  # personnel past the server's cut: no principal on file this run
            continue
        people = [p for p in ppl.get(lic, []) if p["cur"]]
        humans = [p for p in people if not p["entity"] and p["first"]
                  and any(t not in NOT_DM for t in p["cur"])]
        # Size proxy (the file has no headcount): a CA corporation lists every officer, and each RME is a
        # salaried qualifier for one trade. Southland Industries (#114040, ~16 current people, 8 RMEs) is the
        # shape this drops; a 5-200 person shop carries one or two of each.
        # Officer churn is the other tell: Archkey Solutions (#241506, 21 people on file) and Penhall Company
        # (#568673, 16) carry only 3-4 current officers, like a small shop, but a professionally managed
        # corporate rotates officers and qualifiers through the license for decades.
        n_rme = sum(1 for p in people if "Responsible Managing Employee" in p["cur"])
        n_ever = sum(1 for p in ppl.get(lic, []) if not p["entity"])
        if (sum(1 for p in people if not p["entity"]) > MAX_PRINCIPALS or n_rme >= MAX_RMES
                or n_ever >= MAX_EVER):
            stats["corporate"] += 1
            continue
        # The owner behind the license: a company holding a current seat (LLC member/manager, officer, partner)
        # gets the same name tests as the license itself, plus the PE acquisition-vehicle test. The master file
        # never shows these parents; only the personnel file does.
        if any(GOV.search(p["last"]) or NATIONAL.search(p["last"]) or NONPROFIT.search(p["last"])
               or PE_VEHICLE.search(p["last"]) for p in people if p["entity"]):
            stats["corporate_owner"] += 1
            continue
        rank = lambda p: _rank(p, seats)  # noqa: E731
        best_title = _best_title
        owners = sorted((p for p in humans if rank(p) <= 3),
                        key=lambda p: (rank(p), p["first_seen"] or dt.date.max))
        if not owners:
            stats["no_dm"] += 1
            continue

        # Dated signal: new license > ownership change > new principal. Every date is from the files.
        sig, sig_date, sig_kind, dm = "", None, "", owners[0]
        established = issued < cutoff
        if not established:
            sig_kind, sig_date = "new_license", issued
        else:
            ent = [p for p in people if p["entity"] and p["first_seen"] and p["first_seen"] >= cutoff
                   and any(t in OWNER_SEATS for t in p["cur"])]
            newp = [p for p in owners if p["first_seen"] and p["first_seen"] >= cutoff and rank(p) <= 2]
            if ent:
                e = max(ent, key=lambda p: p["first_seen"])
                sig_kind, sig_date = "owner_entity", e["first_seen"]
                sig_entity = company_name(e["last"])
                sig_seat = next(t for t in e["cur"] if t in OWNER_SEATS)
            elif newp:
                p = max(newp, key=lambda p: p["first_seen"])
                sig_kind, sig_date = "new_principal", p["first_seen"]
                if rank(p) <= 1:
                    dm = p  # the new CEO/managing member is the person to call
                newp_name, newp_title = person(p["first"], p["last"]), best_title(p)
        if not sig_kind:
            stats["no_signal"] += 1
            continue

        cls = [c.strip() for c in d["Classifications(s)"].split("|") if c.strip()]
        lab = _labels(cls)
        company = _tidy(company_name(d["BusinessName"]))
        legal = _tidy(company_name(d["BUS-NAME-2"]))
        bt, wc, carrier = d["BusinessType"], d["WorkersCompCoverageType"], d["WCInsuranceCompany"]
        age = (t0 - sig_date).days
        if sig_kind == "new_license":
            sig = (f"Newly licensed contractor business: CSLB license #{lic} issued {issued.isoformat()} "
                   f"({', '.join(lab[:3]) or 'classes n/a'}), with workers' comp on file, so it already has employees")
            sig_score = 5 if age <= 120 else 4 if age <= 240 else 3
            sig_url = DL.format(host="www.cslb.ca.gov", fname=FILES["master"][0])
        elif sig_kind == "owner_entity":
            sig = (f"Ownership change: {sig_entity} became {sig_seat} of the license on {sig_date.isoformat()} "
                   f"(firm licensed since {issued.year}); a company taking an ownership seat is often an "
                   f"acquisition, a roll-up or a holding-company restructure")
            sig_score = 5 if age <= 180 else 4
            sig_url = DL.format(host="www.cslb.ca.gov", fname=FILES["personnel"][0])
        elif newp_title == "Sole Owner":  # a sole-owner license reissued to a successor (Celie Construction, 1978)
            sig = (f"Ownership succession: {newp_name} became Sole Owner of the license on {sig_date.isoformat()} "
                   f"(firm licensed since {issued.year})")
            sig_score = 4 if age <= 180 else 3
            sig_url = DL.format(host="www.cslb.ca.gov", fname=FILES["personnel"][0])
        else:
            sig = (f"New principal: {newp_name} added as {newp_title} on {sig_date.isoformat()} "
                   f"(firm licensed since {issued.year})")
            sig_score = 4 if (age <= 180 and TITLE_RANK.get(newp_title, 9) <= 1) else 3
            sig_url = DL.format(host="www.cslb.ca.gov", fname=FILES["personnel"][0])
        stats["sig_" + sig_kind] += 1

        fit = 4 if bt in ("Corporation", "Limited Liability") else 3
        if PRIME & {_code(c) for c in cls} or len(cls) >= 3:
            fit += 1  # general building/engineering or multi-trade: crews, bids, subs, change orders
        fit = min(fit, 5 if bt in ("Corporation", "Limited Liability") else 4)
        dm_name, dm_title = person(dm["first"], dm["last"]), best_title(dm)
        since = f", associated {dm['cur_since'].isoformat()}" if dm.get("cur_since") else ""
        others = len(humans) - 1
        stats["shipped"] += 1
        out_rows.append({
            "_date": sig_date,
            "company": company,
            "industry": "Contractor: " + (", ".join(lab[:3]) or "n/a"),
            "hq_city": d["City"].title(), "hq_state": d["State"],
            "decision_maker_name": dm_name, "title": dm_title,
            "phone": d["_phone"], "phone_confidence": "main-line",
            "signal": sig, "signal_source": sig_url, "signal_date": sig_date.isoformat(),
            "fit": str(fit), "signal_score": str(sig_score),
            "reachability": "4" if bt == "Sole Owner" else "3",
            "niche": lab[0] if lab else "",
            "backer": sig_entity if sig_kind == "owner_entity" else "",
            "backer_source_url": sig_url if sig_kind == "owner_entity" else "",
            "notes": (f"CSLB license #{lic} ({bt}, issued {issued.isoformat()}"
                      + (f", reissued {_date(d['ReissueDate']).isoformat()}" if _date(d["ReissueDate"]) else "")
                      + f"; classes {', '.join(cls) or 'n/a'}; {d['County']} County)."
                      + (f" Legal name: {legal}." if legal and norm_key(legal) != norm_key(company) else "")
                      + (f" Workers' comp on file with {carrier} (has employees; headcount not disclosed)."
                         if wc.startswith("Workers") else " Employees via a leasing firm/PEO (headcount not disclosed).")
                      + f" DM = current {dm_title} on the CSLB personnel file{since}"
                      + (f"; {others} other current principal(s) on file." if others > 0 else ".")
                      + " Phone = business phone of record on the license (often the owner's line at a small "
                        "contractor; not attributed to a person). Not called yet."),
            "market_tier": market_tier(d["State"]), "gate_status": "shipped",
            "phone_source_url": PORTAL,
        })

    # One row per firm and per phone, strongest first, newest signal breaking ties.
    out_rows.sort(key=lambda r: (-(int(r["fit"]) + int(r["signal_score"])), -r["_date"].toordinal(), r["company"]))
    out, seen_k, seen_p = [], set(), set()
    for r in out_rows:
        k = norm_key(r["company"])
        if k in seen_k or r["phone"] in seen_p:
            continue
        seen_k.add(k)
        seen_p.add(r["phone"])
        r.pop("_date", None)
        out.append(r)

    def _desc(m: dict, what: str) -> str:
        how = "cached copy" if m.get("cached") else f"downloaded via {m.get('host', '?')}"
        tries = "; ".join(f"{t['host']} {t['secs']}s {t['rows']:,} rows{' complete' if t['complete'] else ' cut'}"
                          for t in m.get("tries", []))
        state = "COMPLETE" if m["complete"] else f"PARTIAL, cut by the server after license {m.get('last_lic_str') or m['last_lic']}"
        return f"{what}: {m['rows']:,} rows, {state} ({how}{'; attempts: ' + tries if tries else ''})"

    f = [_desc(mm, "CSLB License Master"),
         _desc(pm, "CSLB Personnel") + ("" if pm["complete"] else
                                        f"; licenses above #{covered_to:,} have no named principal this run"),
         f"{fn['licenses']:,} licenses read; {fn['active']:,} CLEAR, unexpired, mailing address in "
         f"{', '.join(sorted(states))}",
         f"{fn['employer']:,} with employees (workers' comp or a leasing firm; Exempt one-person shops, "
         f"self-insured corporates and joint ventures dropped)",
         f"{fn['independent']:,} after dropping government, tribal, utility, nonprofit, national-builder and "
         f"franchise names; "
         f"{fn['phone']:,} with a dialable non-toll-free phone",
         f"{fn['new']:,} not already in the pipeline; {fn['unshared']:,} after dropping phones shared by "
         f"{SHARED_PHONE}+ licenses (expediters, license services, parent offices); {fn['single']:,} after dropping "
         f"names also licensed from another state (multi-state operators)",
         f"{stats['no_dm_cut']:,} skipped because their personnel is past the server's cut; {stats['corporate']:,} "
         f"dropped as corporate (over {MAX_PRINCIPALS} current people, {MAX_RMES}+ RMEs or {MAX_EVER}+ people "
         f"ever on the license); {stats['corporate_owner']:,} dropped because a current owner seat is held by a "
         f"corporate parent, franchisor, public body or PE acquisition vehicle (holdco, buyer, acquisition, "
         f"rollover blocker); "
         f"{stats['no_dm']:,} with no owner-level principal on file",
         f"{stats['no_signal']:,} established firms with no dated change in the last {days} days (not shipped)",
         f"{stats['shipped']:,} shipped with a named principal and a dated signal: {stats['sig_new_license']:,} new "
         f"licenses, {stats['sig_owner_entity']:,} ownership changes, {stats['sig_new_principal']:,} new principals; "
         f"{len(out)} after one row per firm and per phone"]
    srcs = [f"CSLB License Master (DataPortal MasterLicenseData, {'complete' if mm['complete'] else 'partial'}, "
            f"fetched {dt.datetime.fromtimestamp(mm['t']).date().isoformat()})",
            f"CSLB Personnel (DataPortal PersonnelData, {'complete' if pm['complete'] else 'partial'}, "
            f"fetched {dt.datetime.fromtimestamp(pm['t']).date().isoformat()})"]
    return (out[:limit] if limit else out), f, srcs
