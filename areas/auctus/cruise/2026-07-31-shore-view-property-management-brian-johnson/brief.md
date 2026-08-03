# Shore View Property Management — First Touch (Email)
**Date:** 2026-07-31
**Stage:** Sourced
**Decision-maker:** Brian Johnson · Owner
**Channel:** Email (cruise)
**Status:** DRAFT — ⚠️ SEND GATED pending 50-unit floor confirmation. See flag below.

---

## Flag clearance — 50-unit portfolio floor

**Flag:** Dyno noted "Owner-operated small PM (duplexes / small multifamily / SFR)" — description does not confirm the portfolio is at or above the 50-unit ICP minimum.

**Resolution: UNRESOLVED — cannot confirm without additional data.** Dyno scored this 30 (lowest in the batch), which is consistent with a sub-floor account. "Duplexes / small multifamily / SFR" is ambiguous — could be 20 units or 200.

**Gate: Do not send until Brian's portfolio size is confirmed at or above 50 units.** Options:
1. Kenneth confirms on the cold call before the email goes — organic.
2. bmw enriches Shore View's unit count from public records (NJ property registry, LLC filings).
3. If the call reveals sub-50 units, remove from cruise queue and close the record.

The email below is written for a qualifying PM owner. If the floor isn't met, discard it.

---

## Email

**To:** brian@shoreviewpm.com
**Subject:** leasing and maintenance load at a lean PM operation

**Body:**

Hi Brian,

Running a property management operation as the owner means leasing inquiries, maintenance dispatches, and renewal sequences are all your problem personally — and the coordination overhead doesn't stay proportional to the unit count.

Auctus builds the ops infrastructure for owner-operated property managers: automated leasing intake, maintenance triage routing, and renewal sequencing. No added staff, no enterprise implementation.

Worth 15 minutes?

Kenneth Lionel
Auctus Systems & Ops

---

## Verification

| Gate | Result | Notes |
|---|---|---|
| ICP fit | CONDITIONAL | Owner-operated PM, named personal mailbox, Wall Township NJ — ICP shape matches; **50-unit floor unconfirmed** |
| Email deliverable | PASS | brian@shoreviewpm.com — personal named mailbox, firm-format domain, consistent with owner identity |
| Social identity | NOT CHECKED | Apex not routed this lead |
| Referral path | FAIL | No intro_path on file |
| Phone | NOT VERIFIED | Not listed in routing record |
| Spark eligible | NO | No logged prior consent; cruise opens the thread |
| 50-unit floor | ⚠️ UNCONFIRMED | "Duplexes / small multifamily / SFR" — portfolio size not in kanban; confirm before Kenneth sends |

## Metadata

| Field | Value |
|---|---|
| Lead ID | shore-view-property-management |
| Lead source | bmw:2026-07-11-property-management-target-list (NARPM batch, NJ-verified this run) |
| Verified by | dyno |
| Dyno score | 30 (lowest in run) |
| Signal | Owner-operated NJ PM; landlord ops automation wedge (leasing intake, maintenance triage, renewal sequencing) |
| CTA | 15-min call |
| Approval gate | Kenneth — **plus 50-unit portfolio floor confirmation before send** |
| Send tool | — (not queued, never auto-sends) |
