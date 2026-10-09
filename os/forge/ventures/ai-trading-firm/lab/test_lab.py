"""Lab tests. Run from lab/:  python -m unittest -v

Offline only: uses lab/.cache if it is complete, otherwise a small synthetic fixture.
(a) lookahead (truncation) test for every strategy, plus a canary proving it catches a leak
(b) engine cost / cash / leverage / short arithmetic by hand
(c) metrics by hand (Sharpe, max drawdown)
(d) inverse-normal round trip
(e) ledger chain verify + tamper detection + idempotent signal append
v2: (a) for S1-U, BOOK-EW, S6; the S6 cycle-day hand example around 2019-07-31; the ledger's
    prereg record (accepted, tamper rejected) and the v2 `today` path (book_change, idempotent)
"""
import datetime as dt
import math
import os
import random
import shutil
import tempfile
import unittest

import data as D
import engine
import metrics as M
import paper
import strategies as S

SEED = int(os.environ.get("LAB_TEST_SEED", "20261009"))
TOL = 1e-12


def make_fixture_raw():
    """Deterministic synthetic inputs with the same shapes as the real ones."""
    rng = random.Random(7)
    start, end = dt.date(1999, 1, 4), dt.date(2008, 12, 31)
    days, x = [], start
    while x <= end:
        days.append(x)
        x += dt.timedelta(days=1)
    sessions = [d for d in days if D.is_scheduled_session(d)]
    first = {"SPY": 0, "EFA": 0, "EEM": 200, "IEF": 300, "TLT": 300, "GLD": 450, "DBC": 700, "UUP": 900}
    yahoo = {}
    for sym in D.SYMBOLS:
        p, rows = 100.0, []
        for k, d in enumerate(sessions):
            p *= math.exp(rng.gauss(0.0002, 0.011))
            if k >= first[sym]:
                rows.append((d, p))
        yahoo[sym] = rows
    weekdays = [d for d in days if d.weekday() < 5]
    fred, v = {}, {}
    for key, lvl, step in (("DTB3", 3.0, 0.02), ("DGS10", 5.0, 0.05), ("T10Y3M", 0.8, 0.06)):
        cur, rows = lvl, []
        for d in weekdays:
            cur += rng.gauss(0, step)
            if key == "DTB3":
                cur = max(cur, 0.0)
            if rng.random() > 0.03:          # occasional '.' style gap
                rows.append((d, round(cur, 2)))
        fred[key] = rows
    cur, rows = 100.0, []
    for d in days:
        cur = max(5.0, cur * math.exp(rng.gauss(0, 0.25)) * 0.98 + 2.0)
        rows.append((d, cur))
    fred["USEPUINDXD"] = rows
    cur, dnsi = 0.0, []
    for d in days:
        cur = 0.98 * cur + rng.gauss(0, 0.02)
        dnsi.append((d, cur))
    wednesdays = [d for d in sessions if d.weekday() == 2]
    fomc = [d for k, d in enumerate(wednesdays) if k % 6 == 3]
    return {"yahoo": yahoo, "fred": fred, "dnsi": dnsi, "fomc": fomc}


def load_data():
    if D.cache_complete() and not os.environ.get("LAB_TEST_FIXTURE"):
        try:
            return D.load(offline=True), "cache"
        except Exception as e:  # e.g. FOMC file not on this box
            print("cache present but unusable (%s); using fixture" % e)
    return D.Data(make_fixture_raw(), info={"fixture": True}), "fixture"


DATA, SOURCE = load_data()
engine.add_synthetic_bond(DATA)


def first_mismatch(Wf, Wt, upto):
    """First row <= upto where two Weights disagree (target or rebalance flag), else None."""
    for j in range(upto + 1):
        a, b = Wf.w[j], Wt.w[j]
        if (a is None) != (b is None):
            return j
        if a is not None:
            keys = set(a) | set(b)
            if any(abs(a.get(k, 0.0) - b.get(k, 0.0)) > TOL for k in keys):
                return j
        if Wf.rebal[j] != Wt.rebal[j]:
            return j
    return None


