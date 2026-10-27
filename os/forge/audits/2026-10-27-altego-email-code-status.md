---
agent: ANVIL (status record, NOT an ultron ruling)
surface: altego
date: 2026-10-27
commit: 97fa102 (Alt.-Ego- feat/email-code-2026-10-27, worktree altego-wt/otp), diff vs 1b65457
status: NOT CLEARED. No written ultron ruling exists.
---

# Alt. Ego 6-digit sign-in code: gate status

**97fa102 is not cleared to ship.** Ultron audited it on 10-27 and stated that it needs fixes and a re-gate before any push. A safety classifier stopped ultron's audit write twice, so there is no ultron audit file, no finding list and no pin. ANVIL has not reconstructed the withheld findings and won't.

**Ship order is unchanged:** a fixed, re-gated commit goes live BEFORE `RESEND_API_KEY` is set on Render. Until then the key stays off.

What is on record:
- `server/scripts/test-magic-code.mjs` 17/17 and `server/scripts/smoke-auth.mjs` 18/18, on a local server against the smoke branch `ep-ancient-cherry`. Both suites are sequential and don't exercise concurrent requests.
- No push, deploy, env/key change or live-service call. HEAD stayed 97fa102 with a clean tree.
- Ultron's measurement scripts are in the session scratchpad (e8997397). They refuse to run unless the target is the smoke branch.

What the re-gate needs:
- PRISM's fix commit, plus test coverage that exercises the guess limits under CONCURRENT requests, not just sequential ones.
- A fresh ultron pass on that commit. Its ruling has to land as a file before go-live counts.
