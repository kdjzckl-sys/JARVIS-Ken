---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-04
scope: Alt.-Ego- integ/accuracy-2026-10-04 @ 322b282 vs beta/friends-2026-10-05 @ 3c38c4a (11 files). Ship-now set (fit check, shadow items, dilemma normalization, events allowlist, admin /api/events/fitcheck) and key-on set (POST /api/archetype/read). Gate requested by PRISM via ANVIL.
p0_count: 0
p1_count: 1
p2_count: 2
p3_count: 6
vision_topics: 1
top_finding: ANTHROPIC_API_KEY is a shared switch. Putting it back on for the model read also re-arms every unauthenticated /api/llm/* route, which is metered only per IP. The new route itself is sound.
---

# Alt. Ego: integ/accuracy gate (model read + fit check + shadow items), 2026-10-04

## What I could not verify

- **Real model behaviour.** There was no key and no spend. I couldn't test whether a surviving fence variant like `</ answer>` actually breaks Haiku out of the data frame, or whether forced tool output honours the schema's `minimum`/`maximum`. The validator is written to hold either way, and I tested it directly.
- **Model id liveness.** `claude-haiku-4-5-20251001` is a pinned dated snapshot, not an alias. I didn't check whether it is still served on 2026-10-04. A pin is a perishable fact (CLAUDE.md §8). Check it with one keyed call when the key goes on.
- **Token counts.** I measured characters, not tokens. The worst-case token figures below are estimates. The cost math uses Haiku 4.5 list price (about $1/MTok in, $5/MTok out) and is approximate.
- **Live Render env.** I didn't confirm that `ADMIN_TOKEN` is set, or that `NODE_ENV=production` and `AUTH_MODE=neon` are what's running. render.yaml declares them (l.44-49, l.106), but I didn't read the dashboard.
- **Live Neon schema.** I didn't check `public.events.props` (jsonb) or `public.feedback` as applied. I read the query text only.
- **Whether the fit check can only be reached signed in.** This decides which P2-1 fix applies, so I wrote both versions.
- **Clients.** I didn't run the Capacitor/native builds or the Chromium/WebKit e2e suites. PRISM reports e2e PASS, and I did not reproduce it.

## Verdicts

1. **Ship-now set (key stays OFF): SHIP-WITH-FIXES.** Nothing blocks the merge. I tried the enum validation every way the request asked for and it held. The admin route is closed to everyone without the token. Before this goes to friends: fix the privacy-policy drift (P2-2, copy only), and for the label-integrity issue (P2-1), at least ship the read-side half (XS) before anyone tunes the engine on these labels.
2. **Key-on set: BLOCK on turning the key on. The route code itself is SHIP.** `/api/archetype/read` holds up under attack: auth first, body checked before quota, a per-user cap keyed on the verified id, a validator that fails closed, and no answer text in logs. The block is about P1-1, which is outside this diff: the same env var turns on seven unauthenticated paid routes. Conditions for the key to go back on are at the end.

## Threat model

1. **Wallet drainer.** Wants to burn Kenneth's Anthropic balance. They will pick the cheapest door that a single env var opens. A Google-gated route capped at 3 a day isn't it. The anonymous `/api/llm/*` routes are.
2. **Label poisoner or bored tester.** Wants to skew the fit-check ground truth that PRISM will tune the scoring engine against. The event endpoint is public by design and accepts any well-formed label.
3. **Curious beta user poking at their own read.** Uses prompt injection in their answers to steer their own result, or to make the app render markup back to them. A friend-beta user can do this, and the only intended limit is "self only."

## Ship-now set: attack results

| Vector against `fit_check_submit` (events.js:74-89, :250) | Result (offline harness, verbatim extraction of `cleanProps` + `fitCheckProps`) |
|---|---|
| Case `Sage`, Cyrillic `ѕage`, `constructor` as value | DROPPED. `Set.has` is exact |
| Array, object values | DROPPED. `cleanProps` keeps primitives only |
| `__proto__` JSON key carrying `primary` | DROPPED. A primitive assigned to `__proto__` is a no-op, and `p.primary` resolves to undefined |
| Extra fields (`email`, `text`) | Stripped. The output object is rebuilt from a fixed key list |
| 12 junk keys before the real ones | DROPPED, because the 12-key cap cuts the label. Fails safe; the attacker only loses their own row |
| `margin: 1e309` (Infinity), `words: "120"` | Becomes `null`. `scoring: "<img src=x>"` becomes `"unknown"` |
| `" sage "` | Accepted as `sage`, because `str()` trims. Harmless |
| Oversize | `express.json` caps the body at 256kb, 50 events per batch, and 200 chars per prop |

`sh1..sh8` is only a STEPS allowlist entry. The props on those steps (`index`, `item`, `choice`) go through the generic `cleanProps`, with no enum check. That's the same as the `ph*` dilemmas, and the values stay bounded primitives. This is not a hole. The only "enum validation" in the set is on `fit_check_submit`.

Admin `GET /api/events/fitcheck` (events.js:379) is clean. It sits behind `adminOnly`: a constant-time SHA-256 compare, 503 when `ADMIN_TOKEN` is unset, and 403 on a missing or wrong token. It never looks at `x-dev-user`, so there's no dev-header path in any mode. Unauthenticated, non-admin and signed-in-user requests all get 403. `days` is parsed, clamped to 1..365 and bound as `$1`. The output leaves out `anon_id` and `user_id`. `notes` holds free text that may contain PII, but only the operator can read it.

## Key-on set: attack results

| Check | Result |
|---|---|
| Keyless, no side effects | **Confirmed for spend, auth and DB.** 200 `{ok:true,available:false}`, and 0 model calls across 32 requests. **Not limiter-free**, though: `ipLimiter` runs before `availableGate` (archetype-read.js:174), so request 31 in a minute returns 429. See P3-4 |
| Order | ipLimiter, then key gate, requireAuth, body validation, the per-user daily limiter, and finally the model call. 5 malformed bodies followed by a good one leaves `remaining 2`, so validation consumes no quota (verified) |
| Per-user key | `'arch-read:' + req.auth.sub`. In neon mode that's `user.id` from the per-request DB re-read (_auth.js:134), never a body field. Dev mode refuses to boot in production (verified: `assertAuthConfig` throws) |
| Concurrency | 10 parallel requests produce exactly 3 model calls and 7 × 429. The counter increments synchronously before the await |
| Failed or aborted upstream call | Burns quota. Fetch throw, API 400 and a non-JSON body each consume a slot, and the 4th call gets 429. That's the right choice for cost; the cost is that an outage spends the user's reads for the day. Accepted, not a finding |
| Counter reset | In-process, so it resets on every redeploy (`autoDeploy: true`), and each instance keeps its own count. The worst case is 3 per account per process lifetime, as documented. Acceptable at this tier |
| Tokens per call | SYSTEM is 5,131 chars, plus the tool schema. The user message is at most 16,332 chars (8 × 2,000 plus the fences, measured). That's about 6k input tokens for prose and about 20-25k for adversarial emoji or CJK (estimate), plus 1,200 output at most. About $0.03 worst case per call |
| Fence | `</answer>`, `</ANSWER >`, `<answer\n n="9">` are neutralised. **Surviving:** `</ answer>`, `< /answer>`, ZWSP inside the tag, full-width `＜/answer＞`, an unclosed `</answer`. See P3-2 |
| System prompt leak via evidence | **Not possible.** The substring corpus is the user's own answers only (archetype-read.js:137), and a 120-char slice of SYSTEM is dropped (verified). The defs are already public in the client anyway |
| Markup via evidence | **Passes.** `<img src=x onerror=alert(1)>` typed into an answer comes back as a valid quote (verified). It reaches only the user who wrote it, and nothing renders it today. See P3-3 |
| Quote laundering | `norm()` lowercases and collapses whitespace, so the model may return the user's own words with a different case or line breaks. It can't add new characters |
| Output validation | String or `null` score gives null, then 502. `1e308` clamps to 1, `-1e308` to 0, `-0` to 0. Extra ids are ignored (12 kept). Evidence ids `__proto__`/`constructor`/`toString` are dropped. Non-array evidence becomes `[]`. NaN and Infinity can't be expressed in JSON |
| PII in logs | The API error logs `j.error.type` only. A stub that echoes the prompt in `error.message` logged `invalid_request_error` (verified). A **non-JSON** body does leak about 10 chars into the SyntaxError message (verified). See P3-5 |
| Model id | Full pinned snapshot by default. `ARCHETYPE_READ_MODEL` accepts any string. See P3-6 |
| privacy.html §4 | Accurate once the key is on: §3 names Anthropic, §4 says the text is sent and not used for training. While the beta is keyless, it overstates what happens, which is harmless |
| Client | `requestModelRead` uses `authFetch`, which goes to `_backendUrl()`: same-origin by default, otherwise the operator-set base. The bearer goes nowhere new. `evidence` is stored but never rendered (grep). The new innerHTML sinks in the diff are all constant strings, and the fit-check labels use `textContent` |

## Findings

### P0
None.

### P1 (fix before the key goes on)

#### [P1-1] `ANTHROPIC_API_KEY` is a shared switch: turning it on for the read re-arms seven unauthenticated paid routes
- **Where:** server/routes/llm.js:18-19, 573-576, 590, 612, 716. render.yaml:110 ("powers the LLM routes"). archetype-read.js:50.
- **What:** The model read checks `ANTHROPIC_API_KEY`, and so does every `/api/llm/*` handler. `chart-truth-report`, `astra-guidance`, `chronicle-analysis`, `post-event-debrief`, `higher-self-course-pathway`, `mentor-chat` and `gym-plan` have **no requireAuth**. They're metered by `ipLimiter` (30/min/IP) and a `sessionLimiter` keyed on a client-supplied `sessionId` + IP, so rotating `sessionId` collapses the floor to 30/min/IP. `boundInput` only walks `req.body.data`. The gate request frames the decision as "re-add the key for the model read," but the action actually turns on the whole LLM surface. This is pre-existing (ledger 2026-08-17 recorded `/api/llm/*` as unauthenticated), but the action being gated is what makes it live.
- **Why it matters:** One IP can make 43,200 calls a day. At Haiku list price that's roughly $200/day per IP with small prompts, and into the thousands with bodies near 256kb. IPv6 /64 rotation multiplies it. Nothing requires an account, so the Google-only argument that bounds the read route does not apply.
- **Fix (pick one of a or b, and do c regardless):**
  ```js
  // (a) XS: decouple the read from the shared key. archetype-read.js
  const READ_KEY = () => String(process.env.ARCHETYPE_READ_KEY || '').trim();
  function keyIsSet() { return !!READ_KEY(); }
  // ...and in callModel: 'x-api-key': READ_KEY()
  // Kenneth sets ARCHETYPE_READ_KEY on Render and leaves ANTHROPIC_API_KEY empty.
  ```
  ```js
  // (b) S: close /api/llm. llm.js, before the routes
  import { requireAuth } from './_auth.js';
  router.use(requireAuth);   // after ipLimiter, before boundInput
  // and re-key sessionLimiter on req.auth.sub instead of body.sessionId
  ```
  (c) XS, in the Anthropic console: put a monthly spend limit on the workspace that holds the key. It's the only control that survives a redeploy counter reset and a multi-instance scale-out.
- **Effort:** a = XS, b = S, c = XS

### P2

#### [P2-1] Fit-check labels are forgeable at volume, and the readout can't tell them from real ones
- **Where:** events.js:232 (limiter counts requests, not events), :250 (enum check), :379-412 (readout drops `user_id`/`anon_id`).
- **What:** The enum check makes a label well-formed, not genuine. `POST /api/events` is anonymous by design. 600 requests/min × 50 events is up to 30,000 valid `fit_check_submit` rows per minute per IP. The readout returns `props` without any identity column, so PRISM can't dedupe per person or drop anonymous rows. The code calls this "the only ground truth the archetype engine has," so the integrity of this dataset is the asset at risk.
- **Why it matters:** Anyone with curl can push the tuning toward "users say Jester never fits" and quietly steer the scoring. That isn't a data breach, but it is a product-integrity hit to the core loop.
- **Fix:** Write side (if the fit check is only shown signed in, which I couldn't verify):
  ```js
  if (name === 'fit_check_submit') {
    if (!userId) continue;                 // a label must come from a real account
    props = fitCheckProps(props); if (!props) continue;
  }
  ```
  Read side (XS, ship regardless): one label per person, latest wins, debug rows excluded, plus a count of anonymous rows so you can see poisoning:
  ```sql
  select distinct on (coalesce(user_id::text, anon_id)) props, created_at, (user_id is not null) as signed_in
    from public.events
   where name = 'fit_check_submit' and created_at > now() - ($1 || ' days')::interval
     and coalesce((props->>'debug')::boolean, false) = false
   order by coalesce(user_id::text, anon_id), created_at desc
  ```
- **Effort:** XS

#### [P2-2] privacy.html §2 and §6 don't disclose the new event fields
- **Where:** privacy.html:136-138 ("Two kinds of multiple-choice result are recorded: ... dilemma ... and the primary and shadow archetype"), :224. The new fields come from alt-ego-app.html `chooseShadow` (`intake_step_submit {choice}` on sh1..sh8) and `fit_check_submit`.
- **What:** This branch records a third and a fourth kind: the option picked on each of 8 shadow items, and the fit-check ratings, which add the secondary archetype, three self-ratings, dilemma confidence, word count and birth-time precision. The shadow items ask how you act under stress, after a loss, and what you hide. The policy promises a closed list, and the rows are keyed by `anon_id` and survive deletion (ledger 2026-10-03 P2, still open).
- **Why it matters:** This is a claim/code drift on a consumer app's most sensitive data class, the same pattern as the open 2026-10-03 entry. It's the kind of thing a beta user screenshots.
- **Fix:** Amend the §2 sentence to: "Four kinds of multiple-choice result are recorded: which option you picked on each philosophy dilemma and each pressure item, the primary, secondary and shadow archetype the test computed, and, if you answer it, whether you felt each one fit." Mirror it in §6. Copy only.
- **Effort:** XS

### P3

#### [P3-1] The 200-char fit-check cap is client-side only
- **Where:** alt-ego-app.html (`fit-check-other` `.slice(0, 200)`), events.js:306-307.
- **What:** The server caps every feedback body at 2,000 chars, and `surface` is a free string, so anyone can post `surface: 'fit_check'` notes up to 2,000 chars that show up in the admin readout. The storage bound already exists (2,000), so this is about the accuracy of a stated control, not an exploit.
- **Fix:** `const max = surface === 'fit_check' ? 260 : MAX_FEEDBACK_LEN;` (200 plus the "shown a/b/c: " prefix), and `str(req.body?.body, max)`.
- **Effort:** XS

#### [P3-2] The answer fence misses whitespace, zero-width and full-width variants
- **Where:** archetype-read.js:73.
- **What:** `</ answer>`, `< /answer>`, `<​/answer>`, `＜/answer＞` and an unclosed `</answer` pass through unchanged (verified). The validator bounds the blast radius to self-skew, so this only makes self-injection more reliable.
- **Fix:** Stop pattern-matching and escape the angle brackets, so no tag can exist in user data:
  ```js
  function fence(text) {
    return text.normalize('NFKC').replace(/[​-‍⁠﻿]/g, '')
               .replace(/</g, '‹').replace(/>/g, '›');
  }
  ```
  The substring check still runs against the raw answers. If the model quotes the escaped form, map `‹›` back before `norm()`.
- **Effort:** XS

#### [P3-3] Evidence quotes carry raw markup, and the stored read is user-writable through profile sync
- **Where:** archetype-read.js:139-143. alt-ego-app.html:7620-7655 (`currentModelRead` checks shape and signature only), :15051 (`altego.modelRead` roams through profile sync and is restored unvalidated).
- **What:** A quote containing `<img onerror>` passes the substring check (verified). Separately, the copy the client actually uses comes from localStorage or the synced profile, which the user controls, so the server validator is not the boundary for anything rendered. Self-only today, because nothing renders `evidence`.
- **Fix:** Make this a standing rule, not a code change: evidence is rendered with `textContent` only, never interpolated into HTML. Re-run the numeric clamp and id checks in `currentModelRead` on every read, not only on fetch.
- **Effort:** XS

#### [P3-4] The keyless path consumes, and shares, the `/api/llm` IP budget
- **Where:** archetype-read.js:174 and :25 (the imported `ipLimiter` is the same instance llm.js uses).
- **What:** The comment says the keyless path runs "before any limiter is touched." It doesn't: 30 keyless calls from one IP in a minute 429 the rest. That includes `/api/llm` for everyone behind the same campus NAT, once the key is on.
- **Fix:** `router.post('/read', availableGate, readIpLimiter, requireAuth, ...)` with its own `makeLimiter({ name: 'arch_read_ip', windowMs: 60000, max: 10, keyOf: r => 'ip:' + r.ip })`.
- **Effort:** XS

#### [P3-5] A non-JSON upstream body reaches the error log
- **Where:** archetype-read.js:168, :191.
- **What:** `r.json()` on HTML or plain text throws a SyntaxError whose Node 24 message quotes the start of the body (verified: `Unexpected token '<', "\n\n<answer n="...`). Anthropic doesn't echo prompts in non-JSON bodies, so this needs a misbehaving proxy to matter. The current 120-char cap doesn't remove the class.
- **Fix:** `const ct = r.headers.get('content-type') || ''; if (!ct.includes('json')) throw new Error('http_' + r.status);`, and log `e.name` rather than `e.message` in the catch.
- **Effort:** XS

#### [P3-6] The model override accepts an alias
- **Where:** archetype-read.js:37.
- **What:** If `ARCHETYPE_READ_MODEL` is set to a bare alias, the Class A workload silently re-routes when the alias moves (CLAUDE.md §8, "pin full ids").
- **Fix:** `const MODEL = /-\d{8}$/.test(env) ? env : 'claude-haiku-4-5-20251001';`
- **Effort:** XS

## Conditions for the key to go back on

1. P1-1 closed by (a) or (b), **and** a workspace spend limit set in the Anthropic console (c).
2. One keyed smoke call confirms `claude-haiku-4-5-20251001` is still served and returns a tool_use block that passes `validate()`. Log token counts only.
3. P3-4 reorder (key gate first, own IP limiter), so turning the key on doesn't couple this route's traffic to `/api/llm`. Strongly recommended, not hard-gating.
4. Before any UI renders `evidence`: P3-3's textContent rule, plus re-validation in `currentModelRead`.

## Not checked

The live Render env and the live Neon schema. Real-model fence behaviour. Exact token counts. The native shells. The pre-existing open alt-ego ledger items (OAuth returnTo, login CSRF, readCookie crash, Supabase decommission) were not re-verified in this pass. `/api/llm/*` handlers were read only as far as P1-1 needed, so their individual prompts and output handling are unaudited. That's the next pass if (b) is the chosen fix.

## For Vision (knowledge-gap topics)

- How one secret becomes a feature flag: when the presence of a credential (an API key in env) is also the on/off switch for several features, turning one on arms all of them. Patterns: per-feature keys, explicit enable flags, provider-side spend caps.  [ultron alt-ego 2026-10-04 P1]

## Next pass

Once (a) or (b) lands, audit `/api/llm/*` end to end (prompt injection into mentor-chat with tools, `boundInput` coverage of `messages`). Then re-read `/api/events/fitcheck` output after the first 20 real labels to see the anonymous/signed-in split.

## Ledger lines (for the parent; Ultron is walled out of security-ledger.md)

```
- 2026-10-04 | alt-ego (integ/accuracy @322b282) | ANTHROPIC_API_KEY is a shared switch: re-adding it for /api/archetype/read also arms 7 unauthenticated /api/llm/* routes metered only 30/min/IP (sessionId rotatable) | open | P1, gates the key going back on. Fix XS: ARCHETYPE_READ_KEY separate var, or S: requireAuth on /api/llm; plus Anthropic workspace spend cap. Brief: os/forge/audits/2026-10-04-altego-integ-accuracy.md
- 2026-10-04 | alt-ego (integ @322b282) | fit_check_submit labels: enum-valid but anonymous, 30k rows/min/IP forgeable; /fitcheck readout drops identity so poisoning is invisible | open | P2 data-integrity of tuning ground truth. Fix XS: require softUserId on write and/or distinct-on per person + signed_in flag on read.
- 2026-10-04 | alt-ego (integ @322b282) | privacy.html §2 "two kinds of multiple-choice result" now false: shadow-item choices (sh1..sh8) + fit-check ratings recorded | open | P2 claim/code drift, same class as 2026-10-03 entry. Fix XS: copy.
- 2026-10-04 | alt-ego (integ @322b282) | fit_check_submit enum validation bypass (case, unicode, arrays, __proto__/constructor, extra fields, Infinity) | false-positive | all DROPPED or rebuilt from fixed keys; verified with verbatim extraction of cleanProps+fitCheckProps.
- 2026-10-04 | alt-ego (integ @322b282) | model-read evidence leaking system prompt | false-positive | substring corpus is the user's own answers only; SYSTEM slice dropped (verified). Defs are public in the client anyway.
```

## Re-gate b75bb26

**Scope:** `git diff 322b282 b75bb26` on `beta/friends-2026-10-05` (6 files, +60/-16), plus the JARVIS-side `os/altego/beta-launch/fitcheck-readout.mjs`. I made no changes to the repo; `git status` shows only the untracked `index-legacy-2026-07-08.html` that was already there. I ran everything on a `git archive b75bb26` copy in the scratchpad, with `fetch` stubbed. No key and no spend.

### Verdicts

1. **Ship set (both keys OFF): SHIP.** The P1 and both P2s are closed. Three new P3s turned up, all XS and none blocking. Do P3-7 (copy) before friends see the policy if it's cheap.
2. **Read route under `ARCHETYPE_READ_KEY`: SHIP once the conditions below are met.** The route no longer depends on the shared key. I proved this end to end, not just through PRISM's test.
3. **`ANTHROPIC_API_KEY`: still BLOCKED.** `server/routes/llm.js` is byte-identical to 322b282 (the diff is 0 lines). The seven signed-out `/api/llm/*` routes still arm on it, with no requireAuth, `ipLimiter` at 30/min/IP, and `sessionLimiter`. This is now its own open item and has nothing to do with the read route.

### What I verified

| Claim | Result |
|---|---|
| The read route reads only `ARCHETYPE_READ_KEY` | **Confirmed.** `git grep` at b75bb26: the only reads of `ARCHETYPE_READ_KEY` are archetype-read.js:56 (`readKey()`), the test, render.yaml and .env.example. Nothing falls back to `ANTHROPIC_API_KEY` |
| `ANTHROPIC_API_KEY` alone does not arm the route | **Confirmed over real HTTP.** With only `ANTHROPIC_API_KEY` set and a signed-in dev user: 200 `{ok:true,available:false}`, 0 model calls. Whitespace-only `ARCHETYPE_READ_KEY`: also off |
| The outbound header carries the read key | **Confirmed.** With both keys set, `x-api-key` was `"READ-KEY"` (trimmed). The LLM key never reaches this route |
| PRISM's regression test | `node scripts/test-archetype-read.mjs`: 6/6 plus "P1-1 ok", exit 0. **Mutation-tested:** re-adding an `ANTHROPIC_API_KEY` fallback inside `readKey()` fails it ("P1-1 FAIL ... passed-gate"), and swapping the middleware order back fails it too. The test has teeth. (It also prints a libuv `UV_HANDLE_CLOSING` assertion on Windows at exit after a failure. That's cosmetic.) |
| The off switch runs before `ipLimiter` (P3-4) | **Confirmed.** 45 keyless requests from one IP all returned 200, with no 429s. The keyless path no longer draws on the shared `/api/llm` IP budget. Once the key is on, the read still shares the `ipLimiter` instance with `/api/llm` (the separate `readIpLimiter` part of the fix wasn't done). That's acceptable while `ANTHROPIC_API_KEY` is off, because nothing else draws on it |
| Only a dated model id is accepted (P3-6) | **Confirmed.** `claude-haiku-4-5`, `claude-3-5-haiku-latest`, `gpt-4o-20240513`, uppercase, and an id with a trailing newline all fall back to the default. Only `claude-...-YYYYMMDD` is accepted. A shape like `claude-x-latest-20991231` would pass, but that takes an operator typing nonsense into Render, not an attacker |
| `/api/events/fitcheck` (P2-1) | **Closed.** Still `adminOnly` (that code didn't change). `days` is clamped and bound as `$1`, with no string interpolation, so no SQL injection. **Collision:** `user_id` is `uuid` (0002_events.sql:54), so its text form can never start with `anon:`. `anon_id` is `NOT NULL`, so the coalesce key is never null and anonymous rows can't collapse into one bucket. **Forging `signed_in`:** it is `user_id is not null`, and `user_id` comes only from `softUserId()`, which verifies the bearer with `readSession`. There is no body field for it and no `x-dev-user` on this path. Forging it takes either a session secret or one real Google account per label (latest wins per account). Rotating anonymous `anon_id`s still writes rows, but they arrive as `signed_in:false` and the readout drops them by default |
| fitcheck-readout.mjs | Tunes on signed-in rows only unless `--include-anon`. It defaults fail-open, though (P3-8) |
| privacy.html §2/§6 (P2-2) | **Closed for what was claimed.** Pressure items, the secondary archetype, the three fit ratings and the margin ("how close the test's call was") are all now named, and §6 mirrors them. Two small mismatches with the code remain (P3-7) |
| Open P3s (P3-1, P3-2, P3-3, P3-5) | **Unchanged and not regressed.** The diff doesn't touch the feedback cap (events.js:306-307), `fence()`, the evidence path, or the `r.json()` catch |

### Finding status

| ID | Status |
|---|---|
| P1-1 (shared key arms the read) | **CLOSED for the read route** via option (a). What remains, `ANTHROPIC_API_KEY` arming seven unauthenticated `/api/llm/*` routes, is unchanged and stays **OPEN** as a standing item that gates that key. Part (c), the workspace spend cap, is unverifiable from code and stays a condition |
| P2-1 (forgeable labels) | **CLOSED** (read side). Anonymous writes are still accepted by design; the boundary is the readout's signed-in filter. Residual: P3-8 |
| P2-2 (privacy drift) | **CLOSED.** Residual: P3-7 |
| P3-1 server fit-check 200 cap | OPEN (backlog) |
| P3-2 fence variants | OPEN (backlog) |
| P3-3 evidence markup / stored-read revalidation | OPEN. Hard condition before any UI renders `evidence` |
| P3-4 keyless path uses the IP budget | **CLOSED** (order fixed). The separate read IP limiter wasn't done; fine while the LLM key is off |
| P3-5 non-JSON upstream body in the log | OPEN (backlog) |
| P3-6 model alias | **CLOSED** |

### New findings (all P3, XS)

#### [P3-7] "Deleted with your account" is only true for notes sent while signed in
- **Where:** privacy.html:142 (new copy) and :223-224. 0002_events.sql:86 (`feedback.user_id ... on delete cascade`). alt-ego-app.html:11336-11348 (the bearer is attached only when a session exists in localStorage).
- **What:** The deletion cascade follows `user_id`. A fit-check note sent signed out, or with an expired token (`softUserId` returns null), is stored with `user_id = null` and survives account deletion. The same gap exists for the general feedback panel; the new sentence just states it more confidently. Separately, `fit_check_submit` also stores dilemma confidence (`phil_conf`), birth-time precision (`birth_time`) and the scoring version. The policy names none of them. They're coarse enums, not text, so this is minor.
- **Fix:** Either change the code so that deletion also runs `delete from public.feedback where user_id is null and anon_id in (select distinct anon_id from public.events where user_id = $1)` before the user row goes, or change the copy to "...is deleted with your account if you were signed in when you sent it." Add "and a few coarse facts about how the test ran (answer length, how sure you were on the dilemmas, whether your birth time was exact)" to §2.
- **Effort:** XS

#### [P3-8] The readout treats a missing `signed_in` as signed in
- **Where:** os/altego/beta-launch/fitcheck-readout.mjs:26, `signed: x.signed_in !== false`.
- **What:** If the readout runs against a server that doesn't have b75bb26 yet (prod today, until this deploys), `signed_in` is undefined. Every row, forged anonymous ones included, then counts as signed in, and the header prints "anonymous 0". The control fails open at exactly the moment the old, unfiltered endpoint is live.
- **Fix:** `signed: x.signed_in === true`, and if no row carries the field, exit with "server predates gate P2-1, refusing to tune."
- **Effort:** XS

#### [P3-9] Operator-facing copy still says the read runs on `ANTHROPIC_API_KEY`
- **Where:** server/server.js:192-193 ("Off (available:false) while ANTHROPIC_API_KEY is empty"). Also `/api/health` `hasKey` (server.js:174) reflects only the LLM key.
- **What:** This is the comment an operator reads when the read "doesn't turn on". It points them at the one variable that re-opens P1-1. Docs only, but this is how the original shared-switch mistake would come back.
- **Fix:** Change the comment to `ARCHETYPE_READ_KEY`, and add "never set ANTHROPIC_API_KEY for this route". Leave `hasKey` alone, since it drives client LLM routing.
- **Effort:** XS

### Observed, not a finding

- `coalesce((props->>'debug')::boolean, false)` would raise a cast error on a row where `props.debug` is a non-boolean string. Writes that come through `fitCheckProps` always store a boolean, and `events_name_created_idx` filters to `fit_check_submit` before the cast runs, so I can't reach it today. If the query is ever widened to other event names (whose `debug` passes through `cleanProps` as any string), switch to `props->>'debug' = 'true'`.
- Telemetry flushed by `sendBeacon` on page-hide can't carry the bearer (alt-ego-app.html ~4266). A signed-in user's label sent that way lands as `signed_in:false`. This fails safe, since it undercounts real labels and never overcounts forged ones. Check the anonymous/signed-in split after the first 20 labels.

### Updated conditions

**`ARCHETYPE_READ_KEY` going on (read route only):**
1. Deploy b75bb26 **first.** On the old build the variable does nothing. The obvious "fix" for a read that won't turn on would be to set `ANTHROPIC_API_KEY`, and that is the P1.
2. Use a separate Anthropic key, ideally in its own workspace, **with a workspace monthly spend limit** (the original P1-1(c)). It is still the only control that survives the per-process counter reset on redeploy or scale-out.
3. Leave `ANTHROPIC_API_KEY` empty on Render.
4. Make one keyed smoke call: confirm `claude-haiku-4-5-20251001` is still served and that the tool_use block passes `validate()`. Log token counts only.
5. Before any UI renders `evidence`, do P3-3 (render with textContent only, and re-validate in `currentModelRead`).

**`ANTHROPIC_API_KEY` going on: BLOCKED** until all of the following are done:
1. P1-1(b): `requireAuth` on `/api/llm/*` (after `ipLimiter`, before `boundInput`), with `sessionLimiter` re-keyed on `req.auth.sub`.
2. A workspace spend limit on that key.
3. An end-to-end audit of `/api/llm/*`: prompt injection into `mentor-chat` with tools, `boundInput` coverage of `messages`, and output handling. None of it is audited yet.

### Re-gate counts

P0 0, P1 0 against this route (the `/api/llm` P1 is still open against `ANTHROPIC_API_KEY`), P2 0, and 3 new P3s on top of the 4 still-open ones. No new Vision topic: P3-7 and P3-8 repeat the 2026-10-04 drift and fail-open classes already logged.

### Ledger lines (for the parent)

```
- 2026-10-04 | alt-ego (re-gate @b75bb26) | ANTHROPIC_API_KEY shared switch arming /api/archetype/read | fixed | read route now keyed on ARCHETYPE_READ_KEY only; verified over HTTP + mutation-tested regression. /api/llm/* still unauthenticated on ANTHROPIC_API_KEY: remains open, gates that key.
- 2026-10-04 | alt-ego (re-gate @b75bb26) | fit_check_submit forgeable labels reaching tuning | fixed | readout is distinct-on per person, debug excluded, signed_in from verified bearer; tuning signed-in only. Residual P3: readout script fails open on missing signed_in (fitcheck-readout.mjs:26).
- 2026-10-04 | alt-ego (re-gate @b75bb26) | privacy.html two-kinds drift | fixed | copy names pressure items, secondary, fit ratings, margin. Residual P3: "deleted with your account" false for notes sent signed-out (feedback cascade keys on user_id).
```
