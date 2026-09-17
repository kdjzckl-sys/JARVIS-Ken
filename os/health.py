#!/usr/bin/env python3
"""Per-OS liveness and spend. Class C -- no model, no key, no cost.

WHAT THIS ADDS TO THE REGISTRY
------------------------------
`registry.py` reads the manifests: what each OS is SUPPOSED to own. That is a
declaration, and a declaration cannot tell you that an agent stopped running six
weeks ago or that one OS is eating most of the budget.

This reads what actually happened -- `runtime/agent-usage.log`, every dispatch
since 2026-07-28 with its status and its cost -- and rolls it up by OS. Together
they answer the two halves of the only question that matters about a fleet:

    registry.py   who is supposed to be doing what
    health.py     who actually did it, what it cost, and what broke

THE THREE THINGS IT IS BUILT TO CATCH
-------------------------------------
1. SILENT AGENTS. An agent declared in a manifest that has not run inside the
   window. This repo has hit that twice in a form that took days to notice: an
   NVIDIA model id was EOL'd out from under eight seats and it was found because
   "an agent seemed quiet", and the hunter lane returned a zero that turned out
   to be an unreachable block rather than an empty market. Quiet is a state, not
   an absence of state, and it should be printed.

2. NEVER-RUN AGENTS. Declared, wired, and dispatched zero times ever. Distinct
   from silent, because the fix is different: silent means something broke,
   never-run means it was never actually turned on.

3. SPEND BY OS. The usage log carries `cost_usd` per run. Nothing until now
   grouped it by domain, so "what does Auctus cost me a week" had no answer.

READ THE COST NUMBER WITH ITS LABEL ON
--------------------------------------
`cost_usd` is IMPUTED API LIST PRICE, not a bill. Everything autonomous here runs
through `claude -p` on Kenneth's subscription (docs/jarvis-usage-control.md), so
this figure is a proxy for how much of the usage WINDOW a domain consumes -- it
is not money leaving an account. Two consequences worth stating rather than
leaving for someone to discover:

  - It is useful for SHARE ("career is 59% of the burn") and close to useless as
    an absolute. Compare OSes to each other, not to a bank statement.
  - It is not the same store as the usage ledger, which has its own coverage gap
    -- on 2026-08-16, 45 autonomous sessions ran and 7 were ledgered. Numbers
    from the two will not reconcile, and should not be made to.

The real hard ceiling is the $30/day shared lane pool, which fails loudly as
`status=skipped reason=budget`. That is the number that binds; this one is the
number that explains where it went.

A NOTE ON THE ERROR RATE
------------------------
A third of all logged runs carry `status=error`. Read that with its label on
before reacting: the agent bus replays a backlog after downtime, and a stale
queue draining looks exactly like a burst of failures. `project_agent_bus_
staleness_guard` records precisely that misreading. So this prints the rate per
OS and does NOT editorialize -- a high rate is a place to look, not a verdict.

AND READ IT WITH A DATE ON, NOT JUST A LABEL
--------------------------------------------
An aggregate rate over a long window cannot tell a lane that is failing NOW from
one that failed hard and was already fixed -- it averages them into the same
number. That is not hypothetical: on 2026-09-17 this report showed the kernel at
a 70% error rate over 30 days, which reads as a broken ingest lane. It was not.
767 of clipper's 772 errors landed on four days (08-27, 09-03, 09-04, 09-09) as
`reason=api_429` spend-limit trips, the retry governor in
`bin/clipping-watcher.ps1` fixed the cause on 09-16, and the lane has run clean
since. The number was true and the conclusion it invited was wrong.

So every error count is now reported twice: over the window, and over the last
RECENT_DAYS. A lane whose last error is older than that window is printed as
RESOLVED with the date, not as a live failure. Both halves are needed -- hiding
the window total would erase the outage, and hiding the recent total is what
made a fixed lane look broken. An OS whose errors are all stale gets a `*` in
the table so the eye lands on the live ones first.

USAGE
  python os/health.py                  # last 7 days, all five
  python os/health.py --days 30
  python os/health.py --os auctus      # one OS, with its agent roster
  python os/health.py --json
"""
import argparse
import datetime as dt
import io
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry as reg  # noqa: E402

