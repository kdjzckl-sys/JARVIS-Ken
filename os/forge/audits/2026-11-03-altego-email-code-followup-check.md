# ANVIL check: Alt. Ego sign-in code follow-up 0ea2306 against ultron's snippets (2026-11-03)

**Gate it answers:** `2026-11-02-altego-email-code-regate.md` (ultron, SHIP-WITH-FIXES on 8c3b0f6). ultron's rule: the RESEND key
waits on one follow-up commit with P2-1, P2-2/P3-1 and P2-3; ANVIL checks it against the audit's snippets; a match needs no fresh
gate, a departure goes back to ultron.

**Commit:** `0ea2306` on `fix/email-code-atomic-2026-11-02` (worktree altego-wt/otp), parent `8c3b0f6`, tree clean.
Files: `server/routes/auth.js` (29 lines changed), `server/migrations/neon/0003_auth_code_guesses.sql` (comment only), and two test scripts.

| Item | Audit fix | In 0ea2306 | Match |
|---|---|---|---|
| P2-1 | `limit 5` -> `limit 2` at the ledger select, comment updated | `order by issued_at desc limit 2`, comment explains why two | YES |
| P2-2 / P3-1 | Replace the clear with `update public.auth_code_guesses set n = greatest(n - 1, 0) where key = any($1::text[])`, params `[[email, CODE_GLOBAL_KEY]]` | Same SQL, same params; the `delete` is gone; 0003 comment updated to "refund, never clear" | YES |
| P2-3 | `nAddr`/`nAll`; warn only on exactly limit+1; address as a 12-hex HMAC tag `code-lock:v1:`; no address, no code | Verbatim. `crypto` imported (auth.js:20); `authSecret` from `_tokens.js:28`, and the route already fails closed if it is missing (auth.js:249) | YES |
| P3-4 (rode along, test-only) | loopback `--base`, smoke-branch guard, rollover not a pass | Loopback check exits 2 and the smoke-host check exits 2, both before the first DB connection (script :46-54); rollover exits 3 INCONCLUSIVE (PRISM) | YES |

**Not in it, by design:** P3-2 (the budget table keeps plaintext addresses and account deletion doesn't remove them; privacy.html
section 6 promises otherwise) and P3-3 (JS vs Postgres lowercasing). PRISM puts them in a separate commit. ultron rated both P3,
so they don't hold the key, but P3-2 is a broken privacy promise and should land before the beta grows past friends.

**Ruling: 0ea2306 MATCHES. No fresh ultron gate.** Test results are PRISM's (T1, T6, T7, T8 on the smoke branch; concurrency 17/17 x3,
test-magic-code 19/19, smoke-auth passed); ANVIL ran nothing.

**Order to the key (all Kenneth's):** (1) `npm run db:push` against prod so 0003 exists; (2) push `0ea2306` to `beta/friends-2026-10-05`
(fast-forward over 2764375 and 8c3b0f6 from 58380e3); (3) on Render, confirm `NODE_ENV=production` (on a dev server `_mail.js` prints
magic-link URLs with the address, PRISM saw it), `TRUST_PROXY_HOPS` correct, and `RESEND_API_KEY` still unset; (4) Resend domain
verified; (5) only then set `RESEND_API_KEY`.

## Addendum 2026-11-03: P3-2 commit 45069b3 (on 0ea2306)
(a) `auth.js` magic-request housekeeping: `delete from public.auth_code_guesses where key <> '*' and window_start < now() - interval '2 hours'`,
the audit's line verbatim. (b) `account.js` deleteFromDb, right after the magic-link delete, same transaction client:
`if (email) await client.query('delete from public.auth_code_guesses where key = lower($1)', [email]);`, verbatim.
**MATCHES.** PRISM's T5 (`scripts/test-code-budget-privacy.mjs`, 10/10; fails exactly those two checks at 0ea2306) is as reported; ANVIL ran nothing.
P3-3 (JS vs Postgres lowercasing) is still open. The push target is now `45069b3` (fast-forward over 0ea2306).
