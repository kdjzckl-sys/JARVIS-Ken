#!/usr/bin/env python3
"""Tests for the gate seam -- .loops/ prose -> typed rows. Class C.

WHAT THESE PROTECT
------------------
`os/gates.py` turns 200+ loop-gate runs into the only free external signal in
the fleet. It joins two things that can both drift under it:

  1. NINE VERDICT DIALECTS across the gate scripts in `bin/loops/gates/`, none
     of which knows the others exist. Change one gate's Write-Output and the
     parser keeps running, keeps printing, and quietly stops seeing that gate --
     which reads as "this loop never ran", i.e. the failure looks like good
     news. Every dialect below is copied VERBATIM from a real .loops/ log.

  2. THE PROVENANCE SPLIT, which is the entire point of the file. A build gate
     is reality, a judge score is an LLM's opinion of an LLM, and a volume floor
     is a count of our own output. Only the first may ever be written as an
     external label. If a volume row ever acquires `status: measured`, the fleet
     starts grading itself on how much it produced and `afferent.py` will happily
     report that reality reached Forge. That is the bug this whole layer exists
     to prevent, so it is asserted here from both directions.

THE LEDGER LINE IS PINNED TOO. `bin/loops/gates/eval-gate.ps1` now writes the
judge's score onto its usage-ledger row. That row is read by five parsers in two
languages (`os/health.py`, `jarvis-ui/apps/web/lib/usage.ts`,
`jarvis-office/server.mjs`, `bin/agents/_runner.ps1`, `bin/loops/loop-health.ps1`),
none of which was changed. The line below is copied verbatim from a real run and
every one of those readers' regexes is replayed against it.

  python os/test_gates.py
"""
import io
import json
import os as _os
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gates  # noqa: E402

FAILS = []


def check(name, got, want):
    if got != want:
        FAILS.append("%s\n      got:  %r\n      want: %r" % (name, got, want))


def case(name, cond, why=""):
    if not cond:
        FAILS.append("%s%s" % (name, (" -- " + why) if why else ""))


def verdict(text):
    return gates.verdict_of(text)


def row(text, agent="stark", check_name="x", hard=None):
    import datetime
    return gates.build_row(agent, "20260906-120000", check_name,
                           datetime.date(2026, 9, 6), "2026-09-06T12:00:00",
                           text, hard, ".loops/x/y/gate-x.log", {})


# =============================================================================
# THE DIALECTS. Verbatim lines. If a gate script changes its output, the check
# that breaks here names the gate.
# =============================================================================
v = verdict("SMOKE GATE: GO  (all loopable code green)\n"
            "Note: SSRF on connectors / OAuth scopes -> Ultron /audit.")
check("stark smoke gate, GO (verdict is NOT the last line)",
      (v["kind"], v["result"], v["dialect"]), ("build", "pass", "smoke-gate"))

v = verdict("SMOKE GATE: NO-GO  (3 failure(s))\n  - typecheck\n  - lint")
check("stark smoke gate, NO-GO", (v["kind"], v["result"]), ("build", "fail"))

v = verdict("GATE GREEN - all blocking checks passed.\n"
            "(Live RLS tests deferred - see warnings.)")
check("propsignal gate green (trailing note after the verdict)",
      (v["kind"], v["result"], v["dialect"]), ("build", "pass", "gate-color"))

v = verdict("GATE RED - 2 blocking failure(s):\n  - boot")
check("propsignal gate red", (v["kind"], v["result"]), ("build", "fail"))

v = verdict("altego-smoke: OK - js clean, /api/health up (dataLayer=flat-file "
            "hasKey=False) | courses/health=ok(catalog=54)")
check("altego smoke OK", (v["kind"], v["result"], v["dialect"]),
      ("build", "pass", "named-smoke"))

v = verdict("altego-smoke: BOOT FAIL - /api/health never answered")
check("altego smoke boot fail", (v["kind"], v["result"]), ("build", "fail"))

v = verdict("studio-engine: SHORT - typecheck FAILED:  ;; studio route "
            "unreachable on port 3001")
check("studio engine short", (v["kind"], v["result"]), ("build", "fail"))
check("studio engine ok", verdict("studio-engine: OK")["result"], "pass")

v = verdict("eval-gate: PASS - score=83.2/82 [hook=78 specificity=92 "
            "psychology=80 voice=85 cta=75] :: strong | post.md")
check("eval-gate PASS carries the score and all five dimensions",
      (v["kind"], v["result"], v["score"], v["threshold"], v["dims"]),
      ("judge", "pass", 83.2, 82,
       "hook:78,specificity:92,psychology:80,voice:85,cta:75"))

v = verdict("eval-gate: BELOW BAR - score=81.6/82 [hook=78 specificity=88 "
            "psychology=75 voice=85 cta=80] :: thin | post.md")
