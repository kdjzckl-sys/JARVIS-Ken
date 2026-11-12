# -*- coding: utf-8 -*-
"""One-door-per-firm release check. Class C, read-only (never writes a contact file: extro is the single writer).

    py -3 bin/career/door_release.py                 # S&T CRM (crm: st), table
    py -3 bin/career/door_release.py --crm all       # every lane
    py -3 bin/career/door_release.py --json          # machine output for the weekly run / extro
    py -3 bin/career/door_release.py --stage         # append today's releases to os/career/common-ground/extro-fixes.md

Rule (Kenneth ratified 2026-11-12, os/career/common-ground/door-release.md). A contact with `blocked_by: <door>.md` is
released when the door ahead:
  1. had a conversation: a reply or booked call in areas/network/learning/outcomes.jsonl, or status active/replied/
     booked/met/warm in its frontmatter;
  2. is stale: 21+ days since its first touch with no reply, and its follow-up was sent or is overdue
     (next_touch passed);
  3. is closed: status dropped/dead/parked, or the file is missing.
A door that was never sent (no first_touch) is not released here; the next person is Kenneth's pick. On 2026-11-12
he chose the shared-interest person for RBC, SIG and HSBC, which the report marks "never-sent".
Only ONE contact per firm is released per door (the highest `priority`, then the earliest sourced); the rest are
re-pointed at the released one, so the firm still hears from one person at a time.
"""
import argparse
import datetime as dt
import io
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CONTACTS = REPO / "areas" / "network" / "contacts"
LEDGER = REPO / "areas" / "network" / "learning" / "outcomes.jsonl"
FIXES = REPO / "os" / "career" / "common-ground" / "extro-fixes.md"
STALE_DAYS = 21
TALKED = {"active", "replied", "booked", "met", "warm", "engaged"}
CLOSED = {"dropped", "dead", "parked", "closed"}
PRIO = {"high": 0, "medium": 1, "med": 1, "low": 2}


def front(path):
    t = io.open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    out = {}
    for ln in (m.group(1) if m else "").splitlines():
        km = re.match(r"^([a-z_]+):\s*(.*)$", ln)
        if km:
            v = re.sub(r"\s+#.*$", "", km.group(2)).strip().strip('"').strip("'")
            out[km.group(1)] = v
    return out


def day(s):
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


def ledger():
    rows = {}
    if LEDGER.exists():
        for ln in io.open(LEDGER, encoding="utf-8"):
            if ln.strip():
                d = json.loads(ln)
                rows.setdefault(d.get("id"), []).append(d)
    return rows


def door_state(slug, today, led):
    p = CONTACTS / slug
    if not p.exists():
        return "closed", "door file missing"
    f = front(p)
    st = (f.get("status") or "").lower()
    rows = led.get(slug[:-3], [])
    if any(r.get("replied_at") or r.get("call_booked_at") for r in rows) or st in TALKED:
        when = next((r.get("replied_at") or r.get("call_booked_at") for r in rows if r.get("replied_at") or r.get("call_booked_at")), "")
        return "talked", "conversation logged %s (status %s)" % (when or "?", st or "?")
    if st in CLOSED:
        return "closed", "status %s" % st
    ft = day(f.get("first_touch")) or day(max((r.get("sent_at") or "" for r in rows), default=""))
    if not ft:
        return "never-sent", "no first touch (planned %s)" % (f.get("planned_first_touch") or f.get("next_touch") or "none")
    age = (today - ft).days
    nt = day(f.get("next_touch"))
    if age >= STALE_DAYS and (nt is None or nt <= today):
        return "stale", "first touch %s, %d days, no reply" % (ft, age)
    return "open", "first touch %s, %d days (stale on %s)" % (ft, age, ft + dt.timedelta(days=STALE_DAYS))


def run(crm, today):
    led = ledger()
    blocked = {}
    for p in sorted(CONTACTS.glob("*.md")):
        f = front(p)
        bb = f.get("blocked_by", "")
        if not bb.endswith(".md"):
            continue
        if crm != "all" and f.get("crm") != crm:
            continue
        if (f.get("status") or "").lower() in CLOSED or f.get("first_touch"):
            continue
        blocked.setdefault(bb, []).append((PRIO.get((f.get("priority") or "").lower(), 1), f.get("sourced") or "9999", p.name, f.get("firm", "")))
    out = []
    for door, people in sorted(blocked.items()):
        state, why = door_state(door, today, led)
        people.sort()
        nxt = people[0][2]
        out.append({"door": door, "state": state, "why": why, "firm": people[0][3],
                    "release": nxt if state in ("talked", "stale", "closed") else None,
                    "repoint": [x[2] for x in people[1:]] if state in ("talked", "stale", "closed") else [],
                    "waiting": [x[2] for x in people]})
    return out


def stage(rows, today):
    rel = [r for r in rows if r["release"]]
    if not rel:
        print("nothing to stage")
        return
    t = io.open(FIXES, encoding="utf-8").read()
    if "door release %s" % today in t:
        print("already staged today")
        return
    items = []
    for r in rel:
        items.append("- **door release %s: %s** (%s; door %s %s): clear `blocked_by`, give it the next free "
                     "`planned_first_touch` slot, and add a dated log line naming the rule. %s" % (
                         today, r["release"], r["firm"], r["door"], r["why"],
                         ("Re-point " + ", ".join(r["repoint"]) + " to `blocked_by: " + r["release"] + "`.") if r["repoint"] else ""))
    block = "\n".join(items) + "\n"
    t = t.replace("## Open\n\n", "## Open\n\n" + block, 1)
    io.open(FIXES, "w", encoding="utf-8", newline="\n").write(t)
    print("staged %d releases in %s" % (len(rel), FIXES.relative_to(REPO)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--crm", default="st")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--stage", action="store_true")
    ap.add_argument("--today", default=dt.date.today().isoformat())
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.today)
    rows = run(a.crm, today)
    if a.json:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
    else:
        for r in rows:
            print("%-11s %-30s %-28s waiting %d  -> %s" % (r["state"].upper(), r["door"], r["firm"][:28], len(r["waiting"]),
                                                     r["release"] or "-"))
            print("            %s" % r["why"])
    if a.stage:
        stage(rows, a.today)


if __name__ == "__main__":
    main()
