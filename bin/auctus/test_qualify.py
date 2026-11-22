#!/usr/bin/env python3
"""Tests for qualify.py's industry-neutral scoring (pivot 2026-10-16). Run: python bin/auctus/test_qualify.py"""
import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("qualify", Path(__file__).with_name("qualify.py"))
q = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(q)

FAILS = 0


def check(label, got, want):
    global FAILS
    ok = got == want
    FAILS += not ok
    print(f"  {'ok  ' if ok else 'FAIL'}  {label}" + ("" if ok else f"  (got {got!r}, want {want!r})"))


print("business fit is industry-neutral")
for t in ("HVAC contractor", "dental practice", "title agency", "insurance agency", "staffing agency",
          "real estate brokerage", "law firm", "manufacturer", "landscaping company"):
    check(f"{t} -> 2", q.business_score(t), 2)
for t in ("", "n/a", "other", "Small business", "me"):
    check(f"{t!r} -> 1 (too vague)", q.business_score(t), 1)
for t in ("student", "AI agency", "marketing agency owner", "freelance web design", "automation consultant"):
    check(f"{t} -> 0 (not a buyer)", q.business_score(t), 0)

print("\nverdicts")
def verdict(firm_type, hc, wf):
    v, h, w = q.business_score(firm_type), q.headcount_score(q.parse_headcount(hc)), q.workflow_score(wf)
    total = v + h + w
    out = "fit" if total >= 5 else "maybe" if total >= 3 else "no"
    return "no" if v == 0 and h == 0 else out
check("40-person HVAC with dispatch scheduling = fit",
      verdict("HVAC contractor", "40", "scheduling dispatch and follow up on quotes"), "fit")
check("3-person title shop with a real workflow = maybe (under the 50-999 target since 2026-11-21)",
      verdict("title agency", "3", "chasing payoff letters"), "maybe")
check("120-person title agency with a real workflow = fit (inside the 50-999 target)",
      verdict("title agency", "120", "chasing payoff letters"), "fit")
check("AI agency with no headcount = no", verdict("AI agency", "", "lead gen"), "no")

print("\nthe 'no' draft no longer names a vertical")
d = q.draft("no", "Sam", "x")
check("no title/mortgage/real-estate in the no-draft",
      any(w in d.lower() for w in ("title", "mortgage", "real-estate", "real estate")), False)

print("\nall green" if not FAILS else f"\n{FAILS} FAILED")
sys.exit(1 if FAILS else 0)
