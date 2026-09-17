# Cycle Diagnostic — auctus-re

> **This diagnostic returns no cycle time and therefore no reduction figure.** There is no cycle time to halve yet. insufficient follow-up: 1169 of 1172 never left the stage and the survival curve is still at 1.00 at the 365d horizon, so the median is not merely large, it is unobserved Until the curve descends, any percentage quoted against it is a percentage of the observation horizon, not of a cycle. The first deliverable is follow-up, not software.

*Generated 2026-09-16 from 1428 stage events across 1172 opportunities. Every figure below is computed from your own data; nothing is benchmarked against an industry average.*

## 1. What your cycle actually is

**sourced → meeting: 364d**

Measured by survival curve over 1172 opportunities, of which 1169 are still in flight. Deals still open are counted as *at least* their current age rather than dropped. Dropping them is the standard way this number gets reported and it understates every cycle it touches, because the deals still open are the slow ones.

## 2. Where the days sit

| Stage | Your median | Your best quartile | Removable | Whose clock |
|---|---:|---:|---:|---|
| Sourced | 312d | not yet observed | **no figure** | yours |
| Contacted | 360d | not yet observed | **no figure** | yours |
| Replied | 4d | 4d | **0d** | third party |
| Meeting | 5d | 0d | **5d** | third party |

- *Sourced carries no removable figure: no_entitlement: the 25th percentile is not reached, so the firm has not yet demonstrated a faster quartile at this stage*
- *Contacted carries no removable figure: no_entitlement: the 25th percentile is not reached, so the firm has not yet demonstrated a faster quartile at this stage*

**Removable** is the gap between your median and your own best quartile at that same stage, floored at the physical minimum. It is not an aspiration. It is time your operation has already demonstrated it can hit, on your own deals, and then failed to hit on the other three quarters.

## 3. What we would build

| Build | Attacks | Projected days removed | Evidence |
|---|---|---:|---|


## 4. The number, and what it is worth

| | Days |
|---|---:|
| Cycle today | 364d |
| Committed reduction | 0d |
| Projected cycle | **364d** |

**0% reduction — NO BASELINE.**

There is no cycle time to halve yet. insufficient follow-up: 1169 of 1172 never left the stage and the survival curve is still at 1.00 at the 365d horizon, so the median is not merely large, it is unobserved Until the curve descends, any percentage quoted against it is a percentage of the observation horizon, not of a cycle. The first deliverable is follow-up, not software.

> **Read this before you read the number above.** None of the projected days have been measured on your operation yet. Every one of them is a structural estimate — reasoning about where queue time sits, not a result. The instrumentation we install is what converts them into measured numbers, and until it has run we will not claim otherwise. Any vendor quoting you a percentage before they have seen a single one of your stage timestamps is quoting you their last client's data or nobody's.

## 5. How you will know it worked

The same survival curve, re-run monthly on the same stage definitions, against the baseline frozen on 2026-09-16. Not a dashboard of activity — the one curve. Three conditions void the result and we will say so unprompted:

1. **Cycle falls because volume fell.** Fewer, better leads shorten a cycle without improving anything. Reported alongside every cycle figure.
2. **Cycle falls because slow deals were culled.** Killing a stalled deal removes it from the average. Our curve censors rather than drops, which is what makes it immune to this — and we will show you the censoring rate.
3. **Stage definitions drifted.** If "contacted" quietly starts counting voicemails, the cycle shortens on paper. The definitions in section 2 are frozen at engagement start.
