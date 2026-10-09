"""Data layer: fetch + cache every input, then align it to the SPY trading calendar.

Clock convention (PREREGISTRATION.md "Conventions"):
  An observation dated d with a publication lag of k business days becomes usable at
  the close of the k-th SPY session strictly after d. Values are forward-filled from
  the past only. Lag 0 means "the session on or after d" and is used ONLY to place
  realized market prices/yields for P&L, never for a signal.

Pure standard library. Raw downloads live in lab/.cache/ (gitignored).
"""
import bisect
import csv
import datetime as dt
import io
import json
import math
import os
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor

LAB = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(LAB, ".cache")
UA = {"User-Agent": "Mozilla/5.0"}
MAX_AGE_S = 86400            # refresh a cached download once it is more than 1 day old
MAX_BYTES = 64 * 1024 * 1024  # refuse absurd bodies

SYMBOLS = ["SPY", "EFA", "EEM", "IEF", "TLT", "GLD", "DBC", "UUP"]
FRED_IDS = ["DTB3", "DGS10", "T10Y3M", "USEPUINDXD"]
# Publication lags in business days, PREREGISTRATION.md "Publication lags".
LAGS = {"DTB3": 1, "DGS10": 1, "T10Y3M": 1, "USEPUINDXD": 1, "DNSI": 5}

YAHOO_URL = ("https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1=0&period2={now}"
             "&interval=1d&events=div,split&includeAdjustedClose=true")
FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={id}"
DNSI_URL = "https://www.frbsf.org/wp-content/uploads/news_sentiment_data.xlsx"
FOMC_DEFAULT = r"C:\Users\lionelke\Downloads\fomc-engine\engine\data\fomc_meetings.json"
FOMC_MIN_DATE = dt.date(1994, 2, 4)
EXCEL_EPOCH = dt.date(1899, 12, 30)


def log(msg):
    print(msg, file=sys.stderr)


# --------------------------------------------------------------------------------------
# US Eastern time + NYSE calendar (rules known in advance, so usable without lookahead)
# --------------------------------------------------------------------------------------

def _nth_weekday(year, month, weekday, n):
    d = dt.date(year, month, 1)
    return d + dt.timedelta(days=(weekday - d.weekday()) % 7 + 7 * (n - 1))


def _last_weekday(year, month, weekday):
    d = dt.date(year + (month == 12), month % 12 + 1, 1) - dt.timedelta(days=1)
    return d - dt.timedelta(days=(d.weekday() - weekday) % 7)


def et_offset_hours(utc_naive):
    """UTC offset of US Eastern time for a naive UTC datetime (EDT -4, EST -5)."""
    y = utc_naive.year
    if y >= 2007:
        start = dt.datetime.combine(_nth_weekday(y, 3, 6, 2), dt.time(7))
        end = dt.datetime.combine(_nth_weekday(y, 11, 6, 1), dt.time(6))
    else:
        start = dt.datetime.combine(_nth_weekday(y, 4, 6, 1), dt.time(7))
        end = dt.datetime.combine(_last_weekday(y, 10, 6), dt.time(6))
    return -4 if start <= utc_naive < end else -5


def utc_to_et(utc_naive):
    return utc_naive + dt.timedelta(hours=et_offset_hours(utc_naive))


def session_close_utc(d):
    """Naive UTC datetime of the 16:00 ET close on date d."""
    guess = dt.datetime.combine(d, dt.time(20))
    return dt.datetime.combine(d, dt.time(16)) - dt.timedelta(hours=et_offset_hours(guess))


def _easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    month = (h + l_ - 7 * m + 114) // 31
    day = ((h + l_ - 7 * m + 114) % 31) + 1
    return dt.date(y, month, day)


def _observed(d):
    if d.weekday() == 5:
        return d - dt.timedelta(days=1)
    if d.weekday() == 6:
        return d + dt.timedelta(days=1)
    return d


# Closures announced at least a day in advance (state funerals). 9/11 and Hurricane Sandy
# were NOT known in advance and are deliberately absent: a rule that knew about them would
# be using the future.
_PREANNOUNCED_CLOSURES = {dt.date(1994, 4, 27), dt.date(2004, 6, 11), dt.date(2007, 1, 2),
                          dt.date(2018, 12, 5), dt.date(2025, 1, 9)}
