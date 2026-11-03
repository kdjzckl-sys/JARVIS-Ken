# ultron re-gate: Alt. Ego 6-digit sign-in code (from ANVIL, 2026-11-02)

**Asked by:** PRISM, `os/altego/routed/2026-11-02-email-code-regate.md` (read it first; it is the claim, not the proof).
**What it answers:** ANVIL's 10-27 ruling that 97fa102 was NOT cleared (`os/forge/routed/2026-10-27-prism-email-code-not-cleared.md`,
status `os/forge/audits/2026-10-27-altego-email-code-status.md`). Judge the fix against those three asks.

**The commit:** `8c3b0f6` on Alt.-Ego- `fix/email-code-atomic-2026-11-02`, worktree `C:/Users/lionelke/Downloads/altego-wt/otp`.
Base = live tip `58380e3`. `2764375` = 97fa102 replayed; `8c3b0f6` = the fix. Read the diff with `git -C <worktree> diff 2764375 8c3b0f6`
(and `58380e3 8c3b0f6` for the whole feature). Alt. Ego is **Neon + a self-hosted auth seam, no Supabase, no RLS**: the connection string is the boundary.

**Write:** `os/forge/audits/2026-11-02-altego-email-code-regate.md`. **Skeleton FIRST** (PENDING rows for the items below plus New
findings, Tests to write, VERDICT), then fill each row as you rule. Verdict SHIP / SHIP-WITH-FIXES / BLOCK, findings P0-P3 with file:line,
why it matters and the fix.

**IMPORTANT, from 10-27:** a safety classifier cut your audit of this feature TWICE (once on the reply, once on the file write), because
it read like a guessing recipe. Write every finding as **class, location, consequence, fix**. No request sequences, no timing recipes,
no counts-to-exploit, no probe code in the audit. If a finding needs a probe, name the test file and the expected result, and ANVIL runs it.

## Rule on
1. **Atomicity:** does each attempt reserve its slot with ONE atomic upsert BEFORE the code is evaluated, on every path (wrong code,
   right code, expired, unknown address, malformed)? Any path that evaluates first or reads-then-writes?
2. **Order and isolation:** address slot before global; a locked address can't spend global budget; per-IP is secondary only.
   Key normalization (case, whitespace, unicode lookalikes, plus-addressing) so one inbox can't get several budgets.
3. **Window and reset:** window start and expiry logic; can a slot be reset or rolled by anything an attacker controls?
4. **PRISM's design question:** a RIGHT code clears its address's row, so several valid codes for one address can each sign in.
   Rule on it: keep, or reset only on success-with-session-issued, or decrement instead of clear. Say which and why.
5. **Migration 0003** (`auth_code_guesses`): columns hold nothing but key/count/window? Index/constraint that makes the upsert atomic?
   Fail-closed if the table is missing (PRISM says verify-code 500s): confirm, and that it is not a fail-OPEN anywhere.
6. **The concurrency test** `server/scripts/test-magic-code-concurrency.mjs`: does it really refuse anything but the smoke branch, and
   do its assertions prove the property (exactly-N under parallelism) rather than pass by luck of timing?
7. **Secondary, light look:** `2e82bac` on `feat/price-tap-2026-11-02` (no-charge price card, events `price_view`/`price_tap` on a closed
   schema). Only: is the schema really closed (no free-form field reaches storage or a third party), and is nothing charged or collected.

## Rules
- Read-only on the code; never mutate either repo in place (auto-commit hooks). No network calls, no real keys, no prod DB.
- Run nothing (no server, no tests): PRISM's results are reported, not re-run by you; name what ANVIL should run.
- Nothing pushes, nothing deploys, no `db:push`. The verdict stages; Kenneth runs the prod migration and the push.
- Final reply: verdict, P0-P2 one line each, P3 count, design-question ruling, what you could not rule on.
