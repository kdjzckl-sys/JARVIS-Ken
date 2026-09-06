#!/usr/bin/env python3
"""Build the Primerica warm list from a LinkedIn or Google contacts export.

Class C. Stdlib only, no model, no keys, no network.

WHY THIS EXISTS
---------------
Measured 2026-09-05 on `areas/network/contacts/` (163 files): 162 of 163 are
`entry: sourced` -- people Extro found on public surfaces and Kenneth has never
met (83 S&T recruiting targets, 40 live Auctus prospects, 10 faculty), and
exactly one carries a deliverable address. That store is not a warm list. The
real one is Kenneth's LinkedIn connections.

Which creates the problem this file exists to manage: a Math Finance student
recruiting for S&T has a connection graph made largely of bankers, traders,
recruiters and faculty. Those are the same people the compass names as a
primary bet. So this does not just import -- it SORTS, into four buckets, and
sends the career-adjacent ones to review rather than to a send queue.

  contacts       safe + has an email        -> SMTP lane (send_gmail.py)
  linkedin_only  safe, no email             -> manual paste queue (render_linkedin.py)
  review         career-adjacent            -> Kenneth reads these, one by one
  firewalled     in the CRM / Auctus / self -> never contactable here, no flag to disable

LINKEDIN IS DRAFTED, NEVER AUTOMATED. CLAUDE.md section 6: "No headless-
scheduled LinkedIn actions (account risk)." A connection note is 300
characters; drafting is the slow part and that is automated, the paste is
eight seconds.

HOW TO GET THE INPUTS
---------------------
LinkedIn : Settings > Data privacy > Get a copy of your data > Connections.
           Arrives by email as Connections.csv. Note that LinkedIn only
           includes an email address where that connection allowed it, so
           expect most rows to have none -- that is the export, not a bug.
Google   : contacts.google.com > Export > Google CSV.
Prior    : your existing sheet of who you already reached out to, as CSV.

USAGE
  python bin/sop/import_warm_list.py <export.csv> --dry-run --report
  python bin/sop/import_warm_list.py <export.csv> --already-contacted <sheet.csv>
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import re
import sys
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "areas" / "primerica" / "warm-list.json"
NETWORK_DIR = REPO / "areas" / "network" / "contacts"
ALUMNI_DIR = REPO / "areas" / "network" / "alumni"
DEALS = REPO / "areas" / "auctus" / "lambo" / "deals.json"
ENC = "utf-8-sig"

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
ANY_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

ROLE_LOCALPARTS = {
    "info", "sales", "support", "admin", "contact", "hello", "office", "team",
    "help", "noreply", "no-reply", "donotreply", "billing", "careers", "jobs",
    "marketing", "press", "media", "service", "inquiries", "enquiries",
}

SELF = {"kenneth.lionel73@gmail.com", "kdjzck.l@gmail.com", "astanwa@gmail.com"}

# Career-adjacent signals, read off the LinkedIn export's Company and Position
# columns. A hit does not exclude anyone -- it routes them to review, because
# whether a given banker is a friend first is Kenneth's call and not a regex's.
CAREER_FIRMS = [
    "goldman", "morgan stanley", "jpmorgan", "j.p. morgan", "jp morgan", "citi",
    "bank of america", "merrill", "barclays", "ubs", "deutsche bank", "nomura",
    "jefferies", "evercore", "moelis", "lazard", "houlihan", "rothschild",
    "blackstone", "kkr", "carlyle", "apollo", "ares", "tpg", "bain capital",
    "bridgewater", "citadel", "jane street", "susquehanna", "sig", "optiver",
    "imc", "drw", "jump trading", "two sigma", "point72", "millennium",
    "balyasny", "de shaw", "aqr", "fidelity", "vanguard", "blackrock",
    "t. rowe", "pimco", "wellington", "invesco", "schwab", "state street",
    "wells fargo", "rbc", "bmo", "td securities", "santander", "hsbc",
    "seton hall", "stillman",
]
CAREER_TITLES = [
    "trader", "trading", "sales & trading", "portfolio manager", "quant",
    "investment banking", "investment bank", "equity research", "credit analyst",
    "private equity", "venture capital", "hedge fund", "asset management",
    "wealth management", "financial advisor", "recruiter", "talent acquisition",
    "campus recruit", "university relations", "human resources", "professor",
    "lecturer", "dean", "faculty", "adjunct", "career services",
]

GOOGLE_NAME_COLS = ["Name", "Display Name", "First Name", "Given Name"]


def norm(e):
    return (e or "").strip().strip("<>").lower()


def name_key(s):
    """Compare people by letters only -- 'O'Brien, Sean' and 'Sean OBrien' are one."""
    return re.sub(r"[^a-z]", "", (s or "").lower())


