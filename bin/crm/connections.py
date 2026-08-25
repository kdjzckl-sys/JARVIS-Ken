#!/usr/bin/env python3
"""LinkedIn connections triage — turn the export into a ranked work list.

The CRM holds 121 contacts. 120 are `entry: sourced` — strangers extro found and
verified. **Zero** are `entry: known`. The schema has carried an `entry: known`
path with a `how_kenneth_knows` field since day one and nothing has ever used it.

Meanwhile Kenneth has an accepted 1st-degree network he has never worked. Those
people already said yes. There is no connection request to clear, no seat to
verify from a regulator, no cold-open to justify. It is the warmest list in the
building and it is not in the CRM at all.

This reads LinkedIn's own data export — the file Kenneth requests and downloads
himself. No API, no scraping, no logged-in session, nothing CLAUDE.md section 6
forbids. It is his data, handed over by LinkedIn on request.

It does NOT write `contacts/*.md`. Per CRM-SPEC extro is the single writer
there. This emits a staging file extro converts on its next pass.

Get the export:
  LinkedIn -> Settings & Privacy -> Data Privacy -> Get a copy of your data
  -> pick "Connections" specifically (not the full archive; Connections is
  fast-tracked and usually arrives in ~10 minutes rather than 24 hours)

Usage:
  python bin/crm/connections.py --csv ~/Downloads/Connections.csv
  python bin/crm/connections.py --csv <f> --tier A      # markets seats only
  python bin/crm/connections.py --csv <f> --out stage.md
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import re
import sys
import unicodedata
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

REPO = Path(__file__).resolve().parents[2]
CONTACTS = REPO / "areas" / "network" / "contacts"

# Tier A — an actual markets seat. This is the career target (CLAUDE.md s1:
# "S&T at an investment bank, or S&T in asset management").
TIER_A = [
    "trader", "trading", "sales & trading", "sales and trading", "s&t",
    "portfolio manager", "portfolio management", "market maker", "market making",
    "quant", "quantitative", "derivatives", "fixed income", "equities",
    "securities", "execution", "buy side", "sell side", "hedge fund",
]
# Tier B — finance adjacent. Real value, one hop from the target.
TIER_B = [
    "investment bank", "investment banking", "ib ", "m&a", "private equity",
    "venture", "credit", "asset management", "wealth", "research analyst",
    "equity research", "capital markets", "treasury", "risk", "actuar",
    "financial analyst", "finance", "banking", "investor", "capital",
    "economist", "economics", "strategist", "macro", "rates", "fx",
]
SCHOOL = ["seton hall", "stillman"]

# LinkedIn puts a "Notes:" preamble above the real header. Its length has
# changed over the years, so the header row is located rather than skipped.
HEADER_KEY = "first name"


def strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s)
                   if not unicodedata.combining(c))


def norm_name(s: str) -> str:
    s = strip_accents(s).lower()
    s = re.sub(r"\b(jr|sr|ii|iii|iv|phd|cfa|cpa|mba|dr|mr|ms|mrs)\b", " ", s)
    toks = [w for w in re.sub(r"[^a-z ]", " ", s).split() if len(w) > 1]
    return " ".join(toks)


def read_export(path: Path) -> list[dict]:
    raw = path.read_text(encoding="utf-8-sig", errors="replace")
    lines = raw.splitlines()
    start = next((i for i, ln in enumerate(lines)
                  if HEADER_KEY in ln.lower() and "," in ln), None)
    if start is None:
        raise SystemExit(
            f"no header row found in {path.name}. Expected a line containing "
            "'First Name'. Is this the Connections export?"
        )
    return list(csv.DictReader(io.StringIO("\n".join(lines[start:]))))


def existing_names() -> set[str]:
    out = set()
    if not CONTACTS.is_dir():
        return out
    for p in CONTACTS.glob("*.md"):
        m = re.search(r"^name:\s*(.+)$", p.read_text(encoding="utf-8-sig",
                                                     errors="replace"), re.M)
        if m:
            out.add(norm_name(m.group(1).strip()))
    return out


def tier_of(position: str, company: str) -> tuple[str, str]:
    hay = f"{position} {company}".lower()
    for kw in TIER_A:
        if kw in hay:
            return "A", kw
    for kw in TIER_B:
        if kw in hay:
            return "B", kw
    return "C", ""


def parse_connected(s: str) -> dt.date | None:
    for fmt in ("%d %b %Y", "%d %B %Y", "%Y-%m-%d", "%m/%d/%y", "%m/%d/%Y"):
        try:
            return dt.datetime.strptime(s.strip(), fmt).date()
        except (ValueError, AttributeError):
            continue
    return None


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Triage the LinkedIn connections export.")
    ap.add_argument("--csv", required=True, help="path to Connections.csv")
    ap.add_argument("--tier", help="only this tier: A | B | C")
    ap.add_argument("--out", help="write staging markdown here")
    ap.add_argument("--today", help="override today (YYYY-MM-DD)")
    args = ap.parse_args(argv)

    path = Path(args.csv).expanduser()
    if not path.is_absolute():
        path = Path.cwd() / path
    if not path.exists():
        print(f"not found: {path}", file=sys.stderr)
        return 3

    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    rows = read_export(path)
    known = existing_names()

    people, dupes, nameless = [], 0, 0
    for r in rows:
        first = (r.get("First Name") or "").strip()
        last = (r.get("Last Name") or "").strip()
        name = f"{first} {last}".strip()
        if not name:
            # A connection who has since deleted or restricted their profile.
            nameless += 1
            continue
        if norm_name(name) in known:
            dupes += 1
            continue

        pos = (r.get("Position") or "").strip()
        co = (r.get("Company") or "").strip()
        tier, why = tier_of(pos, co)
        when = parse_connected(r.get("Connected On") or "")
        hay = f"{pos} {co}".lower()
        people.append({
            "name": name, "position": pos, "company": co, "tier": tier, "why": why,
            "url": (r.get("URL") or "").strip(),
            "email": (r.get("Email Address") or "").strip(),
            "when": when,
            "months": ((today - when).days // 30) if when else None,
            "school": any(s in hay for s in SCHOOL),
        })

    if args.tier:
        people = [p for p in people if p["tier"] == args.tier.upper()]

    order = {"A": 0, "B": 1, "C": 2}
    people.sort(key=lambda p: (order[p["tier"]], not p["school"],
                               -(p["months"] or 0), p["name"]))

    by = {t: sum(1 for p in people if p["tier"] == t) for t in "ABC"}
    L = [f"# LinkedIn connections — triage {today}", "",
         f"Source: `{path.name}` · {len(rows)} rows · **{len(people)} new** "
         f"(A {by['A']} · B {by['B']} · C {by['C']})",
         f"Skipped: {dupes} already in the CRM · {nameless} with no name "
         "(deleted or restricted profiles).", "",
         "These are **1st-degree connections Kenneth has never spoken to.** They",
         "are `entry: known`, not `sourced` — the five-field sourcing gate does not",
         "apply, because there is nothing to verify about how he reached them. What",
         "each one needs instead is a `how_kenneth_knows` line.", "",
         "**A reconnect is not a cold open.** These people accepted a connection and",
         "then heard nothing for months. A message pretending this is a first",
         "meeting reads worse than a cold note. Name the gap, then ask one thing.", "",
         "extro converts this into `contacts/<slug>.md`. This file writes nothing.",
         "", "---", ""]

    labels = {"A": "Tier A — markets seats", "B": "Tier B — finance adjacent",
              "C": "Tier C — everyone else"}
    for t in "ABC":
        grp = [p for p in people if p["tier"] == t]
        if not grp:
            continue
        L += [f"## {labels[t]} ({len(grp)})", ""]
        if t == "C":
            L += ["_Not worthless — just not the S&T thesis. Skim for anyone whose "
                  "seat the title does not capture._", ""]
        for p in grp:
            age = f"{p['months']}mo dormant" if p["months"] is not None else "date unknown"
            bits = [age]
            if p["school"]:
                bits.append("**Seton Hall**")
            if p["why"]:
                bits.append(f"matched `{p['why']}`")
            if p["email"]:
                bits.append("has email")
            L += [f"- [ ] **{p['name']}** — {p['position'] or '(no title)'}"
                  f" @ {p['company'] or '(no company)'}  ",
                  f"  {' · '.join(bits)}  ",
                  f"  {p['url'] or '(no profile URL)'}"]
        L += [""]

    doc = "\n".join(L)
    if args.out:
        out = Path(args.out)
        if not out.is_absolute():
            out = REPO / out
        out.write_text(doc, encoding="utf-8")
        print(f"new {len(people)} (A {by['A']} · B {by['B']} · C {by['C']}) · "
              f"skipped {dupes} dupes, {nameless} nameless -> {out}")
    else:
        print(doc)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
