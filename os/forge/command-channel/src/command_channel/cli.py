"""cc.py <subcommand>: the command channel's operator CLI.

Deliberately absent: `decide` and `claim`. A shell on this box cannot prove it
is Kenneth (every agent has one), so approving happens only on an authenticated
surface (Teams card, later the cockpit), and claiming only inside an executor.

  stage   --lane L --action-type T --payload-file F --origin AGENT --expires ISO
  card    ID [--json]                 render the Adaptive Card + plain text
  list    [--status pending|approved|...]
  ledger  verify | import [--write] | tail [-n N] | anchor
  lane    status | check L | trip L --reason R | enable L --audit FILE | disable L --reason R
          clear L --reason R [--board-decision decisions/...md]
          raise-cap linkedin-exec --cap N --board-decision decisions/...md
          (clear and raise-cap need Kenneth at an interactive terminal and a fresh
          6-digit step-up code, typed at a hidden prompt; auto-reply clear also asks
          for the lane name. The code is the authentication; the TTY check is extra.)
  ping    eval --event JSON [--enqueue]
  brief   build | show
"""
from __future__ import annotations

import argparse
import getpass
import json
import sys
from pathlib import Path

from . import approvals, brief, common as c, importers, lanes, ledger, ping


def _out(obj) -> None:
    print(json.dumps(obj, indent=2, ensure_ascii=False, default=str))


def cmd_stage(a) -> int:
    payload = json.loads(Path(a.payload_file).read_text(encoding="utf-8-sig"))
    _out(approvals.stage(a.lane, a.action_type, payload, a.origin, a.expires))
    return 0


def cmd_card(a) -> int:
    r = approvals.render_card(a.id)
    if a.json:
        _out(r["card"])
    else:
        print(r["text"])
    return 0


def cmd_list(a) -> int:
    _out(approvals.list_items(a.status))
    return 0


def cmd_ledger(a) -> int:
    if a.op == "verify":
        v = ledger.verify()
        _out(v.__dict__ | {"path": str(ledger.path())})
        return 0 if v.ok else 1
    if a.op == "import":
        _out({"imported": importers.run(write=a.write),
              "not_imported": [{"source": s, "status": w} for s, w in importers.NOT_IMPORTED]})
        return 0
    if a.op == "anchor":
        _out(ledger.anchor())
        return 0
    rows = list(ledger.records())[-a.n:]
    _out(rows)
    return 0


def cmd_lane(a) -> int:
    if a.op == "status":
        _out(lanes.status())
        return 0
    if not a.lane:
        print("lane name required", file=sys.stderr)
        return 2
    if a.op == "check":
        r = lanes.check(a.lane)
        _out(r.as_dict())
        return 0 if r.allowed else 1
    if a.op == "trip":
        _out(lanes.trip(a.lane, a.reason or "manual trip from cc.py", actor="cc.py"))
        return 0
    if a.op == "enable":
        _out(lanes.enable(a.lane, a.audit))
        return 0
    if a.op == "disable":
        _out(lanes.disable(a.lane, a.reason or "manual"))
        return 0
    if a.op in ("clear", "raise-cap"):
        # An agent's shell is non-interactive; this asks a human at a terminal.
        if not sys.stdin.isatty():
            print(f"REFUSED: lane {a.op} needs Kenneth at an interactive terminal.", file=sys.stderr)
            return 1
        confirmed = False
        try:
            if a.op == "clear" and a.lane in lanes.AUTOREPLY:
                typed = input(f"Kenneth: type the lane name ({a.lane}) to clear its kill switch: ").strip()
                confirmed = typed == a.lane
            code = getpass.getpass("Fresh 6-digit step-up code: ").strip()
        except EOFError:
            print("REFUSED: nothing typed.", file=sys.stderr)
            return 1
        if a.op == "clear":
            _out(lanes.clear(a.lane, a.reason or "", step_up=code, board_decision=a.board_decision,
                             confirmed_by_kenneth=confirmed))
        else:
            _out(lanes.raise_cap(a.lane, a.cap, a.board_decision or "", step_up=code))
        return 0
    return 2


def cmd_ping(a) -> int:
    ev = json.loads(a.event)
    if a.enqueue:
        _out(ping.route(ev))
    else:
        _out(ping.evaluate(ev))
    return 0


def cmd_brief(a) -> int:
    if a.op == "build":
        _out(brief.build())
        return 0
    p = c.sub("brief") / f"{c.et_day()}.md"
    print(p.read_text(encoding="utf-8") if p.exists() else f"no brief yet for today ({p})")
    return 0


def main(argv=None) -> int:
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(prog="cc.py", description="command channel (forge)", allow_abbrev=False)
    sp = ap.add_subparsers(dest="cmd", required=True)

    p = sp.add_parser("stage", allow_abbrev=False)
    p.add_argument("--lane", required=True)
    p.add_argument("--action-type", required=True)
    p.add_argument("--payload-file", required=True)
    p.add_argument("--origin", required=True)
    p.add_argument("--expires", required=True)
    p.set_defaults(fn=cmd_stage)

    p = sp.add_parser("card", allow_abbrev=False)
    p.add_argument("id")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_card)

    p = sp.add_parser("list", allow_abbrev=False)
    p.add_argument("--status")
    p.set_defaults(fn=cmd_list)

    p = sp.add_parser("ledger", allow_abbrev=False)
    p.add_argument("op", choices=("verify", "import", "tail", "anchor"))
    p.add_argument("--write", action="store_true", help="import: append to the ledger (default dry-run)")
    p.add_argument("-n", type=int, default=20)
    p.set_defaults(fn=cmd_ledger)

    p = sp.add_parser("lane", allow_abbrev=False)
    p.add_argument("op", choices=("status", "check", "trip", "clear", "enable", "disable", "raise-cap"))
    p.add_argument("lane", nargs="?")
    p.add_argument("--cap", type=int)
    p.add_argument("--reason")
    p.add_argument("--board-decision")
    p.add_argument("--audit")
    p.set_defaults(fn=cmd_lane)

    p = sp.add_parser("ping", allow_abbrev=False)
    p.add_argument("op", choices=("eval",))
    p.add_argument("--event", required=True, help="event JSON, e.g. '{\"kind\":\"tape\",...}'")
    p.add_argument("--enqueue", action="store_true")
    p.set_defaults(fn=cmd_ping)

    p = sp.add_parser("brief", allow_abbrev=False)
    p.add_argument("op", choices=("build", "show"))
    p.set_defaults(fn=cmd_brief)

    a = ap.parse_args(argv)
    try:
        return a.fn(a)
    except (approvals.Refused, approvals.InvalidPayload, lanes.LaneError, ledger.LedgerError,
            ping.PolicyError, c.StateError) as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 1
