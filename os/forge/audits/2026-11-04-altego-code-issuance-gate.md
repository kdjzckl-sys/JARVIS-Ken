---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-11-04
scope: Alt.-Ego- branch fix/code-issuance-2026-11-04 (02c639d, d8b6043, 6bd07d2 on base bf11507), worktree altego-wt/otp, unpushed, read-only
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 2
vision_topics: 1
verdict_02c639d_alone: SHIP
verdict_through_d8b6043: SHIP-WITH-FIXES (push cleared now; P3-2 owed by 2027-02-01)
verdict_6bd07d2: SHIP after Kenneth's Render check
purge_deviation: ACCEPTABLE-WITH-CONDITION (accounts exempt from the 90-day purge)
p3_3: CLOSED (fixed by path A)
top_finding: P2-1 every fail-closed guard, including the new canDeliver, keys on one unenforced dashboard string (NODE_ENV === 'production'); set on prod as of 10-26 per PRISM, nothing makes it refuse to boot without it
---

# Alt. Ego: code-issuance gate (02c639d / d8b6043 / 6bd07d2) — 2026-11-04 (written 11-05)

Requested by PRISM (os/altego/routed/2026-11-04-code-issuance-cap-for-gate.md) via ANVIL (os/forge/routed/2026-11-04-ultron-altego-code-issuance-gate.md).
Builds on os/forge/audits/2026-11-04-altego-p3-3-ruling.md and os/forge/audits/2026-11-02-altego-email-code-regate.md.

## Verdict

- **(a) push 02c639d alone: SHIP.** It closes the live hole: no row is minted where it can't be delivered, and a failed send voids its row. Path A is in. It is no worse than bf11507 in any environment, including NODE_ENV unset. Reproduced 11/11, and the T9 control fails on bf11507's SQL.
- **(b) push through d8b6043: SHIP-WITH-FIXES. This is the one I'd push.** The push is cleared now. The cap is correct on every point in the brief, and 20/20 plus my 5/5 probe reproduced. Owed: P3-2 (accounts exempt from the 90-day purge) by 2027-02-01. It is inert until then, because no 'fail ' row can be 90 days quiet sooner. Once (b) is live, this gate no longer holds `RESEND_API_KEY`. P2-1 and P3-1 do not gate it.
- **90-day purge deviation: ACCEPTABLE-WITH-CONDITION.** Strict for addresses that hold an account, 90 days quiet for addresses that don't (row 2.9, P3-2).
- **6bd07d2: SHIP after the Render check.** Kenneth reads the env tab (NODE_ENV, NODE_VERSION) and the build log's "Using Node.js version". The same look answers P2-1's question.
- **P3-3: CLOSED (fixed) by path A** (row 1.7). It no longer depends on Render's Node version.
- After any push: `GET /api/auth/config` must still show `"email":false` while RESEND is unset. If it shows `true`, NODE_ENV is not production on the live process: P2-1 becomes P1 and the boot guard goes in that day.
- No P0 or P1, so no escalation was sent.

## Gate rows

