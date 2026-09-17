# -*- coding: utf-8 -*-
"""Sweep Kenneth's own LinkedIn data export for the network the CRM cannot see.
Class C: no LLM, no keys, NO NETWORK. Reads a local zip and local markdown, nothing else.

    python bin/network/linkedin_graph.py gap          # ranked: who is missing from the CRM
    python bin/network/linkedin_graph.py thread <name-substring>   # the full message history
    python bin/network/linkedin_graph.py firm <substring>          # everyone at one firm
    python bin/network/linkedin_graph.py stats        # coverage: graph vs CRM

WHY THIS EXISTS — and it is worth stating precisely, because the failure it fixes was expensive.

On 2026-09-17 a people-map pass swept all 248 files in `areas/network/contacts/` for "Santander"
and reported, correctly: **zero contacts**, "no second candidate", "no named CIB contact is
sourceable first-party." Every sentence was true of the CRM.

Kenneth had FOUR first-degree Santander connections, THREE of them FINRA-verified inside the CIB
broker-dealer, and he had **already spoken by phone with a Managing Director there**.

The CRM is a hand-written index of 248 people. The graph is 1,124 connections with a full message
archive, and it was sitting unread in `~/Downloads`. **A zero from the CRM is a statement about the
index, not about the network** — and this tool exists so no pass ever confuses the two again.

WHAT THIS IS NOT.
  * **A connection is not a relationship.** `accepted` means someone clicked a button. The rank
    below separates `REPLIED` from `SENT-NO-REPLY` from `NEVER-MESSAGED` precisely because those
    are three different things and only the first is evidence of anything.
  * **Not a sourcing tool.** It reads what Kenneth already has. It never fetches, never enriches,
    never guesses an email address.
  * **Not an outreach queue.** It ranks a gap. `extro` decides who enters the CRM, the level model
    in `os/career/outreach/levels.json` decides what may be asked, and `/pitch` gates the wording.

PRIVACY. The export is Kenneth's own personal data about real people. This writes only inside the
repo, prints only to his terminal, and sends nothing anywhere.

Python: C:\\Users\\lionelke\\AppData\\Local\\Python\\bin\\python.exe
"""

import argparse
import csv
import glob
import io
import os
import re
import sys
import zipfile

csv.field_size_limit(10 ** 7)

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
CONTACTS = os.path.join(REPO, "areas", "network", "contacts")
DOWNLOADS = os.path.join(os.path.expanduser("~"), "Downloads")
OUT_CSV = os.path.join(REPO, "areas", "network", "graph-gap.csv")

ME = "Kenneth Lionel"

# Firms worth surfacing: bulge/EB/middle-market banks, the big asset managers, and the
# market-makers and multistrats. DELIBERATELY a named list, not a keyword like "capital" —
# "capital" matches half of LinkedIn and would drown the signal it exists to find.
FIRMS = re.compile(
    r"goldman|morgan stanley|j\.?p\.? ?morgan|jpmorgan|bank of america|merrill|citi\b|citigroup|"
    r"wells fargo|barclays|deutsche bank|ubs\b|credit suisse|hsbc|bnp|societe generale|nomura|"
    r"mizuho|smbc|rbc\b|td securities|bmo\b|scotiabank|santander|jefferies|lazard|evercore|"
    r"moelis|centerview|houlihan|perella|pjt\b|guggenheim|rothschild|greenhill|william blair|"
    r"piper sandler|raymond james|stifel|baird|truist|pnc\b|keybanc|bny\b|state street|northern trust|"
    r"blackstone|kkr|carlyle|apollo|ares\b|tpg\b|warburg|bain capital|blackrock|pimco|vanguard|"
    r"fidelity|t\.? rowe|invesco|nuveen|alliancebernstein|wellington|schroders|janus|neuberger|"
    r"lord abbett|pgim|prudential|metlife|new york life|nyl\b|"
    r"citadel|point72|millennium|balyasny|two sigma|de shaw|jane street|hudson river|jump trading|"
    r"drw\b|imc\b|optiver|sig\b|susquehanna|flow traders|virtu|tower research|verition|"
    r"marshall wace|man group|brevan|elliott|third point|pershing|bridgewater",
    re.I)

# The compass lane. A trading/markets seat outranks an equally senior seat in ops or tech,
# because it is the seat Kenneth is trying to sit in.
MARKETS = re.compile(
    r"\btrading\b|\btrader\b|sales\s*(&|and)?\s*trading|\bmarkets\b|derivativ|"
    r"\bequit(y|ies)\b|fixed income|\bficc\b|\bfx\b|prime brokerage|securities financing|"
    r"electronic sales|credit trading|portfolio manager|\bresearch\b|strategist|quant",
    re.I)

