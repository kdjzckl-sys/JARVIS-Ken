#!/usr/bin/env python3
"""Auctus operating ledger -- retainers, hours, costs. The firsthand H5 record.

Class C. Stdlib only, no model, no keys, no network.

WHY THIS EXISTS
---------------
The OPC learning layer (os/forge/research/opc-2026-10) left H5 -- "a solo AI
agency can carry several clients at >=60% margin without hiring" -- scored on
desk research only. The repo held no retainer count, no hours per client and no
margin; the last record was "2 active clients" on 2026-06-20. This file is where
those three numbers live from now on, so the 2027-01-15 kill check reads tape,
not memory.

Clients are ALIASES (lowercase, digits, dashes). The ledger refuses anything that
looks like an email, phone or URL, so a forge pass can read it without pulling
client identity out of the Auctus walls.

FILES (all append-only JSONL, next to this script)
    retainers.jsonl  one row per state change: start / change / end
    hours.jsonl      one row per logged block: client alias or overhead:<fn>
    costs.jsonl      tools, contractors, anything that is not Kenneth's time
    installs.jsonl   one row per paid install (one-off revenue)

USAGE
    ledger.py retainer start  <alias> --mrr 900 --term quarterly [--date D]
    ledger.py retainer change <alias> --mrr 1500 [--date D]
    ledger.py retainer end    <alias> [--date D] [--reason churn|scope|done]
    ledger.py install <alias> --fee 3500 [--date D]
    ledger.py hours <alias|overhead:sales|overhead:admin|...> <hours> [--date D] [--note ...]
    ledger.py cost <amount> --what "n8n" [--client alias] [--date D]
    ledger.py report [--asof D]          kill check, hiring trigger, S-corp trigger
    ledger.py forge-rows [--asof D]      H5 rows in the learning-layer inbox schema (stdout only)

Thresholds below are PROPOSED (os/auctus/2026-10-04-offer-shape-proposal.md),
not ratified. Change them here when Kenneth rules.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = {k: HERE / f"{k}.jsonl" for k in ("retainers", "hours", "costs", "installs")}

# --- proposed thresholds (unratified) ------------------------------------
KILL_CHECK = dt.date(2027, 1, 15)
KILL_MIN_RETAINERS = 4          # brief's form
KILL_MIN_MRR = 3500             # TORQUE amendment: ~4 Run retainers at $900 (count OR revenue)
KILL_MAX_DELIVERY_H_AT_3 = 25   # h/week of delivery at >=3 clients
TERM_BUDGET_H = 20              # OPC term-week cap (T05)
DELIVERY_BUDGET_H = 12          # 20 - ~8 overhead (T08)
HIRE_DELIVERY_H = 14            # delivery h/wk, 3 consecutive weeks
HIRE_MRR = 6000
HIRE_BACKLOG_DAYS = 14
SCORP_PROFIT = 63000            # T07 break-even at a ~$40k salary; CPA question
MARGIN_FLOOR = 0.60

ALIAS = re.compile(r"^(overhead:)?[a-z0-9][a-z0-9-]{1,31}$")
LEAK = re.compile(r"@|https?://|www\.|\d{3}[-. ]?\d{3}[-. ]?\d{4}")


def today() -> dt.date:
    return dt.date.today()


def parse_date(s: str | None) -> dt.date:
    return dt.date.fromisoformat(s) if s else today()


def check_alias(a: str, allow_overhead: bool = False) -> str:
    if LEAK.search(a) or not ALIAS.match(a):
        sys.exit(f"refused: '{a}' is not an alias (lowercase, digits, dashes; no emails/phones/urls)")
    if a.startswith("overhead:") and not allow_overhead:
        sys.exit("refused: overhead:<fn> is only valid for hours")
    return a


def append(kind: str, row: dict) -> None:
    with FILES[kind].open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, separators=(",", ":")) + "\n")
    print(f"logged {kind}: {row}")


def load(kind: str) -> list[dict]:
    p = FILES[kind]
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


# --- derived state ---------------------------------------------------------
def active_retainers(asof: dt.date) -> dict[str, dict]:
    state: dict[str, dict] = {}
    for r in sorted(load("retainers"), key=lambda r: r["date"]):
        if dt.date.fromisoformat(r["date"]) > asof:
            continue
        a = r["client"]
        if r["event"] == "start":
            state[a] = {"mrr": r["mrr"], "term": r.get("term"), "since": r["date"]}
        elif r["event"] == "change" and a in state:
            state[a]["mrr"] = r["mrr"]
        elif r["event"] == "end":
            state.pop(a, None)
    return state


def weekly_hours(asof: dt.date, weeks: int = 4) -> list[dict]:
    """Per-week totals for the last `weeks` ISO-ish weeks ending at asof."""
    out = []
    rows = load("hours")
    for w in range(weeks):
        end = asof - dt.timedelta(days=7 * w)
        start = end - dt.timedelta(days=6)
        wk = [r for r in rows if start <= dt.date.fromisoformat(r["date"]) <= end]
        deliv = sum(r["hours"] for r in wk if not r["who"].startswith("overhead:"))
        over = sum(r["hours"] for r in wk if r["who"].startswith("overhead:"))
        per = {}
        for r in wk:
            if not r["who"].startswith("overhead:"):
                per[r["who"]] = per.get(r["who"], 0) + r["hours"]
        out.append({"start": start.isoformat(), "end": end.isoformat(),
                    "delivery": deliv, "overhead": over, "per_client": per})
    return out


def trailing_money(asof: dt.date, days: int = 30) -> tuple[float, float]:
    start = asof - dt.timedelta(days=days - 1)
    inwin = lambda r: start <= dt.date.fromisoformat(r["date"]) <= asof
    mrr = sum(v["mrr"] for v in active_retainers(asof).values())
    installs = sum(r["fee"] for r in load("installs") if inwin(r))
    costs = sum(r["amount"] for r in load("costs") if inwin(r))
    return mrr + installs, costs


# --- commands --------------------------------------------------------------
def cmd_report(asof: dt.date) -> None:
    act = active_retainers(asof)
    n, mrr = len(act), sum(v["mrr"] for v in act.values())
    wks = weekly_hours(asof)
    rev, cost = trailing_money(asof)
    margin = (rev - cost) / rev if rev else None
    print(f"Auctus ledger as of {asof}  (thresholds PROPOSED, unratified)\n")
    print(f"Retainers active: {n}   MRR: ${mrr:,.0f}")
    for a, v in sorted(act.items()):
        print(f"  {a:<24} ${v['mrr']:>7,.0f}/mo  {v.get('term') or '-':<10} since {v['since']}")
    print("\nHours (last 4 weeks, newest first):")
    for w in wks:
        tot = w["delivery"] + w["overhead"]
        flag = "  OVER 20h" if tot > TERM_BUDGET_H else ""
        print(f"  {w['start']}..{w['end']}  delivery {w['delivery']:>5.1f}  overhead {w['overhead']:>5.1f}  total {tot:>5.1f}{flag}")
    if n:
        avg = sum(w["delivery"] for w in wks) / len(wks)
        print(f"  avg delivery/client/week: {avg / n:.1f} h  (fits {DELIVERY_BUDGET_H}h budget at <= {DELIVERY_BUDGET_H / max(avg / n, 0.01):.1f} clients)")
    print(f"\nTrailing 30d: revenue ${rev:,.0f}  costs ${cost:,.0f}  margin "
          + (f"{margin:.0%}" + ("  BELOW 60%" if margin < MARGIN_FLOOR else "") if margin is not None else "n/a (no revenue logged)"))
    print("  note: margin here excludes Kenneth's own time; hours above are the time side.")

    # Kill check
    days = (KILL_CHECK - asof).days
    deliv_now = wks[0]["delivery"] if wks else 0
    k_count = n < KILL_MIN_RETAINERS
    k_mrr = mrr < KILL_MIN_MRR
    k_hours = n >= 3 and deliv_now > KILL_MAX_DELIVERY_H_AT_3
    print(f"\nH5 kill check {KILL_CHECK} ({days} days):")
    print(f"  retainers >= {KILL_MIN_RETAINERS}:      {'FAIL' if k_count else 'pass'} ({n})")
    print(f"  MRR >= ${KILL_MIN_MRR:,} (amendment): {'FAIL' if k_mrr else 'pass'} (${mrr:,.0f})")
    print(f"  delivery <= {KILL_MAX_DELIVERY_H_AT_3}h at 3+ clients: {'FAIL' if k_hours else 'pass'}")
    if days <= 0:
        print("  VERDICT: " + ("KILLED -- hire one contractor or narrow the offer" if (k_count and k_mrr) or k_hours else "HOLDS"))

    # Hiring trigger
    hot = len(wks) >= 3 and all(w["delivery"] > HIRE_DELIVERY_H for w in wks[:3])
    print("\nHiring trigger (any one fires):")
    print(f"  delivery > {HIRE_DELIVERY_H}h/wk 3 weeks running: {'FIRED' if hot else 'no'}")
    print(f"  MRR >= ${HIRE_MRR:,}:                 {'FIRED' if mrr >= HIRE_MRR else 'no'}")
    print(f"  signed install waiting > {HIRE_BACKLOG_DAYS}d:   (check by hand; not logged yet)")

    # Run-rate: recurring x12 plus one-offs actually booked in the trailing year.
    yr = asof - dt.timedelta(days=364)
    in_yr = lambda r: yr <= dt.date.fromisoformat(r["date"]) <= asof
    annual_profit = (mrr * 12 + sum(r["fee"] for r in load("installs") if in_yr(r))
                     - sum(r["amount"] for r in load("costs") if in_yr(r)))
    print(f"\nS-corp trigger: run-rate profit ${annual_profit:,.0f} (MRR x12 + trailing-year installs - costs) vs ~${SCORP_PROFIT:,} -> "
          + ("ASK THE CPA" if annual_profit >= SCORP_PROFIT else "not yet"))


def cmd_forge_rows(asof: dt.date) -> None:
    """Print H5 evidence rows in the learning-layer inbox schema. Stdout only:
    forge copies them into its own inbox; this script never writes there."""
    act = active_retainers(asof)
    n, mrr = len(act), sum(v["mrr"] for v in act.values())
    wks = weekly_hours(asof)
    rev, cost = trailing_money(asof)
    if not (load("retainers") or load("hours")):
        print("# ledger empty -- no firsthand H5 rows to emit yet", file=sys.stderr)
        return
    avg_d = sum(w["delivery"] for w in wks) / len(wks)
    margin = (rev - cost) / rev if rev else None
    base = {"h": "H5", "tier": "firsthand", "verified": True,
            "url": "repo:os/auctus/ledger/", "event_date": asof.isoformat(),
            "date": today().isoformat(), "pass": f"auctus-ledger-{asof.isoformat()}"}
    rows = [
        {**base, "dir": "+" if n >= KILL_MIN_RETAINERS else "-",
         "claim": f"Auctus ledger {asof}: {n} concurrent paying retainers, MRR ${mrr:,.0f}."},
        {**base, "dir": "+" if avg_d <= DELIVERY_BUDGET_H else "-",
         "claim": f"Auctus ledger {asof}: delivery averaged {avg_d:.1f} h/week over 4 weeks across {n} retainer(s)."},
    ]
    if margin is not None:
        rows.append({**base, "dir": "+" if margin >= MARGIN_FLOOR else "-",
                     "claim": f"Auctus ledger {asof}: trailing-30d cash margin {margin:.0%} excluding owner time."})
    for r in rows:
        print(json.dumps(r, separators=(",", ":")))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("retainer")
    r.add_argument("event", choices=["start", "change", "end"])
    r.add_argument("client")
    r.add_argument("--mrr", type=float)
    r.add_argument("--term", choices=["monthly", "quarterly", "annual"])
    r.add_argument("--reason")
    r.add_argument("--date")

    i = sub.add_parser("install")
    i.add_argument("client")
    i.add_argument("--fee", type=float, required=True)
    i.add_argument("--date")

    h = sub.add_parser("hours")
    h.add_argument("who")
    h.add_argument("hours", type=float)
    h.add_argument("--note", default="")
    h.add_argument("--date")

    c = sub.add_parser("cost")
    c.add_argument("amount", type=float)
    c.add_argument("--what", required=True)
    c.add_argument("--client")
    c.add_argument("--date")

    for name in ("report", "forge-rows"):
        p = sub.add_parser(name)
        p.add_argument("--asof")

    a = ap.parse_args()
    if a.cmd == "retainer":
        alias = check_alias(a.client)
        if a.event in ("start", "change") and a.mrr is None:
            sys.exit("--mrr is required for start/change")
        row = {"date": parse_date(a.date).isoformat(), "event": a.event, "client": alias}
        if a.mrr is not None:
            row["mrr"] = a.mrr
        if a.term:
            row["term"] = a.term
        if a.reason:
            row["reason"] = a.reason
        append("retainers", row)
    elif a.cmd == "install":
        append("installs", {"date": parse_date(a.date).isoformat(), "client": check_alias(a.client), "fee": a.fee})
    elif a.cmd == "hours":
        if not 0 < a.hours <= 16:
            sys.exit("refused: hours must be in (0, 16] per entry")
        if LEAK.search(a.note):
            sys.exit("refused: note looks like it holds contact data")
        append("hours", {"date": parse_date(a.date).isoformat(), "who": check_alias(a.who, True),
                         "hours": a.hours, "note": a.note})
    elif a.cmd == "cost":
        row = {"date": parse_date(a.date).isoformat(), "amount": a.amount, "what": a.what}
        if a.client:
            row["client"] = check_alias(a.client)
        append("costs", row)
    elif a.cmd == "report":
        cmd_report(parse_date(a.asof))
    else:
        cmd_forge_rows(parse_date(a.asof))


if __name__ == "__main__":
    main()
