# 2026-10-21 — Kenneth overrides the board: both send-authority gates PROCEED

**Status:** active
**Decided by:** Kenneth, directly (2026-10-21, in session: "overide the board decision"). The board stages; Kenneth ratifies — and here he ratified the opposite of the staged verdict, which is his to do. Same form as `2026-09-28-auctus-email-auto-send.md` and `2026-10-05-st-outlook-backup-auto-send.md`.
**Supersedes:** the verdict in `decisions/2026-10-21-send-authority-gates.md` (both DO-NOT-PROCEED calls). The deliberation record there stays intact — the seats' evidence, the protected dissent, and the fresh-eyes critique are the context for the risks accepted below.

## The call

1. **Gate 1 — auto-reply as Kenneth (email + Teams chat): PROCEED.** The hermes-mail drafts-only hard rule is repealed for scoped routine inbound (scheduling, logistics). Excluded classes stand: legal, money, relationship-sensitive, and **Auctus prospect replies** (lambo's human-entry moment — the Domain seat's floor, kept).
2. **Gate 2 — LinkedIn execution as Kenneth: PROCEED.** The never-automate-LinkedIn rule is repealed **for the one-tap-approved path only**: extro/apex stage → Teams approval card → box executes via his logged-in Chrome, human-paced. Headless-scheduled LinkedIn actions remain forbidden — that part of the rule was not on the table.

## The risk he accepted, stated so it isn't lost

The board voted 3-DNP/2-DEFER (Gate 1) and 4–1 DNP (Gate 2). The two findings Kenneth is overriding, verbatim from the record: the Adversary's — an auto-reply lane "assembles the lethal trifecta by design... the attack is a plausible scheduling email, not an exploit," and on LinkedIn "the first symptom is likely a checkpoint, i.e., the account is already flagged" on the channel that produced 89/213 opens vs 0/66 cold email during live S&T recruiting. The Capital seat's Kelly case: a ban can zero the recruiting bankroll for a marginal return. Kenneth heard all of it and decided to proceed. The guardrails below exist because of that risk; they aren't style.

## What still binds (law and account safety, not re-imposed verdict)

- **Ultron audits before first live action on each lane** — standing CLAUDE.md §6 law for every new send surface, not a board condition: (a) the auto-reply path including an adversarial inbound corpus run by a non-gated party, misses failing toward DRAFT; (b) `send_cdp.py` + the LinkedIn staging/execution path (this audit was already owed since 09-28 and the script is already live on email).
- **Hash-bound approval everywhere:** every approval card renders the exact literal outbound text/action and the tap authorizes a hash of those bytes, never a summary (board design law, adopted unopposed).
- **Caps:** LinkedIn ≤5 executed actions/day for the first 30 days, never exceeding Kenneth's manual volume; auto-replies capped 10/day to start. Human pacing on both.
- **Instant reply-handoff:** any reply on any lane goes to Kenneth/lambo; no automated second touch.
- **Actions ledger:** every auto-sent reply and executed LinkedIn action is logged append-only (who, channel, exact text, trigger) and appears in the morning brief's "sent as you" section.
- **Only Kenneth's AAD identity** can approve from Teams; inbound Teams/email remain sanitized untrusted input.
- **Monitoring freshness:** the daily brief must report these lanes' true state same-day (the 48h-stale gap found 10-21 gets fixed as part of go-live).

## Kill condition

**Kill condition:** Gate 2 — any LinkedIn checkpoint, captcha challenge, warning or restriction, or any day exceeding the cap: permanent revert to manual, no re-ratification without a board. Gate 1 — one auto-reply containing a commitment Kenneth didn't authorize, or one reply to an excluded-class or injection-crafted message: revert to drafts-only. Either event drops the lane's kill switch same-day.
**Kill check:** 2026-11-04

## Implementation

Forge (ANVIL) builds both lanes under `inbox/routed/2026-10-21-command-channel-v1.md` plus the override addendum (`inbox/routed/2026-10-21-override-addendum.md`), which replaces that brief's "no send-authority changes" wall with the terms above. Nothing goes live before its ultron audit.
