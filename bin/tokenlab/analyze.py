#!/usr/bin/env python3
"""analyze.py - what the token spend actually is, cut by model, effort, and lane.

Reads runtime/tokenlab/calls.jsonl (from extract.py) and prices it against
bin/tokenlab/prices.json. Deterministic, Class C, $0 to run.

TWO HONESTY RULES BAKED IN.

1. A REPRICE IS NOT A FORECAST. `--reprice <model>` re-prices the SAME measured
   token counts at another model's rates. Token counts would not actually stay the
   same on a different model - a weaker model usually needs more turns, which is
   the whole reason "cheaper per token" and "cheaper per completed task" diverge.
   Every reprice number is printed as a CEILING on the saving, never as the saving.

2. UNPRICED MODELS ARE NOT FREE MODELS. Third-party free-lane calls and synthetic
   harness messages are counted in tokens and reported on their own line, so a $0
   can never be read as "this Anthropic work was free".

  python bin/tokenlab/analyze.py
  python bin/tokenlab/analyze.py --since 2026-08-15 --reprice claude-sonnet-5
"""
import argparse, json, os, sys
from collections import defaultdict

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PRICES = os.path.join(REPO, "bin", "tokenlab", "prices.json")
CALLS = os.path.join(REPO, "runtime", "tokenlab", "calls.jsonl")
EFFORT_ORDER = ["low", "medium", "high", "xhigh", "max", None]


def load_prices():
    p = json.load(open(PRICES, encoding="utf-8"))
    return p["models"], p["multipliers"], p


def cost_of(r, models, mult, override=None):
    """USD for one call. Returns (cost, priced?) - unpriced models return (0, False)."""
    m = models.get(override or r["model"])
    if not m:
        return 0.0, False
    pin, pout = m["in"] / 1e6, m["out"] / 1e6
    rd = m.get("cache_read_mult", mult["cache_read"])
    return (r["in"] * pin
            + r["c5m"] * pin * mult["cache_write_5m"]
            + r["c1h"] * pin * mult["cache_write_1h"]
            + r["read"] * pin * rd
            + r["out"] * pout), True


def components(r, models, mult):
    """Cost split into the five things you can actually be billed for."""
    m = models.get(r["model"])
    if not m:
        return dict.fromkeys(("in", "c5m", "c1h", "read", "out"), 0.0)
    pin, pout = m["in"] / 1e6, m["out"] / 1e6
    rd = m.get("cache_read_mult", mult["cache_read"])
    return {
        "in": r["in"] * pin,
        "c5m": r["c5m"] * pin * mult["cache_write_5m"],
        "c1h": r["c1h"] * pin * mult["cache_write_1h"],
        "read": r["read"] * pin * rd,
        "out": r["out"] * pout,
    }


def money(x):
    return "${:,.2f}".format(x)


def num(x):
    return "{:,}".format(int(round(x)))


def table(title, headers, rows):
    print("\n" + title)
    print("-" * len(title))
    w = [len(h) for h in headers]
    srows = [[str(c) for c in row] for row in rows]
    for row in srows:
        for i, c in enumerate(row):
            w[i] = max(w[i], len(c))
    fmt = "  ".join(("{:<%d}" % w[i]) if i == 0 else ("{:>%d}" % w[i])
                    for i in range(len(headers)))
    print(fmt.format(*headers))
    print(fmt.format(*["-" * x for x in w]))
    for row in srows:
        print(fmt.format(*row))


