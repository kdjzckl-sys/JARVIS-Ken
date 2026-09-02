# Spark brief — NJ Title & Settlement batch (bmw:2026-09-01-nj-title-settlement-targets)

**Run date:** 2026-09-02  
**Source batch:** `bmw:2026-09-01-nj-title-settlement-targets` (25 leads)  
**Upstream dyno brief:** `areas/auctus/dyno/2026-09-02-route-the-25-bmw-verified-nj-title-and-settlemen/brief.md`

---

## Compliance gate result: BLOCKED — 0 drafts produced

**No messages drafted. No messages queued. This is correct.**

### Gate failure: `sms_consent` — blank for all 25 leads

Spark is consent-gated, phone-valid, and follow-up-only. All three must clear. This batch fails on two:

| Gate | Result | Detail |
|---|---|---|
| `sms_consent` logged | **FAIL** | Dyno routing record explicitly states `sms_consent` blank for all 25 leads. No exceptions. |
| Prior channel touch | **FAIL** | The 2 cruise-cleared leads (North Star Title, Mega Title) have cruise sequences *queued* — not sent, not approved, not delivered. No thread is open. A queued draft is not a prior touch. |
| Phone valid | PASS (partial) | 14 of 25 have a verified direct phone on record |

A failure on any single gate is a hard stop. This batch fails two. Drafting on a lead without logged consent is a TCPA violation — not a bad look, a legal liability. The gate holds.

---

## What would unlock spark on this batch

Two conditions must both be true before spark re-evaluates any lead here:

**1. Cruise or apex opens the thread and gets a response — OR — at minimum, the sequence fires and enough time has passed for spark to function as a genuine follow-up (not a simultaneous blast).**

The two cruise-eligible leads:
- `north-star-title-agency-llc` — Dave @ dave@northstartitle.com
- `mega-title-llc` — Samah @ samah@megatitle.com

Once cruise sends (post-approval) and a follow-up interval passes with no reply, spark becomes structurally eligible — but only if condition 2 is also met.

**2. Explicit SMS consent is collected and logged in deals.json for each lead individually.**

This cannot be assumed, inferred from a phone number, or inferred from a reply to a different channel. Consent must be prior, express, and on record. Until that record exists, spark is closed for every lead in this batch regardless of channel activity.

---

## Flagged back to dyno

- All 25 leads: `sms_consent` = blank → spark permanently blocked until consent is logged
- The 2 cruise-cleared leads: revisit spark eligibility after (a) cruise sequence fires + approved send, (b) a follow-up window elapses, AND (c) consent is on record
- The 23 phone-only blocked leads: bosch enrichment can unlock apex/cruise, but unless consent is collected at some point in that process, spark stays blocked regardless

---

## Drafts produced

**0**

No text was drafted. No queue entry was created. This brief is the full output of this spark run.

---

*spark — Auctus SMS/WhatsApp follow-up channel | TCPA-compliant | draft-only, never auto-send*
