---
agent: ultron
mode: audit
surface: other
date: 2026-11-06
scope: Keel v1.1 deploy re-gate (os/forge/ventures/keel/v1/). Checked in code whether V11-1..V11-13 and N-2 are really closed, with stark's 11-06 pass (V11-6 pagination, V11-9 keyed fingerprints and the body_sha256 drop) at the center. Re-ran typecheck, all test files and the 10 touched mutants myself. Swept auth, OAuth, Gmail hand-off and the Supabase migrations for regressions.
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 2
vision_topics: 1
top_finding: SHIP-WITH-FIXES. No P0/P1. Every V11 item is closed in code except the V11-13 .gitignore belt. One new P2 comes from the V11-6 fix itself. Once more than 200 INBOX messages are newer than the cursor, the cursor never moves again and the newest mail (the real people) is never read. I reproduced it in a test (lib/connectors/google.ts:622, maxResults=INBOX_PAGE). The 7-day Testing token death plus a kept cursor triggers it naturally.
---

# Keel v1.1: deploy re-gate after stark's 11-06 pass (2026-11-06)

Baselines: `os/forge/audits/2026-11-02-keel-v11.md` (V11-1..V11-13), `os/forge/ventures/keel/v1/DEPLOY-PLAN.md` step 3,
`os/forge/ventures/keel/v1/STARK-V11-6-9-BRIEF.md`, BUILDLOG 2026-11-04 and 2026-11-06.
No git command was run (box rule), so this checks the current working tree against each finding's file and line. It is not a
`git diff 6ffb8c16..`. Nothing under `keel/v1/` was edited. My one ad-hoc test lives in the session scratchpad, outside the repo.

## Threat model (unchanged from 11-02, plus one)

1. **A hostile inbound sender** shaping a draft or its recipient. Hand-off still means two human steps.
2. **Someone holding a copy of the DB** (Supabase backup, a leaked `DATABASE_URL`). V11-9 is about them.
3. **New: a mail flood, deliberate or not.** Anyone can send 201 messages. A Testing-mode token also dies by design every 7 days,
   and mail piles up until re-consent. Either one now freezes the reader (R-1).

## What I re-ran (RAM rule observed: free RAM 1.86-2.69 GB before every step; C: free 6.4-9.0 GB, never near 50 MB)

| Check | Result |
|---|---|
| `tsc --noEmit --incremental false` (local bin) | **exit 0**. tsconfig includes `**/*.ts`/`**/*.tsx` with incremental off, so this is not the stale-tsbuildinfo false green. |
| `vitest run --maxWorkers=1`, 3 chunks | **14/14 files, 169/169 tests green**: google-connector + personal 39/39; boundary, idempotency, injection, crypto-oauth, handoff 67/67; queue, rls, send-invariant, budget, calendar, console-logic, datadir 63/63. |
| Mutants on a temp copy (`--only=`) | **10/10 caught**: i1, i2, i3, g2, g3, m2, f3, g4, s2, r3. 95 mutant ids, no duplicates. Temp dirs cleaned. |
| Ad-hoc wedge test (scratchpad, `globals`, runs against the real connector + fixture) | **Reproduces R-1**, with positive controls (see R-1). |

**Claims vs the tree.** Every count stark reported holds except one: the suite has **14** test files, not 15. Stark's own chunks
(1 + 6 + 3 + 4) also add up to 14, so nothing was skipped. The "15" is a miscount that DEPLOY-PLAN step 1 also carries.
**Still owed and not run here (box rules):** `next build`, the bundle secret scan, the other 85 mutants on this tree, G11, G12.

## V11 closure, verified in code

