#!/usr/bin/env python3
"""Export the network-outreach email roster.

Writes areas/network/email-roster.md and .csv from the contact files.
Class C -- deterministic, no model, no network.

Tiers, in the CRM's own language:
  VERIFIED  email:          a personal address retrieved from a first-party page
  PATTERN   email_pattern:  a HYPOTHESIS. Never observed. Not a send route.
  ORG       inbox:          reaches the organisation, not the person
  NONE      nothing public was found
"""
import re
import os
import csv
import glob

REAL = r"C:\Users\lionelke\Downloads\JARVIS"
ROOT = os.environ.get("CRM_ROOT", REAL)
OUT = os.path.join(ROOT, "areas", "network")
TODAY = "2026-09-17"

LANE_ORDER = ["s-and-t", "auctus", "college", "faculty", "alt-ego"]
PRI = {"high": 0, "medium": 1, "low": 2, "": 3}


def get(fm, k):
    m = re.search(r"^" + k + r":[ \t]*(.*)$", fm, re.M)
    return m.group(1).strip().strip('"').strip("'") if m else ""


rows = []
for path in sorted(glob.glob(os.path.join(ROOT, "areas", "network", "contacts", "*.md"))):
    if os.path.basename(path).lower() == "readme.md":
        continue
    text = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        continue
    fm = m.group(1)
    name = get(fm, "name")
    if not name:
        continue
    email, pat, inbox = get(fm, "email"), get(fm, "email_pattern"), get(fm, "inbox")
    tier = ("VERIFIED" if email else "PATTERN" if pat
            else "ORG" if inbox else "NONE")
    rows.append({
        "lane": get(fm, "network"), "name": name, "firm": get(fm, "firm"),
        "role": get(fm, "role"), "seniority": get(fm, "tier"),
        "priority": get(fm, "priority"), "tier": tier,
        "email": email or pat or inbox or "",
        "source": get(fm, "email_source") or get(fm, "email_pattern_basis") or "",
        "linkedin": get(fm, "linkedin"), "channel": get(fm, "channel"),
        "first_touch": get(fm, "first_touch"), "next_touch": get(fm, "next_touch"),
        "file": os.path.basename(path),
    })

rows.sort(key=lambda r: (LANE_ORDER.index(r["lane"]) if r["lane"] in LANE_ORDER else 9,
                         {"VERIFIED": 0, "PATTERN": 1, "ORG": 2, "NONE": 3}[r["tier"]],
                         PRI.get(r["priority"], 3), r["name"]))

with open(os.path.join(OUT, "email-roster.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)


def count(pred, rs):
    return sum(1 for r in rs if pred(r))


L = []
L.append("---")
L.append("type: email-roster")
L.append("owner: extro")
L.append("generated: " + TODAY)
L.append("generator: bin/network/export_roster.py")
L.append("---")
L.append("")
L.append("# Email roster — network outreach")
L.append("")
L.append("Generated " + TODAY + ". **Derived file — do not hand-edit.** The contact")
L.append("files under `contacts/` are the source of truth; regenerate after changing one.")
L.append("")
L.append("Four tiers, and the difference between the first two is the whole point:")
L.append("")
L.append("| Tier | Field | What it means |")
L.append("|---|---|---|")
L.append("| **VERIFIED** | `email:` | Retrieved from a first-party page. Sendable today. |")
L.append("| **PATTERN** | `email_pattern:` | A **hypothesis**, never observed. Not a send route. |")
L.append("| **ORG** | `inbox:` | Reaches the organisation, not the person. |")
L.append("| **NONE** | — | Nothing public was found. LinkedIn or no contact. |")
L.append("")
L.append("## Coverage")
L.append("")
L.append("| Lane | VERIFIED | PATTERN | ORG | NONE | Total |")
L.append("|---|---|---|---|---|---|")
for lane in LANE_ORDER:
    rs = [r for r in rows if r["lane"] == lane]
    if not rs:
        continue
    L.append("| `%s` | %d | %d | %d | %d | %d |" % (
        lane,
        count(lambda r: r["tier"] == "VERIFIED", rs),
        count(lambda r: r["tier"] == "PATTERN", rs),
        count(lambda r: r["tier"] == "ORG", rs),
        count(lambda r: r["tier"] == "NONE", rs), len(rs)))
L.append("| **TOTAL** | **%d** | **%d** | **%d** | **%d** | **%d** |" % (
    count(lambda r: r["tier"] == "VERIFIED", rows),
    count(lambda r: r["tier"] == "PATTERN", rows),
    count(lambda r: r["tier"] == "ORG", rows),
    count(lambda r: r["tier"] == "NONE", rows), len(rows)))
L.append("")

for lane in LANE_ORDER:
    rs = [r for r in rows if r["lane"] == lane]
    if not rs:
        continue
    L.append("## `" + lane + "`")
    L.append("")
    for tier, head in [("VERIFIED", "Verified — sendable"),
                       ("PATTERN", "Pattern — hypothesis, do not send"),
                       ("ORG", "Org inbox only — reaches the firm, not the person"),
                       ("NONE", "No address found")]:
        sub = [r for r in rs if r["tier"] == tier]
        if not sub:
            continue
        L.append("### " + head + " (" + str(len(sub)) + ")")
        L.append("")
        if tier == "NONE":
            L.append("| Name | Firm | Pri | LinkedIn |")
            L.append("|---|---|---|---|")
            for r in sub:
                li = "yes" if r["linkedin"] else "—"
                L.append("| %s | %s | %s | %s |" % (
                    r["name"], r["firm"][:52], r["priority"] or "—", li))
        else:
            L.append("| Name | Firm | Pri | Address |")
            L.append("|---|---|---|---|")
            for r in sub:
                L.append("| %s | %s | %s | `%s` |" % (
                    r["name"], r["firm"][:52], r["priority"] or "—", r["email"]))
        L.append("")

with open(os.path.join(OUT, "email-roster.md"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(L) + "\n")

print("wrote areas/network/email-roster.md and .csv  (%d contacts)" % len(rows))
print("VERIFIED %d | PATTERN %d | ORG %d | NONE %d" % (
    count(lambda r: r["tier"] == "VERIFIED", rows),
    count(lambda r: r["tier"] == "PATTERN", rows),
    count(lambda r: r["tier"] == "ORG", rows),
    count(lambda r: r["tier"] == "NONE", rows)))
