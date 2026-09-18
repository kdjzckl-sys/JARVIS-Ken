"""Market-implied policy expectations: the real thing where it exists, the
Treasury-spread proxy everywhere else.

The README has always named this as the engine's biggest known weakness: fed
funds futures are the instrument the market actually prices the next FOMC
decision in, and `DGS1 - EFFR` / `DGS3MO - EFFR` are a blunt stand-in for them.
This module is the seam that lets a genuine futures-derived series in.

WHAT WAS ACTUALLY FOUND (searched 2026-09-18, every candidate fetched, not assumed)

  Atlanta Fed **Market Probability Tracker** -- USABLE, 2023-03-29 onward.
      mpt_histdata.xlsx, free, no key, updated daily, 872 observation dates.
      Probability distributions for the policy rate over forward 3-month
      windows, estimated from CME 3-month SOFR *options* settlements. Each row
      carries its own observation date, so it stamps point-in-time cleanly.
      Licence (LICENSE sheet, quoted): "Use of this data is permitted for
      personal and educational purposes only." This repo is one person's
      research notebook, which is inside that. It is not redistributed.

  CME ZQ settlement history -- NOT FREE. cmegroup.com publishes the current
      settlement table only; the historical archive is a paid data product.

  Stooq (zq.f / zq.c / ff.f) -- NOT MACHINE-FETCHABLE. Returns HTTP 200 with a
      JavaScript browser-verification page instead of CSV. A headless fetch
      cannot get data out of it, and working around that is exactly the kind of
      scraping this repo does not do.

  Cleveland Fed "Fed Funds Rate Predictions" -- GONE. The indicator has been
      retired; /indicators-and-data/fed-funds-rate-predictions is a 404 and the
      indicator index no longer lists it. It is also absent from FRED: there is
      no FRED release for it and a full-text search of FRED for "federal funds
      futures", "fed funds rate predictions" and "market-implied policy rate"
      returns repo operations and unrelated series, nothing futures-derived.

  Academic replication sets (Gurkaynak-Sack-Swanson, Nakamura-Steinsson,
      Bauer-Swanson) -- WRONG OBJECT, and dangerous here. They publish the
      *surprise*: the change in the futures rate in a window bracketing the
      announcement. That is measured after the decision is known. Wiring it as
      a feature would be the single worst look-ahead leak available to this
      repo, so it is deliberately not used even though some of it is free.

WHAT THIS MODULE DOES ABOUT IT

Three point-in-time series, same shape as everything in fred.py:

    expected_move_bp(when)   basis points the market prices between the current
                             policy setting and the near forward window
    p_cut(when), p_hike(when)   market-implied probability of a cut / a hike

`expected_move_bp` is SPLICED: real Atlanta Fed data from 2023-03-29, and
before that the `DGS3MO - EFFR` proxy the engine was already using, expressed in
the same units. `p_cut` / `p_hike` have no proxy -- a spread is not a
probability and inventing one from it would be fabricating data -- so they are
simply None before the real record starts, and matrix.py's expanding-window
imputation handles the gap like any other missing column.

The splice date is not buried: `cli.py provenance` prints it next to the ALFRED
vintage splits, which is the same discipline applied to the same kind of
compromise.

Point-in-time discipline. An MPT row dated D is computed from D's option
settlements and posted by the Atlanta Fed the following morning, so it is
stamped `pub = D + 1 day` -- one day stricter than fred.py treats a daily market
close. The feature builder asks for data as of `meeting start - 1`, so the
earliest row a meeting can see is dated two days before it opens. A meeting can
never see the row that carries its own decision.

No LLM. No key. Class C.
"""

from __future__ import annotations

import datetime
import io
import json
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import fred

HERE = Path(__file__).resolve().parent
CACHE = HERE / "data" / "cache"

MPT_URL = ("https://www.atlantafed.org/-/media/Project/Atlanta/FRBA/Documents/"
           "cenfis/market-probability-tracker/mpt_histdata.xlsx")
MPT_PAGE = "https://www.atlantafed.org/cenfis/market-probability-tracker"
MPT_LICENSE = ("Federal Reserve Bank of Atlanta; CME Group market data used under "
               "permission. Personal and educational use only.")

# The xlsx is ~7 MB and the tracker updates once a day. Same TTL as FRED.
CACHE_TTL_S = 20 * 3600

# Proxy definition, stated once so it can be quoted in provenance output.
PROXY = "100 * (DGS3MO - EFFR), 10-day average -- the spread the engine already used"

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
_FIELDS = ("Rate: mean", "Prob: cut", "Prob: hike")

KINDS = ("exp_move_bp", "p_cut", "p_hike")

_PANELS: dict[str, fred.Panel] | None = None
_META: dict | None = None


# -- Atlanta Fed Market Probability Tracker ---------------------------------


