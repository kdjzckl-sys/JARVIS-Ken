---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-11-03
scope: Re-gate of the 6-digit sign-in code fix 8c3b0f6 (base 58380e3, feature replay 2764375) on fix/email-code-atomic-2026-11-02; light look at 2e82bac (feat/price-tap-2026-11-02)
p0_count: 0
p1_count: 0
p2_count: 3
p3_count: 4
vision_topics: 2
verdict_8c3b0f6: SHIP-WITH-FIXES (push cleared; RESEND_API_KEY gated on P2-1..P2-3)
verdict_2e82bac: SHIP
top_finding: P2-1 per-address budget bounds attempts not odds; each code is checked against up to 5 outstanding links (auth.js:265-272)
---

# Alt. Ego: 6-digit sign-in code re-gate (8c3b0f6) - 2026-11-02

Asked by ANVIL for PRISM. Brief: `os/forge/routed/2026-11-02-ultron-altego-email-code-regate.md`.
Read-only review of diffs; nothing run, nothing pushed. Findings are written as class / location / consequence / fix only.

## Rulings

| # | Item | Ruling | Notes |
|---|---|---|---|
| 1 | Atomicity (one atomic reservation before evaluation, every path) | **PASS** | `server/routes/auth.js:220-233` `reserveCodeGuess` is one `insert ... on conflict (key) do update ... returning n` against the primary key: increment and read are the same statement, so there is no read-then-write. Every path that evaluates a code goes through it first: address slot `:257`, global slot `:260`, and only then the ledger read `:265` and compare `:272`. Wrong code, right code, expired link and unknown address all take the same route (unknown and expired simply return no ledger rows and answer 401 at `:273` with the slot already spent). Malformed input and the per-IP 429 exit at `:240-246` before any reservation, and also before any evaluation, so nothing is evaluated without a slot. The old in-process `codeLocked`/`recordCodeFail` pair (check before await, count after) is gone. The two reservations are separate statements, not one transaction; that is correct here, since each is atomic on its own key and the order is the point (item 2). |
| 2 | Order and isolation; key normalization | **PASS** (P3-3 noted) | Order: address slot `auth.js:257` returns 401 before the global slot `:260` is touched, so a locked address cannot spend global budget. Per-IP `:244` is in-process and only ever adds a refusal; nothing in the address budget reads the source address, so it holds whatever the source. Normalization: the budget key, the ledger row and the user row are all built from the same `String(...).trim().toLowerCase()` value (`:113` on issue, `:238` on verify), and internal whitespace is rejected by `EMAIL_RE` `:37`. Variants that land in one inbox (plus-tags, Gmail dots, punycode vs Unicode domain, lookalike characters) get separate budgets, but they also get separate ledger rows and, via `upsertUserByEmail` on `lower(email)`, separate accounts. No single account ever holds more than one budget. One hygiene gap: the budget key is lowercased in JS only, while the ledger lookup `:267` also applies Postgres `lower()`. See P3-3. |
| 3 | Window and reset | **PASS** | Fixed window anchored at the first attempt, rolled entirely in SQL (`auth.js:225-228`) using the database clock and a server constant (`$2` = `CODE_WINDOW_MS`, fits `int`). No request field reaches `window_start` or the comparison; the key only selects the row. The only writers of `auth_code_guesses` in the tree are the reservation `:222` and the success delete `:287` (test cleanup aside), and the success delete needs a right code, which means inbox access. Restarts and deploys no longer reset anything, which closes the old in-process reset-on-deploy. It is a fixed window, not a sliding one: the bound holds per window, not per arbitrary rolling hour. That is acceptable at this budget. The success delete is the one reset an owner's action can trigger, and it is ruled on in item 4. |
| 4 | PRISM's design question (right code clears the address row) | **CHANGE: decrement, don't clear** | Several valid codes each signing in is not the problem: each one is a distinct, single-use jti burned atomically, and only the inbox holder has them. The problem is the clear at `auth.js:286-287`. It hands back every slot spent in the current window, including slots that were not the owner's, each time the owner signs in, so the cap on wrong attempts per window scales with the owner's own sign-ins instead of staying fixed. "Reset only once a session is issued" moves the same clear a few lines down and keeps that property, so it is rejected. **Ruling: refund only the successful attempt's own slot, on both the address row and the global row, and never clear.** That keeps wrong attempts per window at exactly the budget whatever the owner does, means a right code never costs the owner a slot, and fixes P2-2. Replace `:286-287` with the snippet under P3-1. No regression check relies on the clear (each case in `test-magic-code.mjs` uses its own address). Update the migration comment at `0003...sql:16` to match. |
| 5 | Migration 0003 (`auth_code_guesses`) and fail-closed | **PASS** (P3-2 noted) | `server/migrations/neon/0003_auth_code_guesses.sql:23-27`: `key text primary key`, `n integer`, `window_start timestamptz`. No code, no IP, no outcome. The primary key is the unique index `on conflict (key)` targets, which is what makes the upsert atomic. Without it the statement would error, which still fails closed. Idempotent (`if not exists`). `db:push` (`server/scripts/db-push.mjs:47-51`) re-applies 0001 and 0002 too; both are `if not exists` / `create or replace` / `drop trigger if exists` then recreate, with no data-destructive statements, so the prod push is safe to run. Fail-closed confirmed: a missing table makes `q1` throw inside the try at `auth.js:248`, which returns 500 at `:292-294` before the ledger read; a returned row that is missing or non-integer becomes `Infinity` at `:232`, which is a 401. The only way to reach the compare at `:272` is through two finite `n <= limit` checks; `dbEnabled` false is a 503 at `:236`, and there is no in-memory or flat-file fallback. No fail-open path. Gap: the key is the plaintext address, kept with no expiry and not removed on account deletion. See P3-2. |
| 6 | Concurrency test (`server/scripts/test-magic-code-concurrency.mjs`) | **PASS** (P3-4 noted) | The assertions measure the right outcomes. Gate passes are counted through the global row, which only attempts that clear the address gate can reach (`:76`, `:94`). No lost updates means the final count equals the attempts made (`:77`, `:85`). The lock holds against the right code with the same 401 body (`:87`), and the link is not burned (`:89`). The property itself rests on Postgres `ON CONFLICT DO UPDATE` semantics (row lock, update applied to the latest row version), not on timing, so 9/9 is expected; the test's value is as a regression guard. Undici opens parallel connections and the server pool allows 10, so a regression to read-then-write would very likely fail `:77`/`:85`. It self-detects a server started without `TRUST_PROXY_HOPS=1`: the per-IP limiter turns burst statuses into 429 and fails `:75`. Smoke-only guard: `:39` refuses unless the URL contains the smoke endpoint id. That is a substring match, and it guards only the test's own DB client, not `--base`. Gaps are in P3-4. |
| 7 | 2e82bac price-tap (light look) | **SHIP** | Closed on write: `server/routes/events.js:168-170` gives `price_view` `{from: reveal, debug: bool}` and `price_tap` `{tier: core\|circle, from: reveal, debug: bool}`, enforced by `schemaProps` (`:172-188`, applied at `:387`), which keeps only listed keys of the listed type. No amount is ever sent. Closed on read: `BREAKDOWN_VALUES.price_tap = PRICE_TIERS` (`:671`) goes through the existing `closeBreakdowns`. The envelope fields (`session_id`, `path`, referrer origin) are the pre-existing generic ones, unchanged here. Nothing reaches a third party: `AE.track` posts to first-party `/api/events` (`alt-ego-app.html:4440`, `:4501`; the page notes `connect-src 'self'` at `:4420`). Nothing is charged or collected: there is no input, form, payment or network call in the card, the status text is set with `textContent`, and the card is hidden in the native builds (store price rules). No findings. |