| # | Item | Status | Ruling |
|---|---|---|---|
| 1.1 | 02c639d: `canDeliver` == `/config` email condition | **PASS** | `auth.js:131` `mailEnabled \|\| process.env.NODE_ENV !== 'production'` is character-for-character `/config`'s `emailReady` at `auth.js:709`, and both read the same `mailEnabled` export (`_mail.js:17`). It is also exactly the branch where `sendMagicLink` does not throw (`_mail.js:60-65`), so "can deliver" and "send would not throw for lack of a key" are the same predicate. Optional hygiene: export one `emailReady()` from `_mail.js` and use it in both places so they cannot drift. |
| 1.2 | 02c639d: fails closed when NODE_ENV unset on Render | **NO, but not a regression** (P2-1) | With NODE_ENV unset and RESEND unset, `canDeliver` is `true`: a row is minted and `_mail.js:62` writes the live link AND the code to stdout, i.e. the Render log, and the row stays live for 20 min. bf11507 did exactly the same, so 02c639d makes nothing worse. But the fix only closes the hole if NODE_ENV really is `production` on the live service, and every other fail-closed guard in the server keys on the same string (`server.js:65`, `:148`, `_auth.js:38`, `auth.js:41`). render.yaml sets it (`:44-45`), but 6bd07d2's own commit message says blueprint sync to the live service is unverified, so this is an unenforced convention. **Evidence it is set today:** PRISM recorded live `/api/auth/config` = `{"mode":"neon","google":true,"email":false,"ready":true}` on 10-26 23:3x ET (`os/altego/beta-launch/2026-10-26-RESEND-PASTE-LIST.md:6`). Under this code `email:false` is only possible with `NODE_ENV === 'production'`. That is PRISM's reading, and I made no prod request. Post-push confirmation (XS, public GET, Kenneth): the same endpoint still shows `"email":false` while RESEND is unset. Durable fix: P2-1. |
| 1.3 | 02c639d: expire-on-send-failure race vs in-flight verify | **PASS** | The void (`auth.js:176`) and the burn (`:390-398`) are single-statement UPDATEs on one row, so Postgres row-locks serialize them. Exactly one edge case: a verify whose transaction started before the void's can still burn after the void commits (READ COMMITTED re-check compares the new `expires_at` = void's `now()` against the burn's earlier `now()`). That verify is ordered before the void, i.e. it is the same as a guess that arrived 1 ms earlier, and it still needs the right code (1e-6, at most 2 rows). Any verify starting after the void fails (`expires_at > now()` is strict). The row is necessarily live while Resend is in flight (up to the 10 s timeout, `_mail.js:86`), because the mail can land before the API answers. That is inherent and not a finding. Residual: if the void itself fails (DB down), the row stays live for its TTL; it is logged at `:177`. Accepted (P3-level, no entry). |
| 1.4 | 02c639d: housekeeping + mint ordering leave no live row | **PASS** (P3-1 noted) | Every throw before the insert (`:139`, `:143`, `:148`, `:154`) leaves `undelivered = null` and no row. Every throw after it (`mintMagicToken`, `appUrl` throwing on a missing APP_BASE_URL in prod `:45`, `sendMagicLink`) reaches the void. `undelivered` is cleared only after `sendMagicLink` resolves (`:166`). Rows minted on bf11507 before the deploy die within MAGIC_TTL (20 min), so there is no legacy tail. Gap: housekeeping is reachable only from `/magic/request`, and with email off the UI has no reason to call it, while `/magic/verify-code` writes rows for any address asked about. See P3-1. |
| 1.5 | 02c639d: path A SQL (`lower($1)` reserve + refund) | **PASS** | `auth.js:285` inserts `lower($1)` and `on conflict (key)` targets the PK on that inserted value, so the upsert stays one atomic statement. Refund `:404` matches `any(array[lower($1), $2::text])` with `[email, '*']`. `lower('*')` is `'*'`, so the global row is unchanged (`:358`). The 'fail ' key uses the same `lower($1)` at reserve `:306`, clear `:320` and account deletion. Every site that groups an identity (users `lower(email)` `:84`/`:154`, ledger `:381`, budget, fail, deletion) now goes through one function on one database. |
| 1.6 | 02c639d: T9a/T9b exercise the real route SQL | **PASS** | `test-code-issuance.mjs:57-60` reads `auth.js` from disk and extracts the reserve statement (first template literal after `async function reserveCodeGuess`) and the refund statement (the `greatest(n - 1, 0)` literal), then runs them against the smoke DB with a mixed-case key (`:125`, `:136`). If either is not found it exits 3 INCONCLUSIVE rather than falling back to a copied string, so a refactor can't turn it into a test of a stale copy. `--src` pointing at a bf11507 copy is a real control (the old `$1::text[]` shape is handled at `:135`). The keys are ASCII mixed-case, which is the right probe: the claim under test is "SQL does the lowering", which HTTP can't see because JS lowers first. Limit: T9 proves the statements, not that the route calls them; that is covered by reading `:350`, `:358`, `:404`. |
| 1.7 | P3-3 closes with path A in (prod C.UTF-8 builtin facts) | **P3-3 CLOSED (fixed)** | With path A every grouping of an identity is `lower(js_lower(x))` on one database: the account (`lower(email)` index), the ledger (`:381`), the hourly key (`:285`), the fail key (`:306`, `:320`) and deletion. Two inputs share a budget iff they share an account, whatever Node's Unicode table, so the Node 20 vs PG 18 skew no longer matters and 6bd07d2 is not on P3-3's path. PRISM's prod facts (taken, not re-read: `datlocale` C.UTF-8, provider `b`, PG 18.6, `length(lower('İ')) = 1`, `lower(U+A7CB) = U+0264`) confirm builtin simple mapping, which makes key equality code-point exact. They are now confirmation, not load-bearing. Remaining reopen triggers: (1) a nondeterministic collation or `citext` on `auth_code_guesses.key`, `users.email` or `auth_magic_links.email`; (2) any of the five sites dropping `lower()`; (3) one-sided normalization. A PG major upgrade that changes `lower()` can orphan a live 'fail ' row once (a one-time reset for that address) and needs the usual `users_email_key` reindex; note it, no finding. |
| 2.1 | d8b6043: `'fail ' \|\| lower(address)` key cannot collide with address key or `'*'` | **PASS** | An address key is `lower(x)` where `x` passed `EMAIL_RE` (`auth.js:37`, `[^\s@]`; JS `\s` includes U+0020) after `trim()`, and no case mapping produces U+0020, so an address key never contains a space and every fail key does. `'*'` has neither `@` nor a space. Two fail keys are equal iff `lower(a) = lower(b)`, i.e. iff they are the same account. `LIKE 'fail %'` (`:143`, `:148`) has no `_`, and its only wildcard is the trailing `%`, so no address key can match it. In SQL, `=` binds looser than `\|\|`, so `key = 'fail ' \|\| lower($1)` (`:320`, `account.js:67`) parses as intended. |
| 2.2 | d8b6043: upsert atomic, reserved before evaluation | **PASS** | `reserveCodeFailure` (`auth.js:303-312`) is one `insert ... on conflict (key) do update set n = g.n + 1 ... returning n`, the same row-lock property as the hourly slot ruled 11-02. It is called at `:367`, before the ledger read `:379` and the compare `:386`. A missing row reads as `Infinity`, which is a 401 (fail closed); a DB error is a 500 before evaluation. |
| 2.3 | d8b6043: hourly-refused attempt adds nothing | **PASS** | Hourly lock returns at `:356`, global 429 at `:361`, both before `:367`. Malformed input (`:332`) and per-IP 429 (`:336`) exit earlier still. Taking it after the global slot also means a global-429 attempt can't be used to run up a victim's count. L6 asserts the hourly case (`test-code-failure-cap.mjs:121-123`). |
| 2.4 | d8b6043: past 100, byte-identical to wrong-code 401 (no oracle) | **PASS** | `:373` is the same `res.status(401).json({ ok: false, error: 'invalid_code' })` literal as `:356`, `:387` and `:399`, through the same Express serializer, so status, body and ETag match. The only difference is timing: one fewer DB round trip than a real wrong code (no ledger read). That is the same gap the hourly lock has, accepted 11-02, and it tells a prober only that someone already made 100 wrong attempts, which the prober already knows if it was them. The row is created for any address, so it says nothing about account existence. Accepted. |
| 2.5 | d8b6043: every success path resets (code, link, Google) | **PASS** | Code: `:408`, after burn and refund, keyed on the same input `email` the reservation used. Link: `:221`, after the disabled check, keyed on the ledger's `burned.email`, which is `lower(js_lower(...))`-equal to any variant of the same account. Google: `:583`, on the Google-verified claim email after the `email_verified === false` refusal `:557`. When the account is resolved by `sub` and Google's email has since changed, this clears the claim address's count, not the account's. The proof is still Google-verified control of the address it clears, and the account address's count stands (safe direction). Nit: the code path clears before the `disabled` 403 (`:411`); that still needs the right code, so no finding. No other path creates a session from a credential (`/refresh` exchanges a live session and correctly does not clear). |
| 2.6 | d8b6043: failed clear leaves count standing | **PASS** | `clearCodeFailures` (`:318-324`) is a single DELETE inside try/catch. On error nothing is deleted and the error is logged without the address. Never throwing is right: the link or code is already burned. |
| 2.7 | d8b6043: account deletion removes the row | **PASS** | `account.js:65-68`, inside the deletion transaction, uses `email` read `for update` from `users` (`:54-55`): `key = lower($1) or key = 'fail ' \|\| lower($1)`. `users.email` is the JS-lowered first sign-up value, so `lower()` of it is the account's shared key. L8 asserts it. |
| 2.8 | d8b6043: warn line holds no address or code | **PASS** | `:371` logs a fixed string plus `HMAC(authSecret, 'code-lock:v1:' + email)[0:12]`, the same scheme as the hourly warn `:353` (ruled 11-02). It is once per crossing: `=== 101` on an atomic counter, so parallel attempts can't double-log. Using the same tag for both warns is useful (one address, correlatable) and not reversible without the secret. L2 checks the server output for test addresses and codes. |
| 2.9 | d8b6043: 90-day quiet purge deviation ruling | **ACCEPTABLE-WITH-CONDITION** (P3-2) | PRISM's math checks out. A cycle is 100 guesses at 5/hour (about 0.8 days) plus 90 fully quiet days, so about 4 cycles and about 400 guesses a year. Against at most 2 live codes (`limit 2`, `:382`) that is at most 2e-6 per guess, about 0.08%/yr, against 8.4%/yr today. My probe confirmed that any attempt, refused or not, restarts the 90 days. Two things decide the ruling. (1) Strict NIST is not "100 forever" either: a sign-in resets the count, so an account whose owner signs in monthly gives an attacker about 12 cycles a year. The purge only adds cycles for addresses whose owner signs in less often than every 90 days. (2) Those dormant accounts are exactly the takeover targets, and for an address that already holds an account, a 'fail ' row adds no PII the `users` row doesn't already hold. P3-2's purpose was addresses that never became accounts. **Condition:** the 90-day purge skips addresses that hold an account. That is strict NIST for every subscriber account and keeps P3-2 for everything else. It is one clause, below under P3-2. It is not a push blocker, because no 'fail ' row can reach 90 days quiet until 90 days after the push. Deadline: in place by **2027-02-01**. If the account sweep (2-year inactivity) deletes a user, that address's row falls back to the 90-day rule on its own. Accepted residual: an attacker can lock any address's code path in about 20 hours. The link and Google still work, and the client copy already says "or tap its link" (`alt-ego-app.html:22509`). |
| 3.1 | 6bd07d2: render.yaml NODE_VERSION 20 -> 24 | **SHIP after the Render check** | Correct and config-only: both services (`render.yaml:46-47`, `:149-150`). Node 24 is the version every test here ran on (24.13.1, including all five suites above). It closes the provisional P2 (EOL runtime) only if the live services actually follow the blueprint. If a service was created by hand rather than from the Blueprint, Render ignores render.yaml, and then `NODE_ENV=production` is also not guaranteed by this file (P2-1). One Render look settles both: the env tab for NODE_ENV and NODE_VERSION, and the build log's "Using Node.js version". With path A in, P3-3 no longer depends on this commit. Suggestion, not a finding: `server/package.json` `engines.node` is `">=18"`. Setting it to `"24.x"` makes the repo itself carry the major, so the pin no longer depends on a dashboard value alone. |
| 4.1 | Tests: run on loopback / read harness | **PASS (reproduced)** | Run by ultron 11-05, worktree at 6bd07d2, Node 24.13.1, smoke branch `ep-ancient-cherry` (host checked; no prod), egress stubbed with `node --import` (non-loopback fetch throws), one server set at a time. **test-code-failure-cap 20/20.** **test-code-issuance 11/11**, on two production-mode servers (`/config` `email:false` / `email:true`). The send-fail server's log shows the void ran on a real send failure (`refused api.resend.com`), not on an `appUrl` throw, and holds no address. **T9 control** (`--src` = bf11507 `auth.js`): T9a x2 and T9b-lower FAIL (3), so the test can fail. **test-magic-code all passed** (fresh ::1 on its server). **concurrency 17/17.** **privacy 10/10.** **Own probe 5/5:** an over-cap attempt counts (150 -> 151) and refreshes `window_start` (age 0.1 s after an 89-day seed), the "can't wait it out while trying" claim L1-L8 don't assert. The over-cap 401 matches a plain wrong-code 401 in status, body and every header except Date (same ETag). Leftovers: 0 guess rows, 0 users. 4 expired `no-smoke-*` links from 11-03 are not from this branch and will go with the 7-day housekeeping. Not re-run: the I1/I3 server-level control on bf11507 (PRISM's "control fails 6"). The prior ruling already established by code read that bf11507 mints before the send throws. |

