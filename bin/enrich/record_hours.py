"""Record a lead's business hours found by an agent (bosch's daily hours pass) into areas/auctus/enrich/hours.json.

Fails closed: no --source URL, an unparseable day, or a malformed time means nothing is written.
Only use hours a public page states (the business's own site, its Google Business / Yelp / BBB listing, read logged-out).
A day the source doesn't state is left out (UNKNOWN). Never infer hours from the industry: that is open_today.py's
separate, labelled "likely-open" tier.

  py -3.14 bin/enrich/record_hours.py --id <deal-id> --hours "mon-fri=09:00-17:00; sat=10:00-14:00; sun=closed" \
      --source https://... --method listing
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "areas/auctus/enrich/hours.json"
DEALS = ROOT / "areas/auctus/lambo/deals.json"
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def parse(spec):
    weekly = {d: None for d in DAYS}
    for part in [p.strip() for p in spec.split(";") if p.strip()]:
        if "=" not in part:
            raise ValueError(f"no '=' in {part!r}")
        days, val = [x.strip().lower() for x in part.split("=", 1)]
        if "-" in days:
            a, b = days.split("-", 1)
            if a not in DAYS or b not in DAYS:
                raise ValueError(f"bad day range {days!r}")
            i, j = DAYS.index(a), DAYS.index(b)
            span = [DAYS[k % 7] for k in range(i, i + ((j - i) % 7) + 1)]
        else:
            if days not in DAYS:
                raise ValueError(f"bad day {days!r}")
            span = [days]
        if val == "closed":
            spans = []
        else:
            spans = []
            for rng in val.split(","):
                m = re.fullmatch(r"\s*([01]\d|2[0-3]):([0-5]\d)-([01]\d|2[0-4]):([0-5]\d)\s*", rng)
                if not m:
                    raise ValueError(f"bad time range {rng!r} (use HH:MM-HH:MM, 24h)")
                o, c = f"{m.group(1)}:{m.group(2)}", f"{m.group(3)}:{m.group(4)}"
                if o >= c:
                    raise ValueError(f"open {o} is not before close {c}")
                spans.append([o, c])
        for d in span:
            weekly[d] = spans
    if all(v is None for v in weekly.values()):
        raise ValueError("no days given")
    return weekly


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True)
    ap.add_argument("--hours", required=True)
    ap.add_argument("--source", required=True)
    ap.add_argument("--method", default="listing", choices=["listing", "site", "phone"])
    a = ap.parse_args()
    if not re.match(r"https?://", a.source):
        sys.exit("refused: --source must be the URL of the public page that states the hours")
    ids = {d["id"] for d in json.loads(DEALS.read_text(encoding="utf-8"))["deals"]}
    if a.id not in ids:
        sys.exit(f"refused: no deal with id {a.id}")
    try:
        weekly = parse(a.hours)
    except ValueError as e:
        sys.exit(f"refused: {e}")
    store = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    store[a.id] = {"site": (store.get(a.id) or {}).get("site"), "status": "ok", "weekly": weekly, "method": a.method,
                   "confidence": "medium", "source": a.source,
                   "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(store, indent=1), encoding="utf-8")
    print(f"recorded {a.id}: " + ", ".join(f"{d}={'closed' if v == [] else (v and v[0][0] + '-' + v[0][1]) or '?'}" for d, v in weekly.items()))


if __name__ == "__main__":
    main()
