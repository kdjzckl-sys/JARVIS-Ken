---
description: Build a verified Auctus target list for a segment via BMW, then gate it through Dyno verification before it can be sequenced.
---

# /target [segment]

Second move in the motion. Take a segment — ideally one a /gap-scan surfaced — and produce a clean, verified target list: BMW sources named decision-makers with dialable phones and dated buying signals, then Dyno verifies ICP fit, deliverability, and that the DM is real before any lead is eligible for outreach. Quantity is never the goal; cleared-and-verified is. If the argument is empty, ask once: "Which segment, and how many cleared leads are you after?"

## Read

1. `compass.md` then `memory.md` then today's daily note.
2. `areas/auctus/state.md` — booking target and active cohort.
3. `areas/auctus/bmw/state.md` (the run log) — so the new batch is net-new, not a dedup of a mined-out segment.
4. `areas/auctus/dyno/state.md` — the verification bar Dyno enforces.
5. Any recent Mercedes gap brief in `JARVIS/wiki/raw/agents/mercedes/` for this segment — to inherit the named buyer persona and why-now signal as the targeting spine.

## Steps

1. Parse the segment and the cleared-lead count Kenneth wants. State the BMW quality bar up front: named DM + dialable phone + dated signal, zero guessed data, zero padding to a round number, deduped vs the master list and exclusion list.
2. Dispatch the `bmw` subagent to source the batch against that bar, anchored on the Mercedes persona/signal if a gap brief exists. BMW writes its batch + a run-log line.
3. Chain to the `dyno` subagent: verify each BMW lead for ICP fit, email/phone deliverability, and a live named DM. Dyno splits the batch into cleared (sequence-eligible) and cut (with reason per cut). Dyno writes its verification output.
4. Report the honest funnel: sourced → cleared, with the cut reasons grouped. Give the cleared count, the dominant cut reason, and whether the segment is showing saturation.
5. Name the next step: "Sequence the cleared cohort with /sequence?" — don't auto-run it. Only Dyno-cleared leads are eligible.

## Rules

- Never pad to the requested number. If only N clear, ship N and say why the rest were cut — the run log's honesty bar is load-bearing.
- No guessed phones, emails, or names — ever. A lead missing a dialable DM is a cut, not a ship.
- If BMW's run log shows the segment is mined out, say so and propose the adjacent cohort instead of re-running cold.
- This skill produces a verified list only. It writes no outreach copy and sends nothing.
- Don't store this as ongoing task state — JARVIS is not a task manager. The list lives in the agent batch files; this skill just runs the chain.
- If either agent errors, name which and why; never present an unverified BMW batch as sequence-ready.
