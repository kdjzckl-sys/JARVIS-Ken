"""Smoke + invariant tests. No network: runs against the cached artifacts.

These are the assertions that would actually catch a regression worth catching --
a leak, a mislabelled decision, a broken ordering constraint -- not coverage
theatre.

    python test_fomc.py
"""
import json
import sys
from pathlib import Path

import calendar_fed
import dataset
import features
import fred
import futures
import matrix as mx
import model as M

HERE = Path(__file__).resolve().parent
FAIL = []


def check(name, cond, detail=""):
    print(("  PASS  " if cond else "  FAIL  ") + name + (("  -- " + detail) if detail and not cond else ""))
    if not cond:
        FAIL.append(name)


def main():
    print("\ncalendar")
    cal = calendar_fed.load()
    check("calendar non-empty", len(cal) > 300, "%d" % len(cal))
    sched = [m for m in cal if m["scheduled"]]
    years = {}
    for m in sched:
        years[m["date"][:4]] = years.get(m["date"][:4], 0) + 1
    # The FOMC has met eight times a year since 1981. 2020 is the documented
    # exception (the March 17-18 meeting was cancelled mid-crisis).
    odd = {y: n for y, n in years.items() if n != 8 and "1990" < y < "2027" and y != "2020"}
    check("8 scheduled meetings a year", len(odd) <= 1, str(odd))
    check("future meetings on the calendar", calendar_fed.next_meeting() is not None)

    print("\ndecisions")
    dec = dataset.load()
    check("decisions labelled", len(dec) > 300, "%d" % len(dec))
    check("every delta is a 25bp multiple",
          all(abs(round(r["delta_bp"] / 25) * 25 - r["delta_bp"]) < 0.6 for r in dec))
    check("labels agree with deltas",
          all(r["label"] == dataset.bucket(r["delta_bp"]) for r in dec))
    by_date = {r["date"]: r for r in dec}
    # Four decisions anyone on a desk would know. If the derivation from the
    # target series ever breaks, one of these moves first.
    known = {
        "2020-03-15": -100.0,   # emergency cut to the ZLB
        "2022-06-15": +75.0,    # the first 75 of the 2022 cycle
        "2008-12-16": -75.0,    # cut to 0-0.25, the range begins
        "1994-11-15": +75.0,    # the 1994 shock
    }
    for d, bp in known.items():
        r = by_date.get(d)
        check("known decision %s = %+gbp" % (d, bp),
              r is not None and abs(r["delta_bp"] - bp) < 0.6,
              "got %s" % (r["delta_bp"] if r else "missing"))

    print("\npoint-in-time discipline")
    data = features.load_series()
    # The one that matters: nothing visible at a date may have been published
    # after it. This is the leak the whole design exists to prevent.
    leaks = 0
    for sid, obs in data.items():
        for when in ("1995-06-01", "2008-09-15", "2019-01-01", "2024-06-01"):
            for o in fred.as_of(obs, when):
                if o.pub > when or o.date > when:
                    leaks += 1
                    break
    check("no observation visible before it existed", leaks == 0, "%d leaks" % leaks)
    # NROU carries CBO projections dated years ahead; it is the series that
    # breaks if the date half of the gate is ever dropped.
    nrou = fred.latest_as_of(data["NROU"], "2000-01-01")
    check("projection series cannot leak forward",
          nrou is not None and nrou.date <= "2000-01-01",
          str(nrou))

    print("\nmarket-implied policy expectations (futures.py)")
    # This block runs whether or not the opt-in feature is switched on: the seam
    # has to stay honest while the columns are off, or turning them on later
    # would be turning on something nothing has tested.
    fpanels, fmeta = futures.load()
    check("real futures source loads",
          fmeta["n_real"] > 100 and fmeta["real_from"] is not None,
          str(fmeta.get("n_real")))
    # Same rule as every FRED series: a settlement can never be visible on or
    # before the day it was computed from.
    fleaks = [k for k, panel in fpanels.items()
              if any(o.pub <= o.date for o in panel if o.date >= fmeta["real_from"])]
    check("real futures values are stamped after their settlement date",
          not fleaks, ",".join(fleaks))
    keys = fpanels["exp_move_bp"].keys
    check("panel index is monotone across the splice",
          all(keys[i] <= keys[i + 1] for i in range(len(keys) - 1)))
    # Before the real record exists the spliced column must be the proxy, and
    # the probability columns must be absent rather than invented from it.
    pre = "2015-06-01"
    pc, ph = futures.move_probability(pre)
    check("no probability is fabricated before the real record",
          pc is None and ph is None, "%s / %s" % (pc, ph))
    check("splice falls back to the proxy before %s" % fmeta["real_from"],
          futures.source_at(pre) == "proxy"
          and futures.expected_move_bp(pre) is not None)
    check("splice uses real data after %s" % fmeta["real_to"],
          futures.source_at(fmeta["real_to"]) == "mpt")
    # A meeting must never see the tracker row that carries its own decision.
    last_visible = fred.latest_as_of(fpanels["p_cut"], fmeta["real_to"])
    check("a day's own row is invisible at that day's feature cutoff",
          last_visible is not None and last_visible.date < fmeta["real_to"],
          str(last_visible))
    check("futures columns match the flag",
          all((c in features.COLUMNS) == features.FUTURES
              for c in features.FUTURES_COLUMNS),
          "FUTURES=%s" % features.FUTURES)

    print("\nmatrix")
    m = mx.load()
    check("one row per decision", len(m["rows"]) == len(dec))
    check("column count matches features", len(m["columns"]) == len(features.COLUMNS))
    check("every row is the right width",
          all(len(r["x"]) == len(m["columns"]) for r in m["rows"]))
    dense = [c for j, c in enumerate(m["columns"])
             if sum(1 for r in m["rows"] if r["x"][j] is not None) / len(m["rows"]) >= 0.85]
    check("at least 45 dense columns", len(dense) >= 45, "%d" % len(dense))

    print("\nmodel")
    mdl = M.OrderedLogit(3, l2=1.0)
    th = mdl.thetas()
    check("cutpoints strictly increasing", all(th[i] < th[i + 1] for i in range(len(th) - 1)))
    p = mdl.proba([0.0, 0.0, 0.0])
    check("probabilities sum to 1", abs(sum(p) - 1) < 1e-9)
    # A separable toy problem: one feature, latent ordering preserved.
    X = [[-2.0]] * 30 + [[0.0]] * 30 + [[2.0]] * 30
    y = [-1] * 30 + [0] * 30 + [1] * 30
    mdl = M.OrderedLogit(1, l2=0.01).fit(X, y, epochs=400)
    lo, mid, hi = mdl.proba([-2.0]), mdl.proba([0.0]), mdl.proba([2.0])
    check("learns the ordering",
          lo[1] > lo[3] and hi[3] > hi[1] and mid[2] > mid[0],
          "lo=%s hi=%s" % ([round(v, 2) for v in lo], [round(v, 2) for v in hi]))
    check("expected_bp signs correctly",
          M.expected_bp(hi) > 0 > M.expected_bp(lo))

    print("\ntrained artifact")
    # predict.CURRENT tracks the feature-set flag, so a --futures run checks its
    # own model file instead of failing against the default one.
    import predict
    if predict.CURRENT.exists():
        tm, sc, meta = M.load(predict.CURRENT)
        check("saved column order matches features",
              meta["columns"] == features.COLUMNS)
        check("scaler width matches", sc.n == len(features.COLUMNS))
        check("coefficients finite", all(abs(b) < 1e6 for b in tm.beta))
    else:
        print("  SKIP  no trained model at %s (run: python cli.py train)" % predict.CURRENT.name)

    print("\n%s" % ("ALL PASS" if not FAIL else "FAILED: " + ", ".join(FAIL)))
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
