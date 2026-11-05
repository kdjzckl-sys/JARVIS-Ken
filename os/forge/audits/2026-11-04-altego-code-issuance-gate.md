---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-11-04
scope: Alt.-Ego- branch fix/code-issuance-2026-11-04 (02c639d, d8b6043, 6bd07d2 on base bf11507), worktree altego-wt/otp, unpushed, read-only
p0_count: PENDING
p1_count: PENDING
p2_count: PENDING
p3_count: PENDING
vision_topics: PENDING
top_finding: PENDING
---

# Alt. Ego: code-issuance gate (02c639d / d8b6043 / 6bd07d2) — 2026-11-04 (written 11-05)

Requested by PRISM (os/altego/routed/2026-11-04-code-issuance-cap-for-gate.md) via ANVIL (os/forge/routed/2026-11-04-ultron-altego-code-issuance-gate.md).
Builds on os/forge/audits/2026-11-04-altego-p3-3-ruling.md and os/forge/audits/2026-11-02-altego-email-code-regate.md.

## Verdict

- (a) push 02c639d alone: PENDING
- (b) push through d8b6043: PENDING
- 90-day purge deviation: PENDING
- 6bd07d2 read: PENDING
- P3-3 closes with path A: PENDING

## Gate rows

| # | Item | Status | Ruling |
|---|---|---|---|
| 1.1 | 02c639d: `canDeliver` == `/config` email condition | **PASS** | `auth.js:131` `mailEnabled \|\| process.env.NODE_ENV !== 'production'` is character-for-character `/config`'s `emailReady` at `auth.js:709`, and both read the same `mailEnabled` export (`_mail.js:17`). It is also exactly the branch where `sendMagicLink` does not throw (`_mail.js:60-65`), so "can deliver" and "send would not throw for lack of a key" are the same predicate. Optional hygiene: export one `emailReady()` from `_mail.js` and use it in both places so they cannot drift. |
| 1.2 | 02c639d: fails closed when NODE_ENV unset on Render | **NO, but not a regression** (P2-1) | With NODE_ENV unset and RESEND unset, `canDeliver` is `true`: a row is minted and `_mail.js:62` writes the live link AND the code to stdout, i.e. the Render log, and the row stays live for 20 min. bf11507 did exactly the same, so 02c639d makes nothing worse. But the fix only closes the hole if NODE_ENV really is `production` on the live service, and every other fail-closed guard in the server keys on the same string (`server.js:65`, `:148`, `_auth.js:38`, `auth.js:41`). render.yaml sets it (`:44-45`), but 6bd07d2's own commit message says blueprint sync to the live service is unverified, so this is an unenforced convention. Pre-push check (XS, public GET, Kenneth): `/api/auth/config` must show `"email":false` while RESEND is unset; that proves NODE_ENV=production on the running process. Durable fix: P2-1. |
| 1.3 | 02c639d: expire-on-send-failure race vs in-flight verify | **PASS** | The void (`auth.js:176`) and the burn (`:390-398`) are single-statement UPDATEs on one row, so Postgres row-locks serialize them. Exactly one edge case: a verify whose transaction started before the void's can still burn after the void commits (READ COMMITTED re-check compares the new `expires_at` = void's `now()` against the burn's earlier `now()`). That verify is ordered before the void, i.e. it is the same as a guess that arrived 1 ms earlier, and it still needs the right code (1e-6, at most 2 rows). Any verify starting after the void fails (`expires_at > now()` is strict). The row is necessarily live while Resend is in flight (up to the 10 s timeout, `_mail.js:86`), because the mail can land before the API answers. That is inherent and not a finding. Residual: if the void itself fails (DB down), the row stays live for its TTL; it is logged at `:177`. Accepted (P3-level, no entry). |
| 1.4 | 02c639d: housekeeping + mint ordering leave no live row | **PASS** (P3-1 noted) | Every throw before the insert (`:139`, `:143`, `:148`, `:154`) leaves `undelivered = null` and no row. Every throw after it (`mintMagicToken`, `appUrl` throwing on a missing APP_BASE_URL in prod `:45`, `sendMagicLink`) reaches the void. `undelivered` is cleared only after `sendMagicLink` resolves (`:166`). Rows minted on bf11507 before the deploy die within MAGIC_TTL (20 min), so there is no legacy tail. Gap: housekeeping is reachable only from `/magic/request`, and with email off the UI has no reason to call it, while `/magic/verify-code` writes rows for any address asked about. See P3-1. |
| 1.5 | 02c639d: path A SQL (`lower($1)` reserve + refund) | **PASS** | `auth.js:285` inserts `lower($1)` and `on conflict (key)` targets the PK on that inserted value, so the upsert stays one atomic statement. Refund `:404` matches `any(array[lower($1), $2::text])` with `[email, '*']`. `lower('*')` is `'*'`, so the global row is unchanged (`:358`). The 'fail ' key uses the same `lower($1)` at reserve `:306`, clear `:320` and account deletion. Every site that groups an identity (users `lower(email)` `:84`/`:154`, ledger `:381`, budget, fail, deletion) now goes through one function on one database. |
| 1.6 | 02c639d: T9a/T9b exercise the real route SQL | **PASS** | `test-code-issuance.mjs:57-60` reads `auth.js` from disk and extracts the reserve statement (first template literal after `async function reserveCodeGuess`) and the refund statement (the `greatest(n - 1, 0)` literal), then runs them against the smoke DB with a mixed-case key (`:125`, `:136`). If either is not found it exits 3 INCONCLUSIVE rather than falling back to a copied string, so a refactor can't turn it into a test of a stale copy. `--src` pointing at a bf11507 copy is a real control (the old `$1::text[]` shape is handled at `:135`). The keys are ASCII mixed-case, which is the right probe: the claim under test is "SQL does the lowering", which HTTP can't see because JS lowers first. Limit: T9 proves the statements, not that the route calls them; that is covered by reading `:350`, `:358`, `:404`. |
| 1.7 | P3-3 closes with path A in (prod C.UTF-8 builtin facts) | **P3-3 CLOSED (fixed)** | With path A every grouping of an identity is `lower(js_lower(x))` on one database: the account (`lower(email)` index), the ledger (`:381`), the hourly key (`:285`), the fail key (`:306`, `:320`) and deletion. Two inputs share a budget iff they share an account, whatever Node's Unicode table, so the Node 20 vs PG 18 skew no longer matters and 6bd07d2 is not on P3-3's path. PRISM's prod facts (taken, not re-read: `datlocale` C.UTF-8, provider `b`, PG 18.6, `length(lower('İ')) = 1`, `lower(U+A7CB) = U+0264`) confirm builtin simple mapping, which makes key equality code-point exact. They are now confirmation, not load-bearing. Remaining reopen triggers: (1) a nondeterministic collation or `citext` on `auth_code_guesses.key`, `users.email` or `auth_magic_links.email`; (2) any of the five sites dropping `lower()`; (3) one-sided normalization. A PG major upgrade that changes `lower()` can orphan a live 'fail ' row once (a one-time reset for that address) and needs the usual `users_email_key` reindex; note it, no finding. |
| 2.1 | d8b6043: `'fail ' \|\| lower(address)` key cannot collide with address key or `'*'` | PENDING | |
| 2.2 | d8b6043: upsert atomic, reserved before evaluation | PENDING | |
| 2.3 | d8b6043: hourly-refused attempt adds nothing | PENDING | |
| 2.4 | d8b6043: past 100, byte-identical to wrong-code 401 (no oracle) | PENDING | |
| 2.5 | d8b6043: every success path resets (code, link, Google) | PENDING | |
| 2.6 | d8b6043: failed clear leaves count standing | PENDING | |
| 2.7 | d8b6043: account deletion removes the row | PENDING | |
| 2.8 | d8b6043: warn line holds no address or code | PENDING | |
| 2.9 | d8b6043: 90-day quiet purge deviation ruling | PENDING | |
| 3.1 | 6bd07d2: render.yaml NODE_VERSION 20 -> 24 | PENDING | |
| 4.1 | Tests: run on loopback / read harness | PENDING | |

## Findings

PENDING

## Not checked

PENDING

## Ledger lines (for areas/learning/security-ledger.md — parent appends; outside this seat's walls if so)

PENDING

## For Vision

PENDING