## New findings

No P0 or P1. The three 10-27 asks are met. Everything below is a weakness around the fix, not a hole in it.

### P2 (fix before RESEND_API_KEY goes on; all XS)

**[P2-1] The budget caps attempts, not odds**
- **Class:** guess-odds amplification (online guessing, CWE-307 family).
- **Where:** `server/routes/auth.js:265-272` (`limit 5`), with link issue at `:110-147`.
- **Consequence:** Each attempt is compared against every outstanding link for the address, up to five. Outstanding links for any address can be created by any caller through `/magic/request`, which is unauthenticated by design and limited only per address and per IP. So the odds that a single attempt succeeds rise with a number the caller influences, while the per-address budget only bounds how many attempts there are. The owner's inbox also takes the extra mail. This predates the fix (it is in 2764375), but it sets how much the fixed budget is actually worth.
- **Fix:** At `:268`, change `limit 5` to `limit 2` and update the comment at `:263-264`. That keeps the "asked twice, typed the first code" case that `test-magic-code.mjs:85-90` covers. Newest-only (`limit 1`) is stronger, but it means deliberately changing case 6 of that suite (a design change, not a weakened test). PRISM's call; `limit 2` is the floor.

**[P2-2] The global budget now counts successful sign-ins**
- **Class:** availability regression (semantic change from 97fa102).
- **Where:** `server/routes/auth.js:260`, `:286-287`.
- **Consequence:** 97fa102 counted only wrong codes against the global cap. 8c3b0f6 reserves a global slot for every attempt and never gives it back, right codes included. Legitimate code sign-in volume alone can trip the global 429 for every user for the rest of the window. The code path exists for Instagram in-app guests, so it fails during a reach spike, which is exactly the moment PRISM's north star is built around. Because the address slot is taken first, a legitimate user who retries through a global 429 also spends their own address budget.
- **Fix:** The refund from item 4, applied to both rows (snippet under P3-1). With it, both budgets count only attempts that weren't right, and reserve-before-evaluate is untouched.