SENIOR = re.compile(
    r"managing director|\bmd\b|head of|global head|partner\b|chief|principal\b|"
    r"executive director|\bed\b|senior vice president|\bsvp\b|vice president|\bvp\b|\bdirector\b",
    re.I)

# Titles that match SENIOR/MARKETS but are the wrong function entirely. "Branch Manager" and
# "Wealth Management Platforms" are retail; "Operational Risk" and "Vendor Management" are not
# a desk. Kept out of the top band so the ranking stays honest.
OFF_DESK = re.compile(
    r"branch|retail|wealth management (platform|finance)|private bank|operational risk|"
    r"vendor management|audit|compliance|facilit|human resources|marketing|"
    r"expense management|governance|sustainability|control framework",
    re.I)


def find_export(explicit=None):
    """Newest LinkedIn export. A stale export silently reports stale seats.

    Accepts EITHER the .zip or an already-extracted folder. That is not defensive
    programming for its own sake: on this box `Complete_LinkedInDataExport_09-06-2026.zip`
    is a DIRECTORY that Windows unpacked in place next to a `.zip.zip`, and a zip-only
    reader dies on it with PermissionError — which reads exactly like "no data" if the
    caller is not paying attention.
    """
    if explicit:
        return explicit
    cands = [c for c in glob.glob(os.path.join(DOWNLOADS, "Complete_LinkedInDataExport_*"))
             if os.path.isdir(c) or (c.endswith(".zip") and not c.endswith(".zip.zip"))]
    cands = [c for c in cands
             if os.path.isdir(c) and os.path.exists(os.path.join(c, "Connections.csv"))
             or os.path.isfile(c)]
    if not cands:
        raise SystemExit(
            "no LinkedIn export found in %s\n"
            "  Get one: LinkedIn > Settings > Data privacy > Get a copy of your data >\n"
            "  'Download larger data archive'. It arrives by email in ~10 minutes." % DOWNLOADS)
    return max(cands, key=os.path.getmtime)


def _rows(text):
    """Connections.csv carries a notes preamble before the real header row."""
    lines = text.split("\n")
    start = 0
    for i, line in enumerate(lines[:12]):
        if line.lower().startswith(("first name", "conversation id", "from,")):
            start = i
            break
    return [r for r in csv.DictReader(lines[start:]) if any(r.values())]


def load(path):
    """Returns (connections, messages) from a zip OR an extracted folder."""
    if os.path.isdir(path):
        def read(name, required=True):
            for fn in os.listdir(path):
                if fn.lower() == name:
                    with open(os.path.join(path, fn), encoding="utf-8", errors="replace") as f:
                        return _rows(f.read())
            if required:
                raise SystemExit("%s has no %s — is this a LinkedIn export?" % (path, name))
            return []
    else:
        zf = zipfile.ZipFile(path)
        names = {n.lower(): n for n in zf.namelist()}

        def read(name, required=True):
            if name not in names:
                if required:
                    raise SystemExit("%s has no %s — is this a LinkedIn export?" % (path, name))
                return []
            with zf.open(names[name]) as fh:
                return _rows(io.TextIOWrapper(fh, encoding="utf-8", errors="replace").read())

    return read("connections.csv"), read("messages.csv", required=False)


def crm_slugs():
    out = set()
    for p in glob.glob(os.path.join(CONTACTS, "*.md")):
        out.add(os.path.basename(p)[:-3].lower())
    return out


def slug(first, last):
    s = ("%s-%s" % (first, last)).lower()
    return re.sub(r"[^a-z0-9-]", "", s.replace(" ", "-"))


def thread_state(name, msgs_by_person):
    ms = msgs_by_person.get(name)
    if not ms:
        return "NEVER-MESSAGED", 0
    replied = any((m.get("FROM") or "").strip() == name for m in ms)
    return ("REPLIED" if replied else "SENT-NO-REPLY"), len(ms)


def build(path):
    conns, msgs = load(path)
    by_person = {}
    for m in msgs:
        for who in (m.get("FROM"), m.get("TO")):
            who = (who or "").strip()
            if who and who != ME:
                by_person.setdefault(who, []).append(m)

    known = crm_slugs()
    rows = []
    for c in conns:
        first = (c.get("First Name") or "").strip()
        last = (c.get("Last Name") or "").strip()
        if not first and not last:
            continue
        company = (c.get("Company") or "").strip()
        position = (c.get("Position") or "").strip()
        if not FIRMS.search(company + " " + position):
            continue
        name = ("%s %s" % (first, last)).strip()
        state, n = thread_state(name, by_person)
        rows.append({
            "name": name,
            "company": company,
            "position": position,
            "connected": (c.get("Connected On") or "").strip(),
            "url": (c.get("URL") or "").strip(),
            "in_crm": slug(first, last) in known,
            "state": state,
            "msgs": n,
            "markets": bool(MARKETS.search(position)) and not OFF_DESK.search(position),
            "senior": bool(SENIOR.search(position)) and not OFF_DESK.search(position),
        })
    return rows


