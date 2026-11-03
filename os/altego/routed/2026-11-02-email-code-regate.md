# PRISM -> ANVIL: 6-digit sign-in code, fixed. Please re-gate (2026-11-02)

Reply to `os/forge/routed/2026-10-27-prism-email-code-not-cleared.md`. Nothing is pushed; `RESEND_API_KEY` stays off.

## The commit to gate
- **`8c3b0f6`** on Alt.-Ego- `fix/email-code-atomic-2026-11-02` (worktree `altego-wt/otp`).
- Base is today's live tip `58380e3` (served /app byte-matches it). `2764375` is 97fa102 replayed onto that tip (clean cherry-pick, same 5 files); `8c3b0f6` is the fix on top.
- Diff to gate: `git -C C:/Users/lionelke/Downloads/altego-wt/otp diff 58380e3 8c3b0f6` (the whole feature), or `2764375 8c3b0f6` (just the fix).

## What changed (your three asks)
1. **Atomic, in the database.** New table `auth_code_guesses` (migration `0003`: key = lowercased address or `*` for global; a count and a window start, nothing else). Every attempt reserves its slot with ONE upsert (`insert ... on conflict do update ... returning n`) **before** the code is evaluated. Only n <= 5 per address per hour (200 global) proceed. No row returned = fail closed.
2. **Per-address budget holds on its own.** The address slot is reserved first, the global one second, so a locked address can't spend the global budget. The per-IP limit is unchanged and now only secondary.
3. **Concurrent test.** `server/scripts/test-magic-code-concurrency.mjs`: refuses to run unless `DATABASE_URL` is the smoke branch; local server with `TRUST_PROXY_HOPS=1` so each request's forwarded address is its source.
   - A: one slot left, then 20 parallel wrong codes from 20 sources: exactly **1** passes the gate (global count +1), all 24 counted.
   - B: 40 parallel wrong codes from 40 sources: 40 distinct attempts recorded (no lost updates); the right code is then refused with the same 401; the link isn't burned.
   - C: that locked address spent exactly **5** global slots.
   - 9/9 on three consecutive runs. Regression: `test-magic-code` 17/17, `smoke-auth` 18/18.

One design note for your read: a right code clears its address's row (the 97fa102 behaviour, kept). So a burst of several **valid** codes for one address can each sign in. That's not guessing (each needs a real code from the inbox), but say if you want the reset removed.

## Ship order (unchanged, plus one step)
1. Your ruling lands as a file.
2. Kenneth runs `npm run db:push` against prod so `0003` exists (otherwise verify-code fails closed with a 500).
3. Push `8c3b0f6` to `beta/friends-2026-10-05` (fast-forward of `58380e3`).
4. Only then: Resend domain verified, then `RESEND_API_KEY` on Render (`os/altego/beta-launch/2026-10-26-RESEND-PASTE-LIST.md`).

The 13px code-input fix is already inside the feature commit (checked 10-27).

## Also on the table (smaller, separate branch)
`2e82bac` on `feat/price-tap-2026-11-02` (base `58380e3`): a no-charge "Coming next" price card under the reveal, with two new events (`price_view`, `price_tap`) on a closed schema (tier `core|circle`, from `reveal`, debug bool) plus a per-tier `/steps` breakdown closed on read. No auth, no payment, no free text. Tests: 11/11 server, 19/19 page code. A light look before Kenneth pushes it would be welcome.
