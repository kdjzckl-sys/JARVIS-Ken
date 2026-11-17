"""SEC-registered investment advisers (RIAs, fund managers) with a dated signal.

Two public files:
  1. The SEC monthly adviser roster (sec.gov "Information About Registered
     Investment Advisers and Exempt Reporting Advisers"): one CSV per month
     with main office city/state/PHONE, website, 5A total employees and
     5F(2)(c) regulatory AUM, for every SEC-registered adviser.
  2. Each firm's Form ADV PDF (reports.adviserinfo.sec.gov), whose Schedule A
     lists the CEO / President / managing members BY NAME, with title and the
     month they took the seat. That is the decision-maker, from a filing the
     firm signs.

Signals, all dated and all from the filings:
  - headcount up between this roster and the one ~3 months earlier
  - registered with the SEC in the last 12 months (crossed into SEC size)
  - a new executive officer on Schedule A in the last 12 months (strongest:
    a new COO/President is the operations buyer)
First proven 2026-11-16: 542 CA advisers in band -> 21 with a signal -> 18 shipped.
"""
from __future__ import annotations

import csv
import datetime as dt
import io
import re
import shutil
import subprocess
import time
import zipfile

from common import (BROWSER_UA, company_name, fetch, is_toll_free, known_names, market_tier,
                    norm_key, phone10, today)

PAGE = ("https://www.sec.gov/data-research/sec-markets-data/"
        "information-about-registered-investment-advisers-exempt-reporting-advisers")
SOURCE = "sec-advisers"
BIG = re.compile(r"\b(morgan stanley|merrill|ubs|wells fargo|edward jones|ameriprise|lpl|raymond james|schwab|"
                 r"fidelity|vanguard|blackrock|pimco|capital group|franklin|northern trust|bank|trust company|"
                 r"insurance|securities|guggenheim|nuveen|invesco|apollo|kkr|blackstone|carlyle|ares|oaktree|"
                 r"jpmorgan|j\.p\. morgan|goldman|citi|barclays|nomura|mizuho|natixis|amundi|pgim|tiaa|"
                 r"asset-backed)\b", re.I)
ROW = re.compile(r"^([A-Za-z][A-Za-z' .-]+, [A-Za-z][A-Za-z' .,-]+?)\s{2,}(I|DE|FE)\s{2,}(.+?)\s{2,}(\d{2}/\d{4})\b")
RANK = [("CHIEF EXECUTIVE", 0), ("CO-CEO", 0), ("CEO", 0), ("PRESIDENT", 1), ("MANAGING PARTNER", 2),
        ("MANAGING MEMBER", 2), ("FOUNDER", 2), ("CHIEF OPERATING", 3), ("COO", 3), ("MANAGING DIRECTOR", 4),
        ("PRINCIPAL", 5), ("PARTNER", 5), ("OWNER", 5), ("MEMBER", 6), ("MANAGER", 6)]
OPS = ("CHIEF OPERATING", "COO", "PRESIDENT", "CHIEF EXECUTIVE", "CEO")


def _rosters() -> list[tuple[dt.date, str]]:
    html = fetch(PAGE, SOURCE, "page.html", max_age_h=24).read_text("utf-8", "replace")
    out = []
    for u in re.findall(r'href="(/files/[^"]+\.zip)"', html):
        # The FILENAME says exempt; the folder ("...-exempt-reporting-advisers/") always does.
        if "exempt" in u.rsplit("/", 1)[-1].lower():
            continue
        m = re.search(r"/ia(\d{8}|\d{6})(?:-registered)?(?:_\d)?\.zip$", u)
        if not m:
            continue
        t = m.group(1)
        try:
            d = dt.date(int(t[4:]), int(t[:2]), int(t[2:4])) if len(t) == 8 else dt.date(2000 + int(t[4:]), int(t[:2]), int(t[2:4]))
        except ValueError:
            continue
        out.append((d, "https://www.sec.gov" + u))
    return sorted(set(out), reverse=True)


def _roster_rows(zpath):
    with zipfile.ZipFile(zpath) as zf:
        member = next((n for n in zf.namelist() if n.lower().endswith(".csv")), None)
        if member is None:  # pre-2024 rosters ship as .xlsx; not read here
            return
        with zf.open(member) as raw:
            r = csv.reader(io.TextIOWrapper(raw, encoding="latin-1", newline=""))
            h = next(r)
            ix = {c: i for i, c in enumerate(h)}
            for row in r:
                yield ix, row