# Exact header cell values, across the LinkedIn and Google export shapes. Two
# hits identify a header row; prose that merely mentions "email" scores zero.
HEADER_TOKENS = {
    "first name", "last name", "email address", "e-mail address", "url",
    "company", "position", "connected on", "name", "email", "full name",
    "given name", "family name", "organization", "title", "notes",
}


def read_rows(path):
    """Read a CSV, skipping LinkedIn's 'Notes:' preamble.

    LinkedIn's Connections.csv opens with two or three explanatory lines before
    the real header. DictReader takes the first line it sees as the header, so
    without this every row parses into one garbage column and the import
    silently yields nothing.
    """
    raw = Path(path).read_text(encoding=ENC, errors="replace").splitlines()

    # Find the header by parsing each candidate line and matching FIELDS, not by
    # searching the line for a word. Measured against a real export 2026-09-06:
    # LinkedIn's Notes paragraph is one long quoted cell that says "email
    # addresses" and contains commas, so a substring search selects it as the
    # header and every subsequent row parses into a single garbage column.
    start = 0
    for i, line in enumerate(raw[:12]):
        try:
            fields = {f.strip().lower() for f in next(csv.reader([line]))}
        except Exception:
            continue
        if len(fields & HEADER_TOKENS) >= 2:
            start = i
            break

    rows = list(csv.DictReader(raw[start:]))
    out = []
    for r in rows:
        # A row with more cells than headers puts the overflow in a list under
        # the None key. That only happens on a misdetected header, but it must
        # not crash the import on the way to saying so.
        if any(isinstance(v, str) and v.strip() for k, v in r.items() if k is not None):
            out.append({k: v for k, v in r.items() if k is not None})
    return out


def detect(rows):
    """LinkedIn export vs Google export -- they need different column handling."""
    cols = {(c or "").strip().lower() for c in rows[0].keys()}
    if {"first name", "last name"} <= cols and ("url" in cols or "connected on" in cols):
        return "linkedin"
    return "google"


def get(r, *names):
    for n in names:
        for k, v in r.items():
            if (k or "").strip().lower() == n.lower() and (v or "").strip():
                return v.strip()
    return ""


def parse_person(r, kind):
    if kind == "linkedin":
        first, last = get(r, "First Name"), get(r, "Last Name")
        name = " ".join(x for x in (first, last) if x)
        return {"name": name, "candidates": [name] if name else [],
                "email": norm(get(r, "Email Address")),
                "linkedin": get(r, "URL"),
                "company": get(r, "Company"),
                "title": get(r, "Position"),
                "connected_on": get(r, "Connected On")}

    email = ""
    for k, v in r.items():
        kl = (k or "").lower()
        if "mail" in kl and "type" not in kl and v:
            for cand in re.split(r"[;,]", v):
                if EMAIL_RE.match(norm(cand)):
                    email = norm(cand)
                    break
        if email:
            break
    cands = [re.sub(r"\s+", " ", (r.get(c) or "").strip())
             for c in GOOGLE_NAME_COLS if (r.get(c) or "").strip()]
    first, last = get(r, "First Name", "Given Name"), get(r, "Last Name", "Family Name")
    if first and last:
        cands.append("{} {}".format(first, last))
    return {"name": max(cands, key=len) if cands else "", "candidates": cands,
            "email": email, "linkedin": get(r, "Website 1 - Value"),
            "company": get(r, "Organization 1 - Name"),
            "title": get(r, "Organization 1 - Title"), "connected_on": ""}


