#!/usr/bin/env python3
"""Tempo front door. Class C -- no model, no key, no network, no cost.

  python gaas.py run    --client auctus-re --adapter lambo --model auctus-re
  python gaas.py status --client auctus-re
  python gaas.py list

`run` is the whole chain: ingest -> analyze -> learn -> plan -> report -> seam.
The seam check runs LAST and it raises, so a chain that produced a clean-looking
report over an empty store exits non-zero instead of looking finished.
"""
import argparse
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import CLIENTS, HERE, read_json

PY = sys.executable or "python"


def step(script, args, label):
    print("\n=== %s ===" % label)
    sys.stdout.flush()   # without this the headers land after the child output
    r = subprocess.run([PY, str(HERE / script)] + args, cwd=str(HERE))
    sys.stdout.flush()
    return r.returncode


def cmd_run(a):
    if a.adapter == "synthetic":
        rc = step("demo.py", ["--client", a.client], "generate (SYNTHETIC)")
    else:
        rc = step("ingest.py", ["--client", a.client, "--adapter", a.adapter]
                  + (["--file", a.file] if a.file else []), "ingest")
    if rc:
        sys.exit(rc)
    common = ["--client", a.client, "--model", a.model]
    for script, label in [("analyze.py", "analyze"), ("learn.py", "learn")]:
        if step(script, common, label):
            sys.exit(1)
    if step("plan.py", common + ["--target", str(a.target)], "plan"):
        sys.exit(1)
    if step("report.py", common, "report"):
        sys.exit(1)
    rc = step("seam_check.py", common, "seam check")
    if rc:
        print("\nSEAM CHECK FAILED. The outputs above are not trustworthy.")
        sys.exit(rc)
    print("\nchain complete -> %s" % (CLIENTS / a.client))


def cmd_status(a):
    cdir = CLIENTS / a.client
    if not cdir.exists():
        sys.exit("no such client: %s" % a.client)
    arrival = read_json(cdir / "arrival.json", default={}) or {}
    analysis = read_json(cdir / "analysis.json", default={}) or {}
    effects = read_json(cdir / "effects.json", default={}) or {}
    plan = read_json(cdir / "plan.json", default={}) or {}
    print("client %s" % a.client)
    print("  ingested   %s  (%s events / %s deals)"
          % (arrival.get("ingested_at", "never"), arrival.get("events_written", 0),
             arrival.get("deals_written", 0)))
    print("  model      %s" % analysis.get("model", "--"))
    print("  cycle      %s days over %s -> %s"
          % ((analysis.get("window") or {}).get("central_days", "--"),
             *(analysis.get("headline_window") or ["--", "--"])))
    print("  learner    %s" % (effects.get("tier_counts") or "not run"))
    print("  quotable   %s" % (", ".join(effects.get("quotable_to_client") or []) or "nothing"))
    print("  verdict    %s  (%s%% committed)"
          % (plan.get("verdict", "--"),
             round(100 * plan.get("reduction_achieved", 0))))


def cmd_list(_a):
    if not CLIENTS.exists():
        print("no clients")
        return
    rows = sorted(p.name for p in CLIENTS.iterdir() if p.is_dir())
    if not rows:
        print("no clients")
    for r in rows:
        arrival = read_json(CLIENTS / r / "arrival.json", default={}) or {}
        print("  %-24s %s  %s events"
              % (r, arrival.get("ingested_at", "never"), arrival.get("events_written", 0)))


def main():
    ap = argparse.ArgumentParser(description="Tempo -- the Auctus cycle-compression GaaS")
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="the full chain")
    r.add_argument("--client", required=True)
    r.add_argument("--adapter", required=True, choices=["lambo", "csv", "synthetic"])
    r.add_argument("--model", required=True)
    r.add_argument("--file")
    r.add_argument("--target", type=float, default=0.50)
    r.set_defaults(fn=cmd_run)

    s = sub.add_parser("status", help="one client")
    s.add_argument("--client", required=True)
    s.set_defaults(fn=cmd_status)

    l = sub.add_parser("list", help="every client")
    l.set_defaults(fn=cmd_list)

    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
