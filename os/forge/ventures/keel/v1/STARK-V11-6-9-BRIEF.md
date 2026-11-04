# stark brief: Keel V11-6 + V11-9 (ANVIL, 2026-11-04)

The last two deploy-PR items from ultron's v1.1 gate (os/forge/audits/2026-11-02-keel-v11.md, findings V11-6 and V11-9).
V11-10 and N-2 are done (BUILDLOG 2026-11-04). Dispatch only on AC with commit < 90%. Run nothing in the background.

## V11-6: inbox pagination (audit row 2; Test T8)
- Today: `lib/connectors/google.ts` lists the newest `INBOX_PAGE` (50) ids, and the cursor advances to the newest handled id.
  It moves past mail that was never listed, so a burst over 50 between passes drops the older messages for good.
- Fix: follow `nextPageToken` on the id-only list call up to a bound (say 4 pages, counted against the existing 140-call
  ceiling and the deadline check before every GET). Process oldest-first. The cursor may never pass an id that wasn't listed:
  if the bound stops the walk, the cursor stays below the oldest unlisted message.
- `content/privacy.md` says "up to ${INBOX_PAGE} new messages" and `tests/personal.test.ts` asserts that string. If the
  user-visible behavior changes, change the copy and the test together.
- T8 in `tests/google-connector.test.ts`: 60 INBOX messages newer than the cursor, with a nextPageToken. Expect: after the
  pass, the cursor is not past the oldest unlisted message. Add a positive control (40 messages, one page: all handled).

## V11-9: keyed fingerprints (audit row 4)
- `lib/profile/repo.ts` `suppressionKey()` = unkeyed `sha256(kind:key)`, so anyone holding the DB can confirm a guessed address.
  Fix: HMAC-SHA256 under a key HKDF'd from `KEEL_COOKIE_SECRET` with its OWN info label (not `keel-seal-v1`; see
  `lib/crypto/tokens.ts:84-85` for the existing HKDF). repo.ts has no env today: thread the key in explicitly
  (WorkerDeps and the profile routes) rather than reading process.env inside lib. Fail closed if the secret is missing.
- `body_sha256` (pass.ts PURGE_SET, computed in SQL): no app code reads it. Only tests do (personal, google-connector,
  injection). Ultron's fix: drop it. That needs a new migration (drop the column, then update the retention trigger in
  `20261102000100_keel_v11_gate_fixes.sql` that freezes it once purged), the three tests, and the mutant in
  `scripts/mutation-check.mjs` whose find string names `body_sha256` (~line 829). `tests/injection.test.ts` uses the hash
  to prove the purged text equaled the excerpt; keep that proof by asserting on the excerpt and the null body instead.
- Tests: a suppression made under key A doesn't match under key B; delete-then-refresh still suppresses under one key.

## Rules from today (forge MEMORY 2026-11-04)
- New mutant ids must be unique (`grep -o 'id: "[a-z]*[0-9]*"' scripts/mutation-check.mjs | sort | uniq -d` prints nothing).
- A test that reads a file must read one inside a directory mutation-check.mjs copies (lib, app, components, tests, supabase, content, scripts).
- A test that races two clocked actors hands both the same clock.
- Write the result counts into BUILDLOG.md before replying. The reply dies with the dispatching session.

## Done means
typecheck 0, every test file green, every mutant (old + new) caught, `next build` 0, bundle secret scan PASS, counts in BUILDLOG.
Then ANVIL verifies on the real tree and sends the diff since 6ffb8c16 to ultron for the deploy re-gate.