class TestLookahead(unittest.TestCase):
    """(a) Truncate every input at a date; weights on/before it must not move."""

    @classmethod
    def setUpClass(cls):
        cls.names = S.PRIMARY + ["S3-long", "S4-long"]
        cls.full, _ = S.build(DATA, which=cls.names)
        cls.full_lag, _ = S.build(DATA, lag=1, which=S.PRIMARY)
        print("\n[lookahead] data source: %s, %d sessions %s..%s, seed %d"
              % (SOURCE, DATA.n, DATA.dates[0], DATA.dates[-1], SEED))

    def _check(self, name, full_W, lag, cuts):
        for i in cuts:
            cut = DATA.dates[i]
            td = DATA.truncate(cut)
            self.assertEqual(td.n, i + 1, "truncated calendar must be the exact prefix")
            self.assertEqual(td.dates, DATA.dates[:i + 1])
            engine.add_synthetic_bond(td)
            tW, _ = S.build(td, lag=lag, which=[name])
            bad = first_mismatch(full_W, tW[name], i)
            self.assertIsNone(bad, "%s (lag %d) truncated at %s differs at %s: full=%r trunc=%r"
                              % (name, lag, cut, DATA.dates[bad] if bad is not None else None,
                                 full_W.w[bad] if bad is not None else None,
                                 tW[name].w[bad] if bad is not None else None))

    def _cuts(self, W, rng, k=3):
        lo, hi = W.start + 260, DATA.n - 2
        self.assertLess(lo, hi, "%s has too little history for the test" % W.name)
        cuts = rng.sample(range(lo, hi), k)
        # plus the strategy's last rebalance row before a random point (month/week-end, FOMC eve)
        p = rng.randrange(lo, hi)
        reb = [j for j in range(lo, p + 1) if W.rebal[j] and W.w[j] != W.w[j - 1]]
        if reb:
            cuts.append(reb[-1])
        return sorted(set(cuts))

    def test_every_strategy_three_random_dates(self):
        rng = random.Random(SEED)
        for name in self.names:
            W = self.full[name]
            cuts = self._cuts(W, rng)
            print("[lookahead] %-7s cuts %s" % (name, ", ".join(str(DATA.dates[c]) for c in cuts)))
            self._check(name, W, 0, cuts)

    def test_lag_plus_one_variants(self):
        rng = random.Random(SEED + 1)
        for name in S.PRIMARY:
            W = self.full_lag[name]
            self._check(name, W, 1, self._cuts(W, rng, k=1))

    def test_canary_detects_a_leak(self):
        """A strategy that peeks at tomorrow's return must fail the same check."""
        def leaky(data):
            W = S.Weights("LEAK", data.n, cap=1.0)
            r = data.ret["SPY"]
            for i in range(1, data.n):
                nxt = r[i + 1] if i + 1 < data.n else None
                W.set(i, {"SPY": 1.0} if (nxt is not None and nxt > 0) else {}, True)
            return W
        full = leaky(DATA)
        i = DATA.n // 2
        bad = first_mismatch(full, leaky(DATA.truncate(DATA.dates[i])), i)
        self.assertIsNotNone(bad, "the truncation check failed to catch a deliberate leak")


class TestLookaheadV2(unittest.TestCase):
    """(a) for the v2 trials S1-U, BOOK-EW, S6: same truncation check, same canary-backed helper."""

    _check = TestLookahead._check
    _cuts = TestLookahead._cuts

    @classmethod
    def setUpClass(cls):
        cls.full, _ = S.build(DATA, which=S.V2_NEW)
        cls.full_lag, _ = S.build(DATA, lag=1, which=S.V2_NEW)

    def test_v2_three_random_dates(self):
        rng = random.Random(SEED + 2)
        for name in S.V2_NEW:
            W = self.full[name]
            cuts = self._cuts(W, rng)
            print("[lookahead] %-7s cuts %s" % (name, ", ".join(str(DATA.dates[c]) for c in cuts)))
            self._check(name, W, 0, cuts)

    def test_v2_lag_plus_one(self):
        rng = random.Random(SEED + 3)
        for name in S.V2_NEW:
            W = self.full_lag[name]
            self._check(name, W, 1, self._cuts(W, rng, k=1))

    def test_s6_cut_on_the_closes_before_a_meeting(self):
        """Cut at the day -2 and day -1 closes of a random in-sample meeting: those weights depend on
        knowing the NEXT meeting, which only the advance-published calendar may supply."""
        rng = random.Random(SEED + 4)
        W = self.full["S6"]
        lo = DATA.dates[W.start + 260]
        meetings = [m for m in DATA.fomc if lo < m < DATA.dates[-3] and m in DATA.idx]
        m = rng.choice(meetings)
        j = DATA.idx[m]
        cuts = [j - 2, j - 1, j]
        self.assertEqual(S.fomc_cycle_day(DATA, j - 2)[0], -1)
        self.assertEqual(S.fomc_cycle_day(DATA, j - 1)[0], 0)
        print("[lookahead] S6      meeting %s, cuts %s" % (m, ", ".join(str(DATA.dates[c]) for c in cuts)))
        self._check("S6", W, 0, cuts)


