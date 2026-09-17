# Cycle Diagnostic — demo-brokerage

> ## ⚠ SYNTHETIC — MECHANISM DEMO, NOT A CASE STUDY
> Every figure below is generated from seed `20260916`. It describes no real firm, no real engagement and no real result. It exists to show what the diagnostic produces, and it may not be cited as evidence of anything.

*Generated 2026-09-17 from 1796 stage events across 420 opportunities. Every figure below is computed from your own data; nothing is benchmarked against an industry average.*

## 1. What your cycle actually is

**lead → agreement_signed: 31d**

**Conversion of decided opportunities: 20%** (81 signed, 326 died before signing).

Those two numbers are quoted together and always will be. A sales cycle shortens beautifully if you stop working the hard deals, so a cycle time without a conversion rate beside it is half a fact and the wrong half.

Measured by survival curve over 94 opportunities, of which 13 are still in flight. Deals still open are counted as *at least* their current age rather than dropped — dropping them is the standard way this number gets reported, and it understates every cycle it touches, because the deals still open are the slow ones. Opportunities that died before signing are excluded from the cycle figure entirely and counted in the conversion figure instead.

## 2. Where the days sit

| Stage | Your median | Your best quartile | Removable | Whose clock |
|---|---:|---:|---:|---|
| Lead captured | 4d | 2d | **2d** | yours |
| Two-way contact | 6d | 3d | **3d** | yours |
| Qualified | 4d | 2d | **2d** | yours |
| Appointment on calendar | 5d | 3d | **2d** | yours |
| Appointment held | 12d | 6d | **6d** | yours |
| Listing agreement signed | 7d | 4d | **3d** | yours |


**Removable** is the gap between your median and your own best quartile at that same stage, floored at the physical minimum. It is not an aspiration. It is time your operation has already demonstrated it can hit, on your own deals, and then failed to hit on the other three quarters.

## 3. What we would build

| Build | Attacks | Projected days removed | Evidence |
|---|---|---:|---|
| Book in the first conversation | qualified | 2d | **measured** |
| Conversational qualification | contacted | 3d | **measured** |
| No-show recovery loop | appointment_set | 1d | projected — structural estimate, not yet measured |
| Pre-appointment CMA and net sheet | appointment_held | 3d | projected — structural estimate, not yet measured |
| Day-of-signing launch kit | agreement_signed | 2d | projected — structural estimate, not yet measured |
| Instant first touch | lead | 1d | projected — structural estimate, not yet measured |
| Enforced multi-touch cadence | lead | 1d | projected — structural estimate, not yet measured |
| Dormant database reactivation | lead | 0d | projected — structural estimate, not yet measured |

- **Book in the first conversation** — Live calendar in the qualification thread. The appointment is set inside the conversation that qualified the lead, or the lead is not marked qualified.
- **Conversational qualification** — Assistant that runs the qualification conversation on first contact, writes motivation / timeline / price-expectation to the CRM as structured fields, and refuses to mark qualified without all three.
- **No-show recovery loop** — Confirmation ladder before the appointment and an automatic same-week re-offer after a no-show, with the slot already chosen.
- **Pre-appointment CMA and net sheet** — Automated CMA plus seller net sheet generated and delivered 24h before every listing appointment, from MLS comps and the firm's own fee structure.
- **Day-of-signing launch kit** — Signature fires the launch: photographer booked, listing copy drafted, MLS sheet pre-filled, marketing assets rendered, all queued for one human approval.
- **Instant first touch** — Inbound router that acknowledges every lead within 60 seconds on the channel it arrived on, then opens a live qualification thread and escalates to a human on intent.
- **Enforced multi-touch cadence** — Eight-touch, four-channel cadence with an explicit dead-lead gate, running automatically per lead with the agent in the loop only on reply.
- **Dormant database reactivation** — Segmented sweep of the dormant CRM with a per-segment re-open message, routed into the same cadence.

## 4. The number, and what it is worth

| | Days |
|---|---:|
| Cycle today | 31d |
| Committed reduction | 13d |
| Projected cycle | **18d** |

**41% reduction — PARTIAL.**

A 50% cut is not demonstrable from this data. The entitlement analysis supports 41%. Selling the difference means selling days the operation has never once hit.

> Of the 13d committed, **5d are measured** on your own data at p < 0.05, and 8d remain structural projections pending instrumentation.

## 5. How you will know it worked

The same survival curve, re-run monthly on the same stage definitions, against the baseline frozen on 2026-09-17. Not a dashboard of activity — the one curve. Three conditions void the result and we will say so unprompted:

1. **Cycle falls because volume fell.** Fewer, better leads shorten a cycle without improving anything. Reported alongside every cycle figure.
2. **Cycle falls because slow deals were culled.** Killing a stalled deal removes it from the average. Our curve censors rather than drops, which is what makes it immune to this — and we will show you the censoring rate.
3. **Stage definitions drifted.** If "contacted" quietly starts counting voicemails, the cycle shortens on paper. The definitions in section 2 are frozen at engagement start.