| Item | Status | Evidence |
|---|---|---|
| V11-1 scope check on refresh + revoke on missing | **CLOSED** | `lib/connectors/google.ts:585-592` (revoke, `markError`, throw). Callback revokes on either violation: `lib/auth/google.ts:216-219`. Mutant s2 caught. |
| V11-2 authorship = SENT label | **CLOSED** | `fromSelf` needs `SENT` and the address (`google.ts:730`). SPAM/TRASH dropped before "who wrote last" (`:735`, `:748`). |
| V11-3 purge independent of the connector | **CLOSED** (see R-2 caveat) | `purgeExpired` at `lib/worker/pass.ts:351`, before `connectorFor` at `:354`. `inbox_items_purged_has_no_body` CHECK in `20261102000100:25-26`. r3 caught. |
| V11-4 Delete vs in-flight pass | **CLOSED** | `lib/account/delete.ts`: `claimRunSlot(..., "delete")` before revoke/wipe. `PassRunningError` when the slot is held. Slot released on failure. |
| V11-5 relation shape in code | **CLOSED** | `cleanRelation`: at most 40 chars and 6 words, judged before truncation (`lib/profile/derive.ts:78-92`). The zod max is still 120 (`model/run.ts:20`), which is harmless because code enforces 40. |
| V11-6 pagination | **CLOSED for what it targeted, new P2** | `nextPageToken` walk to `MAX_LIST_PAGES`=4 (`google.ts:618-633`). Reads the oldest 50 first (`:638`). Cursor held when truncated (`:670`). i2/i3/g4 caught. **R-1** below. |
| V11-7 403 rate limits / `invalid_client` | **CLOSED** | `google.ts:120-133` stops on rateLimit reasons. `:577-581` marks the connection `error`. |
| V11-8 privacy copy on what's kept | **CLOSED** | `content/privacy.md:50` names email, Google account ID, display name and time zone. |
| V11-9 keyed fingerprints, body hash dropped | **CLOSED** | `lib/crypto/tokens.ts:90-99`: HKDF-SHA256 (salt `keel-fingerprint-v1`, info `profile-suppression`), separated from `keel-seal-v1`. HMAC-SHA256, 32-byte key asserted. Throws `FingerprintKeyError` below 32 bytes. `repo.ts` takes the key as a parameter. Wiring: `runtime.ts:25`, `pass.ts:66/399/452`. The profile DELETE computes the key before `deleteFact` (`app/api/profile/[id]/route.ts:29-30`; a test pins the order). Cron and onboarding answer 503 on a missing secret, and onboarding checks before its claim (`route.ts:37` vs `:40`). Migration `20261106000100` recreates the retention guard without the column clause, then drops the column; the column grant goes with it. `PURGE_SET = body_text = null` (`pass.ts:166`). No reader of `body_sha256` is left in lib/app. i1/m2/f3 caught. |
| V11-10 onboarding claim-first | **CLOSED** | `claimOnboarding` (`repo.ts:103-114`, conditional upsert ... `returning`) runs before `runUserPass` (`onboarding/start/route.ts:40-43`). |
| V11-11 OAuth client comment | **CLOSED** | `lib/auth/google.ts:20-24`: one client per environment, one redirect URI each. |
| V11-12 remote DB without CA | **CLOSED** | `lib/db/client.ts:125-126` refuses a non-loopback `DATABASE_URL` without `KEEL_DB_CA_PEM` in any `NODE_ENV`. |
| V11-13 cwd-relative data dir | **PARTIAL** | The package-root guard is in (`lib/db/datadir.ts`, tested). The **root `.gitignore` belt was never added** (R-3). |
| N-2 deadline on every trigger | **CLOSED** | `scripts/worker-once.ts:31`, `app/api/dev/run-pass/route.ts:19`. The idempotency test walks app/ and scripts/. |

## Regression sweep (auth, OAuth, Gmail hand-off, Supabase)

- **Gmail stays read-only.** The only POSTs in lib/app go to Google's token endpoint (`auth/google.ts:177`, `connectors/google.ts:551`), revoke
  (`auth/google.ts:287`) and local Ollama. There is no `NEXT_PUBLIC_` anywhere in lib/app/components/next.config. The single `.perform(`
  (`send/executor.ts:224`) sits behind the unchanged source gates, so real sources still go only to the hand-off.
- **OAuth callback**: iss/aud/exp/nonce (`safeEqual`)/sub/email_verified checks and the order scope → allowlist → `sub`-only link are all unchanged.
  The re-consent upsert never touches `gmail_cursor_ms`, which matters for R-1.
- **Supabase**: the only new DDL is `20261106000100`. The function is not `SECURITY DEFINER`, `search_path` is pinned, and no RLS policy, grant or
  table was added. Applied migrations were not edited (N-7 respected).
- **Re-read safety under R-1**: ingest is `on conflict (user_id, source, external_id) do nothing` (`pass.ts:294`), so a body read again after a
  purge is never stored again, and no item is drafted twice.

## Findings

### P0: none. P1: none.

### P2

#### [R-1] P2. The V11-6 truncation hold wedges the cursor for good, and the newest mail is never read
- **Where:** `lib/connectors/google.ts:622` (`maxResults=${INBOX_PAGE}`, so 4 pages list at most 200 ids), `:638` (read the oldest 50 of
  what was listed), `:670` (`if (truncated) cursor = cursorIn`). `content/privacy.md:13` ("the rest wait for the next pass").