check("eval-gate BELOW BAR is a scored fail, not an error",
      (v["kind"], v["result"], v["score"]), ("judge", "fail", 81.6))

v = verdict("eval-gate: FAIL - artifact is stale (30.5h old > 20h): post.md")
check("eval-gate FAIL never produced a score",
      (v["kind"], v["result"], v["scored"]), ("judge", "fail", False))

v = verdict("content-drop[auctus]: 0 reels (<= 1d) / min 5 [SHORT]")
check("content-drop is volume, not build",
      (v["kind"], v["result"], v["counts"]), ("volume", "fail", "reels:0/5"))
check("content-drop OK",
      verdict("content-drop[altego]: 5 reels (<= 1d) / min 5 [OK]")["result"],
      "pass")

v = verdict("auctus-pipeline-full: OK | verify[auctus-pipeline: 106 "
            "verified-dialable / target 100 [OK]] | drafts[auctus-drafts: 78/78 "
            "verified leads drafted (need 78) [OK]]")
check("dyno pipeline gate is volume", (v["kind"], v["result"]),
      ("volume", "pass"))

v = verdict("people=339/20 (contacts=280 alumni=59) draftsToday=0/2\n"
            "SHORT: no drafts logged today - the lane is idle")
check("extro: the metric line alone is not the verdict; the SHORT line is",
      (v["kind"], v["result"], v["counts"]),
      ("volume", "fail", "people:339/20,drafts:0/2"))

v = verdict("people=102/20 (contacts=65 alumni=37) draftsToday=2/2")
check("extro: no SHORT line means it held", (v["kind"], v["result"]),
      ("volume", "pass"))

v = verdict("roles=43/5 livePackets=8/1 openRoles=10 staleDays=0/3 "
            "nearestClose=2026-09-17 (31d)")
check("hunter career-pipeline is volume", (v["kind"], v["result"]),
      ("volume", "pass"))

case("an empty log is unclassified, never assumed green",
     verdict("") is None)
case("unknown prose is unclassified, never guessed",
     verdict("something nobody has ever printed before") is None)


# =============================================================================
# THE PROVENANCE SPLIT. Asserted from both directions, because the dangerous
# failure is silent: a volume row that acquires a measured label makes the fleet
# grade itself on its own output and afferent.py reports it as reality.
# =============================================================================
r = row("SMOKE GATE: GO  (all loopable code green)")
check("a build gate is EXTERNAL truth",
      (r["status"], r["outcome_source"], r["outcome_value"]),
      ("measured", "gate-result", 1))
r = row("SMOKE GATE: NO-GO  (2 failure(s))")
check("a failed build gate is the negative class",
      (r["status"], r["outcome_value"]), ("measured", 0))

r = row("eval-gate: PASS - score=83.2/82 [hook=78 specificity=92 psychology=80 "
        "voice=85 cta=75] :: ok | post.md")
check("a judge score is a PROXY, measured but never external",
      (r["status"], r["outcome_source"], r["outcome_value"]),
      ("measured", "judge-rubric", 1))
r = row("content-drop[auctus]: 9 reels (<= 1d) / min 5 [OK]")
check("a VOLUME gate is never a label, however green it is",
      (r["status"], r["outcome_source"], "outcome_value" in r),
      ("efferent", "volume-threshold", False))

r = row("people=339/20 (contacts=280 alumni=59) draftsToday=0/2\n"
        "SHORT: no drafts logged today - the lane is idle")
check("a failed volume gate is not a negative class either",
      (r["status"], "outcome_value" in r), ("efferent", False))

r = row("eval-gate: FAIL - judge output had no json:")
check("a judge call that never scored carries no label",
      (r["status"], "outcome_value" in r), ("unparsed", False))

r = row("total gibberish")
check("an unreadable gate is unparsed, not a pass",
      (r["kind"], r["result"], r["status"]),
      ("unknown", "unknown", "unparsed"))


# =============================================================================
# THE PROVENANCE TOKENS MUST MATCH afferent.py's TABLES, VERBATIM. A synonym
# here does not error -- afferent.py silently files it as a proxy, so a build
# gate would stop counting as reality and the fix would look like a no-op.
# =============================================================================
sys.path.insert(0, str(Path(__file__).resolve().parent))
import afferent  # noqa: E402

case("gate-result is declared EXTERNAL in afferent.py",
     gates.KIND_SOURCE["build"] in afferent.EXTERNAL)
case("judge-rubric is declared PROXY in afferent.py",
     gates.KIND_SOURCE["judge"] in afferent.PROXY)
case("volume-threshold is in NEITHER table -- it is not a label at all",
     gates.KIND_SOURCE["volume"] not in afferent.EXTERNAL
     and gates.KIND_SOURCE["volume"] not in afferent.PROXY)
