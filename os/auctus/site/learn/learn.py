#!/usr/bin/env python3
"""Landing-page learning layer: OUTCOME half. Class C, deterministic, no model, no key.

Question: which page version gets more owners to book AND hold the free call, per visit?

Stores (append-only JSONL, beside this file):
  visits.jsonl    {version, visits, from, to}: hand-entered from Vercel Analytics
  outcomes.jsonl  {key, version, date, utm_content, event: booked|held|bought, src}

Subcommands
  log-visits VERSION N FROM TO          e.g. log-visits 5187b81-new-v1 312 2026-10-17 2026-10-31
  outcome --version V --date D --event booked|held|bought [--utm-content X] [--ref ID]
  import-inbound                        reads os/auctus/inbound/inbound.jsonl (read-only).
                                        Rows with call=yes become `booked`, held=yes `held`,
                                        won_acv set `bought`. The version is the one whose
                                        visits window contains the row's date. Rows outside
                                        every window are skipped and counted, never guessed.
                                        Firm names never leave inbound.jsonl: the dedupe key
                                        is a hash.
  learn [--out PATH]                    per-version table plus the decision-rule status
  check                                 exit 1 if the capture layer is dark (no visits row,
                                        or none whose window ends within the last 14 days)

Decision rule (also in README): once each live version has >= 200 visits, OR on
2026-12-01, keep the version with more HELD calls per visit. Before that, the structural
score from compare.py is the only signal, and learn says "insufficient".
"""
from __future__ import annotations

import argparse, collections, datetime as dt, hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
JARVIS = HERE.parents[3]
VISITS = HERE / "visits.jsonl"
OUTCOMES = HERE / "outcomes.jsonl"
INBOUND = JARVIS / "os" / "auctus" / "inbound" / "inbound.jsonl"
REPORT = HERE / "reports"
MIN_VISITS = 200
DECIDE_BY = dt.date(2026, 12, 1)
EVENTS = ("booked", "held", "bought")


def rows(p: Path) -> list[dict]:
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def append(p: Path, row: dict) -> None:
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, sort_keys=True) + "\n")


def d(s: str) -> dt.date:
    return dt.date.fromisoformat(s)


def window_for(day: str, visits: list[dict]) -> str | None:
    hits = [v["version"] for v in visits if d(v["from"]) <= d(day) <= d(v["to"])]
    return hits[-1] if hits else None


def cmd_log_visits(a) -> None:
    if a.n < 0 or d(a.to) < d(a.frm):
        sys.exit("visits must be >= 0 and TO must not precede FROM")
    append(VISITS, {"version": a.version, "visits": a.n, "from": a.frm, "to": a.to})
    print(f"logged {a.n} visits for {a.version} {a.frm}..{a.to}")


def cmd_outcome(a) -> None:
    key = a.ref or f"manual:{a.version}:{a.date}:{a.event}:{len(rows(OUTCOMES))}"
    if any(r["key"] == key for r in rows(OUTCOMES)):
        print(f"already logged: {key}")
        return
    append(OUTCOMES, {"key": key, "version": a.version, "date": a.date, "event": a.event,
                      "utm_content": a.utm_content or "", "src": "manual"})
    print(f"logged {a.event} for {a.version} on {a.date}")


def cmd_import_inbound(_a) -> None:
    inbound, visits = rows(INBOUND), rows(VISITS)
    have = {r["key"] for r in rows(OUTCOMES)}
    added = skipped = 0
    for r in inbound:
        base = hashlib.sha256(json.dumps([r.get("date"), r.get("channel"), r.get("firm")],
                                         sort_keys=True).encode()).hexdigest()[:16]
        events = [e for e, on in (("booked", r.get("call") == "yes"),
                                  ("held", r.get("held") == "yes"),
                                  ("bought", r.get("won_acv") not in (None, "", 0)))
                  if on]
        if not events:
            continue
        ver = window_for(r["date"], visits)
        if not ver:
            skipped += 1
            continue
        for e in events:
            key = f"inbound:{base}:{e}"
            if key in have:
                continue
            append(OUTCOMES, {"key": key, "version": ver, "date": r["date"], "event": e,
                              "utm_content": r.get("asset", ""), "src": "inbound.jsonl"})
            have.add(key)
            added += 1
    print(f"imported {added} event(s); {skipped} booking row(s) outside every visits window")


def summarize() -> tuple[list[dict], str]:
    visits, outs = rows(VISITS), rows(OUTCOMES)
    v = collections.Counter()
    for r in visits:
        v[r["version"]] += r["visits"]
    ev = collections.defaultdict(collections.Counter)
    for r in outs:
        ev[r["version"]][r["event"]] += 1
    table = []
    for ver in sorted(set(v) | set(ev)):
        n = v.get(ver, 0)
        c = ev[ver]
        table.append({"version": ver, "visits": n, **{e: c[e] for e in EVENTS},
                      "booked_per_100": round(100 * c["booked"] / n, 2) if n else None,
                      "held_per_visit": round(c["held"] / n, 4) if n else None})
    today = dt.date.today()
    enough = table and all(t["visits"] >= MIN_VISITS for t in table)
    if not table:
        status = "NO DATA: no visits logged. Structural score (compare.py) is the only signal."
    elif not (enough or today >= DECIDE_BY):
        status = (f"INSUFFICIENT: need >= {MIN_VISITS} visits per version or "
                  f"{DECIDE_BY}. Structural score only.")
    else:
        best = max(table, key=lambda t: (t["held_per_visit"] or 0))
        status = f"DECIDE: keep {best['version']} (most held calls per visit)."
    return table, status


def cmd_learn(a) -> None:
    table, status = summarize()
    lines = ["# Landing page outcomes", "", f"Status: **{status}**", "",
             "A number nobody logged is unmeasured, never 0.", "",
             "| Version | Visits | Booked | Held | Bought | Booked/100 visits | Held/visit |",
             "|---|---|---|---|---|---|---|"]
    for t in table:
        lines.append("| {version} | {visits} | {booked} | {held} | {bought} | "
                     "{booked_per_100} | {held_per_visit} |".format(**t))
    REPORT.mkdir(exist_ok=True)
    out = Path(a.out) if a.out else REPORT / f"{dt.date.today()}-outcomes.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(status)
    print(out)


def cmd_check(_a) -> int:
    visits = rows(VISITS)
    if not visits:
        print("DARK: no visits logged yet (enter Vercel Analytics counts with log-visits)")
        return 1
    newest = max(d(v["to"]) for v in visits)
    if (dt.date.today() - newest).days > 14:
        print(f"DARK: newest visits window ends {newest}, more than 14 days ago")
        return 1
    print(f"ok: visits logged through {newest}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("log-visits")
    p.add_argument("version"); p.add_argument("n", type=int)
    p.add_argument("frm", metavar="FROM"); p.add_argument("to", metavar="TO")
    p = sub.add_parser("outcome")
    p.add_argument("--version", required=True); p.add_argument("--date", required=True)
    p.add_argument("--event", required=True, choices=EVENTS)
    p.add_argument("--utm-content"); p.add_argument("--ref")
    sub.add_parser("import-inbound")
    p = sub.add_parser("learn"); p.add_argument("--out")
    sub.add_parser("check")
    a = ap.parse_args(argv)
    fn = {"log-visits": cmd_log_visits, "outcome": cmd_outcome,
          "import-inbound": cmd_import_inbound, "learn": cmd_learn, "check": cmd_check}[a.cmd]
    return fn(a) or 0


if __name__ == "__main__":
    sys.exit(main())