REPO = reg.REPO
USAGE_LOG = REPO / "runtime/agent-usage.log"
BRIEF_ROOT = REPO / "JARVIS/wiki/raw/agents"

KV = re.compile(r"(\w+)=([^\s]+)")
TS = re.compile(r"^(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}:\d{2})")


# How recent an error has to be to count as "still happening". Seven days is the
# shortest window that survives a weekly-cadence lane: a loop that runs Sundays
# and failed last Sunday must not read as resolved on Saturday.
RECENT_DAYS = 7


def parse_log():
    """One row per dispatch. Tolerant by design -- a torn or novel line is
    skipped, never fatal. A health check that dies on a malformed log line is a
    health check that goes dark exactly when something is wrong."""
    rows = []
    if not USAGE_LOG.exists():
        return rows
    with io.open(USAGE_LOG, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = TS.match(line)
            if not m:
                continue
            d = dict(KV.findall(line))
            # `base=` is the canonical agent when a run is a named lane
            # (agent=lambo-dispatch base=lambo). Without it the lane name would
            # be treated as its own agent and every lane would read as unmapped.
            agent = d.get("base") or d.get("agent") or ""
            if not agent:
                continue
            try:
                cost = float(d.get("cost_usd", 0) or 0)
            except ValueError:
                cost = 0.0
            rows.append({
                "date": m.group(1),
                "agent": agent,
                # "ok." appears once in the log -- normalize rather than
                # inventing a status category from a stray keystroke.
                "status": (d.get("status") or "").rstrip(".").lower(),
                "cost": cost,
                "lane": d.get("lane", ""),
            })
    return rows


def days_ago(iso: str) -> int:
    try:
        return (dt.date.today() - dt.date.fromisoformat(iso)).days
    except (ValueError, TypeError):
        return 10_000


def last_brief(agent: str):
    d = BRIEF_ROOT / agent
    if not d.is_dir():
        return None, 0
    files = sorted(d.glob("*.md"))
    if not files:
        return None, 0
    # Briefs are named YYYY-MM-DD-slug.md; the filename date is the write date
    # and is more reliable than mtime, which a git checkout rewrites wholesale.
    dated = [f.name[:10] for f in files if re.match(r"^\d{4}-\d{2}-\d{2}", f.name)]
    return (max(dated) if dated else None), len(files)


def agent_to_os(manifests):
    """Every name that can appear as `base=` in the usage log -> its OS.

    The log's `base=` is not always an agent. A loop dispatches under its own id
    (`base=aston-content`, `base=network-outreach`), and some lanes are
    PowerShell runners with no .claude/agents/ file at all (`base=wow`). Mapping
    agents alone left five names and ~$100/wk of real spend attributed to nobody,
    which defeats the point of a per-OS spend view -- so the chain is:

        agent  ->  loop id  ->  goal id  ->  declared dispatch lane

    Anything still unresolved is reported as UNMAPPED rather than silently
    dropped or silently folded into a total. A spender nobody declares is the
    finding, not a rounding error.
    """
    out = {}
    for oid, m in manifests.items():
        for a in reg.agents_of(m):
            out[a] = oid
        for lp in reg.loops_of(m):
            out.setdefault(lp, oid)
        # A loop may dispatch under a name that is not its config name --
        # auctus-content fires as base=aston-content. Declared as `lanes` on the
        # loop entry so the alias is written down rather than inferred.
        for e in m.get("loops", []) or []:
            if isinstance(e, dict):
                for alias in e.get("lanes", []) or []:
                    out.setdefault(alias, oid)
        for g in m.get("goals", []) or []:
            out.setdefault(g, oid)
        for lane in m.get("dispatch_lanes", []) or []:
            lid = lane.get("id") if isinstance(lane, dict) else lane
            if lid:
                out.setdefault(lid, oid)
    return out


def declared_lanes(manifests):
    out = {}
    for oid, m in manifests.items():
        for lane in m.get("dispatch_lanes", []) or []:
            if isinstance(lane, dict) and lane.get("id"):
                out[lane["id"]] = oid
    return out


def build(days: int):
    manifests = reg.load_all()
    a2os = agent_to_os(manifests)
    rows = parse_log()
    windowed = [r for r in rows if days_ago(r["date"]) <= days]
    # Never wider than the window itself -- on the default 7d run the two
    # windows coincide and the split column is suppressed rather than printed
    # as a duplicate of the column beside it.
    recent = max(1, min(days, RECENT_DAYS))

    per_os = defaultdict(lambda: {"runs": 0, "ok": 0, "error": 0, "other": 0,
                                  "runs_recent": 0, "error_recent": 0,
                                  "spend": 0.0, "agents": defaultdict(
                                      lambda: {"runs": 0, "error": 0, "spend": 0.0,
                                               "error_recent": 0, "last_error": None})})
    unmapped = defaultdict(int)

    for r in windowed:
        oid = a2os.get(r["agent"])
        if not oid:
            unmapped[r["agent"]] += 1
            continue
        fresh = days_ago(r["date"]) <= recent
        b = per_os[oid]
        b["runs"] += 1
        b["spend"] += r["cost"]
        if fresh:
            b["runs_recent"] += 1
        if r["status"] == "ok":
            b["ok"] += 1
        elif r["status"] == "error":
            b["error"] += 1
            if fresh:
                b["error_recent"] += 1
        else:
            b["other"] += 1
        ab = b["agents"][r["agent"]]
        ab["runs"] += 1
        ab["spend"] += r["cost"]
        if r["status"] == "error":
            ab["error"] += 1
            if fresh:
                ab["error_recent"] += 1
            if ab["last_error"] is None or r["date"] > ab["last_error"]:
                ab["last_error"] = r["date"]

    # Liveness is computed over ALL history, not the window -- "has not run in 7
    # days" and "has never run at all" are different findings with different
    # fixes, and collapsing them hides the second one behind the first.
    ever = defaultdict(lambda: {"last": None, "runs": 0})
    for r in rows:
        e = ever[r["agent"]]
        e["runs"] += 1
        if e["last"] is None or r["date"] > e["last"]:
            e["last"] = r["date"]

    out = {"days": days, "recent": recent,
           "generated": dt.date.today().isoformat(),
           "os": {}, "unmapped": dict(unmapped),
           "log_rows": len(rows), "window_rows": len(windowed)}

    for oid in ["kernel"] + reg.OS_IDS:
        m = manifests.get(oid)
        if not m:
            continue
        declared = reg.agents_of(m)
        builtin = reg._builtin_agents({oid: m})
        b = per_os.get(oid, {"runs": 0, "ok": 0, "error": 0, "other": 0,
                             "runs_recent": 0, "error_recent": 0,
                             "spend": 0.0, "agents": {}})
        # An agent marked `interactive` is invoked in-session or from a
        # dashboard, neither of which writes to the usage log. Reporting it as
        # never-run is a permanent false positive, and a check that cries wolf
        # every run is a check nobody reads.
        interactive = {
            e.get("id") for e in (m.get("agents") or [])
            if isinstance(e, dict) and e.get("interactive")
        }
        silent, never = [], []
        for a in declared:
            if a in builtin or a in interactive:
                continue
            e = ever.get(a)
            if not e or not e["runs"]:
                never.append(a)
            elif days_ago(e["last"]) > days:
                silent.append({"agent": a, "last_run": e["last"],
                               "days": days_ago(e["last"])})
        roster = []
        for a in declared:
            if a in builtin:
                continue
            e = ever.get(a, {"last": None, "runs": 0})
            ab = b["agents"].get(a, {"runs": 0, "error": 0, "spend": 0.0,
                                     "error_recent": 0, "last_error": None})
            bd, bn = last_brief(a)
            roster.append({
                "agent": a, "runs": ab["runs"], "error": ab["error"],
                "error_recent": ab["error_recent"], "last_error": ab["last_error"],
                "spend": round(ab["spend"], 2),
                "last_run": e["last"], "last_run_days": days_ago(e["last"]) if e["last"] else None,
                "total_runs": e["runs"], "last_brief": bd, "briefs": bn,
            })
        roster.sort(key=lambda r: -r["spend"])

        out["os"][oid] = {
            "name": m.get("name", oid),
            "chief_of_staff": m.get("chief_of_staff"),
            "loops": len(reg.loops_of(m)),
            "runs": b["runs"], "ok": b["ok"], "error": b["error"], "other": b["other"],
            "runs_recent": b["runs_recent"], "error_recent": b["error_recent"],
            "spend": round(b["spend"], 2),
            "error_rate": round(b["error"] / b["runs"], 3) if b["runs"] else None,
            "error_rate_recent": (round(b["error_recent"] / b["runs_recent"], 3)
                                  if b["runs_recent"] else None),
            "silent": sorted(silent, key=lambda s: -s["days"]),
            "never_run": never,
            "roster": roster,
        }
    return out


def report(s, one=None):
    print(f"\n  OS HEALTH -- last {s['days']} days   "
          f"({s['window_rows']} of {s['log_rows']} logged dispatches)\n")

    if not one:
        total = sum(o["spend"] for o in s["os"].values())
        split = s["recent"] < s["days"]
        rhdr = f"{'live' + str(s['recent']) + 'd':>7}" if split else ""
        print(f"  {'OS':<10} {'runs':>5} {'err':>5} {'rate':>6}{rhdr} {'spend':>9} "
              f"{'share':>6}  silent / never-run")
        print("  " + "-" * (84 + (7 if split else 0)))
        for oid, o in s["os"].items():
            rate = f"{o['error_rate']:.0%}" if o["error_rate"] is not None else "   --"
            share = f"{o['spend']/total:.0%}" if total else "  --"
            rcol = ""
            if split:
                # A star means: this OS logged errors in the window and NONE of
                # them are recent. The rate column beside it is history, not a
                # live fault -- read the star before reacting to the number.
                stale = o["error"] > 0 and o["error_recent"] == 0
                rr = (f"{o['error_rate_recent']:.0%}"
                      if o["error_rate_recent"] is not None else "--")
                rcol = f"{(rr + ' *') if stale else rr:>7}"
            flags = []
            if o["silent"]:
                flags.append(f"{len(o['silent'])} silent")
            if o["never_run"]:
                flags.append(f"{len(o['never_run'])} never run")
            print(f"  {oid:<10} {o['runs']:>5} {o['error']:>5} {rate:>6}{rcol} "
                  f"${o['spend']:>8.2f} {share:>6}  {', '.join(flags)}")
        print("  " + "-" * (84 + (7 if split else 0)))
        print(f"  {'total':<10} {sum(o['runs'] for o in s['os'].values()):>5} "
              f"{sum(o['error'] for o in s['os'].values()):>5} "
              f"{'':>6}{'':>7 if split else 0} ${total:>8.2f}"
              if split else
              f"  {'total':<10} {sum(o['runs'] for o in s['os'].values()):>5} "
              f"{sum(o['error'] for o in s['os'].values()):>5} "
              f"{'':>6} ${total:>8.2f}")
        print("\n  'spend' is IMPUTED API LIST PRICE, not a bill -- autonomous work runs")
        print("  through `claude -p` on the subscription. Read the SHARE column, not the")
        print("  dollars. The ceiling that actually binds is the $30/day lane pool")
        print("  (docs/jarvis-usage-control.md).")

        if s["unmapped"]:
            print(f"\n  UNMAPPED -- ran but no OS declares them "
                  f"({len(s['unmapped'])} names)")
            for a, n in sorted(s["unmapped"].items(), key=lambda kv: -kv[1])[:10]:
                print(f"    {a:<28} {n} run(s)")
            print("    These are dispatch lanes or agents nobody owns. Either")
            print("    declare them in a manifest or find out what is firing them.")

        # The finding this section exists for: an error pile that is over.
        # Without it a fixed outage inside a long window reads as a broken lane
        # every time the report is run, and the reader learns to discount the
        # error column entirely -- which is how a real failure gets missed.
        erring = [(oid, r) for oid, o in s["os"].items() for r in o["roster"]
                  if r["error"] > 0]
        if erring and s["recent"] < s["days"]:
            live = [t for t in erring if t[1]["error_recent"] > 0]
            done = [t for t in erring if t[1]["error_recent"] == 0]
            print(f"
  ERRORS -- live vs resolved  (live = inside {s['recent']}d)")
            for oid, r in sorted(live, key=lambda t: -t[1]["error_recent"]):
                print(f"    LIVE      {r['agent']:<18} {oid:<9} "
                      f"{r['error_recent']} of {r['error']} err in last "
                      f"{s['recent']}d   last {r['last_error']}")
            for oid, r in sorted(done, key=lambda t: t[1]["last_error"] or ""):
                d = days_ago(r["last_error"]) if r["last_error"] else "?"
                print(f"    RESOLVED  {r['agent']:<18} {oid:<9} "
                      f"{r['error']} err in window, none since {r['last_error']} "
                      f"({d}d ago)")
            if done and not live:
                print("    Every error in this window is stale. The rate column")
                print("    above is history; nothing is failing right now.")

        allsilent = [(oid, x) for oid, o in s["os"].items() for x in o["silent"]]
        if allsilent:
            print(f"\n  SILENT  (declared, but nothing in {s['days']}d)")
            for oid, x in sorted(allsilent, key=lambda t: -t[1]["days"]):
                print(f"    {x['agent']:<18} {oid:<9} last ran {x['last_run']} "
                      f"({x['days']}d ago)")

        allnever = [(oid, a) for oid, o in s["os"].items() for a in o["never_run"]]
        if allnever:
            print("\n  NEVER RUN  (declared and wired, dispatched zero times ever)")
            for oid, a in allnever:
                print(f"    {a:<18} {oid}")
            print("    Different from silent: silent means something broke,")
            print("    never-run means it was never turned on.")
        print()
        return

    o = s["os"].get(one)
    if not o:
        print(f"  no such OS: {one}\n")
        return
    print(f"  {o['name']}   CoS {o['chief_of_staff'] or '-- VACANT'}   "
          f"{o['loops']} loop(s)")
    print(f"  {o['runs']} runs, {o['error']} errors, ${o['spend']:.2f} "
          f"in {s['days']}d\n")
    print(f"  {'agent':<18} {'runs':>5} {'err':>4} {'last err':<12} {'spend':>9}  "
          f"{'last run':<12} {'last brief':<12} total")
    print("  " + "-" * 92)
    for r in o["roster"]:
        lr = r["last_run"] or "NEVER"
        lb = r["last_brief"] or "--"
        # An error count with no date is unactionable -- it cannot say whether
        # the fix is "go look now" or "already handled".
        le = r["last_error"] or ("--" if not r["error"] else "?")
        print(f"  {r['agent']:<18} {r['runs']:>5} {r['error']:>4} {le:<12} "
              f"${r['spend']:>8.2f}  {lr:<12} {lb:<12} {r['total_runs']}")
    print()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--os", dest="one", default=None)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    s = build(a.days)
    if a.json:
        print(json.dumps(s, indent=2))
    else:
        report(s, a.one)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
