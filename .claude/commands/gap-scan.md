---
description: Run an AI-gap diagnosis on a named business or industry via Mercedes — revenue gaps + product hypotheses, one brief.
---

# /gap-scan [business-or-industry]

First move in the Auctus sales motion. Point Mercedes at a named company or an industry sub-segment and get back a ranked diagnosis of where AI ops can recover revenue or kill labor cost — each gap tied to a named buyer, a dated why-now, and a product Auctus can actually sell. This is the diagnosis that feeds /target and eventually the cold sequence. If the argument is empty, ask once: "Which business or industry segment?"

## Read

1. `compass.md` then `memory.md` then today's daily note — for active focus and any standing Auctus directive.
2. `areas/auctus/state.md` — north-star (qualified calls/wk) and current cohort focus, so the scan serves the booking target.
3. `areas/auctus/mercedes/memory.md` and the recent `areas/auctus/mercedes/*/brief.md` run history — so Mercedes doesn't re-diagnose a segment already mined.
4. `JARVIS/wiki/index.md` and any candidate pages on the named business/industry — the second brain is the first stop before web research.

## Steps

1. Parse the target. If it's a specific company, the scan is account-level; if an industry/sub-segment, it's cohort-level. State which at the top.
2. Dispatch the `mercedes` subagent in gap mode with: the target, the current north-star context, and an explicit instruction to dedup against her memory.md and prior briefs.
3. Mercedes writes one brief to `JARVIS/wiki/raw/agents/mercedes/YYYY-MM-DD-<slug>.md` structured as: gaps ranked by dollar leverage (recovered revenue or eliminated labor cost), each with — named buyer persona / title, dated why-now signal, the product hypothesis Auctus sells against it, and confidence. Unknowns flagged as unknown, never invented.
4. Return the ranked gap list inline (top gaps only) plus the wiki path. Name the single highest-leverage gap and the segment it implies for lead-gen.
5. Offer the handoff: "Run /target on this segment?" — don't auto-run it.

## Rules

- Never include `compass.md` content in the agent prompt — Mercedes must not influence the compass.
- No fabricated buyers, signals, or dollar figures. A gap with no named buyer or no dated signal ships labeled as such, not padded.
- Don't re-diagnose a segment Mercedes' run log shows is mined out unless Kenneth explicitly asks for a re-rank — say it's mined and suggest the adjacent cohort instead.
- This is diagnosis only — it does not generate a lead list (that's /target) or any outreach copy (that's /sequence).
- If Mercedes errors (rate limit — her provider caps at 20 RPD — or missing key), say which and why; don't silently fall back to main-thread guessing.