- **What:** Gmail lists newest first. When more than 200 INBOX messages are newer than the cursor, the walk lists only the newest 200
  and holds the cursor, which is correct as far as it goes. The next pass then asks the same `after:<cursor>` question. The count newer
  than the cursor can only grow, unless the user archives. So the walk is truncated again, the cursor is held again, and this repeats
  forever. Meanwhile:
  1. Mail older than the newest 200 is **never listed and never read**. That is the drop V11-6 set out to stop, now with no recovery.
  2. Each pass reads only positions 151-200 of the newest 200. **A new message from a real person is first read after about 150 newer
     INBOX messages have arrived on top of it.** Promotions, social and updates mail all carry `INBOX`.
  3. Each pass spends 4 list calls plus about 50 metadata calls plus full reads re-fetching the same window (dedup keeps them from being stored).
  BUILDLOG's "KNOWN BOUND ... holds the cursor (never drops) ... until the flood ends" assumes the flood ends. Under a held
  cursor it can't end.
- **Reproduced (my test, scratchpad, against the real connector and fixture):** the cursor sits below 250 bulk messages plus the 7 base messages.
  The real-person mail (m-ines, m-cafe, m-dev, m-inject) is the newest. Three passes ran. **Positive control:** each pass made 4 list calls
  and read exactly 50 headers (window x143..x192, read on all 3 passes), so reads really ran. **Result:** the cursor moved 0 times,
  0 real-person messages surfaced, and the oldest bulk message (x249) was never requested.
- **How it triggers naturally:** (a) Testing refresh tokens die on day 7 by design (S2). Re-consent keeps the old cursor (the callback upsert
  doesn't touch it), so a weekend of 70+/day INBOX mail is enough. (b) A first pass when the 3-day lookback holds more than 200 INBOX
  messages: the cursor stays null, and the window keeps rolling about 150 messages behind. (c) Anyone sends 201 emails once.
- **Why it matters:** this is availability, not confidentiality, which is why it is P2. But it hits the product's one job (push what's
  waiting on you) for exactly the busy-inbox founders the 11-28 kill check puts in front of it. A tester sees nothing new, and the founder test fails on a bug rather
  than on demand. The privacy page also tells users something the code no longer does.
- **Fix (XS + S):**
  ```ts
  /** Ids per list page. Id-only, so cheap: Gmail's maximum. NOT INBOX_PAGE (what is READ per pass). */
  export const LIST_PAGE = 500;
  // readInbox:
  `${GMAIL_API}/messages?labelIds=INBOX&maxResults=${LIST_PAGE}&q=${query}${pageToken ? `&pageToken=...` : ""}`
  ```
  The same 4 calls now list 2,000 ids. Then add a bounded catch-up, so a wedge can't be permanent: when `truncated` and
  `cursorIn < now - FIRST_PASS_LOOKBACK_MS`, re-anchor to `cursor = now - FIRST_PASS_LOOKBACK_MS` (the first-pass horizon). Record it
  (`keel.google_connections.skipped_before_ms`, new migration) and show one line on the console: "Keel skipped mail older than 3 days
  while it was disconnected." That loss is bounded and disclosed, instead of unbounded and silent. Change `google-connector.test.ts:79` to
  assert `LIST_PAGE` on the list call, keep `INBOX_PAGE` on reads, and update `privacy.md:13` to match.
  **Tests:** add my wedge case as T10. Expect, with 250 newer messages, that pass 1 reads x249 first and the cursor moves. With more than 2,000
  newer messages and an old cursor, expect a re-anchor and a recorded skip. Mutant: `LIST_PAGE` → `INBOX_PAGE`, expect caught.
- **Effort:** S. **Gate:** before deploy (before any tester signs in).

### P3

- **[R-2] The fingerprint key is tied to `KEEL_COOKIE_SECRET` (my own 11-02 recommendation, and these are its side effects).**
  (a) Rotating the cookie secret, the normal move after a suspected leak, silently changes every suppression HMAC. Every fact a user
  deleted is then learned back on the next daily refresh, which breaks `privacy.md:24` ("a deleted fact is not learned again").
  (b) Without the secret, `workerDepsFromEnv` throws before `runWorkerPass` (`runtime.ts:25`), so cron returns 503 and the connector-independent
  24 h purge (V11-3) doesn't run for anyone. Sign-in is also dead without that secret (sealKey), so no new mail comes in, but stored
  bodies outlive 24 h. The profile DELETE route also turns a missing secret into an unhandled 500 (fail-closed, cosmetic).
  **Fix (XS):** read the key from its own `KEEL_FINGERPRINT_SECRET` (fall back to the cookie secret only when that is unset), and
  document "never rotate this without re-keying `profile_suppressions`". In the cron route, on `FingerprintKeyError`, still run a
  purge-only sweep over every user, then return 503.