_HOL_CACHE = {}


def nyse_holidays(y):
    if y in _HOL_CACHE:
        return _HOL_CACHE[y]
    h = set()
    nyd = dt.date(y, 1, 1)
    if nyd.weekday() == 6:
        h.add(dt.date(y, 1, 2))
    elif nyd.weekday() != 5:          # NYSE does not observe a Saturday New Year on Dec 31
        h.add(nyd)
    if y >= 1998:
        h.add(_nth_weekday(y, 1, 0, 3))       # MLK day
    h.add(_nth_weekday(y, 2, 0, 3))           # Washington's birthday
    h.add(_easter(y) - dt.timedelta(days=2))  # Good Friday
    h.add(_last_weekday(y, 5, 0))             # Memorial day
    if y >= 2022:
        h.add(_observed(dt.date(y, 6, 19)))   # Juneteenth
    h.add(_observed(dt.date(y, 7, 4)))
    h.add(_nth_weekday(y, 9, 0, 1))           # Labor day
    h.add(_nth_weekday(y, 11, 3, 4))          # Thanksgiving
    h.add(_observed(dt.date(y, 12, 25)))
    h |= {d for d in _PREANNOUNCED_CLOSURES if d.year == y}
    _HOL_CACHE[y] = h
    return h


def is_scheduled_session(d):
    return d.weekday() < 5 and d not in nyse_holidays(d.year)


def next_session(d):
    """Next NYSE session after d per the published calendar (no market data used)."""
    x = d + dt.timedelta(days=1)
    while not is_scheduled_session(x):
        x += dt.timedelta(days=1)
    return x


def is_month_end(d):
    return next_session(d).month != d.month


def is_week_end(d):
    return next_session(d).isocalendar()[:2] != d.isocalendar()[:2]


# --------------------------------------------------------------------------------------
# Fetch + cache
# --------------------------------------------------------------------------------------

def _http_get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        body = r.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise ValueError("response larger than %d bytes" % MAX_BYTES)
    return body