def _download(refresh: bool = False) -> bytes:
    path = CACHE / "mpt_histdata.xlsx"
    if not refresh and path.exists() and time.time() - path.stat().st_mtime < CACHE_TTL_S:
        return path.read_bytes()
    req = urllib.request.Request(MPT_URL, headers={"User-Agent": "jarvis-fomc/1.0"})
    last: Exception | None = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                blob = r.read()
            CACHE.mkdir(parents=True, exist_ok=True)
            path.write_bytes(blob)
            return blob
        except Exception as e:  # noqa: BLE001 - network; retry on anything
            last = e
            time.sleep(2.0 * (attempt + 1))
    if path.exists():
        # A stale copy beats silently dropping the only real futures data we
        # have. Say so rather than degrading quietly to the proxy.
        print("  futures: Atlanta Fed fetch failed (%s); using cached copy" % last)
        return path.read_bytes()
    raise RuntimeError("Atlanta Fed MPT fetch failed: %s" % last)


def _excel_serial_to_iso(serial: str) -> str:
    return (datetime.date(1899, 12, 30)
            + datetime.timedelta(days=int(float(serial)))).isoformat()


def _range_midpoint_bp(text: str) -> float | None:
    """'475bps - 500bps' -> 487.5.

    The Atlanta Fed computes its own cut/hike probabilities against this same
    range, so measuring the expected move from its midpoint keeps the three
    series internally consistent and needs no second data source.
    """
    try:
        lo, hi = [float(p.strip().replace("bps", "")) for p in text.split("-")]
    except (AttributeError, ValueError):
        return None
    return (lo + hi) / 2.0


def _parse_mpt(blob: bytes) -> list[dict]:
    """xlsx -> one record per observation date, using the nearest forward window.

    Stdlib only: an xlsx is a zip of XML, and pulling in openpyxl for one file
    would put a dependency (and a supply-chain surface) on a Class C repo that
    currently has none.
    """
    z = zipfile.ZipFile(io.BytesIO(blob))

    strings: list[str] = []
    for _, el in ET.iterparse(io.BytesIO(z.read("xl/sharedStrings.xml"))):
        if el.tag == NS + "si":
            strings.append("".join(t.text or "" for t in el.iter(NS + "t")))
            el.clear()

    # The DATA sheet is the last one in the book; resolve it by name rather
    # than assuming sheet3.xml, so a reordered workbook does not read a label.
    book = ET.fromstring(z.read("xl/workbook.xml"))
    rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
    rid_to_target = {r.get("Id"): r.get("Target") for r in rels}
    target = None
    for sh in book.find(NS + "sheets"):
        rid = sh.get("{http://schemas.openxmlformats.org/officeDocument/"
                     "2006/relationships}id")
        if (sh.get("name") or "").strip().upper() == "DATA":
            target = rid_to_target.get(rid)
    if not target:
        raise RuntimeError("Atlanta Fed MPT: no DATA sheet in the workbook")
    if not target.startswith("xl/"):
        target = "xl/" + target.lstrip("/")

    cells_by_key: dict[tuple, dict] = {}
    for _, row in ET.iterparse(io.BytesIO(z.read(target))):
        if row.tag != NS + "row":
            continue
        vals = []
        for c in row:
            v = c.find(NS + "v")
            val = None if v is None else v.text
            if c.get("t") == "s" and val is not None:
                val = strings[int(val)]
            vals.append(val)
        row.clear()
        if len(vals) < 5:
            continue
        d, ref, trange, field, value = vals[:5]
        if not d or not d.startswith("20") or field not in _FIELDS:
            continue
        try:
            num = float(value)
        except (TypeError, ValueError):
            continue
        rec = cells_by_key.setdefault((d, ref), {"target_range": trange})
        rec[field] = num

    by_date: dict[str, list[tuple[str, dict]]] = {}
    for (d, ref), rec in cells_by_key.items():
        try:
            by_date.setdefault(d, []).append((_excel_serial_to_iso(ref), rec))
        except (TypeError, ValueError):
            continue

    out = []
    for d in sorted(by_date):
        forward = sorted(w for w in by_date[d] if w[0] > d)
        if not forward:
            continue
        window, rec = forward[0]          # the nearest window still ahead of us
        mid = _range_midpoint_bp(rec.get("target_range"))
        mean = rec.get("Rate: mean")
        out.append({
            "date": d,
            "window": window,
            "exp_move_bp": None if (mid is None or mean is None) else mean - mid,
            "p_cut": None if rec.get("Prob: cut") is None else rec["Prob: cut"] / 100.0,
            "p_hike": None if rec.get("Prob: hike") is None else rec["Prob: hike"] / 100.0,
        })
    return out


