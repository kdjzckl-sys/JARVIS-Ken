---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-11-04
scope: Narrow ruling on P3-3 (2026-11-02 re-gate) against PRISM's brief os/altego/routed/2026-11-04-p3-3-closed-by-evidence.md; bf11507 code read; local Unicode sweep; one public GET of /app
verdict_p3_3: STAYS OPEN (P3, severity unchanged)
verdict_p3_4: CLOSED (fixed in bf11507, code read)
new_provisional: 2 x P2 (outside the question, each needs its own pass)
p0_count: 0
p1_count: 0
vision_topics: 1
---

# Alt. Ego P3-3 ruling: JS vs Postgres lowercasing (2026-11-04)

## Verdict: P3-3 STAYS OPEN at P3

PRISM's logic is sound and its sweep reproduces exactly. One premise fails on prod. The version-skew paragraph compares PG 18 with the Node on PRISM's box (24, Unicode 17). The key is actually built by Render's Node, and `render.yaml` at bf11507 pins `NODE_VERSION: "20"` for both services. If that runtime's ICU is older than Unicode 16.0, **27 code points** pass through `toLowerCase()` unchanged but PG 18's `lower()` folds them:

U+1C89, U+A7CB, U+A7CC, U+A7DA, U+A7DC, U+10D50..U+10D65

These are the Unicode 16.0 Garay capitals plus five Latin/Cyrillic capitals. Example: `aꟋ@x.co` (U+A7CB) and `aɤ@x.co` (U+0264) would get two budget keys but share one ledger and one account. That is exactly the P3-3 collapse. The real-world exposure is close to zero: the victim's address has to contain one of these letters, and the 200/hour global cap still applies. But closing the finding would rest on a runtime fact nobody has checked, and the repo's own pin points the wrong way. That is an unenforced convention, so it stays open.

**Two ways to close it:**
- **(A) Preferred: one function (XS).** Closes the finding for any provider, collation, PG major version or Node version. `account.js:64` already uses `lower($1)`.
  ```js
  // auth.js reserveCodeGuess (:227)
  values (lower($1), 1, now())
  // auth.js refund (:303-306)
  `update public.auth_code_guesses set n = greatest(n - 1, 0) where key = any(array[lower($1), $2::text])`,
  [email, CODE_GLOBAL_KEY]
  ```
  Test T9 runs on the smoke branch only. Reserve a mixed-case key directly through the SQL and check that the stored key comes back lowercased. HTTP can't tell the difference, because JS lowercases first. Then re-run concurrency, test-magic-code and the privacy test.
- **(B) Close on evidence.** Kenneth reads Render's build log for "Using Node.js version ...", or runs `node -p process.versions.unicode` in the Render shell. If the result is 16.0 or higher, and `render.yaml` `NODE_VERSION` is raised to that same major so the blueprint can't pin it back, the verdict becomes CLOSED-WITH-CONDITION under the triggers below.

## What I verified vs. took from PRISM

**Verified myself (no DB, nothing run against prod):**
- **Sweep, Node 24.13.1 / ICU 78.2 / Unicode 17.0:** 1,488 CWL chars; 0 left unchanged; 0 non-idempotent; 0 changed-but-not-CWL; 0 CWL chars in any output. This matches PRISM.
- **Independent cross-check** against CPython 3.14.3 `unicodedata` 16.0.0 (an independent build of the Unicode 16 table): 1,460 chars change under U16; Node 24 leaves 0 of them unchanged; 0 Node output chars are in that set. Also 0/10 context strings fail (final sigma, `İ`→`i̇`, ligatures, `ΐ`) and 0/200,000 fuzz strings.
- **The 27-char danger set:** these change under U16, and CPython 3.11 (Unicode 14.0) has all 27 as unassigned (`Cn`). That they arrived in 16.0 rather than 15.x is my knowledge of the names, not computed.
- **Code at bf11507:**
  - `EMAIL_RE` (`auth.js:37`) is `[^\s@]+`, with no ASCII restriction, so the non-ASCII analysis is load-bearing.
  - The key is exactly the trimmed, JS-lowercased address, or `'*'`, which cannot collide because it has no `@`.
  - Every `users`/ledger writer lowercases in JS first (`:113`, `:242`, `:451`).
  - No `COLLATE` and no `citext` anywhere in the migrations, so `lower()` uses the database default.
- **Live `/app` = bf11507:** a full sha256 `ff883007...a1c5d6c4` match on the decoded body (1,267,045 bytes, equal to the blob size and the ETag `0x135565`).
  - `sendRoot` is a plain `sendFile`, so a byte comparison is valid.
  - `Last-Modified` is 20:46:27 GMT (15:46 ET), consistent with PRISM's 15:47.
  - Fetched 21:27:30 GMT.
  - This proves the HTML only. That the server routes run bf11507 is still inferred from auto-deploy, and `/api/health` exposes no build id or Node version.

**Taken from PRISM (prod reads):**
- `datcollate = datctype = C.UTF-8`, `datlocprovider = b`, PG 18.
- PG 18 builtin = Unicode 16. This is consistent with my knowledge, but not verified.
- The two `lower()` probes.
- 0003 is present on prod.

For the builtin provider the effective locale is `datlocale`, not `datcollate`. PRISM's probes cover that only if the `İ` result was compared byte-exact: `i` and `i̇` look identical on screen. Next time PRISM is on prod: `select datlocale from pg_database where datname = current_database()` and `select length(lower('İ'))`. A result of 1 means simple mapping (C.UTF-8); 2 means full mapping (PG_UNICODE_FAST).

