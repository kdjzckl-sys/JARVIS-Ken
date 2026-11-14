"""Today's queue for bosch's daily hours lookup (workload auctus-hours-lookup, ratified by Kenneth 2026-11-14).
Deterministic, Class C. Picks leads whose hours are still unknown after the website pass, contacted before sourced,
callable only (has a phone), and skips any lead an agent already looked up in the last 30 days.

  py -3.14 bin/enrich/hours_queue.py            # print the next 60 as JSON lines: {id, title, phone, site, city}
  py -3.14 bin/enrich/hours_queue.py --n 20
"""
import argparse
import datetime as dt
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEALS = ROOT / "areas/auctus/lambo/deals.json"
HOURS = ROOT / "areas/auctus/enrich/hours.json"
LOOKED = ROOT / "areas/auctus/enrich/hours-lookups.jsonl"   # one line per agent lookup, found or not (the agent appends)


def phone_of(d):
    ch = d.get("channels") or {}
    p = ch.get("phone") if isinstance(ch, dict) else None
    if isinstance(p, dict):
        p = p.get("value")
    return p if isinstance(p, str) and any(c.isdigit() for c in p) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=60)
    a = ap.parse_args()
    deals = [d for d in json.loads(DEALS.read_text(encoding="utf-8"))["deals"]
             if d.get("stage") not in ("lost", "won", "closed", "disqualified")]
    hours = json.loads(HOURS.read_text(encoding="utf-8")) if HOURS.exists() else {}
    recent = set()
    if LOOKED.exists():
        cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=30)
        for line in LOOKED.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
                if dt.datetime.fromisoformat(r["at"]) >= cutoff:
                    recent.add(r["id"])
            except Exception:
                continue
    picks = []
    for i, d in enumerate(deals):
        h = hours.get(d["id"]) or {}
        if h.get("status") == "ok" or d["id"] in recent or not phone_of(d):
            continue
        city = ""
        m = re.search(r"·\s*([A-Z][A-Za-z .'-]+,\s*(?:NJ|NY|CT|PA|FL|TX|CA|MA))\b", str(d.get("notes") or ""))
        if m:
            city = m.group(1)
        picks.append(((0 if d.get("stage") != "sourced" else 1, i),
                      {"id": d["id"], "title": d.get("title"), "phone": phone_of(d), "site": h.get("site"), "city": city}))
    picks.sort(key=lambda x: x[0])
    for _, p in picks[: a.n]:
        print(json.dumps(p, ensure_ascii=False))


if __name__ == "__main__":
    main()
