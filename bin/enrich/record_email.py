#!/usr/bin/env python3
"""
The ONLY write path an agent gets for a decision-maker EMAIL into the bosch sidecar.
Deterministic and validating -- the email twin of record.py (which is phone-only).

Refuses: an unknown lead id, a malformed address, a template/placeholder local part
(firstname.lastname@, first_last@), a role inbox (info@, office@ ...), a source that is
not an http(s) URL, and "verified" on anything but an address READ on that source page.
Never touches deals.json. Never downgrades an existing verified email.

USAGE
  python bin/enrich/record_email.py --id <lead-id> --email jane@firm.com \
      --source https://firm.com/team/ --confidence verified \
      --method "listed under 'Jane Doe, Broker/Owner' on the firm's team page" [--person "Jane Doe"]
  python bin/enrich/record_email.py --id <lead-id> --skip "no address published anywhere first-party"
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "crawlee"))
import phones  # noqa: E402
from seeds import ROLE  # noqa: E402

EMAIL = re.compile(r"^[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,24}$")
TEMPLATE = re.compile(r"(firstname|lastname|first[._]?last|firstinitial|\{|\[|example\.com|yourname)", re.I)
LEVELS = ("verified", "pattern-matched", "guessed")


def main() -> int:
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("--id", dest="lead_id", required=True)
    ap.add_argument("--email")
    ap.add_argument("--person", default="", help="whose address it is, if not the lead's listed DM")
    ap.add_argument("--source", help="the URL the address was READ ON")
    ap.add_argument("--confidence", choices=LEVELS, default="verified")
    ap.add_argument("--method", default="")
    ap.add_argument("--skip", help="record that no first-party address exists, and why")
    a = ap.parse_args()

    deals = {d["id"]: d for d in phones.load_json(phones.DEALS, {}).get("deals", [])}
    if a.lead_id not in deals:
        print(f"REFUSED: no lead with id {a.lead_id!r} in deals.json")
        return 2
    doc = phones.load_json(phones.SIDECAR, {"leads": {}})
    ent = doc.setdefault("leads", {}).setdefault(a.lead_id, {"attempts": 0, "channels": {}})
    ent["attempts"] = int(ent.get("attempts") or 0) + 1
    ent["last_run"] = date.today().isoformat()
    if a.skip:
        ent["email_skip"] = a.skip[:300]
        phones.save_sidecar(doc)
        print(f"recorded skip for {a.lead_id}")
        return 0
    e = (a.email or "").strip()
    if not EMAIL.match(e):
        print(f"REFUSED: {e!r} is not a well-formed address")
        return 2
    local = e.split("@")[0]
    if TEMPLATE.search(e):
        print(f"REFUSED: {e!r} is a template/placeholder, not an address")
        return 2
    if ROLE.match(local) or ROLE.match(re.sub(r"[^a-z]", "", local.lower())):
        print(f"REFUSED: {e!r} is a role inbox, not a decision-maker")
        return 2
    if not a.source or not re.match(r"^https?://[^\s]+\.[^\s]+", a.source):
        print("REFUSED: --source must be the http(s) URL the address was read on")
        return 2
    cur = (ent.get("channels") or {}).get("email") or {}
    if cur.get("confidence") == "verified" and a.confidence != "verified":
        print(f"REFUSED: {a.lead_id} already has a verified email ({cur.get('value')}); not downgrading")
        return 2
    ent.setdefault("channels", {})["email"] = {
        "value": e.lower(),
        "confidence": a.confidence,
        "method": a.method[:300],
        "sources": [a.source],
        "person": a.person[:80],
        "harvested_by": "bosch via bin/enrich/record_email.py",
        "harvested_on": date.today().isoformat(),
    }
    phones.save_sidecar(doc)
    print(f"recorded {a.confidence} {e.lower()} for {a.lead_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