## Logic check (the holes asked about)

- **Sufficiency:** yes, for a matching environment.
  - If `lower()` is the identity on every key, it is injective on keys. The account identity `lower(users.email)` then maps back to exactly one key, however the stored value was written.
  - Equality under a deterministic builtin collation is code-point exact.
  - Builtin simple mapping is per code point with no context. JS's one context rule (Final_Sigma) emits `ς`/`σ`, and both are fixed points.
- **Normalization:** not a collapse. Nothing normalizes on either side, so NFC and NFD inputs are separate keys and separate accounts. That is the same split item 2 already accepted for plus-tags. It becomes a collapse only under a nondeterministic collation (trigger 1).
- **"Case stability":** overstated. Unicode guarantees that case pairs and case folding stay stable. It does not guarantee that existing characters never gain a lowercase mapping: Cherokee did in 8.0. The cross-check covers the Node 24 / U16 pair directly, so PRISM's result holds for that pair. It can't be carried to other version pairs on the policy alone, which is the hole above.

## Reopen triggers (for path B; path A needs none unless `lower()` is removed from the key)

1. The database, or any of `users.email`, `auth_magic_links.email`, `auth_code_guesses.key`, moves off builtin C.UTF-8: to ICU, libc, builtin `C`, `PG_UNICODE_FAST`, a column `COLLATE`, or `citext`.
2. A Postgres major upgrade. It brings a new Unicode table, and `users_email_key` on `lower(email)` should then be reindexed.
3. Render's `process.versions.unicode` drops below the database's builtin Unicode version, through a Node downgrade or a PG upgrade that outpaces Node.
4. Any path adds normalization (NFC/NFKC) on only one side of the key, ledger or user lookup.

## P3-4

P3-4 is not affected. It is test-harness only, and nothing in P3-3's argument or fix touches it. Separately, PRISM's "P3-4 stays open" is stale: all three fixes are in bf11507 (`test-magic-code-concurrency.mjs:44-50` loopback and smoke-host guards, `:152` INCONCLUSIVE exit 3), matching the 11-02 snippets and ANVIL's 11-03 check. **P3-4 CLOSED (fixed).** T8 passing is as PRISM reported it; I ran nothing.

## Outside the question (provisional; each needs its own pass)

- **Correction to my 11-02 record (provisional P2).** The 11-02 audit said: "safe while RESEND_API_KEY is off, because no code is ever delivered, so there is nothing to guess." That is wrong, and PRISM's "the code path is still unreachable" is wrong for the same reason.
  - **Why:** `/magic/request` inserts the ledger row (`auth.js:129-133`) before `sendMagicLink` throws in production (`_mail.js:65`), and the error is swallowed at `:144-148`. `mailEnabled` only drives the UI flag in `/config` (`:605`). So since bf11507 went live, anyone can mint a code for any address and guess it. Only legitimate delivery is off.
  - **Bound:** 5 tries per hour per address, against at most 2 live codes, out of 10^6 codes. That is about 1e-5 per target-hour, roughly 0.7% per 30 days and 8.4% per year of sustained targeting.
  - **What a hit gets:** a session on that address's account. If no account exists yet, it gets a pre-created, verified account that a later Google sign-in for the same address joins (`:471`).
  - **Standard:** NIST SP 800-63B caps consecutive failed attempts per account at 100. The hourly window here resets with no cumulative cap.
  - **Fix direction:** a cumulative per-address failure cap that only a successful sign-in resets. The link path stays open, so a lockout can't strand the owner. It touches the reserve, the refund, the housekeeping delete and the purge, so it needs its own gate.
- **Possible end-of-life runtime (provisional P2, unverified).** `render.yaml` has `NODE_VERSION: "20"` on `altego-backend` and `altego-course-agent`, and Node 20 reached end of life on 2026-04-30. If the live service follows the blueprint, prod has had no runtime security fixes for six months. The fix is to raise both to `"24"`, the version every local test ran on. The same check as path (B) confirms it.

No P0 or P1, so no escalation. Nothing was sent anywhere.

## Security-ledger lines (parent appends to areas/learning/security-ledger.md; dedupe against Open risks)

- 2026-11-04 | alt-ego | identity canonicalization (JS vs Postgres case mapping, Unicode version skew) | open | P3-3 stays open: closure needs Render Node Unicode >= PG 18 builtin (16.0), unverified, render.yaml pins Node 20; fix = key computed in SQL with lower($1)
- 2026-11-04 | alt-ego | online guessing with no cumulative per-account cap (CWE-307) | open | code path is live with RESEND unset (row minted before send throws); about 1e-5 per target-hour, 8%/yr sustained; provisional P2, own pass
- 2026-11-04 | alt-ego | end-of-life runtime | open (unverified) | render.yaml NODE_VERSION "20"; Node 20 EOL 2026-04-30; confirm on Render, raise to 24
- (Ruled-out false positives) 2026-11-04 | alt-ego | NFC/NFD normalization collapse | false-positive | nothing normalizes on either side and builtin C.UTF-8 equality is code-point exact: separate keys and separate accounts, not two budgets on one account

## For Vision (knowledge-gap topics)

- Feature-off is not verification-off: when a flow mints a secret (OTP, reset token, invite) and only the delivery is disabled, the secret is still live and guessable; how to gate issuance and verification on the same flag, and how to bound long-horizon guessing with a cumulative cap.  [ultron alt-ego 2026-11-04 P2]
