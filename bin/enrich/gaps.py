#!/usr/bin/env python3
"""
bosch enrichment queue builder -- Class C. No LLM, no keys, no network, no cost.

WHY THIS EXISTS
---------------
dyno.md:24 states the rule that created this lane:

    "A lead that clears nothing (ICP fail, or no cold channel -- a phone-only
     record routes nowhere until enrichment adds an email/social/referral) is
     blocked and routes nowhere."

bmw's verification gate requires a named DM + a direct PHONE. Email is explicitly
"an inference, not a fact" (bmw.md:197). So bmw ships phone-complete leads by
design -- and dyno can only fan those to spark, which is a FOLLOW-UP channel and
never a first touch. The result measured 2026-08-28: of 997 deals, 72% carry no
email at all and 86% carry no LinkedIn. Most of the pipeline routes NOWHERE.

This script decides WHO needs enrichment, deterministically, so the bosch agent
spends its context enriching instead of triaging. Ranking, gap detection, and
the outbound-window filter are arithmetic -- they must not cost a token.

WHAT IT DOES NOT DO
-------------------
It does not fetch anything, guess an address, or write to deals.json. It reads
the pipeline and emits a work queue. bosch does the finding; lambo owns
deals.json; this file owns neither.

USAGE
  python bin/enrich/gaps.py                     # top 25, human-readable
  python bin/enrich/gaps.py --limit 50 --json   # machine-readable for an agent
  python bin/enrich/gaps.py --gap email         # only leads missing an email
  python bin/enrich/gaps.py --stats             # pipeline-wide reachability read
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DEALS = REPO / "areas/auctus/lambo/deals.json"
SIDECAR = REPO / "areas/auctus/enrich/channels.json"

# dyno's outbound window == stage index 0 and 1 (config/pipelines.ts). A lead at
# 'replied' or beyond is human-owned; enriching it is a double-touch risk.
OUTBOUND_STAGES = {"sourced", "contacted"}

# Stage weight, mirroring pipelines.ts intent weighting: a contacted lead is
# further along, so completing its channels is worth more than a raw sourced one.
STAGE_WEIGHT = {"contacted": 16, "sourced": 8}

# An address that is a pattern inference rather than a caught mailbox. bmw marks
# these 'pattern-matched' or 'guessed' in prose; here we detect them structurally
# so a guess is never counted as a reachable channel.
PATTERN_LOCAL = re.compile(
    r"^(firstname|first|fname|lastname|lname|initial|f?\.?lastname)[._-]?", re.I
)
# A shared mailbox is a real address but NOT a decision-maker channel -- cruise
# writing to info@ is a cold email to a receptionist.
ROLE_LOCAL = re.compile(
    r"^(info|contact|hello|hi|admin|office|sales|support|team|inquiries|general|"
    r"reception|frontdesk|mail|email)$", re.I
)
# A status word parked in the email field. See memory: deals.json email = status
# string -- `channels.email` may hold a word like "unknown", not a mailbox.
STATUS_WORD = re.compile(
    r"^(unknown|none|n/?a|tbd|pending|not\s*found|missing|verified|unverified|"
    r"no\s*email|\(.*\))$", re.I
)


def classify_email(raw: str) -> str:
    """-> one of: missing | status_string | malformed | pattern | role | usable"""
    e = (raw or "").strip()
    if not e:
        return "missing"
    if STATUS_WORD.match(e):
        return "status_string"
    if "@" not in e or e.startswith("@") or e.endswith("@"):
        return "malformed"
    local, _, domain = e.partition("@")
    if "." not in domain:
        return "malformed"
    if PATTERN_LOCAL.match(local):
        return "pattern"
    if ROLE_LOCAL.match(local):
        return "role"
    return "usable"


def load_deals() -> list:
    if not DEALS.exists():
        sys.exit("queue: deals file not found at {}".format(DEALS))
    # utf-8-sig: a PowerShell-written BOM has silently emptied this store before.
    with DEALS.open(encoding="utf-8-sig") as fh:
        data = json.load(fh)
    deals = data.get("deals", data if isinstance(data, list) else [])
    if not isinstance(deals, list):
        sys.exit("queue: deals.json is not the expected shape")
    return deals


def load_sidecar() -> dict:
    if not SIDECAR.exists():
        return {}
    try:
        with SIDECAR.open(encoding="utf-8-sig") as fh:
            return (json.load(fh) or {}).get("leads", {}) or {}
    except (json.JSONDecodeError, OSError):
        # A broken sidecar must not stop the queue -- it just means nothing is
        # known to be enriched yet. Fail toward doing the work, not skipping it.
        return {}


def assess(deal: dict, enriched: dict):
    """Return a queue row for a lead that needs enrichment, else None."""
    if deal.get("stage") not in OUTBOUND_STAGES:
        return None
    qual = deal.get("qual") or {}
    if qual.get("disqualified"):
        return None

    ch = deal.get("channels") or {}
    prior = enriched.get(deal.get("id"), {}) or {}
    pch = prior.get("channels", {}) or {}

    # A channel counts as PRESENT only if it is actually actionable. The sidecar
    # can satisfy a gap that deals.json still shows as empty -- that is the whole
    # point of a sidecar (writing back into deals.json freezes bmw enrichment).
    email_state = classify_email(ch.get("email") or "")
    if email_state != "usable":
        side_state = classify_email((pch.get("email") or {}).get("value", ""))
        if side_state == "usable":
            email_state = "usable"

    has_email = email_state == "usable"
    has_social = bool(ch.get("linkedin") or pch.get("linkedin")
                      or ch.get("instagram") or ch.get("x") or ch.get("twitter"))
    has_referral = bool(ch.get("referral") or pch.get("referral"))
    # A harvested phone counts. phones.py writes it to the sidecar and never to
    # deals.json, so reading only the deal record would keep calling a lead
    # "phone-only unreachable" after we already found its number.
    side_phone = (pch.get("phone") or {}).get("value", "")
    has_phone = bool(str(ch.get("phone") or "").strip() or str(side_phone).strip())

    gaps = []
    if not has_email:
        gaps.append("email")
    if not has_social:
        gaps.append("social")
    if not has_referral:
        gaps.append("referral")
    if not gaps:
        return None

    # THE decisive field. Cold channels are email / social / referral. spark
    # (text) is follow-up-only and can never open a thread, so a phone-only lead
    # is unreachable no matter how good it is. These rank first, always.
    cold_channels = sum((has_email, has_social, has_referral))
    phone_only = cold_channels == 0 and has_phone

    score = 0
    score += 60 if phone_only else 0
    score += 20 if cold_channels == 1 else 0
    score += STAGE_WEIGHT.get(deal.get("stage"), 0)
    score += int(qual.get("score") or 0) // 4          # bmw fit/intent, damped
    score += 8 if email_state in ("pattern", "role", "status_string") else 0
    if prior.get("attempts"):
        # Already worked and still gapped: de-rank rather than loop on it. A lead
        # nobody can find an address for is a fact about the lead, not a to-do.
        score -= 25 * int(prior["attempts"])

    return {
        "id": deal.get("id"),
        "title": deal.get("title"),
        "subtitle": deal.get("subtitle") or "",
        "stage": deal.get("stage"),
        "score": score,
        "phone_only": phone_only,
        "cold_channels": cold_channels,
        "gaps": gaps,
        "email_state": email_state,
        "has_phone": has_phone,
        "attempts": int(prior.get("attempts") or 0),
        "source": deal.get("source") or "",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="bosch enrichment queue (Class C)")
    ap.add_argument("--limit", type=int, default=25)
    ap.add_argument("--gap", choices=["email", "social", "referral"],
                    help="only leads missing this specific channel")
    ap.add_argument("--phone-only", action="store_true",
                    help="only leads that route NOWHERE today")
    ap.add_argument("--json", action="store_true", dest="as_json")
    ap.add_argument("--stats", action="store_true")
    args = ap.parse_args()

    deals = load_deals()
    enriched = load_sidecar()
    rows = [r for r in (assess(d, enriched) for d in deals) if r]

    if args.stats:
        total = len(deals)
        window = [d for d in deals if d.get("stage") in OUTBOUND_STAGES
                  and not (d.get("qual") or {}).get("disqualified")]
        po = sum(1 for r in rows if r["phone_only"])
        states = {}
        for d in deals:
            s = classify_email(((d.get("channels") or {}).get("email") or ""))
            states[s] = states.get(s, 0) + 1
        print("deals total          {}".format(total))
        print("in outbound window   {}".format(len(window)))
        print("need enrichment      {}".format(len(rows)))
        print("  PHONE-ONLY (route nowhere today)  {}"
              "   <- dyno blocks every one of these".format(po))
        print("email field states:")
        for k in sorted(states, key=lambda k: -states[k]):
            print("  {:15} {:5}  ({:.0f}%)".format(k, states[k], states[k] / total * 100))
        return 0

    if args.gap:
        rows = [r for r in rows if args.gap in r["gaps"]]
    if args.phone_only:
        rows = [r for r in rows if r["phone_only"]]

    rows.sort(key=lambda r: (-r["score"], r["title"] or ""))
    rows = rows[: args.limit]

    if args.as_json:
        json.dump({"generated_by": "bin/enrich/gaps.py", "count": len(rows),
                   "queue": rows}, sys.stdout, indent=1)
        print()
        return 0

    if not rows:
        print("queue: nothing needs enrichment under these filters.")
        return 0
    print("{:>3}  {:>5}  {:38}  {:9}  gaps".format("#", "score", "lead", "stage"))
    for i, r in enumerate(rows, 1):
        flag = "PHONE-ONLY " if r["phone_only"] else ""
        print("{:>3}  {:>5}  {:38}  {:9}  {}{}".format(
            i, r["score"], (r["title"] or "")[:38], r["stage"],
            flag, "+".join(r["gaps"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