case("the gate store is owned by forge, not by self",
     afferent.OWNER_OVERRIDE.get("areas/learning/gates") == "forge",
     "areas/learning is declared wholesale to self; the gates are Forge's")

# afferent.py must be able to SEE the store: its glob is areas/*/*/ and it skips
# any row without status=measured before it ever reads outcome_value.
case("the store path matches afferent.py's discovery glob",
     re.match(r"^areas/[^/]+/[^/]+/performance\.jsonl$",
              gates.rel(gates.STORE)) is not None,
     gates.rel(gates.STORE))


# =============================================================================
# THE AUTHORITATIVE PATH. From 2026-09-17 agent-loop.ps1 writes the real exit
# code. An exit code beats an inference about an exit code -- including when
# they disagree, which is the case that matters.
# =============================================================================
norm = ("SMOKE GATE: GO  (all loopable code green)\r\n"
        "GATE-VERDICT run=stark-20260917-114658 check=smokey iter=0 exit=1 "
        "result=FAIL kind=build ts=2026-09-17T11:46:59\r\n")
n = gates.normalized_of(norm)
check("the normalized line parses", (n["exit"], n["check"], n["kind"]),
      ("1", "smokey", "build"))
r = row(norm, hard=n)
check("exit code overrides the prose when they disagree",
      (r["result"], r["source"], r["outcome_value"]), ("fail", "exitcode", 0))
case("the normalized line is not itself a dialect",
     gates.classify("GATE-VERDICT run=a check=b exit=0 result=PASS kind=build",
                    [], 0) is None,
     "it carries the exit code, so it is treated like gate.jsonl, not as prose")

n2 = gates.normalized_of(
    "GATE-VERDICT run=a check=b iter=0 exit=0 result=PASS kind=unspecified ts=t")
case("kind=unspecified is dropped so the prose still decides what was measured",
     "kind" not in n2)

# Last iteration wins: the gate re-runs into the same log every iteration.
n3 = gates.normalized_of(
    "GATE-VERDICT run=a check=b iter=1 exit=1 result=FAIL kind=build ts=t\n"
    "GATE-VERDICT run=a check=b iter=2 exit=0 result=PASS kind=build ts=t\n")
check("the last iteration's verdict is the run's verdict", n3["exit"], "0")