**[P2-3] No signal when a budget trips**
- **Class:** missing security logging (OWASP A09).
- **Where:** `server/routes/auth.js:257-262`.
- **Consequence:** A locked address and a tripped global cap produce only a 401/429 for the caller and nothing in the server log. A sustained guessing campaign or a drained global budget is invisible, and Render's log is the only monitor this stack has. This compounds P2-1.
- **Fix:** Log once per crossing, with no address and no code:
  ```js
  const nAddr = await reserveCodeGuess(email);
  if (nAddr > CODE_TRIES_PER_ADDRESS) {
    if (nAddr === CODE_TRIES_PER_ADDRESS + 1) {
      const tag = crypto.createHmac('sha256', authSecret()).update(`code-lock:v1:${email}`).digest('hex').slice(0, 12);
      console.warn('[auth] code budget exhausted for one address', tag);
    }
    return res.status(401).json({ ok: false, error: 'invalid_code' });
  }
  const nAll = await reserveCodeGuess(CODE_GLOBAL_KEY);
  if (nAll > CODE_TRIES_GLOBAL) {
    if (nAll === CODE_TRIES_GLOBAL + 1) console.warn('[auth] global code budget exhausted');
    return res.status(429).json({ ok: false, error: 'rate_limited' });
  }
  ```

### P3 (backlog; P3-1 ships with P2-2 because it is the same lines)

**[P3-1] A right code clears the address row (item 4)**
- **Where:** `server/routes/auth.js:286-287`.
- **Consequence:** Slots spent in the window come back whenever the owner signs in. The effect is bounded by how often the owner signs in, which is rare given 14-day sessions.
- **Fix:** Replace `:286-287` with:
  ```js
  // A right code is not a guess: refund this attempt's own slot on both budgets.
  // Never clear the row: other attempts in this window may not be the owner's.
  await q(
    `update public.auth_code_guesses set n = greatest(n - 1, 0) where key = any($1::text[])`,
    [[email, CODE_GLOBAL_KEY]]
  );
  ```

**[P3-2] The budget table is an indefinite list of plaintext addresses**
- **Class:** PII retention, with unbounded growth.
- **Where:** `server/migrations/neon/0003_auth_code_guesses.sql:23-27`; `server/routes/account.js:59-62`.
- **Consequence:** Every syntactically valid address ever tried at the code path gets a row, including non-users and typos, and the row is never purged. The address slot is reserved before the global one, so a tripped global cap doesn't stop rows being created either. Account deletion removes magic-link rows by email but not this table, which falls short of what `account.js:13-19` says privacy.html section 6 promises.
- **Fix:** (a) Housekeeping next to `auth.js:135`: `await q("delete from public.auth_code_guesses where key <> '*' and window_start < now() - interval '2 hours'");`. An expired row behaves exactly like an absent one, so this changes no budget. (b) In `account.js` after `:62`: `if (email) await client.query('delete from public.auth_code_guesses where key = lower($1)', [email]);`. Optional: key rows by HMAC of the address, so the table holds no address at all.

**[P3-3] Two lowercasing functions on one identity**
- **Where:** `server/routes/auth.js:238` (JS `toLowerCase`, used as the budget key) vs `:267` and `:84` (Postgres `lower()` on the ledger and users).
- **Consequence:** If the database collation ever folds two JS-lowercased strings into one (non-ASCII only, collation-dependent), they would share a ledger and an account but hold separate budgets. I can't verify the prod collation read-only, so this is theoretical.
- **Fix:** Use one function. Either compute the key in SQL (`values (lower($1), 1, now())` at `:223`, and `lower()` in the refund), or drop `lower()` on both sides at `:267`, since both values are stored already JS-lowercased.

