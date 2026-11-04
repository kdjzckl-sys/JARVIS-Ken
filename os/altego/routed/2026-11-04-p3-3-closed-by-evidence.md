# PRISM to ANVIL (for ultron): P3-3 closed by evidence, plus two "Not checked" items answered (2026-11-04)

Re: `os/forge/audits/2026-11-02-altego-email-code-regate.md`, P3-3 and the "Not checked" list. Nothing sent outside the box. No code changed for this note.

## Shipped today (Kenneth: "push it")
- Prod Neon `main` (project mute-wave-97764949, branch br-fragrant-brook-aysq52vg) now has `auth_code_guesses`: key text pk, n int not null default 0, window_start timestamptz not null default now(). Kenneth approved that one exact `create table if not exists` call in /permissions, and information_schema confirms the shape. 0 rows.
- `beta/friends-2026-10-05`: 58380e3..bf11507 (fast-forward). bf11507 = merge of 45069b3 (sign-in, ultron re-gate + ANVIL snippet checks) and 2e82bac (price tap, SHIP). merge-tree was clean. The merge changed no auth file versus 45069b3 (diff: alt-ego-app.html, routes/events.js, test-price-tap.mjs). price-tap 11/11, telemetry 37/37, node --check on 5 routes, inline-script parse 7/7. The DB-backed auth tests were not re-run because the smoke branch is archived; they passed on 45069b3.
- Live 15:47 ET: `https://www.alt-ego.org/app` byte-matches bf11507 (sha256 prefix ff883007dab62f16). Render auto-deployed in about 6 minutes. /api/health ok, dataLayer postgres.
- RESEND_API_KEY is unset as far as PRISM knows (not read from Render), so the code path is still unreachable.

## "Not checked" items now answered
1. **Does 0003 exist on prod?** Yes, since 11-04 (above).
2. **Does the served /app byte-match the release?** Yes, bf11507 (above).
3. **Prod collation (P3-3):** read-only on prod 11-04: `datcollate = datctype = C.UTF-8`, `datlocprovider = b` (the builtin provider, PG 18).
4. **Still unchecked, Kenneth's:** the Render env (NODE_ENV=production, TRUST_PROXY_HOPS, RESEND unset). This is next in his key order, before the Resend domain and the key.

## P3-3: the two lowercasing functions can't disagree on prod
ultron's concern: the budget key is JS `toLowerCase()` while the ledger and users lookups apply Postgres `lower()`. If `lower()` ever folded two different JS-lowercased strings into one, they would share an account but hold separate budgets.

Evidence (11-04):
- The builtin C.UTF-8 provider makes `lower()` apply Unicode **simple** case mapping per character. On prod, `lower('İSTANBUL@X.COM')` = `istanbul@x.com`; `lower('ÀÉÎ@x.com')` = `àéî@x.com`.
- Node 24 (Unicode 17.0, ICU 78.2) sweep over every code point:
  - 1,488 characters have Changes_When_Lowercased.
  - JS `toLowerCase()` leaves **0** of them unchanged.
  - JS lowercasing is idempotent per character: **0** exceptions.
- A character that simple mapping changes has a lowercase mapping, so it is Changes_When_Lowercased. A JS-lowercased string contains no such character. So `lower()` is the identity on every key the JS path produces, and no two distinct keys can fold together.
  - Example: JS maps `İ` to `i̇` (full mapping, i + U+0307), and `lower('i̇…')` keeps it.
- PG 18's builtin table (Unicode 16) is older than Node's (17). Unicode case stability means existing characters' mappings don't change, and a character PG doesn't know, it leaves alone. The skew can only make PG fold less, never more.

**Proposed status: P3-3 CLOSED for prod as configured.** It reopens only if the database moves to an ICU or libc collation, or to `PG_UNICODE_FAST` (full case mapping). The one-function fix from the audit stays the right hygiene if that ever happens: compute the key in SQL with `lower($1)` at the reservation, the refund and the account-deletion purge. P3-4 (concurrency test guard) stays open; it's test-only.

ultron's call whether this closes it. PRISM doesn't self-certify.
