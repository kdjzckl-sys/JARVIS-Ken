#!/usr/bin/env python3
""""Your numbers" one-pager for a booked prospect -- Class C, no model, no network.

WHY
---
The course this came from builds a demo for the prospect before the call. The
version Auctus can stand behind is smaller: a page of checkable facts about the
prospect's OWN business (their review response times, their listing gaps, a
public filing), each read on a cited page on a stated date. On the call it gives
Kenneth a real number to open with instead of a generic AI pitch.

THE RULE
--------
Every fact carries a source URL and the date it was read. A fact without both is
REFUSED: the script exits 2, lists every problem, and writes nothing. This is the
same rule as the newsletter (every figure third-party and checkable) and the
proof rule in bin/sop/presentations.json (nothing Auctus did not actually do).
This script does not scrape and does not compute: a human or bosch reads the page,
the script only refuses to let an unsourced number onto the page.

INPUT (JSON)
  {"firm": "Acme Title",
   "facts": [{"claim": "Google reviews with no owner reply, last 12 months",
              "value": "31 of 44",
              "source_url": "https://www.google.com/maps/place/...",
              "read_on": "2026-10-16"}]}

USAGE
  python bin/auctus/your_numbers.py facts.json            # writes areas/auctus/lambo/qualify/<slug>-numbers.md
  python bin/auctus/your_numbers.py facts.json --dry-run  # print, write nothing
  python bin/auctus/your_numbers.py facts.json --out PATH
Exit: 0 written, 2 refused (bad or unsourced fact), 1 unreadable input.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "areas" / "auctus" / "lambo" / "qualify"
STALE_DAYS = 90


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")[:40] or "prospect"


def validate(doc: dict, today: dt.date) -> tuple[list, list]:
    """-> (problems, warnings). Any problem refuses the whole page."""
    problems, warnings = [], []
    if not str(doc.get("firm") or "").strip():
        problems.append("missing 'firm'")
    facts = doc.get("facts")
    if not isinstance(facts, list) or not facts:
        problems.append("'facts' must be a non-empty list")
        return problems, warnings
    for i, f in enumerate(facts, 1):
        tag = f"fact {i}"
        if not isinstance(f, dict):
            problems.append(f"{tag}: not an object")
            continue
        for k in ("claim", "value"):
            if not str(f.get(k) or "").strip():
                problems.append(f"{tag}: missing '{k}'")
        url = str(f.get("source_url") or "").strip()
        u = urlparse(url)
        if not url:
            problems.append(f"{tag}: no source_url -- an unsourced number never goes on the page")
        elif u.scheme not in ("http", "https") or not u.netloc:
            problems.append(f"{tag}: source_url {url!r} is not an http(s) URL")
        raw = str(f.get("read_on") or "").strip()
        if not raw:
            problems.append(f"{tag}: no read_on date -- say when the page was read")
            continue
        try:
            d = dt.date.fromisoformat(raw)
        except ValueError:
            problems.append(f"{tag}: read_on {raw!r} is not YYYY-MM-DD")
            continue
        if d > today:
            problems.append(f"{tag}: read_on {raw} is in the future")
        elif (today - d).days > STALE_DAYS:
            warnings.append(f"{tag}: read {(today - d).days} days ago -- re-read before quoting it")
    return problems, warnings


def render(doc: dict, warnings: list, today: dt.date) -> str:
    out = [f"# Your numbers: {doc['firm']}", "",
           f"_Prepared {today.isoformat()}. Every line is a public fact read on the cited page on the "
           "date shown. None of it is a result Auctus produced or a benchmark._", ""]
    for f in doc["facts"]:
        out.append(f"- **{f['value']}**: {f['claim']}. Source: {f['source_url']} (read {f['read_on']})")
    if warnings:
        out += ["", "## Re-check before the call", ""] + [f"- {w}" for w in warnings]
    out += ["", "## On the call", "",
            "Open with the first number and ask what it costs them in a normal month. "
            "Let them answer before saying anything about software. "
            "If they dispute a number, the source link is right here: read it together.", ""]
    return "\n".join(out)


def main(argv=None, today: dt.date | None = None) -> int:
    ap = argparse.ArgumentParser(description="Sourced-facts one-pager for a booked prospect. Class C.")
    ap.add_argument("facts", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    today = today or dt.date.today()
    try:
        doc = json.loads(a.facts.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"unreadable {a.facts}: {e}", file=sys.stderr)
        return 1
    problems, warnings = validate(doc if isinstance(doc, dict) else {}, today)
    if problems:
        print("REFUSED -- nothing written:", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        return 2
    md = render(doc, warnings, today)
    if a.dry_run:
        sys.stdout.write(md)
        return 0
    path = a.out or OUT_DIR / f"{slugify(doc['firm'])}-numbers.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(md, encoding="utf-8")
    print(f"wrote {path}" + (f" ({len(warnings)} stale fact(s) flagged)" if warnings else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
