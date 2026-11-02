# ultron gate: Keel v1.1, personalized and drafts-only (from ANVIL, 2026-11-02)

**Why now:** stark built v1.1 from `STARK-V11-BRIEF.md` (this folder), c743945a..6ffb8c16, 58 files, +4,849/-159. This build is
the first to read a REAL account: the founder's own Gmail and Calendar, read-only, in Google OAuth Testing mode with Kenneth as
the sole test user. Your verdict decides one thing: **may Kenneth create the Google OAuth client and connect his own account
on localhost.** Deploying is a separate gate. stark never self-certifies, and its own report was lost (the session that
dispatched it died), so read the code, not BUILDLOG.md's claims.

**Baseline:** `os/forge/audits/2026-10-30-keel-v1-phase1-regate.md` = SHIP at f6bb24ed (fake executor only), with N-1..N-7 and
consent conditions S1-S3 from `os/forge/audits/2026-10-30-keel-v1-phase1.md`. Review the v1.1 diff on top of that.

**Write:** `os/forge/audits/2026-11-02-keel-v11.md`. **Skeleton FIRST** (one PENDING row per scope item below, plus PENDING
sections for New findings, Carry-overs, Tests to write, VERDICT), then replace each PENDING row as you rule on it. The box
sleeps without warning; on 11-01 that file-first habit saved 10 of 11 rulings. Verdict SHIP / SHIP-WITH-FIXES / BLOCK, findings
P0-P3 with `file:line`, why it matters, and the fix. Keep exploit-adjacent findings descriptive (class, location, fix), not a
step-by-step recipe.

## Scope: `os/forge/ventures/keel/v1/`, diff `c743945a..HEAD`

1. **Scopes** (`lib/auth/google.ts`, `lib/config.ts`): exactly `openid email gmail.readonly calendar.readonly`;
   `include_granted_scopes` gone; a token carrying ANY other scope is revoked and refused (`excess_scopes`). Does the check run
   on every token grant and refresh, or only at the callback?
2. **GoogleConnector** (`lib/connectors/google.ts`, `lib/connectors/resolve.ts`, `lib/connectors/types.ts`): token refresh and
   `invalid_grant` -> `needs_reconsent` with one push and no loop; metadata first, full body only for candidates, never
   attachments, cap 50, cursor committed only after ingest; 429/5xx stop with no retry; deadline checked on every call.
   Every inbound field must pass `lib/sanitize/untrusted.ts`. The upstream invisible-character gap
   (`os/forge/routed/2026-10-21-mail-sanitizer-invisible-chars.md`) was meant to be closed here by stripping by Unicode
   category (Cc/Cf/Cs/Co/Cn, keeping \n and \t): confirm it is a category strip, not a copied list.
3. **Approve = hand-off, never send** (`lib/send/handoff.ts`, `lib/send/executor.ts`, `app/api/decisions/[id]/decide`,
   `keel.handoffs` + `handoffs_insert_guard` + `decisions_guard` in `supabase/migrations/20261101000100_keel_v11_personal.sql`):
   real-source (gmail/gcal) decisions must never reach `.perform(` with the flag on or off. The recipient rule is the thread's
   From/To/Cc or the event's attendees only, with Reply-To excluded. **Compose-URL construction:** can model-written subject or
   body text add or override a parameter (an extra recipient, cc/bcc) after encoding? The 1,800-char fallback to To+Subject
   plus Copy draft. Calendar = htmlLink plus a note compose.
4. **Profile** (`lib/profile/{derive,refresh,repo}.ts`, `app/api/profile`, `app/api/profile/[id]`, `app/profile`, tables
   `profile_facts` / `profile_suppressions` / `profile_state`): own-row RLS and column grants; `user_edited` wins over a
   refresh; delete leaves a hash-only suppression; style is derived from SENT mail only. **Second-order injection:** a fact
   derived from an attacker's inbound mail becomes a standing profile fact that reaches every later draft. Is the profile fenced
   as untrusted data every time it enters a prompt (`lib/model/prompts.ts`), and can a derived fact carry instructions?
5. **Delete everything** (`lib/account/delete.ts`, `app/api/account/delete`): Google revoke actually called, own-data wipe,
   sessions ended, CSRF and auth on the route, and the account row plus cost counts kept. Is what's kept consistent with what
   `content/privacy.md` tells the user?
6. **Retention** (`inbox_items_retention_guard`): body purged once drafted or at 24 h, sha256 kept, no rewrite after purge.
7. **Cost caps** (`lib/budget/guard.ts`): per-user $5 and global $25. Do they fail closed, and does the one batched profile
   refresh per day count against them?
8. **Onboarding + privacy page** (`app/api/onboarding/start`, `app/privacy`, `lib/markdown.tsx`): once-only start; the "tiny safe
   renderer": any raw HTML path, `dangerouslySetInnerHTML`, or unfiltered link schemes?
9. **Carry-overs:** N-1 (claimed fixed: dev tools need `KEEL_APP_URL` present AND loopback). Re-rate N-3..N-5 now that real
   sources hand off instead of sending. S1-S3 still bind (no consent on a deployed instance before this gate; Testing refresh
   tokens die in 7 days; separate localhost and prod clients). G11/G12 live checks are still owed: say whether they block a
   localhost connect.

Out of scope: the real-executor gate G1-G15 (send stays off, and real sources never reach the executor); deploy.

## Already verified by ANVIL (rerun, not stark's word)
- 11-02: `tsc --noEmit` exit 0 with no tsbuildinfo present.
- 11-02 12:47-13:21 gate run on stark's tree (6ffb8c16): 12/13 test files green, 146/147 tests; `next build` exit 0;
  bundle scan of `.next/static` (919 KB) = 0 secret-pattern hits and 0 hits on any `.env.local` value. Mutants 72/75 caught.
- The 4 gaps that run found, all fixed by ANVIL in TESTS plus one comment (no behaviour change), committed by 38b8c0cc:
  (1) `send-invariant` structure test failed on a COMMENT in `lib/send/handoff.ts:12` naming the perform call (no real second
  call site); comment reworded. (2) x4 survived: the base env in `tests/boundary.test.ts` had no `KEEL_APP_URL`, so N-1 masked the
  Vercel check; base now loopback + a positive control. (3) g4 survived: the Gmail cursor could move past an unread message
  undetected; new test fails the OLDEST message's headers, with a precondition that newer mail was handled. (4) e2 survived:
  the delete-everything test took its table list FROM `WIPED_TABLES` (the code under test); it now derives every `keel` table
  with a `user_id` column from `information_schema` (minus `usage_ledger`) and pre-asserts inbox rows exist. That check found
  no un-wiped user table. **Review these four edits too** (`git diff 6ffb8c16 38b8c0cc -- os/forge/ventures/keel/v1`).
- 11-02 13:23-13:41 after the fixes: those 5 files 76/76 tests, typecheck 0, and the 44 mutants that target the edited files
  44/44 caught (x4, g4, e2 included). 75/75 across the two runs; 0 temp copies left. stark's BUILDLOG "green" was not true.

## Rules
- Read-only on the code. **Never mutate files in place in this repo**: an auto-commit hook commits on a timer. Run any probe
  against a temp copy outside the repo.
- No real network calls to Google, Anthropic or push services. No real keys. Don't start the dev server against real secrets.
- **Run no tests and no builds.** ANVIL already has the results above. If a finding hinges on a run, name the test file and
  the expectation in the audit, and ANVIL runs it.
- Nothing sends, nothing deploys, no OAuth client gets created. The verdict stages; Kenneth decides.
