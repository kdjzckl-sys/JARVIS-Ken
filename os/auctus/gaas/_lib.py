#!/usr/bin/env python3
"""Tempo shared library. Class C -- no model, no key, no network, no cost.

Everything statistical in this engine lives here, for one reason: a sales cycle
is RIGHT-CENSORED data, and almost every tool that reports "average sales cycle"
gets it wrong in the same direction.

If you take the deals that reached a stage and average how long they took, you
have silently thrown away every deal still sitting in that stage. Those are the
SLOW ones. The number you get back is not the cycle time -- it is the cycle time
of the deals that already escaped, which is always faster than the truth and
always flatters the operator. It is also why "we cut your cycle 40%" is the
easiest lie in sales consulting: kill the slow deals and the average drops.

So: Kaplan-Meier, everywhere. A deal that has not left a stage yet is not a
missing row, it is a row that says "at least this long." That is information and
this file keeps it.
"""
import io
import json
import math
import os
import re
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
CLIENTS = HERE / "clients"


# ---------------------------------------------------------------- io hygiene
def read_json(path, default=None):
    """utf-8-sig, always. This repo has been bitten twice by a PowerShell BOM
    turning a valid store into a parse error that silently wiped a field."""
    p = Path(path)
    if not p.exists():
        return default
    with io.open(p, "r", encoding="utf-8-sig", errors="replace") as fh:
        return json.load(fh)


def write_json(path, obj):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    with io.open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, p)


def read_jsonl(path):
    p = Path(path)
    if not p.exists():
        return []
    out = []
    with io.open(p, "r", encoding="utf-8-sig", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def write_jsonl(path, rows):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    with io.open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(tmp, p)


def write_text(path, text):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


# -------------------------------------------------------------------- clock
def parse_day(s):
    if not s:
        return None
    s = str(s).strip()[:10]
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        return None


_MONTHS = {m: i + 1 for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun",
     "jul", "aug", "sep", "oct", "nov", "dec"])}

_ISO = re.compile(r"^(\d{4})[-/](\d{1,2})[-/](\d{1,2})")
_NUM = re.compile(r"^(\d{1,2})[-/.](\d{1,2})[-/.](\d{2,4})")
_MDY_NAME = re.compile(r"^([A-Za-z]{3,9})\.?\s+(\d{1,2}),?\s+(\d{4})")
_DMY_NAME = re.compile(r"^(\d{1,2})[\s-]+([A-Za-z]{3,9})\.?[\s-]+(\d{4})")


def parse_day_loose(s, dayfirst=False):
    """Parse a date the way a CRM actually exports one. Client exports only.

    `parse_day` accepts ISO and nothing else, which is correct for our own
    stores because we write them. It is wrong for an inbound export: Follow Up
    Boss ships `03/14/2025 9:41 AM`, kvCORE ships `3/14/2025`, a Sierra report
    ships `Mar 14, 2025`. Every one of those returns None from the strict
    parser, which would produce an ingest of zero events on a perfectly good
    export and read as "your CRM data is unusable."

    Returns a date or None. Never raises. `dayfirst` flips the ambiguous
    d/m vs m/d reading -- intake.py decides that per column from evidence
    (a value with a component > 12) rather than assuming.
    """
    if s is None:
        return None
    s = str(s).strip()
    if not s or s.lower() in ("none", "null", "n/a", "na", "-", "0000-00-00"):
        return None

    m = _ISO.match(s)
    if m:
        y, mo, d = (int(x) for x in m.groups())
    else:
        m = _NUM.match(s)
        if m:
            a, b, y = (int(x) for x in m.groups())
            if y < 100:
                y += 2000 if y < 70 else 1900
            # An explicit >12 component settles the order regardless of the hint.
            if a > 12:
                d, mo = a, b
            elif b > 12:
                mo, d = a, b
            else:
                d, mo = (a, b) if dayfirst else (b, a)
        else:
            m = _MDY_NAME.match(s)
            if m:
                name, d, y = m.group(1), int(m.group(2)), int(m.group(3))
                mo = _MONTHS.get(name[:3].lower(), 0)
            else:
                m = _DMY_NAME.match(s)
                if not m:
                    return None
                d, name, y = int(m.group(1)), m.group(2), int(m.group(3))
                mo = _MONTHS.get(name[:3].lower(), 0)

    if not (1 <= mo <= 12) or not (1 <= d <= 31) or not (1900 <= y <= 2100):
        return None
    try:
        return datetime(y, mo, d).date()
    except ValueError:
        return None


def today_et():
    """ET, not UTC. `project_et_day_clock` -- 'today' was UTC in ten places and
    every one of them was a day wrong for five hours a night."""
    return (datetime.utcnow() - timedelta(hours=5)).date()


def days_between(a, b):
    if not a or not b:
        return None
    return (b - a).days


