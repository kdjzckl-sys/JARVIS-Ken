"""California CSLB: licensed contractor firms with employees, a named principal and a dated change.

Source: the Contractors State License Board public data portal
(cslb.ca.gov/OnlineServices/DataPortal/ContractorList), two statewide CSV files,
free, no key, plain GET:
  - License Master: license number, business name (and legal name behind a DBA),
    mailing city, business phone of record, entity type, issue date, status,
    classifications, and the workers' comp coverage type and carrier.
  - Personnel: every principal on each license (sole owner, CEO/President,
    officers, RMO/RME qualifiers, LLC members/managers, partners), with title and
    the date each one was associated with the license. Holding companies that
    become an LLC member/manager show up here too.

Dated signals, all straight from the files:
  1. A newly issued license (IssueDate in the window): a new contractor business.
  2. A holding company added as a member/manager of an established license:
     an ownership change, usually an acquisition or a roll-up.
  3. A new CEO/President, RMO, officer, member or partner added to an established
     license: a leadership or qualifier change.

What it does NOT give: headcount (workers' comp on file only proves the firm has
employees), revenue, email (withheld by B&P Code 27) or a direct dial. The phone
is the license's phone of record: at a small contractor it is often the owner's
cell, but the source does not attribute it to a person, so it ships as main-line.

The server cuts every transfer at ~150 seconds (curl exit 18 / IncompleteRead;
Range is ignored), which at ~0.5 MB/s is ~70 MB. That shapes everything below:
  - The License Master lists 7-digit license numbers first (string order), so the
    newest licenses arrive in the first ~37 MB and a cut file still holds all of
    them. Only the oldest 6-digit licenses at the tail go missing.
  - The Personnel file is in numeric order, so the cut drops the NEWEST licenses.
    On 2026-11-16 it reached #1,083,876 (licenses issued up to ~Nov 2021). A
    corporation or LLC licensed after the cut has no named principal in that run
    and is skipped, never guessed. Sole owners still ship from the master alone
    (the license holder's legal name is on it).
  common.fetch would raise on the cut and keep nothing, so this module streams
  its own copy, retries, and keeps the largest validated partial. Downloads are
  cached outside the repo under %LOCALAPPDATA%/jarvis/leadsources/ca-cslb-master/
  and parsed as CSV only.

Filters, and why (each one is counted in the funnel):
  - Mailing address in CA, PrimaryStatus CLEAR, not expired. A suspended or
    out-of-state licensee is not an SMB ops buyer to call this week.
  - Workers' comp insurance (or a leasing firm/PEO) on file: the firm has
    employees. "Exempt" means no employees (a one-person shop). "Self-insured"
    is only open to large employers, so it is dropped as corporate.
  - Joint ventures dropped: a JV license is a project vehicle, not a firm.
  - Government, tribal enterprises, utilities, national builders, national
    trade-service franchises and big-box/telecom installers dropped by name.
  - A phone listed on 3 or more licenses is dropped: it belongs to a permit
    expediter, a license service or a parent office, not to the firm.
  - More than 10 current principals on one license reads as a corporate
    (CA corporations list every officer), so it is dropped.
  - RMEs (Responsible Managing Employees) are qualifying employees, not owners:
    never used as the decision-maker. Disassociated people are skipped.
"""
from __future__ import annotations

import csv
import datetime as dt
import http.client
import re
import socket
import threading
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

import common
from common import UA, company_name, is_toll_free, known_names, market_tier, norm_key, person, phone10, today

SOURCE = "ca-cslb-master"
PORTAL = "https://www.cslb.ca.gov/OnlineServices/DataPortal/ContractorList"
DL = "https://www.cslb.ca.gov/OnlineServices/DataPortal/DownLoadFile.ashx?fName={}&type=C"
MASTER, PERSONNEL = "MasterLicenseData", "PersonnelData"
MASTER_HEAD, PERSONNEL_HEAD = b"LicenseNo,", b"LIC-NO,"

# Has employees. "Exempt" = no employees; "Self-Insured" = large employer (CA requires substantial net worth).
WC_EMPLOYER = {"Workers' Compensation Insurance", "Leasing Firm, Temp Agency, etc"}
ENTITY_TYPES = {"Corporation", "Limited Liability", "Partnership", "Sole Owner"}  # JointVenture = project vehicle
# Public bodies, tribal enterprises, schools: not a buyer of AI ops consulting.
GOV = re.compile(r"\b(city of|county of|state of|district|authority|university|college|school|tribe|tribal|"
                 r"rancheria|band of|nation|department|federal|government|regents)\b", re.I)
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
    r"aramark|sodexo|cbre|jll|cushman|1-800)\b", re.I)