def make_s6_fixture():
    """Sessions 2019-05-01..2019-10-31 by the NYSE rules, five real 2019 scheduled announcements."""
    days, x = [], dt.date(2019, 5, 1)
    while x <= dt.date(2019, 10, 31):
        days.append(x)
        x += dt.timedelta(days=1)
    sessions = [d for d in days if D.is_scheduled_session(d)]
    rng = random.Random(11)
    p, spy = 280.0, []
    for d in sessions:
        p *= math.exp(rng.gauss(0.0003, 0.01))
        spy.append((d, p))
    fomc = [dt.date(2019, 5, 1), dt.date(2019, 6, 19), dt.date(2019, 7, 31), dt.date(2019, 9, 18),
            dt.date(2019, 10, 30)]
    raw = {"yahoo": {"SPY": spy}, "fred": {"DTB3": [(d, 2.0) for d in days if d.weekday() < 5]},
           "dnsi": [], "fomc": fomc}
    return D.Data(raw, info={"fixture": "s6"})


class TestS6DayMapping(unittest.TestCase):
    """The S6 cycle-day map around the 2019-07-31 announcement, counted by hand.

    Scheduled announcements 2019-06-19, 2019-07-31, 2019-09-18. NYSE closed Mon 2019-09-02 (Labor Day).
    A return day d is the session whose close-to-close return the weight set at the prior close earns.

      return day   d    week          return day   d    week
      Thu 07-25   25    3 (cash)      Tue 08-20   14    3 (cash)
      Fri 07-26   26    3 (cash)      ...08-26    18    3 (cash)
      Mon 07-29   27    3 (cash)      Tue 08-27   19    4  LONG
      Tue 07-30   -1    0  LONG       Wed 08-28   20    4  LONG
      Wed 07-31    0    0  LONG       Thu 08-29   21    4  LONG
      Thu 08-01    1    0  LONG       Fri 08-30   22    4  LONG
      Fri 08-02    2    0  LONG       Tue 09-03   23    4  LONG  (09-02 closed)
      Mon 08-05    3    0  LONG       Wed 09-04   24    5 (cash)
      Tue 08-06    4    1 (cash)      ...09-10    28    5 (cash)
      ...08-12     8    1 (cash)      Wed 09-11   29    6  LONG
      Tue 08-13    9    2  LONG       Thu 09-12   30    6  LONG
      Wed 08-14   10    2  LONG       Fri 09-13   31    6  LONG
      Thu 08-15   11    2  LONG       Mon 09-16   32    6  LONG
      Fri 08-16   12    2  LONG       Tue 09-17   -1    0 of 09-18, LONG (day -1 takes precedence)
      Mon 08-19   13    2  LONG       Wed 09-18    0    0 of 09-18, LONG
    """
    WEEK0 = ["2019-07-30", "2019-07-31", "2019-08-01", "2019-08-02", "2019-08-05"]
    WEEK2 = ["2019-08-13", "2019-08-14", "2019-08-15", "2019-08-16", "2019-08-19"]
    WEEK4 = ["2019-08-27", "2019-08-28", "2019-08-29", "2019-08-30", "2019-09-03"]
    WEEK6 = ["2019-09-11", "2019-09-12", "2019-09-13", "2019-09-16", "2019-09-17"]
    HAND_D = {"2019-07-29": 27, "2019-07-30": -1, "2019-07-31": 0, "2019-08-05": 3, "2019-08-06": 4,
              "2019-08-12": 8, "2019-08-13": 9, "2019-08-19": 13, "2019-08-20": 14, "2019-08-26": 18,
              "2019-08-27": 19, "2019-09-03": 23, "2019-09-04": 24, "2019-09-11": 29, "2019-09-16": 32,
              "2019-09-17": -1, "2019-09-18": 0}

    def _check_data(self, data):
        W = S.s6(data)
        lo, hi = dt.date(2019, 7, 25), dt.date(2019, 9, 18)
        rows = [i for i in range(data.n - 1) if lo <= data.dates[i + 1] <= hi]
        long_days = {data.dates[i + 1].isoformat() for i in rows if (W.w[i] or {}).get("SPY") == 1.0}
        want = set(self.WEEK0 + self.WEEK2 + self.WEEK4 + self.WEEK6 + ["2019-09-18"])
        self.assertEqual(sorted(long_days), sorted(want))
        got_d = {data.dates[i + 1].isoformat(): S.fomc_cycle_day(data, i)[0] for i in rows}
        for day, d in self.HAND_D.items():
            self.assertEqual(got_d[day], d, "cycle day of %s" % day)
        self.assertEqual(S.fomc_cycle_day(data, data.idx[dt.date(2019, 7, 29)])[1], dt.date(2019, 7, 31))
        self.assertEqual(S.fomc_cycle_day(data, data.idx[dt.date(2019, 8, 12)])[1], dt.date(2019, 7, 31))

    def test_hand_example_on_fixture(self):
        self._check_data(make_s6_fixture())

    def test_hand_example_on_real_calendar(self):
        if SOURCE != "cache" or dt.date(2019, 7, 31) not in DATA.fomc:
            self.skipTest("needs the real SPY + FOMC calendars")
        self._check_data(DATA)

    def test_no_anchor_is_cash_and_d_over_33_is_cash(self):
        data = make_s6_fixture()
        data.fomc = [dt.date(2019, 7, 31)]          # no earlier meeting, no later one
        W = S.s6(data)
        i = data.idx[dt.date(2019, 7, 26)]           # next session 07-29 = day -2: no anchor
        self.assertEqual(S.fomc_cycle_day(data, i), (None, None))
        self.assertEqual(W.w[i], {})
        k = data.idx[dt.date(2019, 9, 19)]           # next session 09-20: d = 36 > 33, nothing ahead
        self.assertEqual(S.fomc_cycle_day(data, k)[0], 36)
        self.assertEqual(W.w[k], {})


