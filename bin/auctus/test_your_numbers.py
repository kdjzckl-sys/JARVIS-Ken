#!/usr/bin/env python3
"""Tests for your_numbers.py. Run: python bin/auctus/test_your_numbers.py"""
import contextlib
import datetime as dt
import importlib.util
import io
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("yn", HERE / "your_numbers.py")
yn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(yn)

TODAY = dt.date(2026, 10, 16)
FAILS = []


def check(label, got, want):
    ok = got == want
    print(("  ok    " if ok else "  FAIL  ") + label + ("" if ok else f"  got {got!r} want {want!r}"))
    if not ok:
        FAILS.append(label)


GOOD = {"firm": "Example Title Co", "facts": [
    {"claim": "Google reviews with no owner reply, last 12 months", "value": "31 of 44",
     "source_url": "https://example.com/reviews", "read_on": "2026-10-15"},
    {"claim": "Hours listed on the profile", "value": "Mon-Fri 9-5",
     "source_url": "https://example.com/profile", "read_on": "2026-06-01"},
]}


def run(doc, extra=()):
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / "f.json"
        src.write_text(json.dumps(doc), encoding="utf-8")
        out = Path(d) / "out.md"
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            code = yn.main([str(src), "--out", str(out), *extra], today=TODAY)
        return code, (out.read_text(encoding="utf-8") if out.exists() else None), err.getvalue()


print("a clean page")
code, md, _ = run(GOOD)
check("exit 0", code, 0)
check("every fact on the page with its source", md.count("Source: https://example.com/") if md else 0, 2)
check("banner says not a result", "None of it is a result Auctus produced" in (md or ""), True)
check("a fact older than 90 days is flagged, not dropped", "re-read before quoting it" in (md or ""), True)

print("\nrefusals write nothing")
for label, mutate in [
    ("no source_url", lambda f: f.pop("source_url")),
    ("non-http source", lambda f: f.update(source_url="file:///c:/notes.txt")),
    ("no read_on", lambda f: f.pop("read_on")),
    ("bad date", lambda f: f.update(read_on="10/15/2026")),
    ("future date", lambda f: f.update(read_on="2026-10-17")),
    ("empty value", lambda f: f.update(value=" ")),
]:
    doc = json.loads(json.dumps(GOOD))
    mutate(doc["facts"][0])
    code, md, err = run(doc)
    check(f"{label}: exit 2", code, 2)
    check(f"{label}: nothing written", md, None)
    check(f"{label}: says REFUSED", "REFUSED" in err, True)

code, md, _ = run({"firm": "X", "facts": []})
check("no facts at all: exit 2", code, 2)
code, md, _ = run({"facts": GOOD["facts"]})
check("no firm: exit 2", code, 2)

print("\nslug")
check("slug is filesystem-safe", yn.slugify("Smith & Sons, LLC"), "smith-sons-llc")

print("\n" + ("all green" if not FAILS else f"{len(FAILS)} FAILED"))
sys.exit(1 if FAILS else 0)