SHARED_PHONE = 3  # a number on >= 3 licenses is an expediter / license service / parent office
MAX_PRINCIPALS = 10

# Personnel titles. Rank 0 is the person to call; RMEs, the deceased and passive partners never are.
TITLE_RANK = {
    "Sole Owner": 0,
    "Responsible Managing Officer/Chief Executive Officer/President": 0,
    "Chief Executive Officer/President": 0,
    "Responsible Managing Member": 1, "Responsible Managing Manager": 1, "LLC Manager": 1,
    "General Partner": 1, "Qualifying Partner": 1,
    "Responsible Managing Officer": 2, "LLC Member": 2, "Officer": 3, "LLC Director": 3,
}
NOT_DM = {"Responsible Managing Employee", "Deceased", "Continuance Granted", "Limited Partner", "Entity (JV)"}
OWNER_ENTITY_TITLES = {"LLC Member", "LLC Manager", "General Partner", "Officer", "Responsible Managing Member",
                       "Responsible Managing Manager"}

# CSLB license classifications (cslb.ca.gov licensing classifications list). D-codes are C-61 limited specialties.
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


# ---------------------------------------------------------------- download (server cuts at ~150 s)

def _stream(url: str, dest: Path) -> tuple[bool, int]:
    """Stream url to dest. (complete, bytes). The server's cut surfaces as IncompleteRead."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    n = 0
    try:
        with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
            ctype = (r.headers.get("Content-Type") or "").lower()
            if "csv" not in ctype and "excel" not in ctype:
                raise ValueError(f"unexpected content type {ctype!r}")
            while True:
                chunk = r.read(1 << 16)
                if not chunk:
                    break
                f.write(chunk)
                n += len(chunk)
        return True, n
    except (http.client.IncompleteRead, http.client.HTTPException, ConnectionError, socket.timeout,
            TimeoutError, urllib.error.URLError, OSError):
        return False, dest.stat().st_size if dest.exists() else n


def _fresh(p: Path, hours: float) -> bool:
    return p.exists() and p.stat().st_size > 0 and (time.time() - p.stat().st_mtime) < hours * 3600


def _download(fname: str, head: bytes, attempts: int, fresh_h: float = 72, partial_h: float = 12) -> tuple[Path, bool]:
    """Return (path, complete). A complete copy is reused for fresh_h; a partial one for partial_h,
    after which the next run tries again. Keeps the largest partial of this run's attempts."""
    d = common.CACHE / SOURCE
    d.mkdir(parents=True, exist_ok=True)
    full, part, tmp = d / f"{fname}.csv", d / f"{fname}.partial.csv", d / f"{fname}.download"
    if _fresh(full, fresh_h):
        return full, True
    if _fresh(part, partial_h):
        return part, False
    best = 0
    for _ in range(max(1, attempts)):
        ok, n = _stream(DL.format(fname), tmp)
        with open(tmp, "rb") as f:
            if not f.read(len(head)) == head:  # an error page, not the file
                ok, n = False, 0
        if ok and n > 1_000_000:
            tmp.replace(full)
            part.unlink(missing_ok=True)
            return full, True
        if n > best:
            tmp.replace(part)
            best = n
    tmp.unlink(missing_ok=True)
    if part.exists() and part.stat().st_size > 0:
        if not best:  # every attempt failed: an old partial is better than nothing, but say so via mtime
            pass
        return part, False
    raise RuntimeError(f"CSLB {fname}: no usable download after {attempts} attempt(s)")


# ---------------------------------------------------------------- parsing helpers

def _date(s: str) -> dt.date | None:
    try:
        return dt.datetime.strptime((s or "").strip(), "%m/%d/%Y").date()
    except ValueError:
        return None