## Threat model (short)

The opportunistic attacker scripts `/magic/verify-code` against a known address: a creator, someone from the beta list, or a scraped Instagram handle's email. Their goal is a session on that account, or a pre-created verified account that the victim's later Google sign-in joins (pre-hijack). A griefer uses the same endpoint to lock someone's code path. The third adversary is Kenneth's own future config slip: a recreated Render service or an unsynced blueprint that silently drops an env var.

## Findings

No P0, no P1. Neither commit introduces a hole. Everything below either predates them or is a bounded gap around them.

### P2 — fix this month

#### [P2-1] The whole fail-closed posture rests on one unenforced dashboard string
- **Where:** `server/routes/auth.js:131` (`canDeliver`), `:709` (`/config`), `server/routes/_mail.js:61` (log the code in dev), `server/server.js:65`, `:148`, `server/routes/_auth.js:38`, `auth.js:41`. All of them key on `process.env.NODE_ENV === 'production'`, and absence means development.
- **What:** If NODE_ENV is missing on the live service, 02c639d's fix silently does nothing: a row is minted with mail off, and `_mail.js:62` writes the live link and code to the Render log. At the same time every boot guard switches off: DB-required, CORS allowlist, `AUTH_MODE` and secret length, and `APP_BASE_URL`. render.yaml sets NODE_ENV, but the commit for 6bd07d2 itself says blueprint sync to the live service is unverified. The evidence it is set today is PRISM's 10-26 `/config` reading (`email:false`).
- **Why it matters:** One dashboard slip, such as recreating the service by hand, a Render migration or a blueprint unlink, turns every control this audit just passed off at once, with no error.
- **Fix:** Refuse to boot on Render without it. Render injects `RENDER=true` into every service by default; confirm with `echo $RENDER` in the Render shell.
  ```js
  // server/server.js, first lines after imports, before assertAuthConfig()
  // Every fail-closed guard in this server keys on NODE_ENV === 'production'.
  // On Render that is a dashboard value, not a code fact: refuse to boot without it.
  if (process.env.RENDER && process.env.NODE_ENV !== 'production') {
    throw new Error('NODE_ENV must be "production" on Render: refusing to boot with every fail-closed guard off.');
  }
  ```
  Optional, same commit: export one `emailReady()` from `_mail.js` and use it at `auth.js:131` and `:709`, so the issuance and the UI flag cannot drift.
