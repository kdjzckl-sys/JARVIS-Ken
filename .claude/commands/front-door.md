---
description: Triage inbound Auctus replies via Lambo — classify intent, draft the next move per reply, surface stale deals. Draft-only.
---

# /front-door

Work the Auctus inbox the way the pipeline needs it. Lambo reads the new inbound replies, classifies each by intent, drafts the next move against the deal's current stage, and flags anything that's gone stale past the touch threshold. Replies are drafted, never sent — Kenneth releases each one by hand. This is the front door to the pipeline, not an autoresponder.

## Read

1. `compass.md` then `memory.md` then today's daily note.
2. `areas/auctus/state.md` — booking target and motion.
3. `areas/auctus/lambo/board.md` — the live funnel, open deals, last-touch dates, and needs-action list (stage context for each reply).
4. The Auctus inbound source Lambo reads (its log.csv / deals.json) — so classification is grounded in real replies, not invented ones.

## Steps

1. Dispatch the `lambo` subagent to pull new inbound replies since the last run.
2. For each reply, Lambo classifies intent — interested / objection / not-now / referral / bounce — and matches it to the deal's stage on the board.
3. Lambo drafts the next move per reply, fit to stage and intent: a booking nudge for interested, an objection-handle for pushback, a graceful re-touch date for not-now, an intro-ask for a referral. All drafts, no sends.
4. Lambo surfaces deals crossing the stale threshold (no touch in 5+ days at Meeting or later) as a separate needs-action list.
5. Return: the classified replies with their drafted next move, then the stale-deal flags. State that every draft awaits Kenneth's release.

## Rules

- HARD: draft-only. Never auto-send a reply. The send is Kenneth's, by hand.
- No fabricated replies. If the inbox has nothing new, say so and just surface the stale-deal flags — don't invent inbound to look busy.
- Don't store reminders or task state here — "re-touch on date X" is a drafted note in the reply, not a JARVIS task. JARVIS is not a task manager.
- Don't retroactively rewrite the board's history — Lambo appends; it doesn't edit past stage transitions.
- If a reply implies a closed-won or lost, flag it for Kenneth to confirm before any stage change — don't move money-stages on inference.