def _code(c: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", c.upper())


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


def _split_name(raw: str) -> tuple[str, str]:
    """Personnel 'Name' is fixed-width LAST(35) FIRST(15) MIDDLE. -> (first, last)."""
    s = raw[1:] if raw.startswith(" ") else raw
    parts = [p for p in re.split(r"\s{2,}", s.strip()) if p]
    if len(parts) >= 2:
        return parts[1], parts[0]
    if len(s) > 35:
        return s[35:50].strip(), s[:35].strip()
    return "", s.strip()


def _sole_owner_name(d: dict) -> str:
    """The license holder's legal name, only when the master states it unambiguously."""
    full = (d.get("FullBusinessName") or "").strip()
    alt = (d.get("BUS-NAME-2") or "").strip()  # "LAST FIRST MIDDLE"
    bname = (d.get("BusinessName") or "").strip()
    if " DBA " in full:
        owner = full.split(" DBA ", 1)[0].strip()
        if alt and set(alt.split()) == set(owner.split()):
            toks = alt.split()
            return person(toks[1], toks[0]) if len(toks) in (2, 3) else owner.title()
        return ""
    if full and set(full.split()) == set(bname.split()):  # the license is in the owner's own name
        toks = bname.split()
        return person(toks[1], toks[0]) if len(toks) in (2, 3) else full.title()
    return ""


def _rows(path: Path, width: int):
    """CSV rows with exactly `width` fields (a cut file's last line is dropped by this)."""
    with open(path, encoding="utf-8", errors="replace", newline="") as f:
        r = csv.reader(f)
        header = next(r)
        for row in r:
            if len(row) == width:
                yield dict(zip(header, row)) if width == len(header) else row


# ---------------------------------------------------------------- main

def run(states: set[str], limit: int = 60, days: int = 365, attempts: int = 2) -> tuple[list[dict], list[str], list[str]]:
    if "CA" not in states:
        return [], ["CSLB: skipped (CA not in --states; CSLB licenses California contractors)"], []
    t0 = today()
    cutoff = t0 - dt.timedelta(days=days)

    # Both files in parallel: each transfer is cut at ~150 s regardless, so running them together costs nothing.
    got: dict[str, tuple[Path, bool] | Exception] = {}

    def _get(name: str, head: bytes, n: int) -> None:
        try:
            got[name] = _download(name, head, n)
        except Exception as e:  # noqa: BLE001 - reported below
            got[name] = e

    th = [threading.Thread(target=_get, args=(MASTER, MASTER_HEAD, 1)),
          threading.Thread(target=_get, args=(PERSONNEL, PERSONNEL_HEAD, attempts))]
    for t in th:
        t.start()
    for t in th:
        t.join()
    for k in (MASTER, PERSONNEL):
        if isinstance(got.get(k), Exception) or k not in got:
            raise RuntimeError(f"CSLB {k} unavailable: {got.get(k)}")
    (mpath, mfull), (ppath, pfull) = got[MASTER], got[PERSONNEL]  # type: ignore[misc]

    # ---- License Master
    with open(mpath, encoding="utf-8", errors="replace", newline="") as f:
        mhead = next(csv.reader(f))
    known = known_names()
    phones: Counter = Counter()
    cand: dict[int, dict] = {}
    fn = Counter()
    seen7, wrapped, max7 = False, False, 0
    for row in _rows(mpath, len(mhead)):
        d = {k: (v or "").strip() for k, v in row.items()}
        lic_s = d.get("LicenseNo", "")
        if not lic_s.isdigit():
            continue
        lic = int(lic_s)
        if lic >= 1_000_000:
            seen7, max7 = True, max(max7, lic)
        elif seen7:
            wrapped = True  # past the 7-digit block: every new license has been read
        fn["licenses"] += 1
        ph = phone10(d.get("BusinessPhone", ""))
        if ph:
            phones[ph] += 1
        if d.get("State") not in states:
            continue
        exp = _date(d.get("ExpirationDate", ""))
        if d.get("PrimaryStatus") != "CLEAR" or (exp and exp < t0):
            continue
        fn["active"] += 1
        if d.get("BusinessType") not in ENTITY_TYPES or d.get("WorkersCompCoverageType") not in WC_EMPLOYER:
            continue
        fn["employer"] += 1
        names = " ".join((d.get("BusinessName", ""), d.get("BUS-NAME-2", ""), d.get("FullBusinessName", "")))
        if GOV.search(names) or NATIONAL.search(names):
            continue
        fn["independent"] += 1
        if not ph or is_toll_free(ph):
            continue
        fn["phone"] += 1
        if norm_key(d["BusinessName"]) in known or (d.get("BUS-NAME-2") and norm_key(d["BUS-NAME-2"]) in known):
            continue
        fn["new"] += 1
        d["_phone"], d["_lic"] = ph, lic
        cand[lic] = d
    shared = {lic for lic, d in cand.items() if phones[d["_phone"]] >= SHARED_PHONE}
    for lic in shared:
        cand.pop(lic)
    fn["unshared"] = len(cand)

    # ---- Personnel (only for candidate licenses, to keep memory flat)
    people: dict[int, dict[str, dict]] = {}
    last_lic, pmax = 0, 0
    for row in _rows(ppath, 19):
        lic_s = row[0].strip()
        if not lic_s.isdigit():
            continue
        lic = int(lic_s)
        last_lic, pmax = lic, max(pmax, lic)
        if lic not in cand:
            continue
        kind = row[4].split("|")[0].strip()          # Principal | Business
        raw_name = row[5].split("|")[0]               # first name only; the rest are AKAs
        titles = [x.strip() for x in row[6].split("|")]
        assn = [x.strip() for x in row[9].split("|")]
        dis = [x.strip() for x in row[10].split("|")]
        roles = []
        for i, t in enumerate(titles):
            a = _date(assn[i] if i < len(assn) else "")
            x = _date(dis[i] if i < len(dis) else "")
            roles.append((t, a, x))
        key = row[3].strip() or raw_name.strip()
        p = people.setdefault(lic, {}).setdefault(key, {"kind": kind, "raw": raw_name, "roles": []})
        p["roles"].extend(roles)
    if not pfull:
        people.pop(last_lic, None)  # the license at the cut may be listed only in part
    covered_to = None if pfull else last_lic  # numeric order: licenses >= this are past the cut

    rows, stats = [], Counter()
    for lic, d in cand.items():
        issued = _date(d.get("IssueDate", ""))
        if not issued:
            continue
        bt = d["BusinessType"]
        ppl = people.get(lic, {})
        cur = []  # (rank, first_assn, name, title, kind, role_assn)
        n_principals = 0
        for p in ppl.values():
            live = [(t, a) for t, a, x in p["roles"] if (x is None or x > t0) and t not in NOT_DM]
            if not live:
                continue
            first_assn = min((a for _, a, _ in p["roles"] if a), default=None)
            t, a = min(live, key=lambda ta: TITLE_RANK.get(ta[0], 9))
            if p["kind"] == "Business":
                cur.append((8, first_assn, company_name(p["raw"].strip()), t, "Business", a))
                continue
            n_principals += 1
            first, last = _split_name(p["raw"])
            nm = person(first, last)
            if nm and t in TITLE_RANK:
                cur.append((TITLE_RANK[t], first_assn, nm, t, "Principal", a))
        if n_principals > MAX_PRINCIPALS:
            stats["corporate"] += 1
            continue
        humans = sorted((c for c in cur if c[4] == "Principal"), key=lambda c: (c[0], c[1] or dt.date.max))
        dm = humans[0] if humans else None
        if not dm and bt == "Sole Owner":
            nm = _sole_owner_name(d)
            if nm:
                dm = (0, issued, nm, "Sole Owner (license holder)", "Principal", issued)

        # ---- the dated signal, strongest first
        sig, sig_date, sig_score, backer = "", None, 0, ""
        cls = [c.strip() for c in d.get("Classifications(s)", "").split("|") if c.strip()]
        lab = _labels(cls)
        since = f"license held since {issued.year}"
        if issued >= cutoff:
            sig_date, sig_score = issued, (4 if (t0 - issued).days <= 180 else 3)
            sig = f"Newly licensed contractor: CSLB #{lic} issued {issued.isoformat()} ({', '.join(lab[:3]) or 'n/a'})"
            stats["sig_new_license"] += 1
        else:
            ents = [c for c in cur if c[4] == "Business" and c[1] and c[1] >= cutoff and c[3] in OWNER_ENTITY_TITLES
                    and (c[1] - issued).days > 30]
            newp = [c for c in humans if c[1] and c[1] >= cutoff and (c[1] - issued).days > 90]
            if ents:
                e = max(ents, key=lambda c: c[1])
                sig_date, sig_score, backer = e[1], 4, e[2]
                sig = f"Ownership change: {e[2]} added as {e[3]} on CSLB #{lic} on {e[1].isoformat()} ({since})"
                stats["sig_owner_entity"] += 1
            elif newp:
                e = sorted(newp, key=lambda c: (c[0], -(c[1].toordinal())))[0]
                if e[0] == 0:
                    dm = e  # the new CEO/President is the one to call
                sig_date, sig_score = e[1], (4 if e[0] == 0 else 3)
                sig = f"New {e[3]} {e[2]} added to CSLB #{lic} on {e[1].isoformat()} ({since})"
                stats["sig_new_principal"] += 1
        if not sig:
            continue
        stats["signal"] += 1
        if not dm:
            if covered_to is not None and lic >= covered_to:
                stats["no_dm_cut"] += 1  # personnel for this license is past the server's cut
            else:
                stats["no_dm"] += 1
            continue
        stats["shipped"] += 1

        company = company_name(d["BusinessName"])
        legal = company_name(d.get("BUS-NAME-2", ""))
        fit = 3 if bt == "Sole Owner" else 4
        if len(cls) >= 3 and fit < 5:
            fit += 1  # multi-trade shop: more estimating, scheduling and crew dispatch to run
        wc = d.get("WorkersCompCoverageType", "")
        carrier = d.get("WCInsuranceCompany", "")
        tenure = f", associated {dm[5].isoformat()}" if dm[5] else ""
        rows.append({
            "_date": sig_date,
            "company": company, "industry": "Contractor: " + (", ".join(lab[:3]) or "n/a"),
            "hq_city": d.get("City", "").title(), "hq_state": d.get("State", ""),
            "decision_maker_name": dm[2], "title": dm[3],
            "phone": d["_phone"], "phone_confidence": "main-line",
            "signal": sig, "signal_source": PORTAL, "signal_date": sig_date.isoformat(),
            "fit": str(fit), "signal_score": str(sig_score), "reachability": "3",
            "niche": lab[0] if lab else "", "backer": backer, "backer_source_url": PORTAL if backer else "",
            "notes": (f"CSLB license #{lic} ({bt}, issued {issued.isoformat()}; classes {', '.join(cls) or 'n/a'}; "
                      f"{d.get('County', '')} County)."
                      + (f" Legal name: {legal}." if legal and norm_key(legal) != norm_key(company) else "")
                      + (f" Workers' comp on file ({carrier})." if wc.startswith("Workers") and carrier else
                         " Employees via a leasing firm/PEO." if wc.startswith("Leasing") else "")
                      + f" DM = {dm[3]} on the CSLB personnel file{tenure}."
                      + " Phone = business phone of record on the license (often the owner's cell at a small "
                        "contractor; not confirmed). Not called yet."),
            "market_tier": market_tier(d.get("State", "")), "gate_status": "shipped",
            "phone_source_url": PORTAL,
        })

    # one row per firm and per phone, strongest first
    rows.sort(key=lambda r: (-(int(r["fit"]) + int(r["signal_score"])), -r["_date"].toordinal(), r["company"]))
    out, seen_k, seen_p = [], set(), set()
    for r in rows:
        k = norm_key(r["company"])
        if k in seen_k or r["phone"] in seen_p:
            continue
        seen_k.add(k)
        seen_p.add(r["phone"])
        r.pop("_date", None)
        out.append(r)

    mnote = ("complete" if mfull else
             f"cut by the server; the newest-license block (#1,000,000-#{max7:,}) is "
             + ("complete" if wrapped else "INCOMPLETE, so some new licenses are missing"))
    pnote = ("complete" if pfull else
             f"cut by the server at license #{covered_to:,}: corporations/LLCs above that number have no named "
             f"principal this run")
    f = [f"{fn['licenses']:,} licenses read from the CSLB License Master (file {mnote})",
         f"Personnel file {pnote}",
         f"{fn['active']:,} CLEAR, unexpired, mailing address in {', '.join(sorted(states))}",
         f"{fn['employer']:,} with employees (workers' comp or a leasing firm; Exempt one-person shops, self-insured "
         f"corporates and joint ventures dropped)",
         f"{fn['independent']:,} after dropping government, tribal, utility, national-builder and franchise names; "
         f"{fn['phone']:,} with a dialable non-toll-free phone",
         f"{fn['new']:,} not already in the pipeline; {fn['unshared']:,} after dropping phones shared by "
         f"{SHARED_PHONE}+ licenses (expediters, license services); {stats['corporate']:,} more dropped for "
         f"{MAX_PRINCIPALS}+ current principals",
         f"{stats['signal']:,} with a dated signal in the last {days} days: {stats['sig_new_license']:,} new licenses, "
         f"{stats['sig_owner_entity']:,} ownership changes (holding company added), "
         f"{stats['sig_new_principal']:,} new principals",
         f"{stats['shipped']:,} with a named current principal; {stats['no_dm_cut']:,} skipped because their personnel "
         f"is past the cut, {stats['no_dm']:,} with no owner-level principal on file; {len(out)} after one row per "
         f"firm and per phone"]
    srcs = [f"CSLB License Master (DataPortal MasterLicenseData, downloaded {t0.isoformat()}"
            f"{'' if mfull else ', partial'})",
            f"CSLB Personnel (DataPortal PersonnelData, downloaded {t0.isoformat()}{'' if pfull else ', partial'})"]
    return (out[:limit] if limit else out), f, srcs