def mpt(refresh: bool = False) -> list[dict]:
    """Parsed tracker records, cached as JSON so the 12-second xlsx walk is paid once."""
    path = CACHE / "mpt.atlantafed.json"
    if not refresh and path.exists():
        if time.time() - path.stat().st_mtime < CACHE_TTL_S:
            return json.loads(path.read_text(encoding="utf-8"))
    recs = _parse_mpt(_download(refresh=refresh))
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(recs), encoding="utf-8")
    return recs


# -- the proxy --------------------------------------------------------------


def _proxy_obs(refresh: bool = False) -> list[fred.Obs]:
    """DGS3MO - EFFR in basis points, daily, joined on the observation date.

    This is the same quantity `mkt_3m` already carries, rescaled to bp so the
    spliced column has one unit end to end. Neither leg is ever revised, so
    pub == date, exactly as fred.py treats them.
    """
    bill = fred.series("DGS3MO", vintage=False, refresh=refresh)
    eff = fred.series("DFF", vintage=False, refresh=refresh)
    ff = {o.date: o.value for o in eff}
    out = []
    for o in bill:
        f = ff.get(o.date)
        if f is None:
            continue
        out.append(fred.Obs(o.date, 100.0 * (o.value - f), o.date))
    return out


# -- the spliced panels -----------------------------------------------------


def load(refresh: bool = False) -> tuple[dict, dict]:
    """(panels, meta). Panels are fred.Panel, so every fred.py lookup works on them."""
    global _PANELS, _META
    if _PANELS is not None and not refresh:
        return _PANELS, _META

    recs = mpt(refresh=refresh)
    real_from = recs[0]["date"] if recs else None

    def _real(kind):
        out = []
        for r in recs:
            v = r.get(kind)
            if v is None:
                continue
            # published the morning after the settlements it is computed from
            out.append(fred.Obs(r["date"], float(v), fred.shift_days(r["date"], 1)))
        return out

    proxy = _proxy_obs(refresh=refresh)
    real_move = _real("exp_move_bp")
    cut_from = real_move[0].date if real_move else "9999-12-31"
    spliced = [o for o in proxy if o.date < cut_from] + real_move

    _PANELS = {
        "exp_move_bp": fred.Panel(spliced),
        "p_cut": fred.Panel(_real("p_cut")),
        "p_hike": fred.Panel(_real("p_hike")),
    }
    _META = {
        "source": "Atlanta Fed Market Probability Tracker",
        "url": MPT_PAGE,
        "file": MPT_URL,
        "licence": MPT_LICENSE,
        "instrument": "CME 3-month SOFR options settlements",
        "real_from": real_from,
        "real_to": recs[-1]["date"] if recs else None,
        "n_real": len(real_move),
        "n_proxy": sum(1 for o in proxy if o.date < cut_from),
        "proxy": PROXY,
        "proxy_from": proxy[0].date if proxy else None,
    }
    return _PANELS, _META


# -- point-in-time interface ------------------------------------------------


def expected_move_bp(when: str, days: int = 10, refresh: bool = False) -> float | None:
    """Basis points of policy move the market has priced, as of `when`.

    Averaged over the trailing `days` like every other daily market feature, so
    one settlement print cannot swing the column.
    """
    panels, _ = load(refresh=refresh)
    return fred.avg_window(panels["exp_move_bp"], when, days)


def move_probability(when: str, days: int = 10, refresh: bool = False) -> tuple:
    """(P(cut), P(hike)) as of `when`, or (None, None) before the real record starts.

    There is deliberately no proxy here. A Treasury-minus-funds spread is not a
    probability, and mapping one onto the other would be a number this repo made
    up -- which is the one thing it does not do.
    """
    panels, _ = load(refresh=refresh)
    return (fred.avg_window(panels["p_cut"], when, days),
            fred.avg_window(panels["p_hike"], when, days))


def source_at(when: str, refresh: bool = False) -> str:
    """'mpt' | 'proxy' | 'none' -- which leg of the splice `when` lands on."""
    _, meta = load(refresh=refresh)
    rf = meta.get("real_from")
    if rf and when >= fred.shift_days(rf, 1):
        return "mpt"
    return "proxy" if meta.get("proxy_from") and when >= meta["proxy_from"] else "none"


def provenance(refresh: bool = False) -> dict:
    _, meta = load(refresh=refresh)
    return dict(meta)


if __name__ == "__main__":
    import sys

    p, m = load(refresh="--refresh" in sys.argv)
    print(json.dumps(m, indent=1))
    for when in ("1995-06-01", "2008-09-15", "2019-01-01", "2023-05-01",
                 "2024-09-17", "2026-09-15"):
        c, h = move_probability(when)
        print("  %s  exp_move %8s bp   P(cut) %6s  P(hike) %6s   [%s]"
              % (when,
                 "n/a" if expected_move_bp(when) is None else "%.1f" % expected_move_bp(when),
                 "n/a" if c is None else "%.2f" % c,
                 "n/a" if h is None else "%.2f" % h,
                 source_at(when)))
