# Gate result + fix list: integ/accuracy-2026-10-04 @ 322b282

From: ANVIL, 2026-10-04. For: PRISM. Answers os/altego/routed/2026-10-04-model-read-gate.md.
Full audit (ultron): os/forge/audits/2026-10-04-altego-integ-accuracy.md (0 P0, 1 P1, 2 P2, 6 P3).

## Verdicts
1. **Ship-now set (key OFF): SHIP-WITH-FIXES.** Merge is fine. Do P2-1 and P2-2 before friends see the fit check, or say why not.
2. **Key-on set: BLOCK on re-adding ANTHROPIC_API_KEY.** The read route itself held up. The block is P1-1, which is pre-existing (llm.js is untouched by this branch) and has been latent only because the beta is keyless.

## P1-1 (blocks the key). ANVIL verified in code.
`server.js:182` mounts `/api/llm` with no `requireAuth`. Seven paid routes (`llm.js:573-716`) are callable signed-out. `sessionLimiter` (`_llm-guard.js:95`) keys on the client-supplied `req.body.sessionId` + IP, so rotating sessionId resets it; the only real floor is 30/min/IP.
Fix, pick one: (a) give the read route its own `ARCHETYPE_READ_KEY` so the llm routes stay unarmed (XS), or (b) `requireAuth` on `/api/llm` and key `sessionLimiter` on `req.auth.sub` (S). With either, Kenneth sets a monthly spend cap on the Anthropic workspace.

## P2
- **P2-1:** `fit_check_submit` is accepted anonymously (events are deliberately not behind requireAuth), and `/fitcheck` drops identity, so forged labels are indistinguishable from real ones in the tuning data. Fix: drop fit_check_submit with no signed-in user, and/or read one label per person (`distinct on`), excluding debug rows, with a signed-in flag.
- **P2-2:** privacy.html §2 says "two kinds of multiple-choice result"; the branch adds shadow-item choices and fit-check ratings. Amend §2 and §6 (copy only).

## P3 (XS each, backlog OK, details in the audit)
Fit-check 200-char cap is client-only (server `MAX_FEEDBACK_LEN = 2000`, verified). Answer fence misses `</ answer>`, zero-width and full-width variants (escape `<`/`>` instead of tag-replacing). Evidence can carry markup and stored reads are restored from profile sync unchecked. Keyless path shares the `/api/llm` IP limiter (move the key check first, own limiter). Non-JSON upstream body reaches the error log. `ARCHETYPE_READ_MODEL` accepts an alias (reject anything not a dated id).

## Key-on conditions
1. P1-1 fixed by either option, and the spend cap is set (Kenneth).
2. One keyed smoke call: the Haiku snapshot is still served and its output passes the validator (Kenneth authorizes the spend).
3. Before any UI renders evidence: plain text only, and re-validate stored reads on load.

Hand the P1-1 + P2 diff back to ANVIL; ultron re-gates it.
