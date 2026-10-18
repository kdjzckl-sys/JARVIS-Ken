#!/usr/bin/env python3
"""Response-time meter -- the Diagnostic exhibit kit for the response-time pitch.

Class C. Stdlib only, no model, no network, no keys.

WHAT IT ANSWERS
---------------
"How long does a new lead wait for a first touch?" -- from the prospect's OWN
export, not a benchmark. Two timestamps per lead (received, first touch) give
minutes-to-first-touch. The output is the number the response-time
presentation needs in week one:

  median and p90 minutes, % inside 5 min and inside 60 min,
  split by rep, by lead source, by hour of day and weekday (ET),
  and business hours vs after hours,
  plus the never-touched list and the five slowest.

Same terms as free-course lesson 13 (os/auctus/course/free-course/lessons/
13-measure-response-time.md): median, not mean, so one week-old lead doesn't
drag the number; the split usually says more than the total.

WHY DETERMINISTIC
-----------------
A model doing this arithmetic "in its head" returns a plausible median from
any input. This reads every row, says which rows it could not use and why,
and never drops a row silently:

  - blank first_touch_at      -> NEVER TOUCHED (listed, not in the stats)
  - touch before receipt      -> FLAGGED (clock or export fault; listed, not in the stats)
  - unparseable timestamp     -> REJECTED (listed with the bad value)
  - duplicate lead_id         -> FLAGGED (first row kept, the rest listed)

TIME ZONES
----------
Timestamps with an offset (Z, +00:00, -04:00) are taken as written. Naive
timestamps are read in --tz (default America/New_York, the repo's ET day
clock: jarvis-ui/apps/web/lib/day.mjs). Every bucket (hour, weekday, business
hours) is computed in ET so a 9pm Friday lead is filed under Friday 21:00, not
Saturday 01:00 UTC.

INPUT
  CSV with header: lead_id, received_at, first_touch_at, rep, source
  (rep and source may be blank -> "(none)")

USAGE
  python bin/auctus/response_meter.py export.csv                 # markdown to stdout
  python bin/auctus/response_meter.py export.csv --out-dir DIR --label acme
        # writes DIR/response-time-<label>.md and .json
  python bin/auctus/response_meter.py export.csv --json          # JSON to stdout

This is an exhibit computed on one firm's data. It is never a benchmark, a
result Auctus produced, or a claim about any other firm.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
REQUIRED = ("lead_id", "received_at", "first_touch_at", "rep", "source")
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
FAST, HOUR = 5.0, 60.0


def parse_ts(raw: str, tz: ZoneInfo) -> datetime:
    s = (raw or "").strip()
    if not s:
        raise ValueError("blank")
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    s = s.replace("T", " ", 1) if "T" in s else s
    for fmt in ("%Y-%m-%d %H:%M:%S%z", "%Y-%m-%d %H:%M%z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M",
                "%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M", "%m/%d/%Y %I:%M %p"):
        try:
            dt = datetime.strptime(s, fmt)
        except ValueError:
            continue
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=tz)
        return dt
    raise ValueError(f"unparseable timestamp {raw!r}")


def p90(values: list) -> float:
    """Nearest-rank 90th percentile: deterministic, no interpolation."""
    v = sorted(values)
    return v[max(0, math.ceil(0.9 * len(v)) - 1)]


def summarize(gaps: list) -> dict:
    if not gaps:
        return {"n": 0, "median_min": None, "p90_min": None, "pct_within_5": None, "pct_within_60": None}
    n = len(gaps)
    return {
        "n": n,
        "median_min": round(statistics.median(gaps), 1),
        "p90_min": round(p90(gaps), 1),
        "pct_within_5": round(100 * sum(g <= FAST for g in gaps) / n, 1),
        "pct_within_60": round(100 * sum(g <= HOUR for g in gaps) / n, 1),
    }


def business_hours(dt_et: datetime, start: int, end: int) -> bool:
    return dt_et.weekday() < 5 and start <= dt_et.hour < end


def measure(rows: list, tz: ZoneInfo = ET, bh_start: int = 8, bh_end: int = 18) -> dict:
    measured, never, flagged, rejected, dupes = [], [], [], [], []
    seen = set()
    for i, r in enumerate(rows, start=2):  # line 1 is the header
        lid = (r.get("lead_id") or "").strip() or f"(row {i})"
        if lid in seen:
            dupes.append({"lead_id": lid, "line": i})
            continue
        seen.add(lid)
        rep = (r.get("rep") or "").strip() or "(none)"
        src = (r.get("source") or "").strip() or "(none)"
        try:
            rec = parse_ts(r.get("received_at", ""), tz)
        except ValueError as e:
            rejected.append({"lead_id": lid, "line": i, "why": f"received_at: {e}"})
            continue
        rec_et = rec.astimezone(ET)
        if not (r.get("first_touch_at") or "").strip():
            never.append({"lead_id": lid, "rep": rep, "source": src,
                          "received_et": rec_et.strftime("%Y-%m-%d %H:%M")})
            continue
        try:
            touch = parse_ts(r["first_touch_at"], tz)
        except ValueError as e:
            rejected.append({"lead_id": lid, "line": i, "why": f"first_touch_at: {e}"})
            continue
        gap = (touch - rec).total_seconds() / 60.0
        if gap < 0:
            flagged.append({"lead_id": lid, "line": i, "gap_min": round(gap, 1),
                            "why": "first touch is BEFORE receipt -- clock or export fault"})
            continue
        measured.append({"lead_id": lid, "rep": rep, "source": src, "gap": gap,
                         "hour": rec_et.hour, "weekday": WEEKDAYS[rec_et.weekday()],
                         "bh": business_hours(rec_et, bh_start, bh_end),
                         "received_et": rec_et.strftime("%Y-%m-%d %H:%M")})

    def split(key, order=None):
        groups = {}
        for m in measured:
            groups.setdefault(m[key], []).append(m["gap"])
        keys = order if order else sorted(groups)
        return {str(k): summarize(groups[k]) for k in keys if k in groups}

    slowest = sorted(measured, key=lambda m: -m["gap"])[:5]
    return {
        "rows_in": len(rows),
        "overall": summarize([m["gap"] for m in measured]),
        "by_rep": split("rep"),
        "by_source": split("source"),
        "by_hour_et": split("hour", order=list(range(24))),
        "by_weekday_et": split("weekday", order=WEEKDAYS),
        "business_vs_after": {
            "business_hours": summarize([m["gap"] for m in measured if m["bh"]]),
            "after_hours": summarize([m["gap"] for m in measured if not m["bh"]]),
            "definition": f"business hours = Mon-Fri {bh_start:02d}:00-{bh_end:02d}:00 ET by receipt time",
        },
        "never_touched": never,
        "slowest_five": [{k: (round(v, 1) if k == "gap" else v) for k, v in m.items()
                          if k in ("lead_id", "rep", "source", "gap", "received_et")} for m in slowest],
        "flagged_negative_gap": flagged,
        "rejected": rejected,
        "duplicates": dupes,
    }


def _fmt(v, unit=""):
    return "-" if v is None else f"{v:g}{unit}"


def _table(title, d):
    out = [f"### {title}", "", "| | n | median | p90 | within 5 min | within 60 min |", "|---|---|---|---|---|---|"]
    for k, s in d.items():
        out.append(f"| {k} | {s['n']} | {_fmt(s['median_min'], ' min')} | {_fmt(s['p90_min'], ' min')} | "
                   f"{_fmt(s['pct_within_5'], '%')} | {_fmt(s['pct_within_60'], '%')} |")
    return out + [""]


def to_markdown(res: dict, label: str = "") -> str:
    o = res["overall"]
    out = [f"# Response time{(' -- ' + label) if label else ''}", "",
           "_Computed from this firm's own export. Not a benchmark, not a result Auctus produced._", ""]
    if o["n"]:
        out.append(f"**Median {o['median_min']:g} min to first touch** (p90 {o['p90_min']:g} min) across "
                   f"{o['n']} measured leads. {o['pct_within_5']:g}% answered inside 5 minutes, "
                   f"{o['pct_within_60']:g}% inside an hour.")
    else:
        out.append("**No lead could be measured.** See the lists below for why.")
    out.append(f"{len(res['never_touched'])} lead(s) have no first touch at all.")
    out.append("")
    out += _table("By rep", res["by_rep"])
    out += _table("By source", res["by_source"])
    out += _table("Business hours vs after hours (" + res["business_vs_after"]["definition"] + ")",
                  {k: v for k, v in res["business_vs_after"].items() if k != "definition"})
    out += _table("By weekday received (ET)", res["by_weekday_et"])
    out += _table("By hour received (ET)", {f"{int(h):02d}:00": s for h, s in res["by_hour_et"].items()})
    out += ["### Never touched", ""]
    out += [f"- {n['lead_id']} ({n['source']}, {n['rep']}) received {n['received_et']} ET"
            for n in res["never_touched"]] or ["- none"]
    out += ["", "### Five slowest", ""]
    out += [f"- {s['lead_id']}: {s['gap']:g} min ({s['source']}, {s['rep']}) received {s['received_et']} ET"
            for s in res["slowest_five"]] or ["- none"]
    probs = res["flagged_negative_gap"] + res["rejected"] + res["duplicates"]
    out += ["", "### Rows not in the stats", ""]
    if not probs:
        out.append("- none")
    for f in res["flagged_negative_gap"]:
        out.append(f"- line {f['line']} {f['lead_id']}: {f['why']} ({f['gap_min']:g} min)")
    for r in res["rejected"]:
        out.append(f"- line {r['line']} {r['lead_id']}: rejected, {r['why']}")
    for d in res["duplicates"]:
        out.append(f"- line {d['line']} {d['lead_id']}: duplicate lead_id, first row kept")
    return "\n".join(out) + "\n"


def read_csv(path: Path) -> list:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        rd = csv.DictReader(fh)
        missing = [c for c in REQUIRED if c not in (rd.fieldnames or [])]
        if missing:
            raise SystemExit(f"{path}: missing column(s) {', '.join(missing)} -- need {', '.join(REQUIRED)}")
        return list(rd)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Minutes to first touch from a lead export. Class C.")
    ap.add_argument("csv", type=Path)
    ap.add_argument("--tz", default="America/New_York", help="zone for timestamps WITHOUT an offset")
    ap.add_argument("--bh-start", type=int, default=8)
    ap.add_argument("--bh-end", type=int, default=18)
    ap.add_argument("--label", default="")
    ap.add_argument("--out-dir", type=Path)
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    a = ap.parse_args(argv)
    res = measure(read_csv(a.csv), ZoneInfo(a.tz), a.bh_start, a.bh_end)
    if a.out_dir:
        a.out_dir.mkdir(parents=True, exist_ok=True)
        stem = "response-time" + (f"-{a.label}" if a.label else "")
        (a.out_dir / f"{stem}.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
        (a.out_dir / f"{stem}.md").write_text(to_markdown(res, a.label), encoding="utf-8")
        print(f"wrote {a.out_dir / (stem + '.md')} and .json")
    elif a.json:
        print(json.dumps(res, indent=2))
    else:
        sys.stdout.write(to_markdown(res, a.label))
    return 0


if __name__ == "__main__":
    sys.exit(main())
