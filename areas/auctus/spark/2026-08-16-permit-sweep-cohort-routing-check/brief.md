# Spark — 08-16 Permit Sweep Cohort Routing Check

**Date:** 2026-08-16
**Cohort:** 22-24 permit-sweep leads added 2026-08-12 to 2026-08-15 (NJ independent brokerage, 8-60 agent segment)
**Upstream:** `areas/auctus/dyno/2026-08-16-outreach-draft-timing-miss-22-24-new-permit-swee/brief.md`
**Routing record:** `areas/auctus/bmw/outbound.json`

---

## Result: zero drafts. Nothing queued.

`routed.spark.count = 0` and `routed.spark.leads = []` in the dyno routing record.

No lead in this cohort cleared spark's gate. No SMS was drafted, no message was queued, nothing is pending Kenneth's approval. This is the correct outcome — the gate held.

---

## Why every lead was blocked

Three conditions must all be true before spark touches a lead:

| Condition | Status across this cohort |
|---|---|
| Phone verified | ✅ Most leads carry `"phone": "pass"` in per_lead |
| Explicit prior SMS consent on file | ❌ No `sms_consent` field exists on any per_lead record — the key is absent entirely |
| Prior channel already opened the thread | ✅/pending (cruise/apex drafts exist for 3 leads, but they haven't sent yet — even if consent existed, the prior touch hasn't landed) |

The consent field is the hard blocker. It's not that consent was checked and came back negative — the field was never captured. The pipeline sourced these leads from permit records and brokerage directories. Those sources don't carry SMS opt-in data. No fabricated consent record, no assumption of consent, no message.

---

## Prior channel touch doesn't unlock spark early

Cruise and apex have drafts ready for Wardell Realty (Joseph Pinto), Petra Best Realty (Enrique Hernandez), and Driftwood (Susan Montanti). Even if SMS consent were on file for any of them, spark cannot fire until Kenneth approves and those drafts send. Spark is a follow-up to an actual touch — not a parallel opener running alongside one.

---

## What would need to change for spark to fire on NJ brokerage leads

1. **Consent must be collected at source.** NJ brokerage contacts sourced from permit records or directories have no basis for SMS opt-in. The only path to consent is an inbound interaction — a reply, a form submission, a call where consent is explicitly given and logged — or an explicit opt-in mechanism on the outreach itself.

2. **Consent must be recorded in per_lead.** The routing record has no `sms_consent` field. Dyno needs a consent gate in the per_lead schema, not just in the spark description. Without a logged field, the gate has nothing to evaluate.

3. **Prior touch must have landed first.** Spark is the third step, not the second. Consent + delivered first touch are both prerequisites.

---

## Flagging back to dyno / Kenneth

- **Structural gap:** `sms_consent` is absent from the outbound.json per_lead schema. Dyno is currently evaluating phone validity but has no consent field to gate against. This means spark will return `count=0` on every future cohort sourced from permit sweeps or directory scrapes until consent collection is built into the lead source or intake flow.
- **No action for Kenneth to take on this cohort.** These leads don't need a spark decision — they need a call (lambo's queue) or an email/LinkedIn open first, then a consent mechanism if the relationship advances.
- **State entry logged below** for continuity.

---

## State entry

```
- 2026-08-16 | Permit-sweep cohort 08-12/08-15 (22-24 leads) — routed.spark=0, sms_consent field absent from all per_lead records, zero drafts produced. Consent gap flagged to dyno: per_lead schema needs sms_consent key. Prior touches (cruise/apex) not yet sent so early-touch condition also unmet. | slug: 2026-08-16-permit-sweep-cohort-routing-check
```
