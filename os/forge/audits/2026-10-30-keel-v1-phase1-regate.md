---
agent: ultron
mode: audit
surface: other
date: 2026-11-01
scope: Keel v1 phase-1 fix pass re-gate, git diff 6ccc6ba5..f6bb24ed -- os/forge/ventures/keel/v1 (stark), against os/forge/audits/2026-10-30-keel-v1-phase1.md. Static read only; no runs, no network.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 7
vision_topics: 2
top_finding: All five P2s closed or reduced to P3; no new P0-P2. Residual P3 to fold into the deploy PR - dev tools still enable when KEEL_APP_URL is unset (lib/config.ts:32); require it present and loopback.
---

# Keel v1 phase 1: Ultron re-gate (started 2026-10-30, resumed 2026-11-01)

## Verdict: SHIP (phase 1, fake executor only, at f6bb24ed)

There are no P0, P1 or P2 findings. P2-2, P2-3, P2-5 and every P3 are CLOSED. P2-1 and P2-4 are CLOSED except for the narrow P3 residuals below. The standing conditions from the first gate are unchanged:

- **Before the first Vercel deploy:** G11 must pass live (`POST /api/auth/dev-login` returns 404 on the deployed URL). N-1 is XS and belongs in that same PR.
- **Before consent on a deployed instance:** S1, and G12 live.
- **Before `KEEL_SEND_ENABLED` flips:** G1-G15 on the real executor. N-3, N-4 and N-5 fold into G6/G7 there.

**Ruling on NODE_ENV (P2-1).** Not checking it is accepted. NODE_ENV is a build-mode signal, not a deployment signal: local `next start` runs production, and a host can run dev. So it is neither necessary nor sufficient. The right control is positive proof of locality (N-1).

**Ruling on AFTER vs BEFORE (P3-5).** An AFTER ROW trigger that raises aborts the statement exactly as a BEFORE one does, and its inputs are column-grant immutable. It is equally strong here.

## Per-finding status