class FakeData:
    def __init__(self, rets, cash):
        self.n = len(cash)
        self.dates = [dt.date(2020, 1, 1) + dt.timedelta(days=k) for k in range(self.n)]
        self.ret = rets
        self.cash = cash


class TestCostMath(unittest.TestCase):
    """(b) Engine arithmetic against hand calculations."""

    def test_drift_and_costs(self):
        # A: +10%, -5%, 0. Cash 0. Buy 1.0 at d0 (10 bps), hold, cut to 0.5 at d2.
        fd = FakeData({"A": [None, 0.10, -0.05, 0.0]}, [0.0] * 4)
        W = S.Weights("t", 4, cap=2.0)
        W.set(0, {"A": 1.0}, True)
        W.set(1, {"A": 1.0}, False)
        W.set(2, {"A": 0.5}, True)
        W.set(3, {"A": 0.5}, False)
        r = engine.run(fd, W, cost_bps=10)
        self.assertAlmostEqual(r.turnover[0], 1.0, places=12)
        self.assertAlmostEqual(r.net[1], (1 - 0.001) * 1.10 - 1, places=12)   # 0.0989
        self.assertAlmostEqual(r.net[2], -0.05, places=12)
        self.assertAlmostEqual(r.turnover[2], 0.5, places=12)                  # drifted 1.0 -> 0.5
        self.assertAlmostEqual(r.net[3], (1 - 0.0005) * 1.0 - 1, places=12)   # -0.0005
        self.assertAlmostEqual(r.nav[3], 1.0989 * 0.95 * 0.9995, places=12)

    def test_leverage_cash_and_short(self):
        c = 0.0001
        fd = FakeData({"A": [None, 0.01], "B": [None, 0.02]}, [c, c])
        W = S.Weights("lev", 2, cap=2.0)
        W.set(0, {"A": 1.5}, True)
        r = engine.run(fd, W, cost_bps=5)
        rg = 1.5 * 0.01 - 0.5 * (c + 0.015 / 252)              # borrowed 0.5 pays DTB3 + 150bp
        self.assertAlmostEqual(r.net[1], (1 - 1.5 * 0.0005) * (1 + rg) - 1, places=14)
        self.assertAlmostEqual(r.excess[1], r.net[1] - c, places=14)

        W = S.Weights("ls", 2, cap=2.0)
        W.set(0, {"A": 0.8, "B": -0.5}, True)
        r = engine.run(fd, W, cost_bps=5)
        # own cash 1 - 0.8 = 0.2 earns c; short proceeds earn nothing; 0.5 pays 50bp borrow
        rg = 0.8 * 0.01 - 0.5 * 0.02 + 0.2 * c - 0.5 * 0.005 / 252
        self.assertAlmostEqual(r.net[1], (1 - 1.3 * 0.0005) * (1 + rg) - 1, places=14)

    def test_gross_cap_enforced(self):
        fd = FakeData({"A": [None, 0.0]}, [0.0, 0.0])
        W = S.Weights("cap", 2, cap=2.0)
        W.set(0, {"A": 3.0}, True)
        r = engine.run(fd, W, cost_bps=0)
        self.assertAlmostEqual(r.gross_held[1], 2.0, places=12)

    def test_synthetic_duration(self):
        # 10y par bond at 4%: D_mod = (1 - 1.02^-20)/0.04 = 8.1757...
        self.assertAlmostEqual(engine.dmod_par10(0.04), (1 - 1.02 ** -20) / 0.04, places=12)
        self.assertAlmostEqual(engine.dmod_par10(0.04), 8.175717, places=5)


