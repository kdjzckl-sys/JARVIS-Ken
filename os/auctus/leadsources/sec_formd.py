"""SEC Form D: companies that just raised private money.

Source: the SEC's quarterly "Form D data sets" (sec.gov/data-research/sec-markets-data/
form-d-data-sets), one zip of TSVs per quarter. Every Form D names the issuer, its
phone, its executive officers, who signed, the industry, the revenue band, how
much was offered and sold, and the filing date. A raise is a DATED buying signal
(the company has fresh cash and is about to hire and build), and the signer is
usually the CEO or founder.

What it is NOT: 60% of Form D filings are pooled investment funds (an LP feeder
with no operations of its own), and many "Real Estate" filings are single-asset
SPVs ("123 Main St LLC"). Both are dropped: neither has an ops team to sell to.
"""
from __future__ import annotations

import csv
import datetime as dt
import io
import re
import zipfile

from common import (company_name, fetch, is_toll_free, known_names, market_tier,
                    norm_key, person, phone10, today)

PAGE = "https://www.sec.gov/data-research/sec-markets-data/form-d-data-sets"
SOURCE = "sec-formd"

SPV = re.compile(
    r"\b(L\.?P\.?|Fund|Feeder|SPV|Series [A-Z0-9]+|Master|Offshore|Co-?Invest|Opportunit(y|ies) Zone|DST|Trust)\b"
    r"|\b(Ventures?|Holdings?|Investors?|Partners|Capital|Properties|Opportunit(y|ies)|Income|Credit|Lending)\s+[IVX\d]+\b"
    r"|\b[IVX]{1,4},?\s*(LLC|L\.?P\.?|Inc\.?)?\s*$|^\d+\s+\w+", re.I)
# Corporates and financial arms that are not an SMB ops buyer, whatever they file.
CORPORATE = re.compile(r"\b(insurance|assurance|pimco|blackrock|asset[- ]based|bancorp|bank|reinsurance|"
                       r"life co|mutual|topco|midco|holdco|parent)\b", re.I)
MAX_OFFER = 50_000_000  # a $150M "offering" with $25M sold so far is a public company's placement, not an SMB
# Real-estate Form D filers are almost always the deal entity (the property LLC), not the sponsor
# you would call, so the "company" on the lead would be wrong. Dropped; sponsors come from other sources.
EXCLUDE_INDUSTRY = {"Pooled Investment Fund", "Oil and Gas", "Coal Mining", "Other Energy",
                    "Lodging and Conventions", "Airlines and Airports", "Tourism and Travel Services",
                    "Commercial", "Residential", "Other Real Estate", "REITS and Finance", "Insurance",
                    "Commercial Banking", "Investing"}
SMB_RAISE = (250_000, 25_000_000)  # the buyer: a raise this size funds hiring and ops, not a moonshot
# Revenue band -> fit (0-5). SMB/mid-market is the buyer; pre-revenue rarely buys ops.
REV_FIT = {"$1 - $1,000,000": 3, "$1,000,001 - $5,000,000": 4, "$5,000,001 - $25,000,000": 5,
           "$25,000,001 - $100,000,000": 4, "Over $100,000,000": 2, "Decline to Disclose": 3,
           "No Revenues": 2, "Not Applicable": 2, "": 2}
DM_TITLE = re.compile(r"\b(CEO|Chief Executive|President|Founder|Managing (Member|Partner|Director)|Owner|"
                      r"Principal|General Partner|Chairman|COO|Chief Operating|Manager)\b", re.I)


def _quarters() -> list[tuple[str, str]]:
    html = fetch(PAGE, SOURCE, "page.html", max_age_h=24).read_text("utf-8", "replace")
    found = re.findall(r'href="(/files/[^"]+/(\d{4})q(\d)_d\.zip)"', html)
    found.sort(key=lambda m: (int(m[1]), int(m[2])), reverse=True)
    return [(f"{y}q{q}", "https://www.sec.gov" + u) for u, y, q in found]


def _tsv(zf: zipfile.ZipFile, name: str):
    member = next(n for n in zf.namelist() if n.upper().endswith("/" + name) or n.upper() == name)
    with zf.open(member) as raw:
        yield from csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8", errors="replace", newline=""), delimiter="\t")


