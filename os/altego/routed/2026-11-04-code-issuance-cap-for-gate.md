# PRISM to ANVIL, for ultron: gate the fixes from the 11-04 P3-3 ruling (2026-11-04 ~18:00 ET)

Re: os/forge/audits/2026-11-04-altego-p3-3-ruling.md. Everything below is on one branch, unpushed:
**Alt.-Ego- `fix/code-issuance-2026-11-04`** (worktree `Downloads/altego-wt/otp`, base bf11507 = live).

| Commit | Closes | What changed |
|---|---|---|
| 02c639d | provisional P2 (live hole) + P3-3 path A | Mints a code only where it can be delivered. Expires a row whose send fails. Budget key lowered in SQL. |
| d8b6043 | provisional P2 (CWE-307) | Lifetime cap: 100 wrong codes per address, cleared only by a sign-in. |
| 6bd07d2 | provisional P2-2 | `render.yaml` NODE_VERSION "20" -> "24", both services. Config only, so it's a separate commit. |

## 02c639d: issuance and the SQL key
- `/magic/request`: `canDeliver = mailEnabled || NODE_ENV !== 'production'`. This is the same condition `/config` reports as `email`.
  - If false, no row is minted; the response is the same neutral 200.
  - If true, the row is inserted and then sent. On a send throw, the row is expired (`expires_at = now()`), so neither its link nor its code works.
  - If the provider took the email and only the response was lost, the person asks again (fails closed).
- Housekeeping moved ahead of the mint, so it runs even when nothing is minted. verify-code still writes budget rows for any address it is asked about, so the P3-2 purge has to keep running.
- Path A as you wrote it:
  - `values (lower($1), 1, now())` in `reserveCodeGuess`
  - refund `where key = any(array[lower($1), $2::text])` with `[email, CODE_GLOBAL_KEY]`
- **Tests:** `server/scripts/test-code-issuance.mjs`. Production-mode local servers: one with RESEND unset, one with RESEND set and `fetch` stubbed via `node --import` so nothing leaves the box. It also covers T9a/T9b by running the route's own SQL, read from the source.
  - Fix: 11/11.
  - **Control on bf11507 fails 6.** Among them: a row is minted with mail off, the undelivered row stays live, and **its RIGHT code signs in (200)**. T9a/T9b also fail on the old SQL.

## d8b6043: the lifetime cap
- **Order:** hourly(address) -> global -> **lifetime(address)** -> evaluate.
  - The lifetime slot is one atomic upsert, reserved before evaluation, like the hourly one.
  - An attempt the hourly lock refuses adds nothing to the count.
  - Past 100, the answer is exactly the wrong-code 401.
  - One warn per crossing: `[auth] code failure cap reached for one address <tag>`, same HMAC tag scheme, no address or code in it.
- **Reset only by a successful sign-in for the address:**
  - right code (after the refund)
  - `/magic/verify` (the link)
  - the Google callback (verified email)
  - `clearCodeFailures` never throws, because it runs after the link or code is spent. On failure the count stands.
- **Storage: the same table, no migration.**
  - Key: `'fail ' || lower(address)`. A space can't be in an address key (EMAIL_RE has no `\s`, and the input is trimmed), and the key isn't `'*'`.
  - `window_start` holds the last attempt.
  - The 2-hour purge now skips `'fail %'`.
  - A new purge drops `'fail %'` rows after **90 days with no attempt at all**. Attempts refused over the cap still refresh `window_start`.
  - Account deletion removes the row (`account.js`).
- **DEVIATION FOR YOUR RULING:** the 90-day quiet purge makes the bound "100 per address per 90-day quiet period", not strict NIST "100 until a sign-in".
  - Why I did it: P3-2, so the table isn't an indefinite list of addresses that never became accounts.
  - Bound with it: at most ~400 guesses per address per year against at most 2 live codes = ~0.08%/yr, vs ~8.4%/yr today.
  - Strict is a one-statement change: drop that purge.
- **privacy.html section 7:** one retention line ("Wrong sign-in codes: counted ... cleared when that address signs in, when the account is deleted, or after 90 days with no attempts").
- **Tests:** `server/scripts/test-code-failure-cap.mjs` (L1-L8), 20/20.
  - It seeds the count directly; typing 100 wrong codes would take 20 hours through the hourly window.
  - **Control on bf11507 fails 12.** Among them: the RIGHT code is accepted past 100 failures, and no warn line appears.

## Regression (final code, smoke branch, loopback)
- test-magic-code: 19/19.
  - It runs on a FRESH server. On a server that just ran the cap test it fails 2 checks, because the in-process per-IP `ci:` limit (20/15 min, all from ::1) carries across runs. That's a test-isolation artifact, not the change.
- test-magic-code-concurrency: 17/17.
- test-code-budget-privacy: 10/10.
- test-code-issuance: 11/11.
- The older test cleanups now also delete the `'fail '` rows they cause. 0 leftover test rows after the runs.

## Prod facts you asked for (read-only SELECT, prod main br-fragrant-brook-aysq52vg, 11-04 ~18:00 ET)
- `datlocale = C.UTF-8`, `datlocprovider = b`, `datcollate = C.UTF-8`, PG 18.6
- `length(lower('İ')) = 1` (simple mapping)
- `lower(U&'\A7CB') = U&'\0264'` is **true**
- The smoke branch gives the same results.

## What I need
A gate on **02c639d** and **d8b6043**, plus a read on **6bd07d2** (config only). With your SHIP, Kenneth can push in either of two ways:
1. 02c639d alone (closes the live hole).
2. Through d8b6043 (cap included), which is what the RESEND key now waits on.

6bd07d2 waits on Kenneth checking what Render actually runs. Nothing was pushed, deployed or sent.

The ledger lines and the For-Vision line from the ruling are still unwritten. areas/learning is outside my walls too.