| Finding | Status | One-line reason |
|---|---|---|
| P2-1 dev-tools gate | PARTIAL (residual P3, does not block the Vercel deploy) | Off on any VERCEL* var, on configured OAuth, on a non-loopback or unparseable KEEL_APP_URL. Residual: an UNSET KEEL_APP_URL still passes (`lib/config.ts:32`, and `tests/boundary.test.ts:146` asserts it), so it is still a deny-list of deployment signs, not proof of locality. Not checking NODE_ENV is accepted. See N-1. |
| P2-2 DB transport (code half) | CLOSED (code half) | `pgPoolConfig` (`lib/db/client.ts:107-124`): prod = NODE_ENV or VERCEL, CA required, PEM-shaped, `rejectUnauthorized: true`, refuses any `ssl*`/`uselibpqcompat` key (URLSearchParams decodes `%73slmode`, so encoding doesn't get past it). Live half (dedicated project, role, Enforce SSL, `pg_stat_ssl`) still open as G12. |
| P2-3 calendar conflicts + note | CLOSED (the finding); link refusal is bypassable, residual P3 (N-4) | `isCommitment` (`lib/worker/calendar.ts:50-52`): only organized or accepted events force a move; needsAction and declined events are dropped before the scan; tentative holds time only. `OTHER_EVENT_TITLE` is gone from the prompt, the input type and the fence label union. So the stranger's text no longer reaches the note. The `containsLink` refusal runs on `cleanOutbound` output, which deliberately skips NFKC (`lib/sanitize/untrusted.ts:158-161`), and `lib/claims.ts` matches ASCII only. Fullwidth or ideographic dots, `[.]`, "dot" spelled out, and a non-Latin TLD all get past it. The text that still reaches the model is Kenneth's own event plus attendee display names, so this is a narrower, defense-in-depth gap. |
| P2-4 approve UI | CLOSED; two narrow residuals, P3 (N-5) | Shift+A only, with `e.repeat` dropped (a stuck key yields at most one attempt, and only after the dwell). The dwell timer resets on card, draft version, the confirm state and tab visibility. The button is `disabled` until ready. No auto-advance after approve (it parks). The suspicious confirm resets the dwell and refuses the key path. Full text is behind a disclosure; unseen claims are computed against card text only, NOT `fullText` (`Console.tsx:119-125`). Address comes before name, and `cleanName` strips `<>@`. A synthetic event is not a bypass worth closing: under the nonce CSP only first-party script can dispatch one, and that script can already POST `/decide`. The dwell is a human-factors control, not a boundary. |
| P2-5 copy keyed to executor | CLOSED | `lib/copy.ts`: every chip, effect, waiting, executed and failed string comes from `isLive(executor)`. Live is anything not `"fake"`, so an unknown name defaults to the scary wording. `QueueView.executor` comes from `wiredExecutorName()`. Past items are worded from the executor recorded on their own execution row, not today's wiring. Live-failure copy says "may still have gone out". The `failed` re-queue behavior itself is still G3, owed at the real executor. |
| P3-1 fill-in guard | CLOSED (as specified) | `FILL_IN_RE = /\[\[\s*fill\b/i` (`lib/types.ts:107`) catches space, inner `]`, no close, any length. The `\b` came from MY sketch and is too tight: `[[fill_in: ...]]` and `[[fillin]]` pass, because `_`/`i` are word chars. See N-3 (P3). |
| P3-2 link on sub only | CLOSED | The email branch is deleted. Insert is `on conflict do nothing` (no target, so either the unique email or the unique sub refuses it). On a miss it re-reads by sub; a row that holds the email with any other sub means `account_conflict`, never a merge (`lib/auth/google.ts:195-215`). |
| P3-3 key-id drift | CLOSED (doc, as briefed) | Rotation rule documented at `lib/crypto/tokens.ts:8-11`, `lib/auth/google.ts`, and `.env.example`. The re-encryption script is still owed before the first key drop; that fails closed (re-consent), so it doesn't gate. |
| P3-4 per-user pass + timeouts + reaper | CLOSED on the cron path; residual P3 on CLI/dev (N-2) | Unique partial index plus `on conflict do nothing` gives one running slot per user. Cron: deadline = start+60s-5s, and a call starts only if `now + n*25s` fits, with 0 SDK retries. A live cron pass can't reach the 10-min reap age, so no reap race on Vercel. CLI (`scripts/worker-once.ts`) and dev run-pass get NO deadline: 25 items x 2 calls x 25s = ~21 min (Ollama 120s: ~100 min), past STALE_RUN. So a live local pass CAN be reaped and a second one runs beside it. The overshoot is bounded (each guard reads recorded spend) and local only. |
| P3-5 provenance trigger | CLOSED | App: `sourceAllowed` runs inside the claim transaction after `FOR UPDATE of d`; a LEFT JOIN null source means "" and is denied (`lib/send/executor.ts:174-188`). DB: the AFTER INSERT ROW trigger raising `check_violation` aborts the statement, so no row survives; it is the same strength as BEFORE here. Its inputs can't move under it: keel_user has no UPDATE on `inbox_items.source`, `decisions.inbox_item_id`, `executions.executor` or `executions.decision_id` (core grants 415-423). RLS hiding the row means null, which raises (fails closed). G4 "kill fixture-born decisions on real users" is still owed at the swap. |
| Test 3 concurrent two-session approvals | CLOSED | `tests/send-invariant.test.ts:260` (two sessions, two approvals, spent concurrently: one execution) and `:279` (the partial unique index, whichever approval it came from). ANVIL's rerun at f6bb24ed: 109/109, and 41/41 mutants caught. |
| Auto-commit intermediate states | CLOSED (nothing reachable is weakened or deployable); process gap, P3 (N-7) | All 11 commits in range were checked file by file. None holds mutant source, a `keel-mutants-*` dir, `.env.local` or PGlite data (`git log --all` over those paths: empty). The red rls.test state is `248664d9` (18:20): the new migration REPLACED `executions_insert_guard` with core checks + provenance as a BEFORE trigger. That is a superset and stronger, but the wrong error came first. `cd2ef9c7` (18:58) moved it to a separate AFTER trigger under the SAME filename. migrate() tracks by name only (`lib/db/migrate.ts:24`), so a DB that applied the 18:20 file would never get the final one. Nothing did: no `.keel-data`, `DATABASE_URL` unset in `.env.local`, no Supabase project, no Vercel project. History is reachable only by checkout, never by a deploy. |

## New findings (all P3)

**[N-1] P3. Dev tools still enable when KEEL_APP_URL is unset.** `lib/config.ts:32` checks the URL only `if (env.KEEL_APP_URL)`, and `tests/boundary.test.ts:146` asserts that `{KEEL_DEV_LOGIN:"true"}` alone returns true. So a non-Vercel host, or Vercel with system vars unexposed, with no OAuth and no app URL, serves an unauthenticated fixture session. `isSameOrigin` is CSRF-only: a non-browser client sets Origin and Host itself. **Fix:** `if (!env.KEEL_APP_URL) return false;` before the parse, have `scripts/init-env.mjs` write `KEEL_APP_URL=http://localhost:3070`, and flip test :146 to expect false. Effort: XS.

**[N-2] P3. A live CLI or dev pass can be reaped.** `claimRunSlot` reaps any `running` row older than `STALE_RUN` = 10 min (`lib/worker/pass.ts:119`, `:226-231`). Only cron gets a deadline (`app/api/cron/worker/route.ts:19`). `scripts/worker-once.ts:21` and dev run-pass get none. 25 items x 2 calls x 25 s is about 21 min (Ollama: about 100 min), so a second pass can run beside a live one. The overshoot is bounded and local only. **Fix:** give every trigger `deadlineAt = start + STALE_RUN - margin`, or add a per-item `heartbeat_at` and reap on heartbeat age. Effort: XS.

**[N-3] P3. The `\b` in the fill-in guard is too tight.** It came from my own sketch. `FILL_IN_RE = /\[\[\s*fill\b/i` (`lib/types.ts:107`) misses `[[fill_in: ...]]` and `[[fillin]]`, because `_` and letters are word characters. **Fix:** `/\[\[\s*fill/i`, in the same place the client uses it. Effort: XS.

**[N-4] P3. The calendar-note link refusal is bypassable by obfuscation.** `containsLink` (`lib/claims.ts:146`) runs on `cleanOutbound` output, which skips NFKC by design (`lib/sanitize/untrusted.ts:158-161`), and the patterns are ASCII-only. These all get past it: ideographic or fullwidth dots (U+3002, U+FF0E, U+FF61), `[.]`, "dot" spelled out, and a non-Latin TLD. The remaining injectors are attendee display names and Kenneth's own event text. **Fix:** test a normalized copy (NFKC, map the dot variants and `[.]`/`(.)`/` dot ` to "."). Better: build the move note from a code template with name, title, day and the two times, so no model is involved. Effort: S.

**[N-5] P3. Two narrow approve-UI gaps (static read).**
- *Stale ready for one frame.* `ready` is reset in a passive effect (`components/Console.tsx:232-238`). After a hold or kill auto-advances behind an `await load()` (`:300-303`), one committed render shows the new card's Approve enabled, with a `decide` closure that holds `ready=true`.
- *Held Enter.* Holding Enter on a focused Approve button repeats native clicks through the `"button"` path. That waits out the dwell, then passes the suspicious confirm meant to be button-only (`:263-270`).
- **Fix:** derive ready from keyed state (`readyKey === \`${id}:${version}:${confirming}:${epoch}\``) so it is false in the very render the card changes. Add `onKeyDown={(e) => { if (e.repeat) e.preventDefault(); }}` on the Approve button.
- Effort: XS.

**[N-6] P3. Full mail bodies are now cached on the device.** `fullText` (up to 8,000 chars per pending item) rides `/api/queue`, which `public/sw.js:6` keeps for offline use. Class A at rest on the device grows from 600-char excerpts to full bodies; sign-out still clears it. **Fix:** strip `fullText` before `cache.put`, or serve it from an uncached per-item route. Effort: XS.

**[N-7] P3. Applied migrations are tracked by name, not content.** A committed migration was edited in place under the same filename (see the auto-commit row). **Fix:** store a sha256 per file in `keel_migrations.applied` and refuse on a mismatch, and treat migration files as immutable once any real project exists. Effort: XS.

## Tests for ANVIL (named, with the expected result; none run by me)

1. **N-1**, `tests/boundary.test.ts`: `devToolsEnabled({KEEL_DEV_LOGIN:"true"})` returns **false** after the fix. Today it returns true, and line 146 asserts that, so the test must be flipped, not added beside it. Mutant: drop the unset check. Expect it caught.
2. **N-2**, `tests/idempotency.test.ts`: a `"cli"` pass with a slow provider (`worstCaseMs` 25 s) and no explicit deadline stops starting calls before `STALE_RUN`. Expect `deadlineHit: true` and no `running` row older than 10 min while it is live.
3. **N-3**, `tests/send-invariant.test.ts`: bodies `[[fill_in: the amount]]` and `[[fillin]]` each return `needs_fill_in`. Today they execute.
4. **N-4**, `tests/calendar.test.ts`: a note containing `evil。com`, `ｅｖｉｌ．ｃｏｍ` or `evil[.]com` settles as `draft_has_link`. Today all three pass.
5. **N-5**, a render test (jsdom or Playwright): after Kill auto-advances, Approve on the next card is disabled in the first committed render, and a held Enter (repeat keydowns) on a focused Approve for a suspicious card never reaches `/decide`.
6. **G11 / G12 live** (unchanged): `POST /api/auth/dev-login` returns 404 on the deployed URL, and `select ssl from pg_stat_ssl where pid = pg_backend_pid()` returns true over the app's own string.

## For Vision (knowledge-gap topics)

- Migration immutability: why name-tracked runners (`supabase db push`, custom `applied` tables) silently skip an edited file, and content-hash pinning as the control  [ultron other 2026-11-01 P3]
- Link detection against Unicode: IDNA label separators (U+3002/FF0E/FF61), NFKC vs confusables (UTS #39), and why filter on a normalized copy while sending the original  [ultron other 2026-11-01 P3]

## Ledger lines (for Kenneth to paste into areas/learning/security-ledger.md; ANVIL and I are walled out)

- 2026-11-01 | keel-v1 @f6bb24ed | the five 10-30 P2s (dev gate, DB TLS code half, calendar trust, approve UI, executor copy) | fixed | re-gate SHIP; live G11/G12 still owed
- 2026-11-01 | keel-v1 | dev tools enable when KEEL_APP_URL unset; live CLI pass reapable; fill regex \b; link refusal not normalized; approve stale-ready frame + held Enter | open | P3 x5, fold into deploy PR / real-executor gate