- **[R-3] The V11-13 belt never landed.** The JARVIS root `.gitignore` has no `.keel-data` line (grep, rc=1). A real
  `os/forge/ventures/keel/v1/.keel-data/` exists today. It is covered by the keel folder's own `.gitignore:18-20` and fenced by the
  `datadir.ts` package-root guard, which is the primary control and is tested. The belt matters only if that guard regresses. Under an
  auto-committer, a regression would be irreversible. **Fix (XS):** add `**/.keel-data*/` and `**/.keel-data*.lock` to the root `.gitignore`. Then run
  `git check-ignore -v os/forge/ventures/keel/v1/.keel-data/x` from the root; that is owed, because I may not run git here.

## Not checked

- `next build`, the bundle secret scan, the other 85 of 95 mutants on this tree, `npm audit`/advisories (no dependency change claimed).
  None were run, per the box rules. They are DEPLOY-PLAN step 1 items and stay owed.
- **G11** (dev login 404 on the deployed URL) and **G12** (`pg_stat_ssl` + `KEEL_DB_CA_PEM` on the real project) need a deployment.
- I did not read a `git diff 6ffb8c16..HEAD` (git barred). Coverage is each finding's file plus the full sweep above, not every changed
  line. `components/*` was not re-read.
- **Gmail list ordering** is assumed to follow `internalDate` (the cursor logic depends on it, as before). It is documented loosely and not observed.
- Whether `.keel-data` already holds Kenneth's real mail (that is, whether the localhost connect happened) was not checked. I did not open it.
- GitHub alerts not pulled; the machine-wide `gh` token still has no per-agent isolation (standing note).

## For Vision (knowledge-gap topics)

- Cursor-based sync against a newest-first, paged API: why "hold the cursor when truncated" is a liveness trap (the backlog only grows), and the
  standard fixes (list page size vs read budget, backfill pointers with `before:`, bounded and disclosed catch-up)  [ultron other 2026-11-06 P2]

## VERDICT: SHIP-WITH-FIXES

**What I could not resolve:** the build and bundle scan, 85 untouched mutants, and G11/G12 are unproven on this tree. I don't know whether
Kenneth's own inbox crosses 200 INBOX messages in 3 days. If it does, the first deploy pass already sits in the R-1 wedge.

**Settled:** no P0/P1. V11-1..V11-12 and N-2 are closed in code, not just in BUILDLOG. V11-9 is done correctly: a keyed HMAC under a
domain-separated HKDF key, fail-closed at every entry point, the body hash gone with no remaining reader. My re-runs match stark's counts
(typecheck 0, 169/169 tests, 10/10 mutants). The only discrepancy is the file count, 14 not 15. No regression on auth, OAuth, the hand-off
or the Supabase grants.

**Before deploy:** R-1 (with T10 green) and R-3. Then DEPLOY-PLAN step 1's owed `next build` + bundle scan + the full 95-mutant run,
then G11/G12 live. R-2 belongs in the same PR (XS).
**Not changed by this:** Council KILL 0-7 (held). Founder test 0/10. Kill check 2026-11-28. A hosted build is not demand, and R-1 is a way to
fail that test for the wrong reason.

## Ledger lines (for Kenneth or ANVIL to paste into `areas/learning/security-ledger.md`; this run wrote only this file)

Under `## Open risks`:
- 2026-11-06 | keel-v1.1 | V11-6 truncation hold wedges the Gmail cursor once more than 200 INBOX messages are newer than it; newest mail never read; triggered by the 7-day token death | open | P2; before deploy; `lib/connectors/google.ts:622/670`
- 2026-11-06 | keel-v1.1 | fingerprint key derived from KEEL_COOKIE_SECRET: rotation re-learns deleted facts; a missing secret halts the 24 h purge | open | P3; `lib/runtime.ts:25`

Under `## Confirmed vuln classes`:
- 2026-11-06 | keel-v1.1 | unkeyed low-entropy fingerprints (suppressions, body_sha256) | fixed | HMAC under an HKDF key; body hash column dropped (migration 20261106000100)