def cached_fetch(name, url, offline=False, refresh=False):
    """Return (bytes, status, fetched_at_epoch). status: cache | fetched | stale-cache."""
    path = os.path.join(CACHE, name)
    have = os.path.exists(path)
    if have and (offline or (not refresh and time.time() - os.path.getmtime(path) < MAX_AGE_S)):
        with open(path, "rb") as f:
            return f.read(), "cache", os.path.getmtime(path)
    if offline:
        raise FileNotFoundError("offline and no cache for %s" % name)
    try:
        body = _http_get(url)
    except Exception as e:  # network failure: fall back to a stale cache, never to nothing silently
        if have:
            log("WARN fetch failed for %s (%s); using stale cache" % (name, e))
            with open(path, "rb") as f:
                return f.read(), "stale-cache", os.path.getmtime(path)
        raise
    os.makedirs(CACHE, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(body)
    os.replace(tmp, path)
    return body, "fetched", os.path.getmtime(path)


# --------------------------------------------------------------------------------------
# Parsers
# --------------------------------------------------------------------------------------

def parse_yahoo(body, fetched_at_epoch):
    """-> (rows [(date, adjclose)], notes). Drops null rows and an unfinished session."""
    j = json.loads(body.decode("utf-8"))
    res = j["chart"]["result"][0]
    ts = res.get("timestamp") or []
    adj = res["indicators"]["adjclose"][0]["adjclose"]
    rows, nulls = [], 0
    for t, a in zip(ts, adj):
        if a is None or not math.isfinite(a) or a <= 0:
            nulls += 1
            continue
        d = utc_to_et(dt.datetime.utcfromtimestamp(t)).date()
        if rows and rows[-1][0] == d:      # duplicate stamp for one session: keep the later
            rows[-1] = (d, float(a))
        else:
            rows.append((d, float(a)))
    notes = {"null_rows_dropped": nulls, "partial_session_dropped": None}
    # A bar stamped today while the session is still open is an intraday price, not a close.
    fetched_et = utc_to_et(dt.datetime.utcfromtimestamp(fetched_at_epoch))
    if rows and rows[-1][0] == fetched_et.date() and fetched_et.time() < dt.time(16, 20):
        notes["partial_session_dropped"] = rows[-1][0].isoformat()
        rows.pop()
    return rows, notes


def parse_fred(body, series_id):
    text = body.decode("utf-8-sig")
    rdr = csv.reader(io.StringIO(text))
    header = next(rdr)
    if len(header) < 2 or header[1].strip() != series_id:
        raise ValueError("unexpected FRED header for %s: %r" % (series_id, header))
    rows, missing = [], 0
    for r in rdr:
        if len(r) < 2:
            continue
        v = r[1].strip()
        if v in ("", "."):
            missing += 1
            continue
        rows.append((dt.date.fromisoformat(r[0].strip()), float(v)))
    rows.sort()
    return rows, {"missing_values_skipped": missing, "header": header}


_NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
       "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
_PKG_REL = "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship"


def _col_letters(ref):
    return "".join(ch for ch in ref if ch.isalpha())


def _xlsx_date(v):
    try:
        x = float(v)
        return EXCEL_EPOCH + dt.timedelta(days=int(math.floor(x)))
    except ValueError:
        pass
    s = v.strip()
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%Y-%m-%dT%H:%M:%S"):
        try:
            return dt.datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


def parse_dnsi(body):
    """SF Fed Daily News Sentiment xlsx -> (rows [(date, value)], notes)."""
    z = zipfile.ZipFile(io.BytesIO(body))
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in root.findall("m:si", _NS):
            shared.append("".join(t.text or "" for t in si.iter("{%s}t" % _NS["m"])))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    target = {r.get("Id"): r.get("Target") for r in rels.iter(_PKG_REL)}
    sheets = [(s.get("name"), target.get(s.get("{%s}id" % _NS["r"]))) for s in wb.iter("{%s}sheet" % _NS["m"])]

    def cell_text(c):
        v = c.find("m:v", _NS)
        if c.get("t") == "s" and v is not None:
            return shared[int(v.text)]
        if c.get("t") == "inlineStr":
            return "".join(t.text or "" for t in c.iter("{%s}t" % _NS["m"]))
        return v.text if v is not None else None

    tried = []
    for name, tgt in sheets:
        if not tgt:
            continue
        path = tgt.lstrip("/")
        path = path if path.startswith("xl/") else "xl/" + path
        root = ET.fromstring(z.read(path))
        data_rows = root.find("m:sheetData", _NS)
        if data_rows is None:
            continue
        date_col = val_col = None
        headers, out = None, []
        for row in data_rows.findall("m:row", _NS):
            cells = {_col_letters(c.get("r")): cell_text(c) for c in row.findall("m:c", _NS)}
            if date_col is None:
                labels = {k: (v or "").strip() for k, v in cells.items()}
                dc = [k for k, v in labels.items() if v.lower() == "date"]
                vc = [k for k, v in labels.items() if "sentiment" in v.lower()]
                if dc and vc:
                    date_col, val_col, headers = dc[0], vc[0], labels
                continue
            dv, vv = cells.get(date_col), cells.get(val_col)
            if dv is None or vv is None:
                continue
            d = _xlsx_date(dv)
            try:
                x = float(vv)
            except ValueError:
                continue
            if d is not None and math.isfinite(x):
                out.append((d, x))
        tried.append(name)
        if date_col is not None and out:
            out.sort()
            dedup = []
            for d, x in out:
                if dedup and dedup[-1][0] == d:
                    dedup[-1] = (d, x)
                else:
                    dedup.append((d, x))
            return dedup, {"sheet": name, "headers": headers, "date_col": date_col,
                           "value_col": val_col, "sheets_in_workbook": [s for s, _ in sheets]}
    raise ValueError("no sheet with a 'date' and a '*sentiment*' header; tried %r" % tried)


def load_fomc(path=None):
    path = path or os.environ.get("FOMC_MEETINGS_PATH") or FOMC_DEFAULT
    with open(path, "r", encoding="utf-8") as f:
        j = json.load(f)
    dates = sorted({dt.date.fromisoformat(m["date"]) for m in j["meetings"]
                    if m.get("scheduled") is True and dt.date.fromisoformat(m["date"]) >= FOMC_MIN_DATE})
    return dates, {"path": path, "scheduled_used": len(dates),
                   "first": dates[0].isoformat() if dates else None,
                   "last": dates[-1].isoformat() if dates else None}


# --------------------------------------------------------------------------------------
# Alignment
# --------------------------------------------------------------------------------------

def align(obs, dates, lag):
    """Map sorted [(date, value)] onto the session list `dates`.

    Returns a list (len(dates)) of (obs_date, value) or None. Row i carries the
    latest-dated observation whose availability row <= i (forward fill from the past).
    lag >= 1: obs dated d is available at the lag-th session strictly after d.
    lag == 0: obs dated d is available at the first session on or after d.
    """
    n = len(dates)
    out = [None] * n
    j, cur = 0, None
    avail = []
    for d, _ in obs:
        a = bisect.bisect_left(dates, d) if lag == 0 else bisect.bisect_right(dates, d) + lag - 1
        avail.append(a)
    for i in range(n):
        while j < len(obs) and avail[j] <= i:
            cur = obs[j]
            j += 1
        out[i] = cur
    return out


class Data:
    """Everything a strategy may see, on the SPY session calendar."""

    def __init__(self, raw, info=None):
        self.raw = raw
        self.info = info if info is not None else {}
        self.dates = [d for d, _ in raw["yahoo"]["SPY"]]
        self.n = len(self.dates)
        self.idx = {d: i for i, d in enumerate(self.dates)}
        self.fomc = list(raw["fomc"])
        self._aligned = {}
        self.px, self.ret, self.px_date = {}, {}, {}
        for sym, obs in raw["yahoo"].items():
            al = align(obs, self.dates, 0)
            px = [a[1] if a else None for a in al]
            self.px[sym] = px
            self.px_date[sym] = [a[0] if a else None for a in al]
            r = [None] * self.n
            for i in range(1, self.n):
                if px[i] is not None and px[i - 1] is not None:
                    r[i] = px[i] / px[i - 1] - 1.0
            self.ret[sym] = r
        dtb3 = self.aligned("DTB3", LAGS["DTB3"])
        # cash[i] = daily cash return earned from close i to close i+1, at the T-bill rate
        # known at close i (DTB3 with its 1-day publication lag). Used for P&L AND as the
        # Sharpe hurdle, so an all-cash book has excess return exactly 0.
        self.cash = [(a[1] / 100.0 / 252.0) if a else 0.0 for a in dtb3]
        self.cash_missing_rows = sum(1 for a in dtb3 if a is None)
        self.month_end = [is_month_end(d) for d in self.dates]
        self.week_end = [is_week_end(d) for d in self.dates]

    def native(self, key):
        if key == "DNSI":
            return self.raw["dnsi"]
        return self.raw["fred"][key]

    def aligned(self, key, lag, obs=None):
        """Aligned (obs_date, value) list for a raw series or a derived native series."""
        ck = (key, lag)
        if ck not in self._aligned:
            self._aligned[ck] = align(obs if obs is not None else self.native(key), self.dates, lag)
        return self._aligned[ck]

    def truncate(self, cutoff, fomc_horizon_days=30):
        """Rebuild with every input as it existed at `cutoff` (obs dated <= cutoff).

        The FOMC calendar is a schedule published long in advance, so meetings up to
        `fomc_horizon_days` after the cutoff are kept (they were public at the cutoff).
        """
        raw = {
            "yahoo": {s: [o for o in obs if o[0] <= cutoff] for s, obs in self.raw["yahoo"].items()},
            "fred": {k: [o for o in obs if o[0] <= cutoff] for k, obs in self.raw["fred"].items()},
            "dnsi": [o for o in self.raw["dnsi"] if o[0] <= cutoff],
            "fomc": [d for d in self.raw["fomc"] if d <= cutoff + dt.timedelta(days=fomc_horizon_days)],
        }
        return Data(raw, info={"truncated_at": cutoff.isoformat()})


# --------------------------------------------------------------------------------------
# Loading
# --------------------------------------------------------------------------------------

def _jobs(now_epoch):
    jobs = [("yahoo_%s.json" % s, YAHOO_URL.format(sym=s, now=now_epoch), ("yahoo", s)) for s in SYMBOLS]
    jobs += [("fred_%s.csv" % i, FRED_URL.format(id=i), ("fred", i)) for i in FRED_IDS]
    jobs.append(("news_sentiment_data.xlsx", DNSI_URL, ("dnsi", "DNSI")))
    return jobs


def cache_complete():
    return all(os.path.exists(os.path.join(CACHE, name)) for name, _, _ in _jobs(0))


def load(offline=False, refresh=False, fomc_path=None):
    """Fetch (or read cache) and return a Data object with diagnostics in .info."""
    now = int(time.time())
    jobs = _jobs(now)

    def work(job):
        name, url, kind = job
        return job, cached_fetch(name, url, offline=offline, refresh=refresh)

    with ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(work, jobs))

    raw = {"yahoo": {}, "fred": {}, "dnsi": [], "fomc": []}
    info = {"sources": {}, "warnings": []}
    for (name, url, (kind, key)), (body, status, fetched_at) in results:
        src = {"url": url.split("&period2=")[0] if kind == "yahoo" else url, "cache_file": name,
               "status": status,
               "fetched_at_utc": dt.datetime.utcfromtimestamp(fetched_at).strftime("%Y-%m-%dT%H:%M:%SZ")}
        if kind == "yahoo":
            rows, notes = parse_yahoo(body, fetched_at)
            raw["yahoo"][key] = rows
        elif kind == "fred":
            rows, notes = parse_fred(body, key)
            raw["fred"][key] = rows
        else:
            rows, notes = parse_dnsi(body)
            raw["dnsi"] = rows
        src.update(notes)
        src.update({"n_obs": len(rows), "first": rows[0][0].isoformat() if rows else None,
                    "last": rows[-1][0].isoformat() if rows else None})
        info["sources"][key] = src
    raw["fomc"], info["sources"]["FOMC"] = load_fomc(fomc_path)
    data = Data(raw, info)
    info.update(diagnostics(data))
    return data


