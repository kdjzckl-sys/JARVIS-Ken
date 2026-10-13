#!/usr/bin/env python3
"""Inbound qualifier for Auctus free-call bookings -- Class C, deterministic, no model.

Ratified by Kenneth 2026-10-07: a free 20-min call sits in front of the $2,500
Diagnostic, with three required Calendly questions. This script scores one
booking from those answers, writes lambo a reply DRAFT, and logs the touch into
the inbound layer so attribution is never lost.

It NEVER sends anything. lambo owns the reply; Kenneth presses send. Target:
reply within 60 minutes of the booking (speed-to-lead, HBR 2011: ~7x).

Usage
  python bin/auctus/qualify.py --firm "Acme Title" --first "Dana" \
      --source "LinkedIn post" --firm-type "title agency" --headcount 14 \
      --workflow "chasing payoff letters and lender docs before closing" \
      [--asset li-bottleneck-03-filing-clock] [--booked "2026-10-09 14:05"] [--dry-run]

Score (0-6): vertical 0-2 + headcount 0-2 + workflow 0-2.
  >=5 fit   -> confirm + one prep question
  3-4 maybe -> confirm + one qualifying question
  <=2 no    -> polite redirect to the newsletter (the call is still honoured if they keep it)
Vertical 0 AND headcount 0 is always "no".
"""
from __future__ import annotations
import argparse, datetime as dt, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "areas" / "auctus" / "lambo" / "qualify"
INBOUND = ROOT / "os" / "auctus" / "inbound" / "inbound.py"

V2 = ("title", "settlement", "escrow", "mortgage", "lender", "closing")
V1 = ("real estate", "brokerage", "realty", "law", "legal", "accounting", "cpa", "insurance",
      "property management", "appraisal", "home inspection")
WORKFLOW_WORDS = ("intake", "closing", "schedul", "follow", "invoice", "document", "doc ", "docs",
                  "data entry", "email", "report", "onboard", "payoff", "search", "crm", "lead",
                  "file", "order", "quote", "commission", "transaction", "compliance", "billing")
VAGUE = ("curious", "learn about ai", "not sure", "exploring", "just looking", "n/a", "none")

SOURCE_CHANNEL = {
    "linkedin": "linkedin-personal", "instagram": "instagram", "newsletter": "newsletter",
    "referral": "referral", "search": "search", "google": "search",
}


def vertical_score(t: str) -> int:
    t = t.lower()
    if any(w in t for w in V2):
        return 2
    if any(w in t for w in V1):
        return 1
    return 0


def headcount_score(n: int | None) -> int:
    if n is None:
        return 0
    if 5 <= n <= 200:
        return 2
    if 2 <= n <= 4 or 201 <= n <= 1000:
        return 1
    return 0


def workflow_score(w: str) -> int:
    w = (w or "").strip().lower()
    if not w or any(v in w for v in VAGUE):
        return 0
    return 2 if any(k in w for k in WORKFLOW_WORDS) else 1


def channel_for(source: str) -> str:
    s = source.lower()
    for k, ch in SOURCE_CHANNEL.items():
        if k in s:
            return ch
    return "other"


def parse_headcount(s: str) -> int | None:
    m = re.findall(r"\d+", s or "")
    if not m:
        return None
    nums = [int(x) for x in m]
    return round(sum(nums) / len(nums))  # "10-20" -> 15


def draft(verdict: str, first: str, workflow: str) -> str:
    wf = workflow.strip().rstrip(".")
    if verdict == "fit":
        return (f"Hi {first},\n\nThanks for booking. Looking forward to it.\n\n"
                f"You mentioned {wf}. Before we talk, roughly how many files a month does that touch, "
                f"and who on the team owns it today? That lets me come in with something specific "
                f"instead of a generic AI pitch.\n\nKenneth")
    if verdict == "maybe":
        return (f"Hi {first},\n\nThanks for booking. One quick question so the 20 minutes are useful: "
                f"which single task eats the most staff hours in a normal week? "
                f"A rough number of hours is plenty.\n\nKenneth")
    return (f"Hi {first},\n\nThanks for booking. Honest heads-up: most of what I install is built "
            f"for title, mortgage and real-estate teams of about 5 to 200 people, so I may not be the "
            f"right fit. Happy to keep the call if you'd like a second opinion. If not, The Bottleneck "
            f"newsletter is where I write up what's working: https://auctussystemsops.com/newsletter/\n\nKenneth")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--firm", required=True)
    ap.add_argument("--first", required=True, help="booker's first name, for the draft greeting")
    ap.add_argument("--source", required=True, help="answer to 'What made you book?'")
    ap.add_argument("--firm-type", required=True)
    ap.add_argument("--headcount", required=True)
    ap.add_argument("--workflow", required=True)
    ap.add_argument("--asset", help="UTM campaign id if the booking link carried one")
    ap.add_argument("--booked", help="YYYY-MM-DD HH:MM local; default now")
    ap.add_argument("--dry-run", action="store_true", help="score only; write and log nothing")
    a = ap.parse_args()

    hc = parse_headcount(a.headcount)
    v, h, w = vertical_score(a.firm_type), headcount_score(hc), workflow_score(a.workflow)
    total = v + h + w
    verdict = "fit" if total >= 5 else "maybe" if total >= 3 else "no"
    if v == 0 and h == 0:
        verdict = "no"
    booked = dt.datetime.strptime(a.booked, "%Y-%m-%d %H:%M") if a.booked else dt.datetime.now()
    due = booked + dt.timedelta(minutes=60)

    print(f"{a.firm}: {verdict.upper()} {total}/6 (vertical {v}, headcount {h} [{hc}], workflow {w})")
    print(f"reply due by {due:%Y-%m-%d %H:%M} (60 min). Draft only: Kenneth sends.")
    if a.dry_run:
        print("\n" + draft(verdict, a.first, a.workflow))
        return 0

    OUT.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", a.firm.lower()).strip("-")[:40]
    path = OUT / f"{booked:%Y-%m-%d}-{slug}.md"
    path.write_text(
        f"# Free-call booking: {a.firm}\n\n"
        f"- verdict: **{verdict}** ({total}/6: vertical {v}, headcount {h}, workflow {w})\n"
        f"- booked: {booked:%Y-%m-%d %H:%M} · **reply due {due:%H:%M}**\n"
        f"- source: {a.source} · asset: {a.asset or 'unattributed'}\n"
        f"- firm type: {a.firm_type} · headcount: {a.headcount}\n"
        f"- workflow: {a.workflow}\n\n"
        f"## Draft reply (lambo owns it; Kenneth sends)\n\n{draft(verdict, a.first, a.workflow)}\n\n"
        f"## On the call\n\nThe Diagnostic ($2,499, credited to the Build) is the one thing to offer, and only if "
        f"the workflow is real. Log the outcome: `python os/auctus/inbound/inbound.py update --firm \"{a.firm}\" "
        f"--qualified yes|no --held yes|no` after the call date (no = no-show), and `--won <ACV>` "
        f"if it closes.\n",
        encoding="utf-8")
    print(f"draft: {path}")

    q = {"fit": "yes", "maybe": "unknown", "no": "no"}[verdict]
    cmd = [sys.executable, str(INBOUND), "log", "--date", f"{booked:%Y-%m-%d}",
           "--channel", channel_for(a.source), "--firm", a.firm,
           "--how", f"free-call booking; said: {a.source}", "--qualified", q, "--call", "yes"]
    if a.asset:
        cmd += ["--asset", a.asset]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
