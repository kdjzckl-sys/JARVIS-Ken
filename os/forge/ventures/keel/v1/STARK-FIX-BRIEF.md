# stark fix pass: Keel v1 after ultron's phase-1 gate (from ANVIL, 2026-10-30)

**Source:** `os/forge/audits/2026-10-30-keel-v1-phase1.md` (ultron, SHIP-WITH-FIXES, 0 P0/P1). The finding text, `file:line`s and fix
sketches are in that file. Read each section before you touch its code. This brief only sets scope, order and rules.

## In scope (fix mode, one pass, complete)
Order = what each one blocks, earliest first.
1. **P2-1** dev-tools gate (`lib/config.ts`). Write the boundary tests FIRST and confirm they fail on today's code, then apply the fix. Also make
   `scripts/init-env.mjs` say in a comment that the value is local-only.
2. **P3-1** fill-in guard: deny on `/\[\[\s*fill\b/i` server-side (`lib/types.ts`, executor) and in `Console.tsx`. Test: `[[ fill: the amount ]]` -> `needs_fill_in`.
3. **P3-5** provenance: `executions_insert_guard` requires the inbox item's `source` to match the executor kind. With only `fake` wired, keep `fixture`
   allowed for `fake` and nothing else. Add a test.
4. **P2-5** add `executor: "fake" | "gmail" | "gcal"` to `QueueView` / `SendResult` and derive every "nothing left Keel" string and the chip from it.
   Test: the fake wording never renders when `executor !== "fake"`.
5. **P2-4** approve UI: no bare single-key approve (modifier + card on screen >= ~1.5 s), no auto-advance after approve, a second confirm when
   `suspicious`, "show full message", highlight URLs/amounts/dates in the draft that aren't in the visible excerpt, and render the address before the display
   name (or strip `<>@` from NAME fields).
6. **P2-3** calendar: `selfResponse` on `CalendarEvent` (fixture too), conflicts only against organized/accepted events, drop `OTHER_EVENT_TITLE` from the
   note prompt, reject URLs in `calendar_move` notes. Test: a `needsAction` overlap -> zero `calendar_move` decisions.
7. **P2-2, code half only:** in production, `openPg` requires `KEEL_DB_CA_PEM` and passes `ssl: { ca, rejectUnauthorized: true }`, throws if it's missing,
   and refuses a `DATABASE_URL` carrying a conflicting `sslmode`. Put the dedicated project + role + Enforce SSL steps in `.env.example`. The live
   `pg_stat_ssl` check waits for a real project.
8. **P3-2** link on `sub` only (delete the email branch). **P3-4** per-user advisory lock on a worker pass, plus client timeout + retries that fit inside `maxDuration`.
   **P3-3:** document that rotation must read the key id per blob. No code change needed unless it's trivial.
9. **New coverage (ultron's test 3):** two approvals of the same decision from two live sessions, spent concurrently -> exactly one `executions` row `done`,
   one `decision_invalid`.

## Rules
- **Never mutate source in place in this repo.** The auto-commit hook committed a send-gate mutant on 10-29. For every new or changed invariant test, add
  a mutant to `scripts/mutation-check.mjs` (it works in a temp copy) and show it caught.
- RAM: run test files one at a time (`npx vitest run tests/<file>`). Don't run `next build` (ANVIL runs it). Delete tsbuildinfo before your final `npm run typecheck`.
- Don't touch `.env.local`'s secrets, and don't add real keys anywhere. No network calls to Google, Anthropic or push services.
- Keep `KEEL_SEND_ENABLED` handling and the fake executor's status as they are: this pass does not wire a real executor.
- Write `REPORT.md` in this folder BEFORE your final reply: each finding -> files changed -> the test that covers it -> mutant id + result. Then the full
  `vitest run` and `typecheck` results, and anything you could not do.
- stark never self-certifies: ultron re-gates this diff after ANVIL reruns the tests.
