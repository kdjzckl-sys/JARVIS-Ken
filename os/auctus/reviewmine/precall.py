"""Pre-call review read: every lead that booked a call gets its public 1-2 star reviews read and sorted into the four
leaks before the call, so render.py --lead can put "Your reviews, read" into its playbook.

Kenneth 2026-11-21: "the review miner should handle that" (the playbooks promise: before the call, we read your
public Google reviews). Run from os/auctus/outreach/morning.ps1. At most --max leads a run, human-paced; stops at the
first sign-in wall (exit 3) and tries again tomorrow. A lead read in the last 14 days is skipped.

  py -3 -I os/auctus/reviewmine/precall.py            # leads at stage meeting / proposal
  py -3 -I os/auctus/reviewmine/precall.py --dry-run  # list who would be read
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
DEALS = REPO / "areas" / "auctus" / "lambo" / "deals.json"
OUT = HERE / "out"
CITY = re.compile(r"(?:·|\?|\|)\s*([A-Z][A-Za-z .'\-]{2,40}),\s*([A-Z]{2})\b")


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def area_of(d: dict) -> str:
    notes = str(d.get("notes") or "")
    m = CITY.search(notes)
    if m:
        return f"{m.group(1).strip()} {m.group(2)}"
    return str(d.get("hq_state") or "")


def read_recently(company: str, days: int = 14) -> bool:
    cut = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    s = slug(company)
    return any(p.name[:10] >= cut and f"-lead-{s}" in p.name for p in OUT.glob("*-reviews-lead-*.md"))


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=3)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    deals = json.loads(DEALS.read_text(encoding="utf-8-sig")).get("deals", [])
    todo = [d for d in deals if d.get("stage") in ("meeting", "proposal") and not read_recently(d.get("title", ""))]
    print(f"precall: {len(todo)} booked lead(s) without a review read in 14 days")
    for d in todo[: a.max]:
        area = area_of(d)
        print(f"  {d.get('title')} / {area or '(no city on file)'}")
        if a.dry_run or not area:
            continue
        r = subprocess.run([sys.executable, "-I", str(HERE / "run.py"), "--lead", d["title"], "--area", area, "--reviews", "30"],
                           capture_output=True, text=True, encoding="utf-8", timeout=600)
        print("   ", (r.stdout.strip().splitlines() or ["(no output)"])[-1])
        if r.returncode == 3 or "sign-in wall" in r.stdout:
            print("  sign-in wall: stopping; tomorrow's run retries")
            return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
