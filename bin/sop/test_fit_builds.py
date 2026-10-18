#!/usr/bin/env python3
"""Tests for the menu-only `builds` block in presentations.json and fit.py's card.

Run: python bin/sop/test_fit_builds.py   (stdlib only; exits 1 on any failure)
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fit", HERE / "fit.py")
fit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fit)

LIB = json.loads((HERE / "presentations.json").read_text(encoding="utf-8-sig"))
FAILS = []


def check(label, ok):
    print(("  ok    " if ok else "  FAIL  ") + label)
    if not ok:
        FAILS.append(label)


print("schema")
pres_ids = {p["id"] for p in LIB["presentations"]}
builds = LIB.get("builds") or []
check("five menu builds present", len(builds) == 5)
check("builds_rule says nothing was delivered", "none of these has been delivered" in LIB.get("builds_rule", ""))
for b in builds:
    for k in ("id", "name", "outcome", "fits_under", "what", "status", "delivered"):
        check("{} has {}".format(b.get("id"), k), k in b)
    check("{} fits under real presentations".format(b["id"]),
          bool(b["fits_under"]) and set(b["fits_under"]) <= pres_ids)
    check("{} is menu-only, not delivered".format(b["id"]),
          b["status"] == "menu-only" and b["delivered"] is False)
check("ids unique", len({b["id"] for b in builds}) == len(builds))
check("entry offer is $2,499", LIB["entry_offer"]["price"] == 2499)

print("\nfit.py card")
deal = {"title": "Test Co", "subtitle": "Owner", "stage": "meeting",
        "notes": "inbound lead response lag; property management shop",
        "source": "", "next_action": "", "qual": {}}
card = fit.card(deal, LIB)
check("card lists the response-time meter under response time", "Response-time meter" in card)
check("card marks menu items as never delivered", "MENU ONLY, never delivered" in card)
check("card still prints the entry offer at $2,499", "$2,499" in card)

print("\nrefuses a delivered claim")
bad = json.loads(json.dumps(LIB))
bad["builds"][0]["delivered"] = True
try:
    fit.builds_for(bad, bad["builds"][0]["fits_under"][0])
    check("delivered=true is refused", False)
except SystemExit:
    check("delivered=true is refused", True)

print("\n" + ("all green" if not FAILS else "{} FAILED".format(len(FAILS))))
sys.exit(1 if FAILS else 0)
