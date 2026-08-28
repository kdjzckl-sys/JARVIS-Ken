#!/usr/bin/env python3
"""Load the Fortune 100/500/1000 enterprise target list into the Auctus pipeline.

Source of truth is areas/auctus/enterprise-targets/targets.csv (written by the
2026-08-27 research pass). This script is the ONLY thing that turns those rows
into deals.json records, so the two never drift: re-running re-derives every
field from the CSV.

Financial qualification is the point of this loader, not a decoration. Every
lead carries:
  - acv            : the conservative FIRST-contract value to Kenneth (low end
                     of the band, so pipeline math is never inflated)
  - acv_band       : the realistic range, in notes
  - customer_value : what the buyer gets, with the arithmetic shown
  - basis          : the comparable that sets the price, named
A lead with no defensible economics on BOTH sides is loaded `disqualified`, not
dropped, so the reasoning survives and nobody re-adds it in three months.

Contract with the rest of the stack:
  - writes deals.json THROUGH write_json_atomic (UTF-8, LF, no BOM) -- the BOM
    was the 2026-08 corruption trigger that wiped phone_verified
  - appends a durable row to log.csv per inserted deal, so the load survives a
    deals.json rebuild from the BMW CSVs
  - NEVER writes `channels` -- there are no verified contacts for these accounts
    yet, and a placeholder string in channels.email is the exact shape of the
    "email = status string" bug. Contact discovery is BMW's verify gate.
  - idempotent: existing ids are updated in place, never duplicated
  - fail-closed: any error aborts BEFORE the atomic replace

Usage:
  python bin/auctus/load-enterprise-targets.py            # dry run, writes nothing
  python bin/auctus/load-enterprise-targets.py --apply
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "bin", "loops", "gates"))
from _atomic_json import write_json_atomic  # noqa: E402

TARGETS = os.path.join(REPO, "areas", "auctus", "enterprise-targets", "targets.csv")
DEALS = os.path.join(REPO, "areas", "auctus", "lambo", "deals.json")
LOG = os.path.join(REPO, "areas", "auctus", "lambo", "log.csv")

TODAY = "2026-08-27"
SOURCE = "enterprise:2026-08-27-fortune-propsignal-wsos"

# --- Financial qualification model ------------------------------------------
# acv_low/acv_high are the realistic FIRST contract, priced against a NAMED
# comparable -- not a wish. Public comps used, all annual:
#   corp-dev / deal sourcing : Grata ~$25-60k, Sourcescrub ~$25-50k,
#                              DealCloud ~$50-150k
#   land / parcel data       : Regrid, LandGlide, CoStar Land, Lightbox
#                              ~$10-40k at division scale
#   agent seat tools         : $50-150 / seat / month
# Tier defaults; per-account overrides below carry the specific arithmetic.
TIER_MODEL = {
    "1-serial-acquirer": dict(
        acv_low=35000, acv_high=75000, fit=68,
        comp="Grata / Sourcescrub / DealCloud corp-dev seat pricing ($25-150k)",
        value="Corp-dev analyst time is the cheap half. The real number is auction "
              "avoidance: a proprietary (non-brokered) deal typically clears 1-2 turns "
              "of EBITDA below a banker-run process, so ONE additional proprietary "
              "tuck-in per year is worth multiples of any software price.",
    ),
    "2-middle-market-ib": dict(
        acv_low=40000, acv_high=120000, fit=56,
        comp="DealCloud team deployment ($50-150k) at one coverage group",
        value="Coverage bankers are paid on mandates won. Surfacing private targets "
              "ahead of a competing pitch converts directly into mandate share.",
    ),
    "1-homebuilder-land": dict(
        acv_low=18000, acv_high=35000, fit=66,
        comp="Division-scale land/parcel data (Regrid, LandGlide, CoStar Land) $10-40k",
        value="Land is bought at a negotiated price. A 2-3% price edge on a single "
              "$5M parcel is $100-150k -- several times the annual license -- and a "
              "division buys many parcels a year.",
    ),
    "2-cre-brokerage": dict(
        acv_low=28000, acv_high=60000, fit=54,
        comp="Capital-markets team data seat, CoStar/Lightbox adjacent",
        value="Investment-sales teams win on being first to a motivated owner. "
              "Owner-intent scoring compresses time-to-first-call.",
    ),
    "3-resi-channel": dict(
        acv_low=45000, acv_high=90000, fit=50,
        comp="Per-seat agent tooling at $75/seat/mo, 50-100 seat pilot",
        value="Licensed as a platform add-on the brokerage resells to its agents, "
              "so distribution is theirs and acquisition cost is near zero.",
    ),
    "5-data-incumbent": dict(
        acv_low=0, acv_high=0, fit=30,
        comp="n/a -- not a software sale",
        value="Data partnership or acquisition conversation. No seat revenue.",
    ),
    "3-alts": dict(
        acv_low=0, acv_high=0, fit=32,
        comp="n/a", value="In-house origination already built.",
    ),
    "4-acquirer": dict(
        acv_low=0, acv_high=0, fit=30,
        comp="n/a", value="Exit / partner track, not a customer.",
    ),
    "4-killed-sfr": dict(
        acv_low=0, acv_high=0, fit=12,
        comp="n/a", value="No sourcing problem to sell into.",
    ),
    "killed": dict(
        acv_low=0, acv_high=0, fit=10,
        comp="n/a", value="Disqualified on fit and procurement.",
    ),
}

# Per-account economics where the arithmetic is specific and evidenced.
OVERRIDES = {
    "Arthur J. Gallagher": dict(
        acv_low=60000, acv_high=120000, fit=78, budget=True,
        value="48 acquisitions closed in 2024. At that cadence the sourcing "
              "function is a standing, funded operation, not a project. If the "
              "product surfaces ONE additional proprietary agency per year and "
              "that agency clears one turn of EBITDA below an auction, the saving "
              "on a $10M-EBITDA target at ~10x is ~$10M. Software at $60-120k is "
              "rounding error against that -- this is the strongest ROI case on "
              "the list.",
        comp="DealCloud enterprise corp-dev deployment ($50-150k); justified by "
             "deal count, not by seat count",
    ),
    "Republic Services": dict(
        acv_low=45000, acv_high=90000, fit=72, budget=True,
        value="Rolls up owner-operated local haulers -- private, no banker, and "
              "genuinely absent from Capital IQ. Nobody is selling them "
              "origination software, so this is a greenfield budget line rather "
              "than a displacement fight.",
        comp="Grata / Sourcescrub corp-dev seat pricing, uplifted for exclusivity",
    ),
    "D.R. Horton": dict(
        acv_low=25000, acv_high=45000, fit=76, budget=True,
        value="Bought $5.9B of land and finished lots in FY2025 and controls "
              "$26.0B of lots. Spread across ~100 divisions that is roughly "
              "$50-60M of land per division per year. A 2% price edge on that "
              "spend is ~$1M per division. A $25-45k license against a $1M edge "
              "is the easiest yes on the list -- and the division manager can "
              "approve it without corporate procurement.",
        comp="Division-scale land data (CoStar Land / Lightbox), priced per division",
    ),
    "Marcus & Millichap": dict(
        acv_low=50000, acv_high=95000, fit=74, budget=True,
        value="~1,700 agents whose whole job is cold-calling private middle-market "
              "owners. M&M's private-client book is largely $1-10M assets; at a "
              "2-3% commission a single $5M transaction grosses roughly $100-150k. "
              "One incremental listing per agent per year across even a 60-agent "
              "pilot region dwarfs the license. ASSUMPTION: commission rate and "
              "incremental-listing lift are modelled, not observed -- validate in "
              "the pilot before quoting them back.",
        comp="Per-seat agent tooling, 50-100 seat regional pilot at $75/seat/mo",
    ),
    "Lennar": dict(acv_low=25000, acv_high=45000, fit=70, budget=True,
        value="82,500+ closings in 2025 on a deliberately land-light model, which "
              "makes sourcing -- not capital -- the binding constraint. Same "
              "per-division arithmetic as D.R. Horton.",
        comp="Division-scale land data, priced per division"),
    "Century Communities": dict(acv_low=15000, acv_high=30000, fit=72, budget=True,
        value="Same land-sourcing arithmetic at smaller scale, but the decision is "
              "faster and the logo still reads as enterprise to the next buyer. "
              "Cheapest path to a reference customer on this list.",
        comp="Division-scale land data at F1000 builder scale"),
    "Marsh & McLennan": dict(acv_low=50000, acv_high=100000, fit=66, budget=True,
        value="MMA is the tuck-in vehicle sourcing sub-$50M agencies. Same "
              "auction-avoidance economics as Gallagher, one rung smaller.",
        comp="DealCloud team deployment inside MMA, not corporate MMC"),
    "Brown & Brown": dict(acv_low=45000, acv_high=90000, fit=70, budget=True,
        value="~30-40 agency tuck-ins a year. Same succession-driven sourcing "
              "thesis as Gallagher, with a thinner corp-dev bench -- which argues "
              "FOR tooling rather than against it.",
        comp="Grata / Sourcescrub corp-dev seat pricing"),
    "Houlihan Lokey": dict(acv_low=60000, acv_high=140000, fit=62,
        value="#1 in US mid-market M&A by deal count, $2.39B advisory fees. Fee "
              "per mandate is large enough that a single incremental mandate pays "
              "for a firmwide license many times over. Offsetting risk: a mature "
              "internal CRM means this is displacement, and displacement sales are "
              "long.",
        comp="DealCloud multi-team deployment"),
}

DISQUALIFY_TIERS = {"killed", "4-killed-sfr"}
NO_REVENUE_TIERS = {"5-data-incumbent", "3-alts", "4-acquirer"}


def slug(name):
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s[:60]


def band_for(score):
    if score >= 65:
        return "hot"
    if score >= 40:
        return "warm"
    return "cold"


def build_records():
    out = []
    with open(TARGETS, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            tier = row["tier"]
            model = dict(TIER_MODEL.get(tier, TIER_MODEL["killed"]))
            model.setdefault("budget", False)
            model.update(OVERRIDES.get(row["company"], {}))

            product = "PropSignal" if row["product"] == "propsignal" else "Wall Street OS"
            disq = tier in DISQUALIFY_TIERS
            no_rev = tier in NO_REVENUE_TIERS
            fit = int(model["fit"])
            score = fit  # intent is 0 -- nothing inbound on any of these yet

            rank = row["fortune_rank"].strip()
            if rank:
                fortune = "Fortune #%s" % rank
                if row["revenue_usd_b"].strip():
                    fortune += " ($%sB revenue)" % row["revenue_usd_b"].strip()
            else:
                fortune = "Fortune 1000 tier (rank UNVERIFIED -- verify before outreach)"

            acv_low = int(model["acv_low"])
            acv_high = int(model["acv_high"])

            econ = []
            if acv_low:
                econ.append("MY SIDE: first contract $%s-%sk/yr, priced against %s."
                            % (acv_low // 1000, acv_high // 1000, model["comp"]))
            else:
                econ.append("MY SIDE: no seat revenue -- %s" % model["comp"])
            econ.append("THEIR SIDE: %s" % model["value"])

            notes_parts = [
                "PRODUCT: %s." % product,
                "%s." % fortune,
                "ENTRY POINT: %s -- sell to the business unit, not the company. "
                "A departmental buy stays under the threshold that triggers "
                "corporate procurement and the SOC 2 security review."
                % row["business_unit"],
                "FIT: %s" % row["fit_thesis"].rstrip("."),
                "RISK: %s" % (row["disqualifier"].rstrip(".") or "none recorded"),
            ]
            notes_parts += econ
            notes_parts.append(
                "READINESS GATE: not sellable until PropSignal P0-1/P0-2 (auth + RLS) "
                "close and the Wall Street OS cross-layer join fires; SOC 2 Type 2 is "
                "a contract prerequisite at most F500/F1000 procurement."
            )
            notes_parts.append("src: 2026 Fortune 500 (pub 2026-07-28) + "
                               "areas/auctus/enterprise-targets/fortune-target-list.md")

            if disq:
                reason = row["disqualifier"] or "killed in the 2026-08-27 research pass"
                next_action = "Do not work. Recorded so it is not re-added."
            elif no_rev:
                reason = ""
                next_action = "Partner / exit track -- not an outreach target"
            else:
                reason = ""
                next_action = "Identify decision-maker (BMW verify gate: name + direct phone)"

            rec = {
                "id": "ent-" + slug(row["company"]),
                "title": row["company"],
                "subtitle": "%s -- %s" % (product, row["business_unit"]),
                "stage": "sourced",
                "acv": acv_low or None,
                "next_action": next_action,
                "next_touch": "",
                "source": SOURCE,
                "priority": None,
                "qual": {
                    "fit": fit,
                    "intent": 0,
                    "score": score,
                    "band": band_for(score),
                    "checklist": {
                        "budget": bool(model["budget"]),
                        "authority": bool(row["business_unit"].strip()),
                        "need": not (disq or no_rev),
                        "timeline": False,
                    },
                    "disqualified": disq,
                    "reason": reason,
                },
                "notes": " | ".join(notes_parts),
                "created": TODAY,
                "updated": TODAY,
            }
            out.append(rec)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    recs = build_records()
    with open(DEALS, encoding="utf-8") as f:
        store = json.load(f)
    existing = {d["id"]: d for d in store["deals"]}

    new = [r for r in recs if r["id"] not in existing]
    upd = [r for r in recs if r["id"] in existing]

    active = [r for r in recs if not r["qual"]["disqualified"] and r["acv"]]
    pipeline_value = sum(r["acv"] for r in active)

    print("Enterprise target load -- %s" % ("APPLY" if args.apply else "DRY RUN"))
    print("-" * 66)
    print("  parsed from targets.csv : %d" % len(recs))
    print("  new deals               : %d" % len(new))
    print("  existing (update)       : %d" % len(upd))
    print("  disqualified (recorded) : %d"
          % sum(1 for r in recs if r["qual"]["disqualified"]))
    print("  no-revenue (partner)    : %d"
          % sum(1 for r in recs if not r["acv"] and not r["qual"]["disqualified"]))
    print("  FINANCIALLY QUALIFIED   : %d" % len(active))
    print("  weighted pipeline (low) : $%s" % format(pipeline_value, ","))
    print()
    for r in sorted(active, key=lambda x: -x["qual"]["score"])[:8]:
        print("   %-26s fit %2d  $%-7s %s"
              % (r["title"][:26], r["qual"]["fit"], format(r["acv"], ","),
                 r["subtitle"][:44]))

    if not args.apply:
        print("\n  dry run -- nothing written. re-run with --apply")
        return 0

    for r in recs:
        if r["id"] in existing:
            existing[r["id"]].update(r)
        else:
            store["deals"].append(r)
    store["updated"] = TODAY

    write_json_atomic(DEALS, store)

    with open(LOG, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        for r in new:
            w.writerow([TODAY, r["title"], "sourced", "", "sourced",
                        r["acv"] or "", SOURCE,
                        "enterprise target load (%s)" % r["subtitle"]])

    print("\n  [applied] deals.json now %d deals; %d rows appended to log.csv"
          % (len(store["deals"]), len(new)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