class TestMetrics(unittest.TestCase):
    """(c) Sharpe and max drawdown by hand."""

    def test_sharpe_by_hand(self):
        x = [0.01, -0.02, 0.03, -0.01, 0.02]
        # mean 0.006; squared deviations sum to 0.00172; sample var 0.00043
        sd = math.sqrt(0.00172 / 4)
        inf = M.sharpe_inference(x)
        self.assertAlmostEqual(inf["sr_daily"], 0.006 / sd, places=12)
        self.assertAlmostEqual(inf["sharpe"], 0.006 / sd * math.sqrt(252), places=10)
        self.assertAlmostEqual(inf["sharpe"], 4.59325, places=4)

    def test_max_drawdown_by_hand(self):
        x = [0.01, -0.02, 0.03, -0.01, 0.02]
        navs = [1.0]
        for r in x:
            navs.append(navs[-1] * (1 + r))
        dates = [dt.date(2021, 1, 1) + dt.timedelta(days=k) for k in range(len(navs))]
        dd = M.drawdown(dates, navs)
        self.assertAlmostEqual(dd["max_dd"], -0.02, places=12)   # 1.01 -> 0.9898
        self.assertEqual(dd["max_dd_peak"], "2021-01-02")
        self.assertEqual(dd["max_dd_trough"], "2021-01-03")
        self.assertEqual(dd["max_dd_duration_days"], 2)            # peak 01-02, recovered 01-04

    def test_dsr_reduces_to_psr_at_zero_hurdle(self):
        rng = random.Random(1)
        x = [rng.gauss(0.0005, 0.01) for _ in range(2000)]
        inf = M.sharpe_inference(x)
        self.assertAlmostEqual(M.deflated_sharpe(inf, 0.0), inf["psr_vs_0"], places=12)
        self.assertLess(M.deflated_sharpe(inf, M.expected_max_sr(1e-4, 7)), inf["psr_vs_0"])


class TestNormal(unittest.TestCase):
    """(d) Inverse normal round trip."""

    def test_round_trip(self):
        for p in [1e-12, 1e-6, 0.001, 0.02425, 0.025, 0.1, 0.3, 0.5, 0.7, 0.9, 0.97575, 0.999, 1 - 1e-9]:
            x = M.norm_ppf(p)
            self.assertAlmostEqual(M.norm_cdf(x) / p, 1.0, places=9, msg="p=%r" % p)
        for x in [-6, -2.5, -1, 0, 0.3, 1.7, 4]:
            self.assertAlmostEqual(M.norm_ppf(M.norm_cdf(x)), x, places=8)

    def test_known_values(self):
        self.assertAlmostEqual(M.norm_ppf(0.975), 1.959963984540054, places=12)
        self.assertAlmostEqual(M.norm_ppf(0.5), 0.0, places=14)
        self.assertAlmostEqual(M.norm_cdf(1.959963984540054), 0.975, places=14)


