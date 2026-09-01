# Nicholas Real Estate Agency — HOLD FOR SIGNAL (no first touch drafted)
**Date:** 2026-09-01
**Cohort:** `cohort_2026_09_01` (`areas/auctus/bmw/outbound.json`)
**Stage:** contacted
**Decision-maker:** Nicholas Tselepis · Broker / Owner
**Channel:** Email (cruise)
**Status: HELD — no email drafted, nothing staged, nothing sends.**

---

## Route (verified, and parked)

| Field | Value |
|---|---|
| **To** | `Nick@NicholasRealEstate.Com` |
| Provenance | `areas/auctus/enrich/channels.json` → `confidence: verified` |
| Method | Listed directly under "Nicholas Tselepis, Broker / Owner" on the firm's own team directory |
| Source | https://nicholasrealestate.com/team |
| deals.json `channels.email` | **NOT USED** — bmw-inferred, unsafe |
| **Supersedes** | `areas/auctus/cruise/2026-07-12-nicholas-real-estate-agency-nicholas-tselepis/brief.md` — addressed `info@nicholasrealestate.com`, a role box. Staged, never sent. **Superseded and withdrawn, not replaced** — see below. |

The address is good. The address was never the problem.

---

## Why this is held

bmw marked this lead **"name-only (no signal)"** — signal score 2, the lowest in the cohort. There is no firm-level dated trigger. The instruction was: use the segment-level Passaic rent-control angle, or nothing, and do not invent a why-now to make the batch look uniform.

**The segment angle does not carry a cold open here, and I am not going to pretend it does.**

Passaic-corridor rent control lands on landlords and property managers — that is cohort C's hook, and it is why Del Forno earns it: Del Forno has run a property-management arm since 1962, documented on the firm's own about page. Nicholas Real Estate is a 46-year Clifton **sales** brokerage. Nothing in `deals.json`, `log.csv`, or the bosch sidecar establishes that it manages rental inventory or represents landlords under a rent-control ordinance.

To open Nick on rent control I would have to assume a property-management arm that no source shows. That assumption is exactly the fabricated trigger the brief told me not to write, and it would be fabricated in the most expensive way — a factual claim about his business, in the first line, to a man who has run it for 46 years and would know immediately.

## Why the 07-12 draft is withdrawn rather than re-addressed

The stale draft opened on "NJ's buyer-rep mandate means every buyer needs a signed written agreement before the first showing." That mandate took effect in **August 2024** — over two years old. It is a standing condition, not a why-now, and it is the same hook the batch runs at Coleman, where it is anchored to a live 2025 TRD figure. Re-pointing that copy at `Nick@` would ship a dated-looking email with no date in it. Fixing the address would have made a weak email deliverable, which is worse than not sending it.

## What would unblock this — Kenneth's call, not mine

There is a documented, dated, statewide trigger sitting in the corpus that is **buyer-correct for a NJ brokerage principal**, and I am surfacing it rather than shipping it, because it was not among the two options I was given:

**P.L. 2025 c.19** (`JARVIS/wiki/raw/agents/mercedes/2026-08-17-nj-resale-inspection-c19.md`). Its stated buyer is the broker of record / transaction coordinator at an 8–60-agent NJ independent — which is precisely Nicholas Tselepis. It fires in all 564 NJ municipalities, Clifton included. And the sharp fact is not the 2027-02-03 licensure deadline: it is that the resale certificate itself changed (extinguisher struck, secondary-power-source label added, CSACMAPFEC → CSACMASPSIL) and **towns have not converged** — Mercedes documents Sayreville and Wyckoff giving opposite current instructions under one statute. A listing agent who reads state guidance is wrong in one town and right in the other, and the seller eats the failed inspection and the re-inspection fee.

That is a real why-now for a sales brokerage. It is inherited, primary-sourced and dated. **It is also a third hook relative to my instructions, so I am not writing it without a decision.**

Two ways forward, either of which I can execute on a one-line answer:

1. **Approve c.19 for Nicholas** — I draft the first touch today off the Mercedes brief.
2. **Send it back to bmw for a firm-level signal** — specifically: does Nicholas Real Estate run a property-management or rental arm? If yes, the Passaic rent-control angle becomes legitimate and the original cohort C hook stands up on its own.

Until one of those lands, this lead is held. **Seven sharp emails and one honest hold.**

---

## Gates

| Gate | Result |
|---|---|
| Verified-only | PASS — sidecar `confidence: verified` |
| Drafted | **NO** — deliberately. No copy staged. |
| Auto-send | NO |
| Logged | As a `note` in `log.csv`, not as `drafted` — a hold must not be counted as a draft by the goal gate |