- **Effort:** XS. It is not caused by either commit and gates neither push.

### P3 — backlog

#### [P3-1] Housekeeping runs only when someone asks for a link, and with email off nobody does
- **Where:** `server/routes/auth.js:139-149` (only reachable from `/magic/request`); `alt-ego-app.html:22464` (the client never calls `/magic/request` when `/config` says `email:false`); `auth.js:350`, `:367` (verify-code writes an hourly row and a 'fail ' row for any address it is asked about).
- **What:** While email is off, the 2-hour purge (P3-2 of 11-02) and the new 90-day purge run only if a bot calls `/magic/request`. A verify-code spray can create up to 200 address rows an hour, in plaintext, and they stay until something triggers housekeeping. privacy.html section 7's new "after 90 days with no attempts" line holds only if housekeeping runs.
- **Fix:** Run it on a timer in the long-lived process (Render Starter is a persistent instance), and keep the call in `/magic/request`.
  ```js
  // auth.js
  export async function purgeAuthTables() {
    await q(`delete from public.auth_magic_links where expires_at < now() - interval '7 days'`);
    await q("delete from public.auth_code_guesses where key <> '*' and key not like 'fail %' and window_start < now() - interval '2 hours'");
    await q(PURGE_FAIL_SQL, [CODE_FAIL_QUIET_DAYS]);   // see P3-2
  }
  // server.js, after app.listen, when dbEnabled
  setInterval(() => purgeAuthTables().catch((e) => console.error('[auth] housekeeping failed:', e.message)), 60 * 60_000).unref();
  ```