class TestLedger(unittest.TestCase):
    """(e) Hash chain verify, tamper detection, idempotent append."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.ledger = os.path.join(self.tmp, "paper", "ledger.jsonl")
        self.prereg = os.path.join(self.tmp, "PREREGISTRATION.md")
        with open(self.prereg, "w", encoding="utf-8") as f:
            f.write("rules\n")
        paper.ensure_genesis(self.ledger, self.prereg)
        for k in range(3):
            paper.append(self.ledger, {"type": "signal", "strategy": "S%d" % k, "signal_date": "2026-10-08",
                                       "target": {"SPY": 0.5 + k / 10}})

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _lines(self):
        with open(self.ledger, "r", encoding="utf-8", newline="") as f:
            return f.read().split("\n")

    def _write(self, lines):
        with open(self.ledger, "w", encoding="utf-8", newline="") as f:
            f.write("\n".join(lines))

    def test_intact(self):
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 0)
        recs = paper.read_records(self.ledger)
        self.assertEqual(recs[0]["type"], "genesis")
        self.assertEqual(recs[0]["prereg_sha256"], paper.sha256_file(self.prereg))
        self.assertEqual(recs[0]["prev_sha256"], "0" * 64)
        self.assertEqual(len(recs), 4)

    def test_edit_detected(self):
        lines = self._lines()
        lines[2] = lines[2].replace("0.6", "0.9")
        self._write(lines)
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 1)

    def test_rehash_still_detected(self):
        """Editing a record and recomputing its own hash breaks the next line's back-link."""
        import json
        lines = self._lines()
        rec = json.loads(lines[1])
        rec["target"] = {"SPY": 9.0}
        rec.pop("sha256")
        rec["sha256"] = paper.sha256_text(paper.canonical(rec))
        lines[1] = paper.canonical(rec)
        self._write(lines)
        code, msgs = paper.verify(self.ledger, self.prereg)
        self.assertEqual(code, 1)
        self.assertTrue(any("line 3" in m for m in msgs))

    def test_delete_and_reorder_detected(self):
        lines = self._lines()
        self._write([lines[0], lines[2], lines[3], ""])
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 1)
        self._write([lines[0], lines[2], lines[1], lines[3], ""])
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 1)

    def test_crlf_checkout_still_verifies(self):
        lines = [ln for ln in self._lines() if ln]
        with open(self.ledger, "w", encoding="utf-8", newline="") as f:
            f.write("\r\n".join(lines) + "\r\n")
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 0)

    def test_prereg_change_flagged(self):
        with open(self.prereg, "a", encoding="utf-8") as f:
            f.write("edited after the clock started\n")
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 2)

    def test_refuses_to_extend_broken_chain(self):
        lines = self._lines()
        lines[3] = lines[3].replace("S2", "SX")
        self._write(lines)
        with self.assertRaises(RuntimeError):
            paper.append(self.ledger, {"type": "mark"})

    def test_today_is_idempotent(self):
        """run.py today twice for one signal date appends each (date, strategy) once."""
        import run
        old = (run.LEDGER, run.PREREG, run.PAPER, run.RESULTS, run.D.load)
        run.LEDGER, run.PREREG = self.ledger, self.prereg
        run.PAPER, run.RESULTS = os.path.dirname(self.ledger), os.path.join(self.tmp, "results")
        run.D.load = lambda **kw: DATA
        open(self.ledger, "w").close()   # fresh ledger: genesis comes from today
        try:
            class A:
                offline, refresh = True, False
            import contextlib, io
            with contextlib.redirect_stdout(io.StringIO()):
                run.cmd_today(A())
                run.cmd_today(A())
            recs = paper.read_records(self.ledger)
            sig = [r for r in recs if r["type"] == "signal"]
            self.assertEqual(recs[0]["type"], "genesis")
            self.assertEqual(len(sig), len(S.PRIMARY))
            self.assertEqual(len({(r["signal_date"], r["strategy"]) for r in sig}), len(S.PRIMARY))
            self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 0)
        finally:
            run.LEDGER, run.PREREG, run.PAPER, run.RESULTS, run.D.load = old