# --------------------------------------------------- Kaplan-Meier survival
class KM:
    """Kaplan-Meier over stage dwell.

    obs: list of (duration_days, observed) where observed=True means the deal
    actually LEFT the stage, and False means it is still sitting there and all
    we know is that the dwell is at least this long.
    """

    def __init__(self, obs):
        self.obs = [(float(d), bool(e)) for d, e in obs if d is not None and d >= 0]
        self.n = len(self.obs)
        self.n_events = sum(1 for _, e in self.obs if e)
        self.n_censored = self.n - self.n_events
        self.curve = self._fit()

    def _fit(self):
        """-> [(t, S(t))], a step function with S(0) = 1."""
        if not self.obs:
            return [(0.0, 1.0)]
        times = sorted({d for d, e in self.obs if e})
        curve = [(0.0, 1.0)]
        s = 1.0
        for t in times:
            at_risk = sum(1 for d, _ in self.obs if d >= t)
            events = sum(1 for d, e in self.obs if e and d == t)
            if at_risk <= 0:
                continue
            s *= (1.0 - events / at_risk)
            curve.append((t, s))
        return curve

    def quantile(self, q):
        """Smallest t where S(t) <= 1-q. None when the curve never gets there --
        which is the honest answer, not a number to invent."""
        target = 1.0 - q
        for t, s in self.curve:
            if s <= target + 1e-12:
                return t
        return None

    def median(self):
        return self.quantile(0.50)

    def p25(self):
        return self.quantile(0.25)

    def p75(self):
        return self.quantile(0.75)

    def restricted_mean(self, horizon):
        """Area under S(t) out to `horizon` days -- RMST, the expected dwell if
        we stop the clock at the horizon. Always defined, even when the median
        is not reached, which is why the planner falls back to it on a heavily
        censored stage instead of reporting nothing."""
        if horizon <= 0:
            return 0.0
        area, prev_t, prev_s = 0.0, 0.0, 1.0
        for t, s in self.curve:
            t = min(t, horizon)
            if t > prev_t:
                area += prev_s * (t - prev_t)
            prev_t, prev_s = t, s
            if prev_t >= horizon:
                break
        if prev_t < horizon:
            area += prev_s * (horizon - prev_t)
        return area

    def s_at(self, t):
        out = 1.0
        for tt, s in self.curve:
            if tt <= t:
                out = s
            else:
                break
        return out

    def summary(self, horizon=None):
        """`p25_reached` and `median_reached` are the two flags everything
        downstream gates on. A quantile the curve never reaches is not a large
        number, it is an unknown one, and the difference is the whole product.

        The RMST horizon defaults to the longest observation in the sample --
        tau = max follow-up, the standard choice. A fixed horizon invents a
        number: the first version of this file hardcoded 365 and then reported
        a "364 day cycle" that was the horizon with a rounding error on it.
        """
        if horizon is None:
            horizon = max((d for d, _ in self.obs), default=0.0)
        return {
            "n": self.n,
            "n_left_stage": self.n_events,
            "n_still_in_stage": self.n_censored,
            "censoring_rate": round(self.n_censored / self.n, 3) if self.n else None,
            "p25_days": self.p25(),
            "median_days": self.median(),
            "p75_days": self.p75(),
            "rmst_days": round(self.restricted_mean(horizon), 2),
            "rmst_horizon_days": horizon,
            "survival_at_horizon": round(self.s_at(horizon), 3),
            "p25_reached": self.p25() is not None,
            "median_reached": self.median() is not None,
        }


# ------------------------------------------------------------ log-rank test
def normal_sf(z):
    return 0.5 * math.erfc(abs(z) / math.sqrt(2.0))


def logrank(obs_a, obs_b):
    """Two-arm log-rank test.

    Used instead of "compare the two medians" because the medians of two
    censored samples can differ by a week purely from who happened to be
    followed longer. Positive o_minus_e on arm A means A had MORE exits than
    expected, i.e. arm A is faster.
    """
    a = [(float(d), bool(e)) for d, e in obs_a if d is not None and d >= 0]
    b = [(float(d), bool(e)) for d, e in obs_b if d is not None and d >= 0]
    if not a or not b:
        return {"o_minus_e": None, "var": None, "z": None, "p": None,
                "usable": False, "why": "an arm is empty"}
    times = sorted({d for d, e in a + b if e})
    o1 = e1 = v = 0.0
    for t in times:
        n1 = sum(1 for d, _ in a if d >= t)
        n2 = sum(1 for d, _ in b if d >= t)
        d1 = sum(1 for d, e in a if e and d == t)
        d2 = sum(1 for d, e in b if e and d == t)
        n, dtot = n1 + n2, d1 + d2
        if n <= 1 or dtot == 0:
            continue
        o1 += d1
        e1 += dtot * n1 / n
        v += dtot * (n1 / n) * (1 - n1 / n) * (n - dtot) / (n - 1)
    if v <= 0:
        return {"o_minus_e": round(o1 - e1, 3), "var": round(v, 4), "z": None,
                "p": None, "usable": False,
                "why": "zero variance -- the risk sets never overlap"}
    z = (o1 - e1) / math.sqrt(v)
    return {"o_minus_e": round(o1 - e1, 3), "var": round(v, 4),
            "z": round(z, 3), "p": round(2 * normal_sf(z), 5),
            "usable": True, "why": ""}


def fmt_days(x):
    if x is None:
        return "not reached"
    return "%.0fd" % x


def pct(x):
    if x is None:
        return "--"
    return "%.0f%%" % (100.0 * x)
