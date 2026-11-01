---
agent: ultron
mode: audit
surface: other
date: 2026-11-01
scope: Keel v1 phase-1 fix pass re-gate, git diff 6ccc6ba5..f6bb24ed -- os/forge/ventures/keel/v1 (stark), against os/forge/audits/2026-10-30-keel-v1-phase1.md. Static read only; no runs, no network.
p0_count: PENDING
p1_count: PENDING
p2_count: PENDING
p3_count: PENDING
vision_topics: PENDING
top_finding: PENDING
---

# Keel v1 phase 1: Ultron re-gate (started 2026-10-30, resumed 2026-11-01)

## Verdict: PENDING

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
| Auto-commit intermediate states | PENDING | |

## New findings

PENDING

## Tests for ANVIL

PENDING