class TestLedgerV2(unittest.TestCase):
    """(e) v2: the prereg record is accepted, a tampered one is rejected, and `today` in v2 mode
    writes one prereg line, one book_change for a v1 GO-PAPER that drops out, and 10 strategies."""

    def setUp(self):
        import json
        self.json = json
        self.tmp = tempfile.mkdtemp()
        self.ledger = os.path.join(self.tmp, "paper", "ledger.jsonl")
        self.prereg = os.path.join(self.tmp, "PREREGISTRATION.md")
        self.prereg2 = os.path.join(self.tmp, "PREREGISTRATION-v2.md")
        with open(self.prereg, "w", encoding="utf-8") as f:
            f.write("rules\n")
        with open(self.prereg2, "w", encoding="utf-8") as f:
            f.write("rules v2\n")
        self.h1, self.h2 = paper.sha256_file(self.prereg), paper.sha256_file(self.prereg2)
        paper.ensure_genesis(self.ledger, self.prereg)
        paper.append(self.ledger, {"type": "signal", "strategy": "S1-LF", "signal_date": "2026-10-08",
                                   "target": {"SPY": 1.0}, "prereg_sha256": self.h1})

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _lines(self):
        with open(self.ledger, "r", encoding="utf-8", newline="") as f:
            return [ln for ln in f.read().split("\n") if ln]

    def _write(self, lines):
        with open(self.ledger, "w", encoding="utf-8", newline="") as f:
            f.write("\n".join(lines) + "\n")

    def _register_and_sign(self):
        p = paper.ensure_prereg(self.ledger, self.prereg2, extra={"cumulative_n_trials": 10})
        paper.append(self.ledger, {"type": "signal", "strategy": "S6", "signal_date": "2026-10-08",
                                   "target": {}, "prereg_sha256": self.h1, "prereg_v2_sha256": self.h2})
        return p

    def test_prereg_record_accepted(self):
        p = self._register_and_sign()
        self.assertEqual(p["type"], "prereg")
        self.assertEqual(p["prereg_sha256"], self.h2)
        self.assertIsNone(paper.ensure_prereg(self.ledger, self.prereg2))      # one per file
        code, msgs = paper.verify(self.ledger, self.prereg)
        self.assertEqual(code, 0, msgs)
        self.assertTrue(any("prereg record line 3: PREREGISTRATION-v2.md sha256 matches" in m for m in msgs), msgs)
        self.assertEqual(sum(1 for r in paper.read_records(self.ledger) if r["type"] == "prereg"), 1)

    def test_tampered_prereg_rejected(self):
        self._register_and_sign()
        lines = self._lines()
        self._write(lines[:2] + [lines[2].replace(self.h2, "f" * 64)] + lines[3:])
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 1)

    def test_tampered_and_rehashed_prereg_rejected(self):
        """Rewriting the prereg hash AND resealing the line still breaks the next line's back-link."""
        self._register_and_sign()
        lines = self._lines()
        rec = self.json.loads(lines[2])
        rec["prereg_sha256"] = "f" * 64
        rec.pop("sha256")
        rec["sha256"] = paper.sha256_text(paper.canonical(rec))
        self._write(lines[:2] + [paper.canonical(rec)] + lines[3:])
        code, msgs = paper.verify(self.ledger, self.prereg)
        self.assertEqual(code, 1)
        self.assertTrue(any("line 4" in m for m in msgs), msgs)

    def test_resealed_tail_prereg_caught_by_file_hash(self):
        """A resealed prereg record at the tail keeps the chain intact; its file hash still exposes it."""
        paper.ensure_prereg(self.ledger, self.prereg2)
        lines = self._lines()
        rec = self.json.loads(lines[-1])
        rec["prereg_sha256"] = "f" * 64
        rec.pop("sha256")
        rec["sha256"] = paper.sha256_text(paper.canonical(rec))
        self._write(lines[:-1] + [paper.canonical(rec)])
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 2)

    def test_v2_file_changed_or_missing(self):
        self._register_and_sign()
        with open(self.prereg2, "a", encoding="utf-8") as f:
            f.write("edited after the clock started\n")
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 2)
        os.remove(self.prereg2)
        self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 2)

    def test_v2_signal_before_prereg_rejected(self):
        paper.append(self.ledger, {"type": "signal", "strategy": "S6", "signal_date": "2026-10-08",
                                   "target": {}, "prereg_v2_sha256": self.h2})
        code, msgs = paper.verify(self.ledger, self.prereg)
        self.assertEqual(code, 1)
        self.assertTrue(any("referenced before" in m for m in msgs), msgs)
        with self.assertRaises(RuntimeError):
            paper.ensure_prereg(self.ledger, self.prereg2)              # refuses to extend a broken chain

    def test_second_prereg_for_same_file_rejected(self):
        paper.ensure_prereg(self.ledger, self.prereg2)
        lines = self._lines()
        dup = {"type": "prereg", "created_at_utc": "2026-10-09T00:00:00Z", "prereg_file": "PREREGISTRATION-v2.md",
               "prereg_sha256": self.h2}
        self._write(lines + [paper.seal(dup, lines[-1])])
        code, msgs = paper.verify(self.ledger, self.prereg)
        self.assertEqual(code, 1)
        self.assertTrue(any("second registration" in m for m in msgs), msgs)

    def test_today_v2_prereg_book_change_idempotent(self):
        """v1 today (7 lines, S1-LF in the book), then v2 registered: one prereg line BEFORE the v2 signal
        lines, one book_change (S1-LF exit, old and new DSR), 3 new strategies, all idempotent."""
        import contextlib, io, json
        import run
        os.remove(self.prereg2)                      # start in v1 mode
        open(self.ledger, "w").close()
        results = os.path.join(self.tmp, "results")
        os.makedirs(results)
        v1 = {"deflation": {"n_trials": 7}, "strategies": {
            k: {"verdict": {"label": "GO-PAPER" if k == "S1-LF" else "WATCH", "inputs": {}},
                "full": {"dsr": 0.9616 if k == "S1-LF" else 0.5}} for k in S.PRIMARY}}
        with open(os.path.join(results, "summary.json"), "w", encoding="utf-8") as f:
            json.dump(v1, f)
        old = (run.LEDGER, run.PREREG, run.PAPER, run.RESULTS, run.D.load)
        run.LEDGER, run.PREREG = self.ledger, self.prereg
        run.PAPER, run.RESULTS = os.path.dirname(self.ledger), results
        run.D.load = lambda **kw: DATA

        class A:
            offline, refresh = True, False
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                run.cmd_today(A())
            recs = paper.read_records(self.ledger)
            self.assertEqual([r["strategy"] for r in recs if r["type"] == "signal"], S.PRIMARY)
            self.assertTrue([r for r in recs if r.get("strategy") == "S1-LF"][0]["in_paper_book"])

            with open(self.prereg2, "w", encoding="utf-8") as f:      # v2 registered
                f.write("rules v2\n")
            gates = {"full_sample_dsr_gt_0.95": False, "post_publication_sharpe_gt_0.30": True,
                     "positive_at_10bps_full_and_post": True}
            v2 = {"meta": {"prereg_v2_sha256": self.h2}, "strategies": {
                k: {"verdict": {"label": "GO-PAPER" if k == "S6" else "WATCH", "gates": gates},
                    "full": {"dsr": 0.9301 if k == "S1-LF" else 0.6}} for k in S.ALL_V2}}
            with open(os.path.join(results, "summary-v2.json"), "w", encoding="utf-8") as f:
                json.dump(v2, f)
            with contextlib.redirect_stdout(io.StringIO()):
                run.cmd_today(A())
                run.cmd_today(A())                                       # idempotent
            recs = paper.read_records(self.ledger)
            types = [(r["type"], r.get("strategy")) for r in recs]
            pre = [n for n, r in enumerate(recs) if r["type"] == "prereg"]
            self.assertEqual(len(pre), 1)
            v2_lines = [n for n, r in enumerate(recs) if "prereg_v2_sha256" in r]
            self.assertTrue(v2_lines and min(v2_lines) > pre[0], types)
            bc = [r for r in recs if r["type"] == "book_change"]
            self.assertEqual(len(bc), 1, types)
            self.assertEqual((bc[0]["strategy"], bc[0]["action"]), ("S1-LF", "exit"))
            self.assertEqual((bc[0]["old"]["dsr"], bc[0]["new"]["dsr"]), (0.9616, 0.9301))
            self.assertEqual((bc[0]["old"]["n_trials"], bc[0]["new"]["n_trials"]), (7, 10))
            sig = [r for r in recs if r["type"] == "signal"]
            self.assertEqual([r["strategy"] for r in sig], S.PRIMARY + S.V2_NEW)
            self.assertEqual({r["strategy"] for r in sig if r["in_paper_book"]}, {"S1-LF", "S6"})
            self.assertTrue(all(r["prereg_v2_sha256"] == self.h2 for r in sig[7:]))
            self.assertEqual(paper.verify(self.ledger, self.prereg)[0], 0)
            snap = os.path.join(run.PAPER, "signals-%s-v2.json" % DATA.dates[-1].isoformat())
            with open(snap, "r", encoding="utf-8") as f:
                self.assertEqual(sorted(json.load(f)["strategies"]), sorted(S.ALL_V2))
        finally:
            run.LEDGER, run.PREREG, run.PAPER, run.RESULTS, run.D.load = old


