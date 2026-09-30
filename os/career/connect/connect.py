#!/usr/bin/env python3
"""Connect - the path layer under networking. Class C: offline, no model, no keys.

    py -3 connect.py status            # the network by rung, and what the tape says
    py -3 connect.py week              # this week's moves, capped per move, warmest first
    py -3 connect.py who [--lane L] [--rung R] [--n 30]
    py -3 connect.py why <slug>        # every bridge found for one person, with evidence
    py -3 connect.py learn             # the data layer: what converts, with n and bounds
    py -3 connect.py benchmark         # score a published template through /pitch's gate
    py -3 connect.py freeze <slug...>  # snapshot the rung at send time (mark_sent calls this)

/pitch asks "is this message distinguishable from the mass?"  This asks the
question upstream of it: "is there a path to this person that is not a cold
email at all?"  On Kenneth's own tape the answer to the second question decides
more than any wording does. Constitution: README.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE))
import bridges  # noqa: E402

LEARNING = REPO / "areas" / "network" / "learning"
OUTCOMES = LEARNING / "outcomes.jsonl"
PATHS = LEARNING / "paths.jsonl"
HISTORY = HERE / "history.json"
BENCH = HERE / "benchmarks"

# The week, capped. Warm moves are uncapped in spirit but a person can only run
# so many real conversations; the caps keep the list something he will finish.
WEEK_CAPS = {"report_back": 4, "ask_for_intro": 3, "office_hours": 2, "exchange_feature": 2,
             "linkedin_note": 8, "affinity_open": 2, "hsf_invite": 2, "fomc": 1, "hsf_pitch": 1,
             "tempo": 0, "auctus_build": 0, "park": 0}
MOVE_ORDER = ["report_back", "ask_for_intro", "office_hours", "exchange_feature",
              "linkedin_note", "affinity_open", "hsf_invite", "fomc", "hsf_pitch"]


# ---------------------------------------------------------------- stats

def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def fmt_rate(k: int, n: int) -> str:
    if n == 0:
        return "n=0 -- no rate"
    lo, hi = wilson(k, n)
    if k == 0:
        return "%d/%d  (95%% upper bound %.1f%% -- rule of three)" % (k, n, 300.0 / n)
    return "%d/%d = %.0f%%  (95%% CI %.0f-%.0f%%)" % (k, n, 100.0 * k / n, 100 * lo, 100 * hi)


# ---------------------------------------------------------------- evidence

def linkedin_rates() -> dict | None:
    """Kenneth-opened LinkedIn threads, measured from his own export. Same
    classification as bin/network/linkedin_graph.py `replies`."""
    sys.path.insert(0, str(REPO / "bin" / "network"))
    try:
        import linkedin_graph as lg  # noqa: PLC0415
        path = lg.find_export()
        conns, msgs = lg.load(path)
    except (SystemExit, Exception):  # noqa: BLE001
        return None
    people = {("%s %s" % ((c.get("First Name") or "").strip(),
                          (c.get("Last Name") or "").strip())).strip(): c for c in conns}
    conv: dict = {}
    for m in msgs:
        conv.setdefault(m.get("CONVERSATION ID"), []).append(m)
    sent, got = Counter(), Counter()
    for ms in conv.values():
        ms.sort(key=lambda m: m.get("DATE") or "")
        if not ms or (ms[0].get("FROM") or "").strip() != lg.ME:
            continue
        other = next(((m.get("TO") or "").strip() for m in ms
                      if (m.get("TO") or "").strip() != lg.ME), None)
        if not other:
            continue
        c = people.get(other)
        if not c:
            k = "not-a-connection"
        else:
            blob = (c.get("Company") or "") + " " + (c.get("Position") or "")
            pos = c.get("Position") or ""
            if not lg.FIRMS.search(blob):
                k = "other"
            elif lg.MARKETS.search(pos) and not lg.OFF_DESK.search(pos):
                k = "bank-markets"
            elif lg.SENIOR.search(pos) and not lg.OFF_DESK.search(pos):
                k = "bank-senior"
            else:
                k = "bank-other"
        sent[k] += 1
        if any((m.get("FROM") or "").strip() == other for m in ms):
            got[k] += 1
    return {"export": Path(path).name, "sent": dict(sent), "replied": dict(got)}


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return out


def ledger_by_rung() -> dict:
    """Join sends (outcomes.jsonl) to the rung frozen at send time (paths.jsonl)."""
    paths = {r["id"]: r for r in read_jsonl(PATHS)}
    out: dict = {}
    unfrozen = 0
    for o in read_jsonl(OUTCOMES):
        p = paths.get(o.get("id"))
        if not p:
            unfrozen += 1
            continue
        b = out.setdefault(p["rung"], {"sent": 0, "replied": 0, "call": 0})
        b["sent"] += 1
        b["replied"] += 1 if o.get("replied_at") else 0
        b["call"] += 1 if o.get("call_booked_at") else 0
    return {"by_rung": out, "unfrozen_sends": unfrozen, "frozen": len(paths)}


# ---------------------------------------------------------------- commands

def cmd_status(a) -> int:
    rows = bridges.scan(graph=not a.no_graph)
    crm = [r for r in rows if r["source"] == "crm"]
    li = [r for r in rows if r["source"] == "linkedin"]
    print("CONNECT -- the network by path  (%d people: %d CRM files + %d LinkedIn connections not in the CRM)\n"
          % (len(rows), len(crm), len(li)))
    print("  %-12s %6s %6s %6s   move it maps to" % ("rung", "crm", "li", "total"))
    for rung in bridges.RUNGS:
        rc = sum(1 for r in crm if r["rung"] == rung)
        rl = sum(1 for r in li if r["rung"] == rung)
        mv = Counter(r["move"] for r in rows if r["rung"] == rung).most_common(3)
        print("  %-12s %6d %6d %6d   %s" % (rung, rc, rl, rc + rl, ", ".join("%s %d" % m for m in mv)))
    h = json.loads(HISTORY.read_text(encoding="utf-8"))
    cold_d = sum(v["delivered"] for v in h["cold"].values())
    cold_c = sum(v["calls"] for v in h["cold"].values())
    print("\n  THE TAPE (details: `learn`)")
    print("    cold email, delivered   calls %s" % fmt_rate(cold_c, cold_d))
    lr = linkedin_rates()
    if lr:
        s, g = sum(lr["sent"].values()), sum(lr["replied"].values())
        print("    LinkedIn, Kenneth-opened  replies %s" % fmt_rate(g, s))
    print("    warm path               booked calls %d, denominator never recorded" % h["warm"]["booked_calls"])
    top = rows[0] if rows else None
    if top:
        print("\n  Warmest open door: %s (%s, %s) -> %s" % (top["name"], top["rung"], top["firm"][:40], top["move"]))
    return 0


def _line(r: dict) -> str:
    hook = ("  [hook: %s]" % r["hooks"][0]["evidence"][:70]) if r["hooks"] else ""
    return "    %-28s %-10s %-34s%s" % (r["name"][:28], r["tier"] or "-", (r["firm"] or "")[:34], hook)


def cmd_week(a) -> int:
    rows = bridges.scan(graph=not a.no_graph)
    today = dt.date.today()
    print("CONNECT -- week of %s. Warmest first. Every message is sent by hand.\n" % today.isoformat())
    by = {}
    for r in rows:
        by.setdefault(r["move"], []).append(r)
    profile = bridges.load_profile()
    gives = {g["id"]: g for g in profile["gives"]}
    for mv in MOVE_ORDER:
        cap = WEEK_CAPS.get(mv, 0)
        pool = by.get(mv, [])
        if not cap or not pool:
            continue
        text = pool[0]["text"]
        print("  %s  (%d of %d)  -- %s" % (mv.upper(), min(cap, len(pool)), len(pool), text))
        for r in pool[:cap]:
            print(_line(r))
        print()
    parked = len(by.get("park", []))
    print("  Not this week: %d Auctus/Alt.Ego substance moves (their own lanes), %d parked (no path, nothing to give)."
          % (sum(len(by.get(m, [])) for m in ("tempo", "auctus_build")), parked))
    return 0


def cmd_who(a) -> int:
    rows = bridges.scan(graph=not a.no_graph)
    if a.lane:
        rows = [r for r in rows if r["lane"] == a.lane]
    if a.rung:
        rows = [r for r in rows if r["rung"] == a.rung]
    if a.json:
        print(json.dumps(rows[: a.n], indent=1, default=str))
        return 0
    for r in rows[: a.n]:
        ev = next(iter(r["evidence"].get(r["rung"], [])), {})
        print("%-11s %-26s %-8s %-9s %-17s %s" % (r["rung"], r["id"][:26], r["lane"][:8], r["tier"] or "-",
                                                   r["move"], (ev.get("evidence") or "")[:70]))
    print("\n%d shown of %d" % (min(a.n, len(rows)), len(rows)))
    return 0


def cmd_why(a) -> int:
    rows = bridges.scan(graph=not a.no_graph)
    hit = [r for r in rows if r["id"] == a.slug or r["id"] == "li:" + a.slug]
    if not hit:
        hit = [r for r in rows if a.slug.lower() in r["name"].lower()]
    if not hit:
        print("no one matches %r" % a.slug)
        return 1
    for r in hit[:3]:
        print("%s  (%s, %s)  source=%s" % (r["name"], r["role"][:60], r["firm"][:40], r["source"]))
        print("  rung : %s  -> move: %s" % (r["rung"], r["move"]))
        print("  do   : %s" % r["text"])
        for rung, evs in r["evidence"].items():
            for e in evs:
                print("  %-11s %-16s %s" % (rung, e["id"], e["evidence"][:110]))
        for hk in r["hooks"]:
            print("  hook        %-16s %s" % (hk["id"], hk["evidence"][:110]))
        if r["gives"]:
            print("  gives that fit: %s" % ", ".join(r["gives"]))
        print()
    return 0


def cmd_learn(a) -> int:
    h = json.loads(HISTORY.read_text(encoding="utf-8"))
    print("CONNECT LEARNING -- what converts, measured on Kenneth's own tape\n")
    print("  1. COLD EMAIL (backfill: %s)" % h["source"])
    for lane, v in h["cold"].items():
        print("     %-8s sent %3d  bounced %2d  replies %s   calls %s"
              % (lane, v["sent"], v["bounced"], fmt_rate(v["replies"], v["delivered"]),
                 fmt_rate(v["calls"], v["delivered"])))
    lr = linkedin_rates()
    print("\n  2. LINKEDIN, THREADS KENNETH OPENED (export: %s)" % (lr["export"] if lr else "none on disk"))
    if lr:
        for k in ("bank-markets", "bank-senior", "bank-other", "other", "not-a-connection"):
            if lr["sent"].get(k):
                print("     %-17s %s" % (k, fmt_rate(lr["replied"].get(k, 0), lr["sent"][k])))
        s, g = sum(lr["sent"].values()), sum(lr["replied"].values())
        print("     %-17s %s" % ("TOTAL", fmt_rate(g, s)))
        print("     A reply is not a call. Of the senior-bank replies: one office visit, one phone call,")
        print("     one call booked then cancelled by Kenneth, one emoji.")
    print("\n  3. WARM PATHS: %d booked call, %d warm reply; denominator never recorded, so no rate."
          % (h["warm"]["booked_calls"], h["warm"]["replies"]))
    print("     \"%s\"" % h["warm"]["quote"])

    print("\n  4. THE LEDGER (areas/network/learning: outcomes.jsonl joined to paths.jsonl)")
    L = ledger_by_rung()
    if not L["by_rung"]:
        print("     empty. %d rung(s) frozen, %d send(s) with no frozen rung. Nothing to fit yet, and"
              % (L["frozen"], L["unfrozen_sends"]))
        print("     nothing is fitted. The ladder order below is the prior, not a result.")
    for rung in bridges.RUNGS:
        b = L["by_rung"].get(rung)
        if b:
            print("     %-12s replies %s   calls %s" % (rung, fmt_rate(b["replied"], b["sent"]),
                                                      fmt_rate(b["call"], b["sent"])))
    # The only rule allowed to reorder the ladder: a colder rung whose reply-rate
    # LOWER bound clears a warmer rung's UPPER bound, with n >= 20 on both sides.
    challenged = []
    br = L["by_rung"]
    for i, hi in enumerate(bridges.RUNGS):
        for lo in bridges.RUNGS[i + 1:]:
            A, B = br.get(hi), br.get(lo)
            if A and B and A["sent"] >= 20 and B["sent"] >= 20:
                if wilson(B["replied"], B["sent"])[0] > wilson(A["replied"], A["sent"])[1]:
                    challenged.append((lo, hi))
    print("\n  5. WHAT THE DATA SAYS TO DO")
    rows = bridges.scan(graph=not a.no_graph)
    comp = Counter(r["rung"] for r in rows)
    warm = comp["known"] + comp["intro"] + comp["connected"]
    print("     - The network holds %d people on rungs 0-2 (known / intro / connected) and %d on 5-6."
          % (warm, comp["substance"] + comp["cold"]))
    print("       The CRM was built almost entirely from rungs 5-6: %d of %d CRM files are cold-sourced."
          % (sum(1 for r in rows if r["source"] == "crm" and r["rung"] in ("substance", "cold")),
             sum(1 for r in rows if r["source"] == "crm")))
    if lr:
        print("     - LinkedIn to people who accepted him replies at %s; cold email to strangers at %s."
              % (fmt_rate(sum(lr["replied"].values()), sum(lr["sent"].values())).split("  ")[0],
                 fmt_rate(sum(v["replies"] for v in h["cold"].values()),
                          sum(v["delivered"] for v in h["cold"].values())).split("  ")[0]))
        print("       Different channel AND different relationship: the gap is the path, not the prose.")
    print("     - Follow-ups sent across 50 finance cold emails: 0. A call Kenneth booked, he cancelled.")
    print("       The cheapest win on the tape is finishing threads that already opened.")
    if challenged:
        for lo, hi in challenged:
            print("     ! ORDER CHALLENGED: %s is outperforming %s beyond noise. Review the ladder." % (lo, hi))
    else:
        print("     - Ladder order holds (no rung has overtaken a warmer one beyond noise at n>=20).")
    return 0


def cmd_benchmark(a) -> int:
    sys.path.insert(0, str(REPO / "os" / "career" / "outreach"))
    import score as sc  # noqa: PLC0415
    lex = sc.Lexicon(REPO / "os" / "career" / "outreach" / "mass.json")
    levels = sc.load_json(REPO / "os" / "career" / "outreach" / "levels.json", {}) or {}
    th = levels.get("thresholds", {})
    files = sorted(BENCH.glob("*.md")) if not a.file else [Path(a.file)]
    recips = [("Sarah", "New York", "JPMorgan", "analyst"), ("Henry", "New York", "Morgan Stanley", "associate"),
              ("Danielle", "Newark", "Citi", "vp"), ("Owen", "New York", "the New York Fed", "analyst"),
              ("Aadi", "Chicago", "JPM Asset Management", "md")]
    for f in files:
        text = f.read_text(encoding="utf-8")
        m = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
        meta, body = (m.group(1), m.group(2).strip()) if m else ("", text)
        src = re.search(r"^source:\s*(.*)$", meta, re.M)
        items = [{"id": "%s/%s" % (f.stem, n.lower()), "subject": "Seton Hall student - quick question",
                  "body": body.replace("{name}", n).replace("{city}", c).replace("{bank}", b),
                  "level": lvl, "anchors": [b]} for n, c, b, lvl in recips]
        res = sc.score_batch(items, lex, levels, th)
        print("BENCHMARK  %s\n  source: %s\n" % (f.stem, src.group(1) if src else "?"))
        print("  %-28s %-9s %5s %7s %6s %7s  %s" % ("filled for", "level", "MASS", "boiler%", "words", "SIGNAL", "verdict"))
        for r in res:
            print("  %-28s %-9s %5.0f %7.0f %6d %7.0f  %s" % (r["id"], r["level"], r["mass"]["score"],
                                                            r["mass"]["boilerplate_share"], r["mass"]["words"],
                                                            r["signal"]["score"], r["verdict"]))
        sends = sum(1 for r in res if r["verdict"] == "SEND")
        print("\n  %d/%d clear the gate. Fixes the gate names on the first one:" % (sends, len(res)))
        for fx in res[0]["fixes"][:6]:
            print("   - " + fx[:150])
        print()
    return 0


def freeze(ids: list[str], date: str | None = None) -> int:
    """Record the rung each person sat on at the moment of a send. Idempotent:
    the FIRST freeze wins, because a later one would score a different relationship."""
    LEARNING.mkdir(parents=True, exist_ok=True)
    have = {r["id"] for r in read_jsonl(PATHS)}
    todo = [i for i in ids if i not in have]
    if not todo:
        return 0
    rows = {r["id"]: r for r in bridges.scan(graph=False)}
    n = 0
    with PATHS.open("a", encoding="utf-8") as f:
        for i in todo:
            r = rows.get(i)
            if not r:
                continue
            f.write(json.dumps({"id": i, "rung": r["rung"], "move": r["move"],
                                "hooks": [h["id"] for h in r["hooks"]],
                                "frozen_at": date or dt.date.today().isoformat()}) + "\n")
            n += 1
    return n


def cmd_freeze(a) -> int:
    n = freeze(a.ids, a.date)
    print("froze %d rung(s) into %s" % (n, PATHS.relative_to(REPO)))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--no-graph", action="store_true", help="CRM only; skip the LinkedIn export")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("status")
    sub.add_parser("week")
    w = sub.add_parser("who")
    w.add_argument("--lane")
    w.add_argument("--rung", choices=bridges.RUNGS)
    w.add_argument("--n", type=int, default=30)
    w.add_argument("--json", action="store_true")
    y = sub.add_parser("why")
    y.add_argument("slug")
    sub.add_parser("learn")
    b = sub.add_parser("benchmark")
    b.add_argument("file", nargs="?")
    fz = sub.add_parser("freeze")
    fz.add_argument("ids", nargs="+")
    fz.add_argument("--date")
    a = ap.parse_args()
    return {"status": cmd_status, "week": cmd_week, "who": cmd_who, "why": cmd_why, "learn": cmd_learn,
            "benchmark": cmd_benchmark, "freeze": cmd_freeze, None: cmd_status}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