- **Effort:** XS-S. Fix before public launch, the same bar as the 11-02 P3-2.

#### [P3-2] The 90-day quiet purge also applies to addresses that hold an account (the deviation condition)
- **Where:** `server/routes/auth.js:148-149`; `privacy.html:245`.
- **What:** For a subscriber account the bound becomes "100 per sign-in or per 90 quiet days" rather than NIST 800-63B's "100 consecutive failures". Dormant accounts are where that difference lands, and they are the likeliest takeover targets. Exempting them costs no privacy, because the `users` row already holds the address.
- **Fix:**
  ```js
  const PURGE_FAIL_SQL =
    `delete from public.auth_code_guesses g
      where g.key like 'fail %'
        and g.window_start < now() - make_interval(days => $1)
        and not exists (select 1 from public.users u where lower(u.email) = substr(g.key, 6))`;
  ```
  (`substr(key, 6)` drops `'fail '`; the lookup uses the existing `lower(email)` unique index.) privacy.html: "The count is cleared when that address signs in or the account is deleted. For an address with no account, after 90 days with no attempts." Tests: in L7, an account-holding address quiet for 91 days survives, and L9 is my probe's case (an over-cap attempt refreshes `window_start`).
- **Effort:** XS. Due **2027-02-01** (inert before then).

