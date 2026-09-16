#!/usr/bin/env python3
"""Tests for the usage-log seam and the OS attribution chain. Class C.

WHAT THESE PROTECT
------------------
`os/health.py` derives every number it prints -- spend share, error rate,
liveness -- from one line format in `runtime/agent-usage.log`. That format has
**seven writers across two languages** and no shared schema between them:

    bin/lib/usage-ledger.ps1              bin/agents/_runner.ps1
    jarvis_voice/usage_ledger.py          jarvis_voice/agent_bus.py
    jarvis_voice/subagent_client.py       jarvis_voice/app_bridge.py
    jarvis_voice/mail_triage_dispatch.py

A parser reading seven independent writers is the join most likely to break
silently in this repo: change a key name in one of them and health.py keeps
running, keeps printing, and quietly stops seeing that writer's runs. The OS
would look cheaper and quieter than it is -- the failure reads as good news,
which is the worst possible direction for a monitoring layer to fail in.

So the format is pinned here, verbatim from real log lines.

THE ATTRIBUTION CHAIN IS ALSO PINNED. `base=` is frequently NOT an agent -- it
is a loop id, a lane alias, or a PowerShell runner. Getting that chain wrong is
not cosmetic: the first run of health.py left five names and roughly a tenth of
the total consumption attributed to nobody, including a cron lane (`wow`) that
no part of the fleet acknowledged.

  python os/test_health.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import health  # noqa: E402
import registry as reg  # noqa: E402

FAILS = []


def check(name, got, want):
    if got != want:
        FAILS.append(f"{name}\n      got:  {got!r}\n      want: {want!r}")


def case(name, cond, why=""):
    if not cond:
        FAILS.append(f"{name}{(' -- ' + why) if why else ''}")


def parse_one(line):
    """Run a single line through the real parser."""
    import io
    import tempfile
    fd, tmp = tempfile.mkstemp(suffix=".log")
    import os as _os
    _os.close(fd)
    with io.open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    orig = health.USAGE_LOG
    health.USAGE_LOG = Path(tmp)
    try:
        rows = health.parse_log()
    finally:
        health.USAGE_LOG = orig
        _os.unlink(tmp)
    return rows[0] if rows else None


# =============================================================================
# LINE FORMAT -- every one of these is copied verbatim from the real log.
# =============================================================================
r = parse_one(
    "2026-09-16T15:38:44 agent=kenny status=ok cost_usd=1.8241963 turns=4 "
    "duration_ms=497090 brief=JARVIS/wiki/raw/agents/kenny/2026-09-16-markets-preclose.md")
check("plain agent line", (r["agent"], r["status"], round(r["cost"], 4), r["date"]),
      ("kenny", "ok", 1.8242, "2026-09-16"))

# `base=` is the canonical agent when a run is a named lane. Without honouring
# it, every lane reads as its own unmapped agent.
r = parse_one(
    "2026-09-16T11:45:00 agent=lambo-dispatch status=ok cost_usd=1.0485377 turns=26 "
    "duration_ms=372880 lane=dispatch base=lambo cid=169ade65189b")
check("base= wins over agent=", (r["agent"], r["lane"]), ("lambo", "dispatch"))

# An error line carries cost_usd=0 and a quoted detail with spaces. This is the
# shape that hid 719 clipper failures -- zero cost, so invisible in any
# spend-only view.
r = parse_one(
    '2026-09-09T13:14:17 agent=clipper-brief status=error reason=api_429 cost_usd=0 '
    'turns=1 duration_ms=2331 lane=brief base=clipper detail="You\'ve hit your '
    'monthly spend limit raise it at claude.ai/settings"')
check("error line with quoted detail", (r["agent"], r["status"], r["cost"]),
      ("clipper", "error", 0.0))

# One line in the real log carries `status=ok.` with a trailing period. Normalize
# rather than inventing a status category from a stray keystroke.
r = parse_one("2026-08-01T10:00:00 agent=ford status=ok. cost_usd=0.5")
check("trailing-period status normalizes", r["status"], "ok")

# Robustness: the parser must never die on a malformed line. A health check that
# crashes on bad input goes dark exactly when something is wrong.
case("a line with no timestamp is skipped, not fatal",
     parse_one("garbage with agent=x status=ok") is None)
case("a non-numeric cost degrades to 0, not an exception",
     parse_one("2026-09-01T10:00:00 agent=x status=ok cost_usd=NaNish")["cost"] == 0.0)
case("a line with no agent is skipped",
     parse_one("2026-09-01T10:00:00 status=ok cost_usd=1.0") is None)

# =============================================================================
# ATTRIBUTION CHAIN -- agent -> loop id -> goal id -> declared dispatch lane
# =============================================================================
manifests = reg.load_all()
a2os = health.agent_to_os(manifests)

check("an agent maps to its OS", a2os.get("bmw"), "auctus")
check("a loop id maps to its OWNING os, not its operator's",
      a2os.get("rev-engine"), "auctus")   # operated by stark (forge)
check("altego-mobile likewise", a2os.get("altego-mobile"), "altego")
check("a declared dispatch lane maps", a2os.get("wow"), "career")
check("a loop lane ALIAS maps", a2os.get("aston-content"), "auctus")
check("a goal id maps", a2os.get("ultralearning"), "self")

# The whole point of the chain: nothing that actually spent budget is left
# unattributed. This runs against the REAL log, so it fails the day a new
# unowned lane starts running -- which is exactly when someone should look.
state = health.build(days=30)
case("no unmapped spenders in the last 30d",
     not state["unmapped"],
     f"unattributed: {sorted(state['unmapped'])} -- declare them in a manifest "
     f"(agents / loops[].lanes / dispatch_lanes) or find out what is firing them")

# =============================================================================
# THE TWO EXEMPTIONS -- each exists to stop a permanent false positive, and a
# check that cries wolf every run is a check nobody reads.
# =============================================================================
never = {a for o in state["os"].values() for a in o["never_run"]}
case("an `interactive` agent is exempt from never-run",
     "stark" not in never and "belfort" not in never,
     "stark/belfort are invoked in-session and never touch the usage log")
case("a `builtin` seat is exempt from the exists-on-disk check",
     "claude" not in never)
case("a genuinely unwired agent is still reported",
     "bosch" in never or "bosch" not in reg.agents_of(manifests.get("auctus", {})),
     "bosch has no registry entry -- if it is still unwired it must still surface")

# =============================================================================
# SILENT vs NEVER-RUN are different findings with different fixes. Collapsing
# them hides the second one behind the first.
# =============================================================================
for oid, o in state["os"].items():
    silent_names = {s["agent"] for s in o["silent"]}
    overlap = silent_names & set(o["never_run"])
    case(f"{oid}: silent and never-run do not overlap", not overlap, str(overlap))


if FAILS:
    print(f"\n  {len(FAILS)} FAILED\n")
    for f in FAILS:
        # ASCII only -- this console is cp1252 and a check mark raises
        # UnicodeEncodeError, turning a test failure into a crash report.
        print(f"  [X] {f}")
    print()
    raise SystemExit(1)
print("\n  health seam OK - the usage-log format and the attribution chain both hold.\n")