def diagnostics(data):
    """Data-quality facts worth printing. Never modifies data."""
    out = {"calendar": {}, "gaps": {}, "big_moves": {}}
    spy_set = set(data.dates)
    d0, d1 = data.dates[0], data.dates[-1]
    rule_sessions = []
    x = d0
    while x <= d1:
        if is_scheduled_session(x):
            rule_sessions.append(x)
        x += dt.timedelta(days=1)
    missing = [d.isoformat() for d in rule_sessions if d not in spy_set]
    extra = [d.isoformat() for d in data.dates if not is_scheduled_session(d)]
    months = {}
    for d, me in zip(data.dates, data.month_end):
        months.setdefault((d.year, d.month), 0)
        months[(d.year, d.month)] += 1 if me else 0
    bad_months = ["%d-%02d" % k for k, v in months.items() if v != 1 and k != (d1.year, d1.month)]
    out["calendar"] = {"spy_first": d0.isoformat(), "spy_last": d1.isoformat(), "sessions": data.n,
                       "rule_sessions_missing_in_spy": missing,
                       "spy_sessions_the_rules_call_closed": extra,
                       "months_without_exactly_one_month_end": bad_months}
    for sym, obs in data.raw["yahoo"].items():
        if not obs:
            continue
        own = {d for d, _ in obs}
        first = obs[0][0]
        gap_days = [d.isoformat() for d in data.dates if d >= first and d not in own]
        out["gaps"][sym] = {"sessions_ffilled": len(gap_days), "examples": gap_days[:5]}
        big = [(data.dates[i].isoformat(), round(r, 4)) for i, r in enumerate(data.ret[sym])
               if r is not None and abs(r) > 0.15]
        out["big_moves"][sym] = big
    fset = set(data.fomc)
    out["fomc_dates_not_spy_sessions"] = [d.isoformat() for d in data.fomc
                                          if d0 <= d <= d1 and d not in spy_set]
    out["fomc_in_sample"] = sum(1 for d in data.fomc if d0 <= d <= d1)
    return out