def levers(rows, models, mult, total):
    """The four measurements that decide where a dollar is actually recoverable.

    Order matters: the cheapest lever to reason about is not the biggest one, and
    the biggest-LOOKING one (the 1h cache premium) turns out to be already optimal.
    Each block prints the number that makes its own case, not a recommendation.
    """
    from datetime import datetime
    by = defaultdict(list)
    for r in rows:
        if r["ts"] and r["model"] in models:
            by[r["session"]].append(r)
    for v in by.values():
        v.sort(key=lambda r: r["ts"])
    priced = [r for v in by.values() for r in v]

    def c(r, ov=None):
        return cost_of(r, models, mult, override=ov)[0]

    # 1. Is the 1-hour TTL actually the right call? Simulate a 5m TTL: an entry
    #    expires when the gap since the previous call in that session exceeds 300s,
    #    and the tokens that WERE read must then be re-written at 1.25x. A read
    #    refreshes the timer for free, so gap-since-last-call is the right test.
    real = alt = 0.0
    miss_calls = miss_tok = 0
    for v in by.values():
        prev = None
        for r in v:
            m = models[r["model"]]
            pi, po = m["in"] / 1e6, m["out"] / 1e6
            rd = m.get("cache_read_mult", mult["cache_read"])
            w = r["c5m"] + r["c1h"]
            real += c(r)
            gap = 1e9 if prev is None else (
                datetime.fromisoformat(r["ts"]) - datetime.fromisoformat(prev)).total_seconds()
            base = r["in"] * pi + w * pi * mult["cache_write_5m"] + r["out"] * po
            if gap <= 300:
                alt += base + r["read"] * pi * rd
            else:
                alt += base + r["read"] * pi * mult["cache_write_5m"]
                miss_calls += 1
                miss_tok += r["read"]
            prev = r["ts"]
    print("\nLEVER 1 - IS THE 1-HOUR TTL RIGHT? (simulated 5m TTL, expiry on >300s gap)")
    print("  measured, 1h TTL   %s" % money(real))
    print("  simulated, 5m TTL  %s" % money(alt))
    print("  verdict            %s %s on 5m  - %d calls (%.1f%%) would have gone cold, "
          "re-writing %s tokens at 12.5x a read"
          % ("SAVES" if alt < real else "COSTS", money(abs(real - alt)),
             miss_calls, 100 * miss_calls / max(len(priced), 1), num(miss_tok)))

    # 2. The context tax. Cost per call rises with turn index because every turn
    #    re-reads the whole conversation. Priced against the cheapest band.
    bands = [(10, "turns 1-10"), (25, "turns 11-25"), (50, "turns 26-50"),
             (100, "turns 51-100"), (200, "turns 101-200"), (10 ** 9, "turns 200+")]
    buck = defaultdict(lambda: [0, 0, 0.0])
    for v in by.values():
        for i, r in enumerate(v, 1):
            k = next(j for j, (hi, _) in enumerate(bands) if i <= hi)
            b = buck[k]
            b[0] += 1
            b[1] += r["read"]
            b[2] += c(r)
    table("LEVER 2 - THE CONTEXT TAX (cost per call by turn index in its session)",
          ["BAND", "CALLS", "READ/CALL", "$/CALL"],
          [[bands[k][1], num(buck[k][0]), num(buck[k][1] / buck[k][0]),
            "$%.4f" % (buck[k][2] / buck[k][0])] for k in sorted(buck)])
    cheap = min((v[2] / v[0], k) for k, v in buck.items())
    tax = sum(v[2] - v[0] * cheap[0] for k, v in buck.items() if k > cheap[1])
    print("  context tax        %s (%.1f%% of the bill) - what calls after the cheapest band"
          % (money(tax), 100 * tax / max(total, 1e-9)))
    print("                     (%s/call) cost above that rate, for the same unit of work."
          % ("$%.4f" % cheap[0]))
    sl = sorted(((len(v), sum(c(r) for r in v)) for v in by.values()), key=lambda t: -t[1])
    tot_s = sum(x for _, x in sl) or 1
    for thr in (50, 100, 200):
        sub = [(n, x) for n, x in sl if n > thr]
        print("  sessions >%3d calls: %4d of %4d (%.1f%%) carry %s (%.1f%% of spend)"
              % (thr, len(sub), len(sl), 100 * len(sub) / max(len(sl), 1),
                 money(sum(x for _, x in sub)), 100 * sum(x for _, x in sub) / tot_s))

    # 3. The standing preamble - system prompt + CLAUDE.md + memory + tool defs.
    #    Measured, not estimated: it is the first cache write of each session.
    #    Priced per 1k tokens so a file's size converts straight into dollars.
    firsts = [v[0] for v in by.values() if v]
    fw = sorted(r["c5m"] + r["c1h"] for r in firsts if (r["c5m"] + r["c1h"]) > 0)
    if fw:
        q = lambda p: fw[int(len(fw) * p / 100)]
        print("\nLEVER 3 - THE STANDING PREAMBLE (measured from each session's first cache write)")
        print("  size               p25 %s | median %s | p75 %s | p95 %s tokens"
              % (num(q(25)), num(q(50)), num(q(75)), num(q(95))))
        # Per 1k tokens of preamble: written once per session at the 1h rate, then
        # read on every later call in that session.
        w_rate = sum(models[r["model"]]["in"] / 1e6 * mult["cache_write_1h"] for r in firsts)
        r_rate = sum(models[r["model"]]["in"] / 1e6
                     * models[r["model"]].get("cache_read_mult", mult["cache_read"])
                     for v in by.values() for r in v[1:])
        per_1k = (w_rate + r_rate) * 1000
        print("  price of size      %s per 1,000 tokens of standing prompt over this window"
              % money(per_1k))
        print("                     (%s/day) - every KB of CLAUDE.md and memory rides in "
              "EVERY call" % money(per_1k / max(len({r['day'] for r in rows}), 1)))
        cold = sum(c(r) for r in firsts)
        print("  cold-start floor   %s (%.1f%% of the bill) is the FIRST call of each session"
              % (money(cold), 100 * cold / max(total, 1e-9)))

    # 4. What tuning effort can possibly win. Effort moves thinking tokens; thinking
    #    tokens are billed at the output rate. That product is the whole prize.
    tk = sum(models[r["model"]]["out"] / 1e6 * r["think"] for r in priced)
    print("\nLEVER 4 - WHAT EFFORT CAN WIN")
    print("  thinking tokens cost %s (%.1f%% of the bill). Effort moves thinking; it does"
          % (money(tk), 100 * tk / max(total, 1e-9)))
    print("  not move the re-sent context that is most of the bill. Dropping every call to")
    print("  the lowest effort cannot recover more than that figure, and would cost quality.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--calls", default=CALLS)
    ap.add_argument("--since", default=None)
    ap.add_argument("--project", default=None, help="substring filter on project dir")
    ap.add_argument("--reprice", default=None, help="ceiling-only counterfactual model id")
    a = ap.parse_args()

    models, mult, praw = load_prices()
    if not os.path.exists(a.calls):
        sys.exit("analyze: no %s - run extract.py first" % a.calls)

    rows = []
    for line in open(a.calls, encoding="utf-8"):
        r = json.loads(line)
        if a.since and (r["day"] or "") < a.since:
            continue
        if a.project and a.project not in (r["project"] or ""):
            continue
        rows.append(r)
    if not rows:
        sys.exit("analyze: no rows after filters")

    total = 0.0
    comp = defaultdict(float)
    unpriced_calls, unpriced_tok = 0, 0
    by_model, by_effort, by_proj, by_day, by_sess = (
        defaultdict(lambda: defaultdict(float)) for _ in range(5))
    by_me = defaultdict(lambda: defaultdict(float))   # (model, effort)
    by_entry = defaultdict(lambda: defaultdict(float))
    side = defaultdict(lambda: defaultdict(float))

    for r in rows:
        c, priced = cost_of(r, models, mult)
        total += c
        for k, v in components(r, models, mult).items():
            comp[k] += v
        prompt = r["in"] + r["c5m"] + r["c1h"] + r["read"]
        if not priced:
            unpriced_calls += 1
            unpriced_tok += prompt + r["out"]

        for bucket, key in ((by_model, r["model"]), (by_effort, r["effort"]),
                            (by_proj, r["project"]), (by_day, r["day"]),
                            (by_sess, r["session"]),
                            (by_me, (r["model"], r["effort"])),
                            (by_entry, r["entrypoint"]),
                            (side, "subagent" if r["sidechain"] else "main")):
            b = bucket[key]
            b["cost"] += c
            b["calls"] += 1
            b["out"] += r["out"]
            b["think"] += r["think"]
            b["read"] += r["read"]
            b["write"] += r["c5m"] + r["c1h"]
            b["c1h"] += r["c1h"]
            b["in"] += r["in"]
            b["prompt"] += prompt

    days = len({r["day"] for r in rows})
    tot_read = sum(r["read"] for r in rows)
    tot_5m = sum(r["c5m"] for r in rows)
    tot_1h = sum(r["c1h"] for r in rows)
    tot_write = tot_5m + tot_1h
    tot_in = sum(r["in"] for r in rows)
    tot_out = sum(r["out"] for r in rows)
    tot_think = sum(r["think"] for r in rows)

    print("=" * 78)
    print("TOKENLAB - measured Claude spend, %s .. %s (%d ET days)"
          % (rows[0]["day"], rows[-1]["day"], days))
    print("prices as of %s (%s)" % (praw["as_of"], praw["source"]))
    print("=" * 78)
    print("api calls          %s" % num(len(rows)))
    print("total cost         %s   (%s/day avg)" % (money(total), money(total / max(days, 1))))
    print("prompt tokens      %s   (uncached %s / cache-write %s / cache-read %s)"
          % (num(tot_in + tot_write + tot_read), num(tot_in), num(tot_write), num(tot_read)))
    print("output tokens      %s   (of which thinking %s, %.0f%%)"
          % (num(tot_out), num(tot_think), 100 * tot_think / max(tot_out, 1)))
    if unpriced_calls:
        print("unpriced calls     %s calls / %s tokens - third-party or synthetic, "
              "NOT $0 Anthropic work" % (num(unpriced_calls), num(unpriced_tok)))

    table("WHERE THE MONEY GOES (cost by billed component)",
          ["COMPONENT", "COST", "%", "TOKENS"],
          [[label, money(comp[key]), "%.1f%%" % (100 * comp[key] / max(total, 1e-9)), num(tok)]
           for label, key, tok in (("uncached input", "in", tot_in),
                                   ("cache write 5m", "c5m", tot_5m),
                                   ("cache write 1h", "c1h", tot_1h),
                                   ("cache read", "read", tot_read),
                                   ("output", "out", tot_out))])

    def agg_table(title, bucket, keyfmt=str, sort_cost=True, limit=None):
        items = list(bucket.items())
        items.sort(key=(lambda kv: -kv[1]["cost"]) if sort_cost
                   else (lambda kv: EFFORT_ORDER.index(kv[0]) if kv[0] in EFFORT_ORDER else 99))
        if limit:
            items = items[:limit]
        table(title,
              ["KEY", "CALLS", "COST", "%", "$/CALL", "OUT/CALL", "THINK/CALL",
               "READ/CALL", "CACHE-HIT"],
              [[keyfmt(k), num(v["calls"]), money(v["cost"]),
                "%.1f%%" % (100 * v["cost"] / max(total, 1e-9)),
                "$%.4f" % (v["cost"] / v["calls"]),
                num(v["out"] / v["calls"]), num(v["think"] / v["calls"]),
                num(v["read"] / v["calls"]),
                "%.0f%%" % (100 * v["read"] / max(v["prompt"], 1))]
               for k, v in items])

    agg_table("BY ENTRYPOINT (cli = Kenneth at the keyboard; sdk-cli = headless fleet)",
              by_entry, keyfmt=lambda k: k or "(none)")
    agg_table("BY MODEL", by_model)
    agg_table("BY EFFORT LEVEL", by_effort, keyfmt=lambda k: k or "(none)", sort_cost=False)
    agg_table("BY MODEL x EFFORT", by_me, keyfmt=lambda k: "%s / %s" % (k[0], k[1] or "(none)"))
    agg_table("BY PROJECT (working dir)", by_proj)
    agg_table("MAIN THREAD vs SUBAGENT", side)
    agg_table("TOP 12 SESSIONS BY COST", by_sess, keyfmt=lambda k: (k or "?")[:36], limit=12)

    # --- cache economics -----------------------------------------------------
    print("\nCACHE ECONOMICS")
    print("-" * 15)
    hit = 100 * tot_read / max(tot_in + tot_write + tot_read, 1)
    print("cache hit rate            %.1f%% of prompt tokens served from cache" % hit)
    print("read:write ratio          %.1f : 1  (a write needs >=2 reads at 5m, "
          ">=3 at 1h to pay off)" % (tot_read / max(tot_write, 1)))
    print("1h-TTL share of writes    %.1f%%  (%s tokens at the 2.0x premium)"
          % (100 * tot_1h / max(tot_write, 1), num(tot_1h)))
    # A 1h write costs 2.0x input; the same bytes at 5m cost 1.25x. The delta is
    # the standing premium paid for surviving gaps longer than 5 minutes.
    prem = 0.0
    for r in rows:
        m = models.get(r["model"])
        if m and r["c1h"]:
            prem += r["c1h"] * (m["in"] / 1e6) * (mult["cache_write_1h"] - mult["cache_write_5m"])
    print("1h premium paid           %s  (%.1f%% of total) - what the 1h TTL cost over 5m"
          % (money(prem), 100 * prem / max(total, 1e-9)))

    levers(rows, models, mult, total)

    # --- daily burn ----------------------------------------------------------
    dl = sorted(by_day.items())
    table("DAILY BURN (last 14 ET days)", ["DAY", "CALLS", "COST", "OUT", "READ"],
          [[d, num(v["calls"]), money(v["cost"]), num(v["out"]), num(v["read"])]
           for d, v in dl[-14:]])
    costs = sorted(v["cost"] for _, v in dl)
    med = costs[len(costs) // 2]
    print("\nmedian day %s / worst day %s / mean %s"
          % (money(med), money(costs[-1]), money(total / max(days, 1))))

    # --- counterfactual ------------------------------------------------------
    if a.reprice:
        if a.reprice not in models:
            sys.exit("analyze: unknown reprice model %s" % a.reprice)
        alt = sum(cost_of(r, models, mult, override=a.reprice)[0]
                  for r in rows if r["model"] in models)
        base = sum(cost_of(r, models, mult)[0] for r in rows if r["model"] in models)
        print("\nCEILING-ONLY COUNTERFACTUAL: every priced call re-billed at %s" % a.reprice)
        print("  measured %s -> %s   (ceiling on saving: %s, %.0f%%)"
              % (money(base), money(alt), money(base - alt),
                 100 * (base - alt) / max(base, 1e-9)))
        print("  NOT a forecast. Same token counts assumed; a weaker model usually")
        print("  needs more turns, and cost per COMPLETED TASK is what decides a route.")


if __name__ == "__main__":
    main()
