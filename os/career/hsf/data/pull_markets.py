# -*- coding: utf-8 -*-
"""Pull daily closes for an HSF monthly markets recap.

    py data/pull_markets.py 2026 10        -> data/markets_2026-10.json

Sources (no keys, Class C):
  Yahoo Finance chart API   index, futures, FX, crypto and SPDR sector ETF daily closes
  U.S. Treasury             daily par yield curve (2Y / 10Y / 30Y), the official source

FRED would be the first choice for the index and yield series, but it was down for maintenance on
2026-10-21, so the build doesn't depend on it. Pulls from the last few days of the prior month (for
the month-end base) through the end of the requested month. Re-run after the month's last session
to finalize a recap.
"""
import calendar, csv, io, json, os, sys, time, urllib.request
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/155 Safari/537.36"}
SYMS = {
    "^GSPC": "S&P 500", "^IXIC": "Nasdaq Composite", "^DJI": "Dow Jones Industrial Average",
    "^RUT": "Russell 2000", "^SOX": "PHLX Semiconductor", "^VIX": "VIX",
    "DX-Y.NYB": "U.S. Dollar Index", "CL=F": "WTI crude", "BZ=F": "Brent crude", "GC=F": "Gold",
    "BTC-USD": "Bitcoin",
    "XLK": "Technology", "XLF": "Financials", "XLE": "Energy", "XLV": "Health Care", "XLI": "Industrials",
    "XLY": "Consumer Discretionary", "XLP": "Consumer Staples", "XLU": "Utilities", "XLB": "Materials",
    "XLRE": "Real Estate", "XLC": "Communication Services",
}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def main(year, month):
    first = datetime(year, month, 1, tzinfo=timezone.utc)
    last = datetime(year, month, calendar.monthrange(year, month)[1], tzinfo=timezone.utc)
    p1, p2 = int((first - timedelta(days=7)).timestamp()), int((last + timedelta(days=2)).timestamp())
    out = {"names": SYMS, "pulled": datetime.now().isoformat(timespec="seconds"), "series": {}, "ust": {}}
    def fetch(sym):
        url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(sym)}"
               f"?period1={p1}&period2={p2}&interval=1d")
        j = json.loads(get(url))["chart"]["result"][0]
        m = j["meta"]
        off = m.get("gmtoffset", 0)
        day = lambda t: datetime.fromtimestamp(t + off, tz=timezone.utc).strftime("%Y-%m-%d")
        closes = list(j["indicators"]["quote"][0]["close"])
        # The latest bar can arrive with a null close after the session ends (sector ETFs, 2026-10-21).
        # Fill it from the quote's regularMarketPrice only when that quote is stamped at or after that
        # session's regular close, so an intraday price can never stand in for a close.
        reg_end = (m.get("currentTradingPeriod") or {}).get("regular", {}).get("end")
        if closes and closes[-1] is None and m.get("regularMarketTime") and reg_end \
                and day(m["regularMarketTime"]) == day(j["timestamp"][-1]) and m["regularMarketTime"] >= reg_end:
            closes[-1] = m["regularMarketPrice"]
            out.setdefault("filled_from_quote", []).append(f"{sym} {day(j['timestamp'][-1])}")
        return [[day(t), round(c, 4)] for t, c in zip(j["timestamp"], closes) if c is not None]

    for sym in SYMS:
        rows = fetch(sym)
        # Yahoo intermittently omits the latest bar for some tickers (the sector ETFs, 2026-10-21).
        # Anything exchange-traded must end on the S&P's last session; retry before accepting less.
        ref = out["series"].get("^GSPC", rows)[-1][0]
        tries = 0
        while sym != "BTC-USD" and rows[-1][0] < ref and tries < 4:
            time.sleep(2); rows = fetch(sym); tries += 1
        out["series"][sym] = rows
        print(f"{sym:9s} {len(rows):3d} rows  {rows[-1]}" + ("  STALE" if sym != "BTC-USD" and rows[-1][0] < ref else ""))
        time.sleep(0.4)
    for ym in sorted({(first - timedelta(days=7)).strftime("%Y%m"), first.strftime("%Y%m")}):
        url = ("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/all/"
               f"{ym}?type=daily_treasury_yield_curve&field_tdr_date_value_month={ym}&page&_format=csv")
        for r in csv.DictReader(io.StringIO(get(url))):
            d = datetime.strptime(r["Date"], "%m/%d/%Y").strftime("%Y-%m-%d")
            out["ust"][d] = {k: float(r[k]) for k in ("2 Yr", "10 Yr", "30 Yr") if r.get(k)}
    print("UST", len(out["ust"]), "days, last", max(out["ust"]))
    path = os.path.join(HERE, f"markets_{year}-{month:02d}.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