def load_blocklist():
    blocked_emails, blocked_names = {}, {}
    for f in glob.glob(str(NETWORK_DIR / "*.md")) + glob.glob(str(ALUMNI_DIR / "*.md")):
        try:
            t = Path(f).read_text(encoding=ENC, errors="replace")
        except OSError:
            continue
        m = re.search(r"^name:\s*(.+)$", t, re.M)
        who = (m.group(1).strip() if m else Path(f).stem.replace("-", " "))
        n = re.search(r"^network:\s*(.+)$", t, re.M)
        why = "network CRM ({})".format(n.group(1).strip() if n else "unclassified")
        blocked_names[name_key(who)] = why
        for e in ANY_EMAIL_RE.findall(t):
            blocked_emails.setdefault(norm(e), why)

    if DEALS.exists():
        try:
            for d in json.loads(DEALS.read_text(encoding=ENC)).get("deals", []):
                e = norm((d.get("channels") or {}).get("email"))
                if EMAIL_RE.match(e or ""):
                    blocked_emails.setdefault(e, "live Auctus pipeline")
        except (ValueError, OSError):
            pass

    for e in SELF:
        blocked_emails[e] = "Kenneth's own / connector account"
    return blocked_emails, blocked_names


def load_prior(path):
    """The sheet of people already reached out to -- keys by name, email and URL."""
    if not path:
        return set(), set()
    rows = read_rows(path)
    if not rows:
        return set(), set()
    names, emails = set(), set()
    for r in rows:
        for v in r.values():
            v = (v or "").strip()
            if not v:
                continue
            if EMAIL_RE.match(norm(v)):
                emails.add(norm(v))
            elif re.search(r"linkedin\.com/in/", v, re.I):
                names.add(name_key(re.sub(r".*/in/", "", v).strip("/")))
            elif re.match(r"^[A-Za-z][A-Za-z.'\- ]{2,60}$", v) and " " in v:
                names.add(name_key(v))
    return names, emails


def career_flag(p):
    hay = "{} {}".format(p.get("company", ""), p.get("title", "")).lower()
    hits = [k for k in CAREER_FIRMS if k in hay] + [k for k in CAREER_TITLES if k in hay]
    return hits