def _date(s: str) -> dt.date | None:
    for fmt in ("%d-%b-%Y", "%Y-%m-%d"):
        try:
            return dt.datetime.strptime((s or "").strip(), fmt).date()
        except ValueError:
            continue
    return None


def _money(s: str) -> float:
    try:
        return float(re.sub(r"[^\d.]", "", s or "") or 0)
    except ValueError:
        return 0.0


def run(states: set[str], days: int = 120, limit: int = 60, quarters: int = 2) -> tuple[list[dict], list[str], list[str]]:
    cutoff = today() - dt.timedelta(days=days)
    known = known_names()
    best: dict[str, dict] = {}  # CIK -> newest qualifying filing
    funnel = {"filings": 0, "in_state": 0, "operating": 0, "dated": 0, "phone": 0, "new": 0}
    srcs = []
    for label, url in _quarters()[:quarters]:
        z = fetch(url, SOURCE, f"{label}_d.zip", max_age_h=24 * 7)
        srcs.append(f"SEC Form D data set {label}")
        with zipfile.ZipFile(z) as zf:
            sub = {r["ACCESSIONNUMBER"]: r for r in _tsv(zf, "FORMDSUBMISSION.TSV")}
            off = {r["ACCESSIONNUMBER"]: r for r in _tsv(zf, "OFFERING.TSV")}
            sigs: dict[str, list[dict]] = {}
            for r in _tsv(zf, "SIGNATURES.TSV"):
                sigs.setdefault(r["ACCESSIONNUMBER"], []).append(r)
            rel: dict[str, list[dict]] = {}
            for r in _tsv(zf, "RELATEDPERSONS.TSV"):
                rel.setdefault(r["ACCESSIONNUMBER"], []).append(r)
            for iss in _tsv(zf, "ISSUERS.TSV"):
                if (iss.get("IS_PRIMARYISSUER_FLAG") or "").upper() not in ("YES", "Y", "TRUE", "1", ""):
                    continue
                acc = iss["ACCESSIONNUMBER"]
                funnel["filings"] += 1
                st = (iss.get("STATEORCOUNTRY") or "").strip().upper()
                if st not in states:
                    continue
                funnel["in_state"] += 1
                o = off.get(acc, {})
                name = (iss.get("ENTITYNAME") or "").strip()
                ind = (o.get("INDUSTRYGROUPTYPE") or "").strip()
                if ((o.get("ISPOOLEDINVESTMENTFUNDTYPE") or "").lower() == "true" or ind in EXCLUDE_INDUSTRY
                        or SPV.search(name) or CORPORATE.search(name)
                        or (o.get("REVENUERANGE") or "").strip() == "Over $100,000,000"):
                    continue
                sold_chk = _money(o.get("TOTALAMOUNTSOLD", ""))
                if not (SMB_RAISE[0] <= sold_chk <= SMB_RAISE[1]) or _money(o.get("TOTALOFFERINGAMOUNT", "")) > MAX_OFFER:
                    continue
                funnel["operating"] += 1
                s = sub.get(acc, {})
                filed = _date(s.get("FILING_DATE", ""))
                if not filed or filed < cutoff:
                    continue
                funnel["dated"] += 1
                ph = phone10(iss.get("ISSUERPHONENUMBER", ""))
                if not ph or is_toll_free(ph):
                    continue
                funnel["phone"] += 1
                if norm_key(name) in known:
                    continue
                funnel["new"] += 1
                cik = iss.get("CIK") or norm_key(name)
                prev = best.get(cik)
                if prev and prev["_filed"] >= filed:
                    continue
                # Decision-maker: the signer when the title is a real seat, else the first executive officer.
                dm, title = "", ""
                for sg in sigs.get(acc, []):
                    if DM_TITLE.search(sg.get("SIGNATURETITLE", "")):
                        raw_name = (sg.get("NAMEOFSIGNER") or sg.get("SIGNATURENAME") or "").strip()
                        dm = re.sub(r"^/s/\s*", "", raw_name, flags=re.I).strip()
                        # "Amir S., CEO, by William T. McCartan, POA" -> the principal, not the attorney-in-fact
                        dm = re.split(r",?\s+by\s+|,\s*(?:CEO|President|Founder|COO|Managing)\b", dm, maxsplit=1, flags=re.I)[0].strip(" ,")
                        title = re.sub(r"^by POA for .*$", "Executive Officer", sg["SIGNATURETITLE"].strip(), flags=re.I)
                        break
                if not dm:
                    for rp in rel.get(acc, []):
                        if "Executive Officer" in " ".join(rp.get(k, "") for k in ("RELATIONSHIP_1", "RELATIONSHIP_2", "RELATIONSHIP_3")):
                            dm = person(rp.get("FIRSTNAME", ""), rp.get("LASTNAME", ""))
                            title = (rp.get("RELATIONSHIPCLARIFICATION") or "Executive Officer").strip() or "Executive Officer"
                            break
                if not dm:
                    continue
                if dm.isupper():
                    dm = dm.title()
                sold = _money(o.get("TOTALAMOUNTSOLD", ""))
                offered_raw = (o.get("TOTALOFFERINGAMOUNT") or "").strip()
                offered = _money(offered_raw)
                rev = (o.get("REVENUERANGE") or "").strip()
                kind = "new offering" if (s.get("SUBMISSIONTYPE") or "") == "D" else "amended filing"
                sale = (o.get("SALE_DATE") or "").strip()
                raised = f"${sold:,.0f}" if sold else "an undisclosed amount"
                of = f" of ${offered:,.0f}" if offered else (" (open-ended)" if offered_raw.lower() == "indefinite" else "")
                fit = REV_FIT.get(rev, 2)
                sig_score = 5 if sold >= 5e6 else 4 if sold >= 1e6 else 3
                best[cik] = {
                    "_filed": filed, "_sold": sold,
                    "company": company_name(name), "industry": ind or "Other",
                    "hq_city": (iss.get("CITY") or "").strip().title(), "hq_state": st,
                    "revenue_band": rev, "decision_maker_name": dm, "title": title,
                    "phone": ph, "phone_confidence": "main-line",
                    "signal": f"Raised {raised}{of} in a private offering (Form D {kind} filed {filed.isoformat()}"
                              + (f"; first sale {sale}" if sale else "") + ")",
                    "signal_source": f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={iss.get('CIK','').lstrip('0')}&type=D",
                    "signal_date": filed.isoformat(),
                    "fit": str(fit), "signal_score": str(sig_score), "reachability": "3",
                    "notes": (f"Form D issuer (CIK {iss.get('CIK','').lstrip('0')}), {ind or 'industry n/a'}, revenue band "
                              f"'{rev or 'n/a'}'. DM = {('signer of the filing' if title and DM_TITLE.search(title) else 'executive officer listed on the filing')}. "
                              "Phone = issuer phone on the filing (often the founder's line at a small company, not confirmed). Not called yet."),
                    "market_tier": market_tier(st), "gate_status": "shipped",
                    "phone_source_url": f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={iss.get('CIK','').lstrip('0')}&type=D",
                }
    rows = sorted(best.values(), key=lambda r: (-int(r["fit"]) - int(r["signal_score"]), -r["_sold"], r["company"]))
    for r in rows:
        r.pop("_filed", None)
        r.pop("_sold", None)
    f = [f"{funnel['filings']:,} primary-issuer filings in the last {quarters} quarterly data sets",
         f"{funnel['in_state']:,} in {', '.join(sorted(states))}",
         f"{funnel['operating']:,} operating companies raising $250K-$25M (pooled funds, SPVs, real-estate deal entities, "
         f"insurers/banks, energy and $100M+ revenue dropped)",
         f"{funnel['dated']:,} filed in the last {days} days; {funnel['phone']:,} with a dialable non-toll-free phone",
         f"{funnel['new']:,} not already in the pipeline or a prior bmw CSV; {len(rows)} distinct companies after keeping each one's newest filing"]
    return rows[:limit] if limit else rows, f, srcs