def _num(v) -> float:
    try:
        return float(str(v).replace(",", "").strip() or 0)
    except ValueError:
        return 0.0


def _mdy(s: str) -> dt.date | None:
    try:
        m, d, y = s.strip().split("/")
        return dt.date(int(y), int(m), int(d))
    except Exception:
        return None


def _rank(title: str) -> int:
    t = title.upper().replace("VICE PRESIDENT", "")
    return next((r for k, r in RANK if k in t), 9)


def schedule_a(crd: str) -> list[dict]:
    """Individuals on Schedule A, best decision-maker first. [] when unreadable."""
    pdftotext = shutil.which("pdftotext") or r"C:\Program Files\Git\mingw64\bin\pdftotext.exe"
    try:
        pdf = fetch(f"https://reports.adviserinfo.sec.gov/reports/ADV/{crd}/PDF/{crd}.pdf", SOURCE,
                    f"adv-{crd}.pdf", max_age_h=24 * 14, ua=BROWSER_UA)
        txt = pdf.with_suffix(".txt")
        subprocess.run([pdftotext, "-layout", str(pdf), str(txt)], check=True, timeout=90,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        lines = txt.read_text("utf-8", "replace").splitlines()
    except Exception:
        return []
    try:
        a = next(i for i, l in enumerate(lines) if "FULL LEGAL NAME" in l)
        b = next(i for i in range(a, len(lines)) if lines[i].strip().startswith("Schedule B"))
    except StopIteration:
        return []
    people = []
    for i in range(a, b):
        m = ROW.match(lines[i].strip())
        if not m or m.group(2) != "I":
            continue
        title = m.group(3).strip()
        for j in range(i + 1, min(b, i + 5)):  # wrapped title lines, never another person's row
            s = lines[j].strip()
            if not s:
                continue
            if ROW.match(s) or "," in s or not re.fullmatch(r"[A-Z&./' -]{2,40}", s):
                break
            title += " " + s
        last, first = m.group(1).split(",", 1)
        first = first.split(",")[0].strip()
        name = f"{first.title() if first.isupper() else first} {last.strip().title() if last.isupper() else last.strip()}"
        mm, yy = m.group(4).split("/")
        people.append({"name": name, "title": re.sub(r"\s+", " ", title).title(), "since": dt.date(int(yy), int(mm), 1),
                       "r": _rank(title)})
    people.sort(key=lambda p: (p["r"], -p["since"].toordinal()))
    return people


def run(states: set[str], days: int = 365, limit: int = 30, emp=(8, 60), aum=(250e6, 4e9)):
    rosters = _rosters()
    if not rosters:
        raise RuntimeError("SEC roster page lists no registered-adviser zips")
    latest_d, latest_u = rosters[0]
    prior = next(((d, u) for d, u in rosters if (latest_d - d).days >= 75), None)
    latest = fetch(latest_u, SOURCE, f"roster-{latest_d.isoformat()}.zip", max_age_h=24 * 30)
    prior_emp: dict[str, float] = {}
    if prior:
        for ix, row in _roster_rows(fetch(prior[1], SOURCE, f"roster-{prior[0].isoformat()}.zip", max_age_h=24 * 60)):
            prior_emp[row[ix.get("Organization CRD#", 1)]] = _num(row[ix["5A"]])
    known = known_names()
    cutoff = today() - dt.timedelta(days=days)
    band, cands = 0, []
    for ix, row in _roster_rows(latest):
        st = row[ix["Main Office State"]].strip().upper()
        if st not in states:
            continue
        name = row[ix["Primary Business Name"]].strip()
        e, a = _num(row[ix["5A"]]), _num(row[ix["5F(2)(c)"]])
        if BIG.search(name) or norm_key(name) in known or not (emp[0] <= e <= emp[1]) or not (aum[0] <= a <= aum[1]):
            continue
        ph = phone10(row[ix["Main Office Telephone Number"]])
        if not ph or is_toll_free(ph):
            continue
        band += 1
        crd = row[ix.get("Organization CRD#", 1)]
        was = prior_emp.get(crd)
        grew = int(e - was) if was is not None and e > was else 0
        eff = _mdy(row[ix["SEC Status Effective Date"]])
        new_reg = bool(eff and eff >= cutoff)
        if not grew and not new_reg:
            continue
        cands.append({"crd": crd, "name": name, "st": st, "city": row[ix["Main Office City"]].strip().title(),
                      "phone": ph, "web": row[ix["Website Address"]].strip(), "emp": int(e), "was": None if was is None else int(was),
                      "grew": grew, "aum": a, "eff": eff, "filed": _mdy(row[ix["Latest ADV Filing Date"]])})
    # Strongest first: relative growth, then new registration.
    cands.sort(key=lambda c: (-(c["grew"] / max(c["was"] or 1, 1)), not (c["eff"] and c["eff"] >= cutoff), -c["aum"]))
    rows = []
    for c in cands[: max(limit * 2, limit)]:
        if len(rows) >= limit:
            break
        people = schedule_a(c["crd"])
        time.sleep(0.8)  # polite to adviserinfo
        if not people:
            continue
        dm = people[0]
        sigs, sdate, score = [], None, 3
        newexec = next((p for p in people if p["since"] >= cutoff.replace(day=1) and any(k in p["title"].upper() for k in OPS)), None)
        if newexec:
            sigs.append(f"New {newexec['title']} ({newexec['name']}) since {newexec['since']:%m/%Y}")
            sdate, score = newexec["since"], 5
            if "OPERAT" in newexec["title"].upper() or "COO" in newexec["title"].upper():
                dm = newexec  # a new COO is the operations buyer: ask for them
        if c["grew"]:
            sigs.append(f"headcount {c['was']} -> {c['emp']} between the {prior[0]:%b %Y} and {latest_d:%b %Y} SEC rosters")
            sdate = sdate or c["filed"] or latest_d
            score = max(score, 4 if c["grew"] / max(c["was"] or 1, 1) >= 0.25 else 3)
        if c["eff"] and c["eff"] >= cutoff:
            sigs.append(f"registered with the SEC {c['eff']:%m/%d/%Y}")
            sdate = sdate or c["eff"]
            score = max(score, 3)
        others = ", ".join(f"{p['name']} ({p['title']})" for p in people[1:3] if p is not dm)
        src = f"https://adviserinfo.sec.gov/firm/summary/{c['crd']}"
        rows.append({
            "company": company_name(c["name"]), "industry": "Investment adviser", "hq_city": c["city"], "hq_state": c["st"],
            "headcount": str(c["emp"]), "decision_maker_name": dm["name"], "title": dm["title"],
            "phone": c["phone"], "phone_confidence": "main-line",
            "linkedin_url": c["web"] if "/in/" in c["web"] else "",
            "signal": "; ".join(sigs)[:1].upper() + "; ".join(sigs)[1:], "signal_source": src,
            "signal_date": (sdate or latest_d).isoformat(),
            "fit": "4" if c["emp"] <= 40 else "3", "signal_score": str(score), "reachability": "3",
            "notes": (f"SEC-registered adviser, CRD {c['crd']}. ~${c['aum']/1e6:,.0f}M regulatory AUM, {c['emp']} employees. "
                      f"DM named on Form ADV Schedule A (in the seat since {dm['since']:%m/%Y})."
                      + (f" Also on Schedule A: {others}." if others else "")
                      + " Phone = main office line from the ADV. Not called yet."),
            "market_tier": market_tier(c["st"]), "gate_status": "shipped", "phone_source_url": src,
        })
    rows.sort(key=lambda r: (-int(r["signal_score"]), -int(r["fit"])))
    funnel = [f"SEC roster {latest_d:%Y-%m-%d} vs {prior[0]:%Y-%m-%d}" if prior else f"SEC roster {latest_d:%Y-%m-%d} (no prior roster for a headcount diff)",
              f"{band} advisers in {', '.join(sorted(states))} with {emp[0]}-{emp[1]} staff, ${aum[0]/1e6:,.0f}M-${aum[1]/1e9:,.0f}B AUM, a dialable phone, not already worked",
              f"{len(cands)} with a dated signal (headcount growth or SEC registration in the last {days} days)",
              f"{len(rows)} shipped with a named decision-maker from Schedule A"]
    return rows, funnel, ["SEC adviser roster (monthly)", "Form ADV Schedule A (reports.adviserinfo.sec.gov)"]
