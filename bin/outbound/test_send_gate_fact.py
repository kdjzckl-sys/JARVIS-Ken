#!/usr/bin/env python3
"""Tests for the optional sourced `fact` line in send_gate.check_message.

Run: python bin/outbound/test_send_gate_fact.py   (no network, no send)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import send_gate  # noqa: E402
from human_voice import check_voice  # noqa: E402

FAILS = []


def check(label, got, want):
    ok = got == want
    print(("  ok    " if ok else "  FAIL  ") + label + ("" if ok else f"  got {got!r} want {want!r}"))
    if not ok:
        FAILS.append(label)


TO = "owner@example-firm.com"
VERIFIED = {TO: "test"}
CFG = {"physical_address": ""}
LINE = "Your Google profile shows 31 reviews with no reply since March."
BODY = (f"Hi Dana,\n\n{LINE} I help owner-run firms answer faster without hiring. "
        "Worth a short call?\n\nKenneth\n\nReply stop to opt out.")
GOOD = {"text": LINE, "source_url": "https://www.google.com/maps/place/example", "read_on": "2026-10-15"}


def run(fact="__absent__", body=BODY):
    msg = {"to": TO, "subject": "your reviews", "body": body}
    if fact != "__absent__":
        msg["fact"] = fact
    return send_gate.check_message(msg, 0, CFG, set(), VERIFIED)


print("no fact key: unchanged behaviour")
ok, reasons, _ = run()
check("message without a fact still passes", (ok, reasons), (True, []))

print("\na sourced fact")
ok, reasons, _ = run(GOOD)
check("passes", (ok, reasons), (True, []))
check("the body still passes the human-voice rule", check_voice("your reviews", BODY), [])

print("\nrefusals")
for label, fact, body in [
    ("no source_url", dict(GOOD, source_url=""), BODY),
    ("non-http source", dict(GOOD, source_url="notes.txt"), BODY),
    ("no read_on", dict(GOOD, read_on=""), BODY),
    ("future read_on", dict(GOOD, read_on="2999-01-01"), BODY),
    ("text not in body", dict(GOOD, text="Your site loads slowly."), BODY),
    ("empty text", dict(GOOD, text=""), BODY),
    ("not an object", "31 reviews", BODY),
]:
    ok, reasons, _ = run(fact, body)
    check(f"{label}: denied", ok, False)
    check(f"{label}: says why", any("fact" in r for r in reasons), True)

print("\n" + ("all green" if not FAILS else f"{len(FAILS)} FAILED"))


def test_fact_checks():
    """pytest entry point. The checks above run at import; a sys.exit() here
    used to kill `python -m pytest bin/outbound` with INTERNALERROR and
    'no tests ran' (Ultron 2026-10-21 P3-7), so any gate on that command
    checked nothing."""
    assert not FAILS, FAILS


if __name__ == "__main__":
    sys.exit(1 if FAILS else 0)
