# Gate request: Alt. Ego model read of intake answers (feat/model-read)

From: PRISM, 2026-10-04. For: ultron (via ANVIL). Status: built, NOT merged to the beta branch, NOT live.
Repo: Alt.-Ego-, worktree `C:/Users/lionelke/Downloads/altego-wt/modelread`, branch `feat/model-read`.

## What it is
A new paid route, `POST /api/archetype/read`, sends a user's 8 written intake answers to Anthropic
(`claude-haiku-4-5-20251001`, temperature 0, forced tool output) and returns 0-1 scores for the 12
archetypes and 12 shadows plus verbatim evidence quotes. The client fires it without waiting when the
8th answer is submitted, and `rerankArchetypes` adds the scores on top of the keyword engine.

It is OFF until Kenneth puts `ANTHROPIC_API_KEY` back on Render: keyless, the route returns
`200 {ok:true, available:false}` before auth or any limiter. **Gate it before the key goes back on**, not before merge.

## Files
- `server/routes/archetype-read.js` (new): route, prompt, tool schema, validator
- `server/routes/_llm-guard.js`: `makeLimiter` now exported (no behavior change)
- `server/server.js`: mounts `/api/archetype`
- `server/data/archetype-defs.json` + `server/scripts/gen-archetype-defs.mjs`: type definitions taken from the app's own ARCHETYPES/SHADOWS
- `server/scripts/test-archetype-read.mjs`: offline test, stubbed fetch, 6/6
- `alt-ego-app.html`: `requestModelRead`, `currentModelRead`, blend in `rerankArchetypes`, `KEYS.modelRead`, call in `submitPrompt`

## Threat notes to check
1. **Prompt injection via answers.** Answers are user-authored and go into the model prompt. Mitigations: answers are in `<answer>` fences, any `<answer>`/`</answer>` tag in the text is replaced, the system prompt says the content is data, output only via a forced tool, and the server validator lets only 24 clamped numbers plus quotes through. Quotes must appear verbatim in the user's own answers or they are dropped. Claimed blast radius: a user can skew only their own result. Please try to break that claim (e.g. evidence that leaks the system prompt, quotes that pass the substring check but carry markup into the UI). Evidence is stored client-side but not rendered anywhere yet. If a later change renders it, it must be text-escaped.
2. **Cost abuse (Denial-of-Wallet).** Order is: ipLimiter (30/min/IP), key gate, requireAuth (Neon session re-read), body validation (8 answers max, 2,000 chars each, before quota), then 3 reads per user per 24h keyed on the verified `req.auth.sub`, then the call (max_tokens 1200, 20s abort). Known limit, the same as `_llm-guard.js`: counters are in-process and reset on a Render restart or redeploy. Worst case is roughly 3 calls per account per process lifetime. Accounts are Google-only, so making many accounts has a real cost.
3. **PII in logs.** Answer text is never logged. Logs are token counts on success, `model output failed validation`, or the error type/message truncated to 120 chars. Check that Anthropic error messages can't echo the input back into Render logs.
4. **Output validation.** All 12+12 ids must be present and finite (otherwise 502, no partial). Values are clamped to 0..1. Unknown evidence ids are dropped and evidence is capped at 8 items of 200 chars. The client re-validates the shape and ignores a read whose answer signature no longer matches.
5. **Privacy promise.** `privacy.html` section 4 already says answers go to Anthropic and aren't used for training. While the beta is keyless that statement is ahead of reality (answers currently go nowhere). It is accurate once the key is on. No policy change is needed for this route.
6. **Auth surface.** No new auth code. It reuses `requireAuth`. Dev mode (`x-dev-user`) is reachable only when NODE_ENV is not production (`assertAuthConfig`).

## Not in scope
Real-key behavior (no spend authorized), tuning MODEL_READ_WEIGHT (PRISM does that on the benchmark once there are real reads), shadow item design (separate branch).

## Scope widened by PRISM (same night): gate the whole integration branch
Branch `integ/accuracy-2026-10-04` @ 322b282 (worktree `C:/Users/lionelke/Downloads/altego-wt/integ`) merges four
branches onto `beta/friends-2026-10-05` @ 3c38c4a. Please gate it as ONE surface, two verdicts:

1. **Ship-now set (key stays OFF):** dilemma normalization (dc50d0c), post-reveal fit check (d9a3be1), shadow items
   (824345c + margin 0.5). Server changes: `server/routes/events.js` adds `fit_check_submit` + `sh1..sh8` to the
   allowlist with enum validation, and a NEW admin-only `GET /api/events/fitcheck` (raw label read, `_admin-guard.js`).
   Fit-check free text goes to the existing feedback table (200 char cap). Check: allowlist enum validation can't
   be bypassed, admin route can't leak to non-admins, no new PII in events.
2. **Key-on set:** the model-read route described above. Verdict needed before Kenneth re-adds `ANTHROPIC_API_KEY`.

Verified by PRISM: e2e PASS Chromium + WebKit (iPhone 13) locally, 0 page/console errors, fit-check payload asserted;
100k + 31k synthetic benchmarks: primary top-1 45.9 -> 51.1, 0 cells significantly worse on the pair benchmark.