# =============================================================================
# ENCODING. PS 5.1 `*>` writes UTF-16LE. Reading it as UTF-8 yields an empty
# log, an empty log classifies as unknown, and an unknown gate reads as "this
# loop never ran" -- the failure direction that looks like good news.
# =============================================================================
tmpd = tempfile.mkdtemp()
try:
    p16 = _os.path.join(tmpd, "u16.log")
    with open(p16, "wb") as fh:
        fh.write(b"\xff\xfe" + "SMOKE GATE: GO  (all green)\r\n".encode("utf-16-le"))
    check("UTF-16LE with BOM is read", verdict(gates.read_log(p16))["result"], "pass")

    p16n = _os.path.join(tmpd, "u16-nobom.log")
    with open(p16n, "wb") as fh:
        fh.write("GATE RED - 1 blocking failure(s):\r\n".encode("utf-16-le"))
    check("UTF-16LE without a BOM is read",
          verdict(gates.read_log(p16n))["result"], "fail")

    p8 = _os.path.join(tmpd, "u8.log")
    with io.open(p8, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("studio-engine: OK\n")
    check("plain UTF-8 is read", verdict(gates.read_log(p8))["result"], "pass")

    # gate.jsonl round-trip, exactly as agent-loop.ps1 writes it.
    rundir = _os.path.join(tmpd, "run")
    _os.makedirs(rundir)
    with io.open(_os.path.join(rundir, "gate.jsonl"), "w", encoding="utf-8",
                 newline="\n") as fh:
        fh.write(json.dumps({"ts": "2026-09-17T11:46:59", "run": "stark-x",
                             "agent": "stark", "check": "smokey", "kind": "build",
                             "iter": 0, "exit": 0, "result": "pass",
                             "cmd": "echo hi"}) + "\n")
        fh.write(json.dumps({"ts": "2026-09-17T11:47:59", "run": "stark-x",
                             "agent": "stark", "check": "smokey", "kind": "build",
                             "iter": 1, "exit": 1, "result": "fail",
                             "cmd": "echo hi"}) + "\n")
    hard = gates.read_gate_jsonl(rundir)
    check("gate.jsonl keeps the LAST row per check", hard["smokey"]["exit"], 1)

    # The store must be BOM-less: every jsonl reader in this repo opens utf-8.
    store = _os.path.join(tmpd, "performance.jsonl")
    gates.write_store([row("SMOKE GATE: GO")], store)
    with open(store, "rb") as fh:
        head = fh.read(3)
    case("the store is written without a UTF-8 BOM", head != b"\xef\xbb\xbf")
finally:
    shutil.rmtree(tmpd, ignore_errors=True)


# =============================================================================
# THE LEDGER LINE eval-gate.ps1 now writes. Verbatim from a real stubbed run.
# Five readers in two languages parse this file and none of them was changed, so
# every one of their regexes is replayed here against the NEW shape.
# =============================================================================
LINE = ("2026-09-17T11:38:45 agent=aston-content-judge status=ok "
        "cost_usd=0.0421 turns=1 duration_ms=8123 lane=judge base=aston-content "
        "eval_rubric=aston-content eval_result=pass "
        "eval_dims=hook:78,specificity:92,psychology:80,voice:85,cta:75 "
        "eval_artifact=post.md eval_threshold=82 eval_score=83.2 "
        "outcome_source=judge-rubric")

kv = dict(re.findall(r"(\w+)=([^\s]+)", LINE))          # os/health.py
check("health.py still reads the cost", kv["cost_usd"], "0.0421")
check("health.py still reads the canonical agent", kv["base"], "aston-content")
check("health.py still reads the status", kv["status"], "ok")
check("health.py still reads the lane", kv["lane"], "judge")

# jarvis-ui/apps/web/lib/usage.ts + bin/agents/_runner.ps1: FIRST match wins, so
# `agent=` must still lead and nothing added may contain `cost_usd=`.
check("usage.ts agent=(\\S+) still takes the lane token first",
      re.search(r"agent=(\S+)", LINE).group(1), "aston-content-judge")
check("usage.ts cost_usd=([0-9.]+) still finds the real cost",
      re.search(r"cost_usd=([0-9.]+)", LINE).group(1), "0.0421")
case("usage.ts /status=ok/ still counts this as a run",
     re.search(r"status=ok", LINE) is not None)
case("_runner.ps1 still sees this as a lane fire", re.search(r"\slane=", LINE))

# jarvis-office/server.mjs: (\w+)=("[^"]*"|\S+)
fields = {m[0]: m[1].strip('"')
          for m in re.findall(r'(\w+)=("[^"]*"|\S+)', LINE)}
check("server.mjs still reads the agent", fields["agent"], "aston-content-judge")
check("server.mjs still reads duration", fields["duration_ms"], "8123")

# And the new payload itself.
check("the composite score is on the row", kv["eval_score"], "83.2")
check("the threshold is on the row", kv["eval_threshold"], "82")
check("the verdict is on the row", kv["eval_result"], "pass")
check("provenance is on the row and it is a PROXY token",
      kv["outcome_source"], "judge-rubric")
dims = dict(p.split(":") for p in kv["eval_dims"].split(","))
check("all five dimensions survive, in rubric order",
      list(dims.items()),
      [("hook", "78"), ("specificity", "92"), ("psychology", "80"),
       ("voice", "85"), ("cta", "75")])
case("the eval fields cannot be mistaken for an external label",
     kv["outcome_source"] in afferent.PROXY
     and kv["outcome_source"] not in afferent.EXTERNAL)
case("no added key shadows a key a reader depends on",
     not any(k.endswith("agent") and k != "agent" for k in kv)
     and not any(k.endswith("cost_usd") and k != "cost_usd" for k in kv)
     and not any(k.endswith("status") and k != "status" for k in kv))


# =============================================================================
# THE LIVE TREE. Not a fixture -- the real .loops/, so a gate that starts
# printing something new shows up as a regression here rather than as silence.
# =============================================================================
live = gates.collect({})
case("the live .loops/ tree still parses", len(live) > 0)
unknown = [r for r in live if r["kind"] == "unknown"]
case("no more than the three known-empty bmw logs are unclassified",
     len(unknown) <= 3,
     "unclassified: " + ", ".join(sorted({r["run"] for r in unknown})))
case("every live row carries a kind and a status",
     all(r.get("kind") and r.get("status") for r in live))
case("no volume row anywhere in the live tree carries an outcome label",
     not [r for r in live if r["kind"] == "volume" and "outcome_value" in r])
case("every external label in the live tree came from a build gate",
     all(r["kind"] == "build" for r in live
         if r.get("outcome_source") == "gate-result"))


if FAILS:
    print("\n  %d FAILED\n" % len(FAILS))
    for f in FAILS:
        # ASCII only -- this console is cp1252.
        print("  [X] %s" % f)
    print()
    raise SystemExit(1)
print("\n  gate seam OK - %d dialects parse, the provenance split holds, and "
      "the\n  eval ledger line still reads clean in all five readers.\n" % 9)
