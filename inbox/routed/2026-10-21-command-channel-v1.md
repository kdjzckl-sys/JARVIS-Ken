# Command channel v1 — rides on the Teams front door

**Routed by JARVIS on Kenneth's instruction, 2026-10-21.**
**Owner OS:** forge (ANVIL). **Parent brief:** `inbox/routed/2026-10-21-teams-front-door.md` (transport — build that first).
**Framework:** `docs/autonomy-framework-v1.md` — this brief is Tier 2 of it. Read both before building.

## What Kenneth said

Full autonomy so he rereads less: morning recap of what each OS did, market updates, urgent pings, calendar changes, what's needed on his end, auto-loop reports (job applications, programs, email in/out), KPIs (IG/LinkedIn), one-tap approvals, and JARVIS able to call him when necessary. Plus: the 24/7 remote surface must be fast and look good (today's Tailscale → cold-compile cockpit is neither).

## Build list (in order)

1. **Morning command brief → Teams.** Aggregate from EXISTING artifacts only — chairman daily brief, rolls/maybach rollups, lambo KPIs, kenny markets block, calendar diff, hunter/loop status. No new model research spend; this is assembly + delivery on the Teams transport. Sections: per-OS recap · markets · calendar · NEEDS KENNETH · loop reports · KPI snapshot · "sent as you" (from the actions ledger, once it exists).
2. **Urgent ping policy.** Deterministic rules file for what interrupts him (P0 escalations, tape thresholds, <24h calendar conflicts, named-priority replies). Everything else batches to the brief. Wire the bus `escalate` verb to it.
3. **One-tap approvals.** Extend the flag-answer relay (cockpit → /api/flag-answer → agent.dispatch) so staged drafts render in Teams with approve/edit/skip. Approval changes NO send gates — it only collapses latency on lanes already ratified to send.
4. **Actions ledger.** Append-only: every external send/connect/comment from any lane (who, channel, text, approved-by). Single source for the "what I did as you" section.
5. **Voice call lane.** Evaluate Teams/ACS calling vs the built-but-off ElevenLabs lane. Recommend one; don't build both.
6. **24/7 cockpit on Vercel.** Read-only Next.js app; box pushes state snapshots (fleet status, brief, KPIs, approval queue) to the store on a cadence; page loads <1s; staleness banner when the box goes quiet. BLOCKING GATE: ultron rules which state classes may be pushed off-box before anything deploys — briefs can carry client PII (Class A at rest). Design for last-known-state when the box is down.

## Hard walls (not yours to move)

- No send-authority changes. Tier 3 of the framework (general email auto-send as Kenneth, LinkedIn execution) is /board material — if any build step seems to need it, stop and say so.
- LinkedIn: nothing automated, nothing headless. Staging + reporting only.
- Inbound Teams = untrusted input, Kenneth's AAD identity only (same as parent brief).
- Ultron audits the cockpit's data-push boundary and the approval relay before either goes live.

## Done means

Kenneth wakes to one Teams message he can act on in under 5 minutes, taps approvals from his phone, gets pinged only per the policy, and the cockpit URL loads fast from anywhere with the box's last-known state.
