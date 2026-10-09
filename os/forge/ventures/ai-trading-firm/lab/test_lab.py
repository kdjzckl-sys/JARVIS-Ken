"""Lab tests. Run from lab/:  python -m unittest -v

Offline only: uses lab/.cache if it is complete, otherwise a small synthetic fixture.
(a) lookahead (truncation) test for every strategy, plus a canary proving it catches a leak
(b) engine cost / cash / leverage / short arithmetic by hand
(c) metrics by hand (Sharpe, max drawdown)
(d) inverse-normal round trip
(e) ledger chain verify + tamper detection + idempotent signal append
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