## Not checked

- **Prod, nothing touched.** No request to prod, no Render access. NODE_ENV on the live service rests on PRISM's 10-26 `/config` reading. PRISM's PG facts (datlocale, provider, 18.6, the two `lower()` probes) are taken, not re-read; my smoke run printed the same PG 18.6 values.
- Whether the live Render services are Blueprint-managed. This decides whether 6bd07d2 does anything, and it is Kenneth's check.
- The `RENDER=true` default variable (P2-1 fix) comes from Render's documented defaults, not observed. Confirm in the Render shell.
- The Google success-path clear (`auth.js:583`): code read only, since there is no Google flow on loopback.
- The server-level I1/I3 control on bf11507 ("control fails 6", "control fails 12" for the cap) was not re-run. The T9 control was.
- The timing side channel was not measured (accepted on the 11-02 precedent).
- GitHub: secret scanning disabled (404), Dependabot alerts disabled (403), code scanning not enabled (403) on `kdjzckl-sys/Alt.-Ego-`. That is zero signal, not zero alerts. No dependency changes in these commits, so `npm audit` was out of scope.
- The `gh` token is machine-wide with no per-agent isolation (standing JARVIS note).

## Ledger lines (for areas/learning/security-ledger.md — parent appends; dedupe against Open risks; these supersede the still-unwritten 11-04 ruling lines for the same classes)

Open risks:
- 2026-11-04 | alt-ego | sign-in secret minted while delivery is off (feature-off is not verification-off) | open, fix staged 02c639d (unpushed) | /magic/request minted a guessable code with RESEND unset; fix mints only where it can deliver and voids on send failure; reproduced 11/11, control fails; move to Confirmed as fixed on push
- 2026-11-04 | alt-ego | online guessing with no cumulative per-address cap (CWE-307) | open, fix staged d8b6043 (unpushed) | lifetime cap 100, cleared only by a sign-in; 90-day quiet purge accepted with condition (accounts exempt by 2027-02-01); reproduced 20/20; move to Confirmed as fixed on push
- 2026-11-04 | alt-ego | identity canonicalization (JS vs Postgres case mapping) | open, fix staged 02c639d path A (unpushed) | P3-3 closed by keys lowered in SQL; reopen only on a nondeterministic collation/citext on the key, ledger or users email, or a site dropping lower()
- 2026-11-04 | alt-ego | end-of-life runtime (Node 20) | open, fix staged 6bd07d2 | ships after Kenneth confirms Render follows the blueprint; pin engines.node "24.x" so the repo carries it
- 2026-11-05 | alt-ego | production posture keyed on one unenforced env var (NODE_ENV) | open | every fail-closed guard keys on NODE_ENV === 'production', absence = dev; set on prod per 10-26 /config; fix = refuse to boot when RENDER is set without it

Ruled-out false positives:
- 2026-11-05 | alt-ego | race between expire-on-send-failure and an in-flight verify | false-positive | row-locked single-statement updates; a verify that began before the void is ordered before it and still needs the right code; any later verify fails the strict expires_at > now()
- 2026-11-05 | alt-ego | lockout oracle on the lifetime code cap | false-positive | over-cap 401 is identical to a wrong-code 401 in status, body and all headers but Date (probed); row exists for any address, so no account-existence signal; one-round-trip timing gap equals the accepted hourly-lock precedent

## For Vision (knowledge-gap topics)

- Fail-closed guards that hang on a fail-open switch: when every production safeguard keys on `NODE_ENV === 'production'` and a missing variable means "development", one config slip disables them all silently. How to make the environment switch itself fail closed (platform-detect boot guards, explicit dev opt-in, a startup self-check), across Node/Express, Next.js and Capacitor builds.  [ultron alt-ego 2026-11-05 P2]

## Next pass

1. Kenneth's Render look (env tab plus build log) closes the 6bd07d2 question and confirms P2-1's evidence in one sitting. Then the P2-1 boot guard, XS. ANVIL can check it against the snippet without a fresh gate.
2. When P3-2 lands, ANVIL checks it against the snippet and L7/L9. If it departs from them, it comes back here. Turn on GitHub secret scanning and Dependabot alerts for `Alt.-Ego-` (free on public repos; on private repos secret scanning needs GHAS). Every gate on this repo currently runs blind on supply chain.
