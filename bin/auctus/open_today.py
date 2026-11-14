"""Which pipeline leads are open TODAY (Eastern time), ranked for calling. Deterministic, no LLM, Class C.

Kenneth, 2026-11-14: "all the leads in the pipeline where the business is open today put them at the top of the list
and keep this as a loop for the agents to do everyday".

Reads deals.json and the hours sidecar (bin/enrich/hours.py), writes areas/auctus/lambo/open-today.json:
  1. open now        (closing soonest first: call them before they close)
  2. opens later today
  3. hours unknown   (the site posts no hours; never assumed closed)
  4. closed today
Within a group: contacted before sourced, then the existing deals.json order. Only leads with a phone count as callable.
The cockpit (/pipeline board and /dial queue) reads this file to put open-today leads first; that wiring is ANVIL's.

  py -3.14 bin/auctus/open_today.py            # write the file, print the top 25
  py -3.14 bin/auctus/open_today.py --top 50
"""
import argparse
import datetime as dt
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEALS = ROOT / "areas/auctus/lambo/deals.json"
HOURS = ROOT / "areas/auctus/enrich/hours.json"
OUT = ROOT / "areas/auctus/lambo/open-today.json"
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def et_now():
    """US Eastern without tzdata: EDT from the 2nd Sunday of March 02:00 to the 1st Sunday of November 02:00."""
    u = dt.datetime.now(dt.timezone.utc)
    y = u.year
    mar1 = dt.datetime(y, 3, 1)
    start = mar1 + dt.timedelta(days=(6 - mar1.weekday()) % 7 + 7, hours=7)       # 2nd Sun Mar, 07:00 UTC = 02:00 EST
    nov1 = dt.datetime(y, 11, 1)
    end = nov1 + dt.timedelta(days=(6 - nov1.weekday()) % 7, hours=6)             # 1st Sun Nov, 06:00 UTC = 02:00 EDT
    naive = u.replace(tzinfo=None)
    off = -4 if start <= naive < end else -5
    return u + dt.timedelta(hours=off), off


# Weekend norms by kind of business, used ONLY when a lead has no posted hours. Labelled "likely-open (industry norm,
# unverified)" and ranked below every verified open lead. Weekdays need no norm: hours-unknown leads keep stage order.
WEEKEND_LIKELY = {   # whole-word matches only ("spa" must not match "space"); no bare "broker" (mortgage/insurance shut Sat)
    "sat": [r"real estate", r"realty", r"realtors?", r"real estate brokerage", r"homes", r"properties", r"property management",
            r"car wash", r"auto (?:body|repair|group|sales)", r"dealership", r"restaurant", r"salon", r"spa",
            r"fitness", r"gym", r"veterinary", r"pet care", r"emergency", r"urgent care", r"dental", r"landscaping",
            r"movers?", r"moving", r"self storage"],
    "sun": [r"real estate", r"realty", r"realtors?", r"homes", r"car wash", r"restaurant", r"emergency", r"urgent care",
            r"veterinary"],
}
_RX = {day: [(k, re.compile(r"\b" + k + r"\b", re.I)) for k in kws] for day, kws in WEEKEND_LIKELY.items()}


def likely_open(d, day):
    rxs = _RX.get(day)
    if not rxs:
        return None
    blob = " ".join(str(d.get(k) or "") for k in ("title", "subtitle", "source")).replace("-", " ")
    return next((k.replace("?", "").replace(r"(?:", "(") for k, rx in rxs if rx.search(blob)), None)


def phone_of(d):
    ch = d.get("channels") or {}
    p = ch.get("phone") if isinstance(ch, dict) else None
    if isinstance(p, dict):
        p = p.get("value")
    return p if isinstance(p, str) and any(c.isdigit() for c in p) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=25)
    a = ap.parse_args()
    now, off = et_now()
    day = DAYS[now.weekday()]
    hhmm = now.strftime("%H:%M")
    deals = [d for d in json.loads(DEALS.read_text(encoding="utf-8"))["deals"]
             if d.get("stage") not in ("lost", "won", "closed", "disqualified")]
    hours = json.loads(HOURS.read_text(encoding="utf-8")) if HOURS.exists() else {}

    rows = []
    for i, d in enumerate(deals):
        h = hours.get(d["id"]) or {}
        spans = (h.get("weekly") or {}).get(day) if h.get("status") == "ok" else None
        if spans:
            open_now = any(o <= hhmm < c for o, c in spans)
            later = [o for o, c in spans if o > hhmm]
            if open_now:
                group, key = 1, min(c for o, c in spans if o <= hhmm < c)
                status = "open-now"
            elif later:
                group, key, status = 2, min(later), "opens-later"
            else:
                group, key, status = 5, "", "closed-for-today"     # hours today already over
        elif spans == []:
            group, key, status = 5, "", "closed-today"
        elif likely_open(d, day):
            group, key, status = 3, "", "likely-open"
        else:
            group, key, status = 4, "", "unknown"
        rows.append({
            "id": d["id"], "title": d.get("title"), "stage": d.get("stage"), "phone": phone_of(d),
            "status": status, "hours_today": ", ".join(f"{o}-{c}" for o, c in spans) if spans else None,
            "hours_source": h.get("source"), "confidence": h.get("confidence"),
            "why": ("industry norm, unverified: " + likely_open(d, day)) if status == "likely-open" else None,
            "_k": (group, key, 0 if d.get("stage") != "sourced" else 1, i),
        })
    rows.sort(key=lambda r: r["_k"])
    for r in rows:
        r.pop("_k")
    callable_rows = [r for r in rows if r["phone"]]
    counts = {}
    for r in callable_rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    out = {
        "date": now.strftime("%Y-%m-%d"), "weekday": day, "et_time": hhmm, "utc_offset": off,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "rule": "open now (closing soonest) > opens later today > hours unknown > closed today; contacted before sourced",
        "callable_counts": counts, "hours_coverage": f"{sum(1 for v in hours.values() if v.get('status') == 'ok')} of {len(deals)} leads",
        "leads": rows,
    }
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{out['date']} ({day}) {hhmm} ET  callable: {counts}  hours known: {out['hours_coverage']}")
    for r in callable_rows[: a.top]:
        print(f"  {r['status']:16} {r['hours_today'] or '':13} {r['stage']:9} {str(r['title'])[:44]:44} {r['phone']}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