def rank(r):
    """A reply outranks everything. Then a markets seat. Then seniority.

    The ordering is the argument: an answered message is the only evidence in this dataset
    that a person will engage, and it cannot be manufactured by picking a better title.
    """
    return (
        0 if r["state"] == "REPLIED" else (1 if r["state"] == "SENT-NO-REPLY" else 2),
        0 if r["markets"] else 1,
        0 if r["senior"] else 1,
        -r["msgs"],
        r["name"],
    )


def p(s, width=None):
    s = (s or "").encode("ascii", "replace").decode()
    return s[:width] if width else s


def cmd_stats(a):
    rows = build(find_export(a.export))
    conns, _ = load(find_export(a.export))
    tot = len([c for c in conns if (c.get("First Name") or c.get("Last Name"))])
    in_crm = sum(1 for r in rows if r["in_crm"])
    print("  export            : %s" % find_export(a.export))
    print("  connections       : %d" % tot)
    print("  CRM contact files : %d" % len(crm_slugs()))
    print()
    print("  at a named bank / fund / market-maker : %d" % len(rows))
    print("    already in the CRM                  : %d" % in_crm)
    print("    MISSING from the CRM                : %d" % (len(rows) - in_crm))
    print()
    for st in ("REPLIED", "SENT-NO-REPLY", "NEVER-MESSAGED"):
        sub = [r for r in rows if r["state"] == st]
        print("  %-15s %4d   (markets seat: %d)"
              % (st, len(sub), sum(1 for r in sub if r["markets"])))
    print()
    print("  A connection is not a relationship. REPLIED is the only column that is evidence.")
    return 0


def cmd_gap(a):
    rows = [r for r in build(find_export(a.export)) if not r["in_crm"]]
    if a.markets:
        rows = [r for r in rows if r["markets"]]
    rows.sort(key=rank)
    if a.limit:
        rows = rows[: a.limit]
    cur = None
    for r in rows:
        if r["state"] != cur:
            cur = r["state"]
            print("\n  === %s ===" % cur)
        flag = ("MKTS" if r["markets"] else ("sr" if r["senior"] else "  "))
        print("  %-4s %-26s | %-28s | %-46s | %s%s"
              % (flag, p(r["name"], 26), p(r["company"], 28), p(r["position"], 46),
                 r["connected"], ("  [%d msgs]" % r["msgs"]) if r["msgs"] else ""))
    if a.csv:
        os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
        with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["name"])
            w.writeheader()
            w.writerows(rows)
        print("\n  wrote %s" % OUT_CSV)
    print("\n  %d in the gap. Nothing here has entered the CRM and nothing here is a draft." % len(rows))
    return 0


def cmd_firm(a):
    if not a.rest:
        print("usage: linkedin_graph.py firm <substring>")
        return 2
    needle = " ".join(a.rest).lower()
    rows = [r for r in build(find_export(a.export))
            if needle in (r["company"] + " " + r["position"]).lower()]
    rows.sort(key=rank)
    for r in rows:
        print("  %-26s | %-34s | %-46s | %s | %s%s"
              % (p(r["name"], 26), p(r["company"], 34), p(r["position"], 46),
                 r["connected"], r["state"], "  [in CRM]" if r["in_crm"] else ""))
    print("\n  %d connection(s) matching %r." % (len(rows), needle))
    return 0


def cmd_thread(a):
    """The actual message history. This is the file the CRM should have been reading."""
    if not a.rest:
        print("usage: linkedin_graph.py thread <name-substring>")
        return 2
    needle = " ".join(a.rest).lower()
    _conns, msgs = load(find_export(a.export))
    hits = [m for m in msgs
            if needle in ((m.get("FROM") or "") + " " + (m.get("TO") or "")).lower()]
    hits.sort(key=lambda m: m.get("DATE") or "")
    for m in hits:
        who = p((m.get("FROM") or "").strip(), 22)
        print("  [%s] %-22s %s" % (m.get("DATE", "")[:16], who,
                                   p(re.sub(r"\s+", " ", m.get("CONTENT", "")), 1000)))
    print("\n  %d message(s)." % len(hits))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["gap", "stats", "firm", "thread"])
    ap.add_argument("rest", nargs="*")
    ap.add_argument("--export", help="path to a specific Complete_LinkedInDataExport_*.zip")
    ap.add_argument("--markets", action="store_true", help="gap: markets/trading seats only")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--csv", action="store_true", help="gap: also write areas/network/graph-gap.csv")
    a = ap.parse_args()
    return {"gap": cmd_gap, "stats": cmd_stats,
            "firm": cmd_firm, "thread": cmd_thread}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