class TestNewsCollector(unittest.TestCase):
    def test_failed_feed_is_logged_and_skipped(self):
        import contextlib, importlib.util, io
        spec = importlib.util.spec_from_file_location(
            "collect", os.path.join(os.path.dirname(os.path.abspath(__file__)), "news", "collect.py"))
        col = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(col)
        tmp = tempfile.mkdtemp()
        try:
            col.OUT = os.path.join(tmp, "headlines.jsonl")
            col.CACHE = os.path.join(tmp, "cache")
            col.FEEDS = [("dead", "http://127.0.0.1:9/nothing.xml")]
            err = io.StringIO()
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(col.main(), 0)
            self.assertIn("WARN feed dead failed", err.getvalue())
            self.assertFalse(os.path.exists(col.OUT) and os.path.getsize(col.OUT))
            items = col.parse(b"<rss><channel><item><title>t</title><link>http://x/1</link>"
                              b"<pubDate>Fri, 09 Oct 2026 14:00:00 GMT</pubDate></item></channel></rss>")
            self.assertEqual(items, [{"title": "t", "link": "http://x/1", "published": "2026-10-09T14:00:00Z"}])
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class TestCalendar(unittest.TestCase):
    def test_rules_match_spy_sessions(self):
        if SOURCE != "cache":
            self.skipTest("needs the real SPY calendar")
        cal = DATA.info["calendar"]
        self.assertEqual(cal["spy_sessions_the_rules_call_closed"], [])
        self.assertTrue(set(cal["rule_sessions_missing_in_spy"]) <= {
            "2001-09-11", "2001-09-12", "2001-09-13", "2001-09-14", "2012-10-29", "2012-10-30"})
        self.assertEqual(cal["months_without_exactly_one_month_end"], [])

    def test_s2_hits_every_in_sample_fomc_day(self):
        W = S.s2(DATA)
        fset = {d for d in DATA.fomc if DATA.dates[W.start] < d <= DATA.dates[-1]}
        long_into = {DATA.dates[i + 1] for i in range(W.start, DATA.n - 1) if W.w[i].get("SPY")}
        self.assertEqual(long_into, fset)


if __name__ == "__main__":
    unittest.main()
