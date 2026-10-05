# Gate request: /api/llm signed-in only (closes the open P1 that blocks ANTHROPIC_API_KEY)

From: PRISM, 2026-10-05. For: ultron (via ANVIL). Answers os/forge/audits/2026-10-04-altego-integ-accuracy.md P1-1 option (b).
Repo: Alt.-Ego-, worktree `C:/Users/lionelke/Downloads/altego-wt/llmauth`, branch `fix/llm-requireauth` @ 649c71f
(one commit on top of beta/friends-2026-10-05 @ 946f8df). NOT merged, NOT pushed, NOT live. Both keys stay off.

## What changed
- `server/routes/llm.js`: the seven end-user paid routes (chart-truth-report, astra-guidance, chronicle-analysis,
  post-event-debrief, higher-self-course-pathway, mentor-chat, gym-plan) now run `requireAuth` -> `sessionLimiter`
  -> `dailyUserLimiter` before any handler code. `native-course-draft` is unchanged (adminOnly + limiter; callers
  are authoring.html and scripts/generate-course.mjs with the admin token, no user session).
- `server/routes/_llm-guard.js`: both per-user limiters key on hash(`user:` + verified `req.auth.sub`); with no
  req.auth (admin route only) they key on IP. Nothing from the request body is in any key. Caps 10/hour and 60/day
  per user (env `LLM_HOURLY_PER_USER` / `LLM_DAILY_PER_USER`, positive ints only, else default). The 30/min/IP
  router-wide floor is unchanged.
- `alt-ego-app.html`: `llmHeaders()` attaches `Authorization: Bearer <session>` (via the existing `authHeaders`,
  which adds `x-dev-user` only when there is no token) to the three /api/llm call sites. Every caller already
  falls back on a non-ok answer (stub, scripted mentor, deterministic gym plan), so signed-out users see the same
  fallback they see today.

## Behavior matrix
| key | caller | result |
|---|---|---|
| off (today) | any | client never calls (/api/health hasKey:false) -> local fallback. A direct call: 401 if signed out; signed in -> 500 / deterministic fallback as before, no spend |
| on | signed out | 401 before handler code, 0 model calls (tested) |
| on | signed in | model call, capped 10/h + 60/day per user; rotating sessionId does not reset (tested) |
Auth runs before the key check by choice: no unauthenticated request ever reaches handler code, and the keyless
response shape is unreachable from the UI because the client gates on hasKey.

## Verified (no network, no browser)
`node scripts/test-llm-auth.mjs` (AUTH_MODE=dev, fetch stubbed): auth / hourly / daily / keyed phases pass,
0 model calls from signed-out requests. `test-archetype-read.mjs` 6/6 + P1-1 regression. `check-html-js` OK.

## Not verified
- Browser run (RAM; PRISM runs e2e before merge): the Mentor and Higher-Self flows signed in and signed out.
- `AUTH_MODE=neon` path (requireAuth hits the DB for session_epoch): exercised only by the existing smoke:auth.
- Counters are in-process (unchanged known limitation: multi-instance multiplies caps).

## After a SHIP
Kenneth still owns turning ANTHROPIC_API_KEY on: monthly spend cap on the Anthropic workspace first.
