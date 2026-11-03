---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-11-03
scope: Re-gate of the 6-digit sign-in code fix 8c3b0f6 (base 58380e3, feature replay 2764375) on fix/email-code-atomic-2026-11-02; light look at 2e82bac (feat/price-tap-2026-11-02)
p0_count: PENDING
p1_count: PENDING
p2_count: PENDING
p3_count: PENDING
vision_topics: PENDING
top_finding: PENDING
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
| 4 | PRISM's design question (right code clears the address row) | PENDING | |
| 5 | Migration 0003 (`auth_code_guesses`) and fail-closed | **PASS** (P3-2 noted) | `server/migrations/neon/0003_auth_code_guesses.sql:23-27`: `key text primary key`, `n integer`, `window_start timestamptz`. No code, no IP, no outcome. The primary key is the unique index `on conflict (key)` targets, which is what makes the upsert atomic. Without it the statement would error, which still fails closed. Idempotent (`if not exists`). `db:push` (`server/scripts/db-push.mjs:47-51`) re-applies 0001 and 0002 too; both are `if not exists` / `create or replace` / `drop trigger if exists` then recreate, with no data-destructive statements, so the prod push is safe to run. Fail-closed confirmed: a missing table makes `q1` throw inside the try at `auth.js:248`, which returns 500 at `:292-294` before the ledger read; a returned row that is missing or non-integer becomes `Infinity` at `:232`, which is a 401. The only way to reach the compare at `:272` is through two finite `n <= limit` checks; `dbEnabled` false is a 503 at `:236`, and there is no in-memory or flat-file fallback. No fail-open path. Gap: the key is the plaintext address, kept with no expiry and not removed on account deletion. See P3-2. |
| 6 | Concurrency test (`server/scripts/test-magic-code-concurrency.mjs`) | **PASS** (P3-4 noted) | The assertions measure the right outcomes. Gate passes are counted through the global row, which only attempts that clear the address gate can reach (`:76`, `:94`). No lost updates means the final count equals the attempts made (`:77`, `:85`). The lock holds against the right code with the same 401 body (`:87`), and the link is not burned (`:89`). The property itself rests on Postgres `ON CONFLICT DO UPDATE` semantics (row lock, update applied to the latest row version), not on timing, so 9/9 is expected; the test's value is as a regression guard. Undici opens parallel connections and the server pool allows 10, so a regression to read-then-write would very likely fail `:77`/`:85`. It self-detects a server started without `TRUST_PROXY_HOPS=1`: the per-IP limiter turns burst statuses into 429 and fails `:75`. Smoke-only guard: `:39` refuses unless the URL contains the smoke endpoint id. That is a substring match, and it guards only the test's own DB client, not `--base`. Gaps are in P3-4. |
| 7 | 2e82bac price-tap (light look) | PENDING | |

## New findings

PENDING

## Tests to write (ANVIL runs)

PENDING

## VERDICT

PENDING