def main():
    ap = argparse.ArgumentParser(description="Build the Primerica warm list. Class C.")
    ap.add_argument("export", help="LinkedIn Connections.csv or Google Contacts CSV")
    ap.add_argument("--already-contacted", metavar="CSV",
                    help="your existing sheet of people already reached out to")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()

    if not Path(a.export).exists():
        sys.exit("no such file: {}".format(a.export))

    rows = read_rows(a.export)
    if not rows:
        sys.exit("no data rows in {}".format(a.export))
    kind = detect(rows)
    people = [parse_person(r, kind) for r in rows]
    blocked_emails, blocked_names = load_blocklist()
    prior_names, prior_emails = load_prior(a.already_contacted)

    contacts, linkedin_only, review, dropped, prior_hits = [], [], [], [], []
    seen = set()

    for p in people:
        e, n = p["email"], p["name"]
        base = {"name": n, "email": e, "linkedin": p.get("linkedin", ""),
                "company": p.get("company", ""), "title": p.get("title", ""),
                "connected_on": p.get("connected_on", ""),
                "consent_basis": "existing personal relationship (LinkedIn connection)",
                "status": "queued", "touches": 0, "added": date.today().isoformat()}

        if not n and not e:
            dropped.append({**base, "why": "no name and no address"})
            continue
        if e and e in blocked_emails:
            dropped.append({**base, "why": "FIREWALL: " + blocked_emails[e]})
            continue
        hit = next((blocked_names[name_key(c)] for c in p["candidates"]
                    if name_key(c) in blocked_names), None)
        if hit:
            dropped.append({**base, "why": "FIREWALL: " + hit})
            continue
        if e and e.split("@", 1)[0] in ROLE_LOCALPARTS:
            dropped.append({**base, "why": "role mailbox, not a person"})
            continue
        if e and e in seen:
            dropped.append({**base, "why": "duplicate"})
            continue

        if (e and e in prior_emails) or name_key(n) in prior_names:
            base["status"] = "prior_contact"
            prior_hits.append(base)
            continue

        flags = career_flag(p)
        if flags:
            base["career_flags"] = flags[:4]
            review.append(base)
            continue

        if e:
            seen.add(e)
            base["channel"] = "email"
            contacts.append(base)
        else:
            base["channel"] = "linkedin"
            linkedin_only.append(base)

    fw = [d for d in dropped if d["why"].startswith("FIREWALL")]

    print("export        : {}  ({} rows, detected: {})".format(a.export, len(rows), kind))
    if a.already_contacted:
        print("prior sheet   : {}  ({} names, {} emails)".format(
            a.already_contacted, len(prior_names), len(prior_emails)))
    print()
    print("SEND NOW      : {:>5}   email lane, SMTP as kenneth.lionel73@".format(len(contacts)))
    print("PASTE QUEUE   : {:>5}   no email -- LinkedIn note, by hand, 8s each".format(len(linkedin_only)))
    print("REVIEW        : {:>5}   career-adjacent -- YOUR call, one by one".format(len(review)))
    print("ALREADY TOUCHED:{:>5}   on your sheet -- not a first touch".format(len(prior_hits)))
    print("firewalled    : {:>5}   CRM / Auctus / self -- never contactable here".format(len(fw)))
    print("other drops   : {:>5}".format(len(dropped) - len(fw)))

    if review:
        print()
        print("  review sample: " + "; ".join(
            "{} ({} @ {})".format(r["name"], (r["title"] or "?")[:28], (r["company"] or "?")[:22])
            for r in review[:5]))
        print("  These are the S&T/faculty/recruiter side of your graph. A Primerica")
        print("  pitch here is aimed at the same people as the JP Morgan bet.")
    if a.report:
        print()
        for r in review:
            print("   [REVIEW {}] {} -- {} @ {}".format(
                ",".join(r["career_flags"]), r["name"], r["title"], r["company"]))
        for d in dropped:
            print("   [{}] {} <{}>".format(d["why"], d["name"], d["email"]))

    if a.dry_run:
        print("\ndry run -- nothing written.")
        return 0

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "built": date.today().isoformat(), "source_export": str(a.export),
        "source_kind": kind, "prior_sheet": a.already_contacted or None,
        "counts": {"contacts": len(contacts), "linkedin_only": len(linkedin_only),
                   "review": len(review), "prior_contact": len(prior_hits),
                   "firewalled": len(fw)},
        "_firewall": "Anyone in areas/network/contacts, areas/network/alumni, or the "
                     "Auctus deal store is excluded by construction.",
        "_review": "career_flags rows are NOT approved. Move a row into contacts by hand "
                   "only after deciding it is a friend first and a finance contact second.",
        "_linkedin": "linkedin_only rows are drafted and pasted by hand. CLAUDE.md section 6 "
                     "forbids headless-scheduled LinkedIn actions.",
        "contacts": contacts, "linkedin_only": linkedin_only,
        "review": review, "prior_contact": prior_hits,
    }, indent=2), encoding="utf-8")
    print("\nwrote {}".format(OUT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