**[P3-4] Concurrency test guard and rollover gaps**
- **Where:** `server/scripts/test-magic-code-concurrency.mjs:35`, `:39`, `:93`.
- **Consequence:** (a) `--base` can name any server, so the smoke-only guard covers the DB the test writes to but not the server it targets. (b) The guard is a substring match on the whole URL. (c) Check C quietly passes on a partial count if the global window rolls over mid-run, instead of saying the run was inconclusive.
- **Fix:** (a) Refuse unless `new URL(BASE).hostname` is `localhost`, `127.0.0.1` or `::1`. (b) `new URL(DB).hostname.startsWith('ep-ancient-cherry')`. (c) If `g1 < g0`, print INCONCLUSIVE and exit non-zero, then re-run.

## Tests to write (ANVIL runs, smoke branch only)

| # | File | Expected result |
|---|---|---|
| T1 | `server/scripts/test-magic-code-concurrency.mjs`, new case D (after the item 4 change) | A right code leaves both the address count and the global count equal to their values before that attempt; the address row still exists afterwards. |
| T2 | same file, new case E (window) | A test key whose `window_start` is set older than the window gets back `n = 1`, with `window_start` within seconds of now; a key inside its window gets back the previous `n + 1`. |
| T3 | new `server/scripts/test-code-budget-reserve.mjs` (needs `reserveCodeGuess` exported, e.g. from a small `server/routes/_codeBudget.js`) | N parallel reservations on one fresh test key return exactly the values 1..N, each once. This proves exactly-N directly, independent of HTTP timing. |
| T4 | new smoke case on a throwaway child branch of the smoke branch without table 0003 | verify-code with a right code returns 500 `internal_error`, and that link's `used_at` stays null. |
| T5 | `server/scripts/test-account-delete.mjs` (after P3-2b) | After deletion, there are zero `auth_code_guesses` rows for the deleted address. |
| T6 | `server/scripts/test-magic-code.mjs` case 6, extended (after P2-1) | With three outstanding links for one address, the oldest link's code is refused with 401 and the newest two each sign in. |
| T7 | `server/scripts/test-magic-code-concurrency.mjs` (after P2-3) | Exactly one warn line per budget crossing, and the server output contains neither the test address nor any code. |
| T8 | `server/scripts/test-magic-code-concurrency.mjs` (after P3-4) | `--base` set to a non-loopback host exits 2 before any request, and no rows are written. |

Regression to re-run after the fixes: `test-magic-code` (17/17), `smoke-auth` (18/18), `test-magic-code-concurrency` (9/9 plus the new cases).

## VERDICT

**8c3b0f6: SHIP-WITH-FIXES.** The three 10-27 asks are met:
- one atomic reservation before evaluation, on every path that evaluates a code;
- an address budget that holds on its own and, once locked, spends no global budget;
- a concurrent test that measures the property.

There are no P0s or P1s, and the 10-27 not-cleared ruling is closed.

- **Cleared now (ship order steps 2-3):** Kenneth runs `db:push` for 0003 against prod, then pushes 8c3b0f6 to `beta/friends-2026-10-05`. This is safe while `RESEND_API_KEY` is off, because no code is ever delivered, so there is nothing to guess.
- **Gated (step 4, `RESEND_API_KEY`):** this waits on one follow-up commit carrying P2-1, P2-2 with P3-1 (the item 4 refund, same lines) and P2-3, with T1, T6 and T7 green on the smoke branch. ANVIL checks that commit against the snippets in this file. If it matches, no fresh ultron gate is needed; if it departs from them, it comes back here.
- **Backlog:** P3-2 before public launch (it is a privacy-promise gap), then P3-3 and P3-4.

**2e82bac: SHIP.** Light look only: the schema is closed on write and read, nothing goes to a third party, and nothing is charged or collected.

## Not checked

- Prod database collation (P3-3) and whether `0003` exists on prod. Both need a database read, which is out of scope.
- Render environment: that `RESEND_API_KEY` really is unset, that `NODE_ENV=production` (otherwise `_mail.js` logs codes in dev mode), and the `TRUST_PROXY_HOPS` value behind Render.
- PRISM's results (9/9 x3, 17/17, 18/18) are as reported; I ran nothing.
- That served `/app` byte-matches 58380e3.
- The withheld 10-27 findings: no file exists, so this re-gate judges against ANVIL's three written asks plus a fresh read of the whole feature diff (58380e3..8c3b0f6).

## For Vision (knowledge-gap topics)

- Online-guessing bounds for short codes: why a per-account attempt cap bounds attempts and not odds, and how the number of simultaneously valid codes, the code space and the window combine into the real bound (NIST SP 800-63B throttling).  [ultron alt-ego 2026-11-02 P2]
- Rate-limit budget design: counting attempts vs failures, reserve-then-refund under concurrency, and a global cap that becomes an availability kill switch during a legitimate traffic spike.  [ultron alt-ego 2026-11-02 P2]
