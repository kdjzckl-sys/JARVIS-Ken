# Cockpit (Vercel) v1: build report

**Build:** stark, 2026-10-22, about 14:15 to 16:30 ET, from BRIEF.md. The harness blocked stark from writing this file, so ANVIL transcribed it from stark's final message.
**State:** built and verified locally, on fake data only. Nothing was deployed, linked, set on Vercel or created on Neon, and the neon sink was never run.
**Gate:** ultron re-gate of the exporter, schema, canary and auth, then Kenneth's one-word deploy go. Ruling it implements: os/forge/audits/2026-10-21-cockpit-offbox-state-classes.md.

## UX: "Signal board"
- **State field:** one full-bleed field built on railway signal aspects, on a night-ink ground (#131726).
  - "Moving" shows in signal green (#1c4a42), "Quiet since 14:05" in sodium amber (#d6921f), "Down since 13:20" in signal red (#a8261d).
  - Snapshot age and heartbeat age sit underneath.
- **Rows:**
  - "Waiting on you" comes first: counts only.
  - Then one row per OS: codename, north-star numeral against its target, a 24-hour strip of run ticks, and the run count.
  - Then failing scheduled tasks, lane pills with cap gauges, a 48-hour busy bar, pipeline and Instagram counts, and FOMC odds as a footer.
- **Drill-down:** a bottom sheet (drag to dismiss, Escape closes, respects reduced motion).
- **Type:** Big Shoulders and Atkinson Hyperlegible, self-hosted.
- **Locked screen:** a red field with one "Unlock with passkey" button.
- **At 390 px:** horizontal overflow 0, tap targets under 44 px 0, console errors 0.
- **Screenshots:** in the ANVIL session scratchpad, under shots/cockpit-390*.png. They are not in the repo.

## Verification (run by stark)
- **Python:** 53 tests OK.
  - End to end on a fake source tree, including one run through the real node egress guard.
  - The canary goes red on a leak. A leaked task name is refused as schema-invalid.
  - With the schema deliberately holed open, the byte backstop still refuses, writes nothing, and escalates without the text, at most once per 6 h.
  - A guard block refuses, and a guard that can't run fails closed.
  - A missing source gives null, never zeros.
  - `seq` only increases.
  - Size limits: a 64 KB ceiling, and a 3× size jump is refused.
  - Heartbeats are kept for 7 days.
  - The Neon request shape is tested with a fake transport.
  - DPAPI round-trip works.
  - The installer is dry-run by default.
  - Drift: the manifest tasks and agents are all in the schema enums.
  - The schema is closed.
  - CI grep: no forms, no `use server`, no non-GET handlers and no raw HTML. A seeded bad file proves the grep can go red.
  - The Python and TypeScript validators agree on 29 corpus cases.
- **TypeScript and build:** `tsc --noEmit` is clean. `next build` passes, with every route dynamic.
- **Anonymous sweep:** `node tests/run_sweep.mjs` against `next start` returned 107 checks and 0 failures.
  - It covers 13 routes, each as anonymous GET, `RSC: 1`, prefetch, and with forged, tampered and wrong-credential cookies.
  - Non-GET requests return 405. CSP is present.
  - Positive control: a valid session renders the canary.
- **Real sources:** `export_snapshot.py check`, which writes nothing.
  - Code `none`, 11,963 bytes.
  - Guard rules: none. Marker hits: 0 of 4,774.
  - `brief` and `calendar` are absent on this box.

## Deviations from BRIEF.md
- **Neutral wire vocabulary.** OSes cross as codenames, and tasks cross as ids like `agent-bmw`. Unmapped tasks are counted as `unlisted` and never named, because sticky-note task names embed firm names.
- **Every section is `{source_ts, data}`.** A missing section is null.
  - North stars measured: TORQUE (log.csv, last 7 ET days, target 15), PRISM (IG reach, null at source) and BALLAST (nonneg.py).
  - OUTCRY and ANVIL cross as null.
- **Markets is FOMC numbers only.** No headlines.
- **Auth is GET-only.**
  - The passkey assertion travels in a request header, never in the URL.
  - Verify requires `Sec-Fetch-Site: same-origin` plus a signed, single-use, 5-minute challenge cookie.
  - The session cookie is `__Host-cockpit`: HMAC, 12 h, bound to the credential id.
  - If the auth env is missing, every route returns 503.
  - Auth is checked in middleware and again by `requireSession()`.
- **Lane state is read through `cc.py lane status` in a child process,** and only if the state dir already exists.
  - Early probing created three empty folders: `%LOCALAPPDATA%\jarvis\command-channel\{lanes,ledger}`.
  - They hold nothing and are safe to delete.
- **Writer credential:** an env var or a DPAPI blob, never `setx`.
- **Neon roles:** Kenneth creates the roles in the Neon console. `roles.sql` grants INSERT-only to the writer and SELECT on `latest` to the reader, and revokes `neon_superuser`.
- **Retention and the seq guard** run as SECURITY DEFINER triggers.
- **Dev servers bind 127.0.0.1.** The first `next dev` run bound 0.0.0.0; stark stopped it and pinned loopback.

## Open questions stark put to ultron
1. The exporter reads lanes via `cc.py lane status`. That child process loads the step-up key to verify kill-clears; the exporter never holds it.
2. GET ceremony with a header-borne assertion. The signature counter is not persisted.
3. CSP: `style-src 'unsafe-inline'`, and scripts use a nonce with `strict-dynamic`.
4. Is DPAPI CurrentUser enough for an INSERT-only credential?
5. Seq-regression detection lives in the store trigger and the exporter, not the stateless reader.
6. Lanes carry a `mode` enum beyond the ruling's allowlist. Loops omit `consecutive_failures`, `breaker` and `gate_ok` because they have no source.
7. The backstop is exact-substring only; the schema is the primary control.
8. No Ed25519 snapshot signing (optional for v1).
9. Unmapped usage-log names count under kernel / "other".

## Kenneth's steps (only after the ultron re-gate and his deploy go)
SETUP.md has the full runbook: Neon project → schema.sql → console roles → roles.sql + verify → `store-writer-url` → `install_task.py` (dry-run, then `--install`) → Vercel project (root `web/`, preview protection, six Sensitive production env vars) → `/enroll` → `COCKPIT_PASSKEY` → delete the enroll token → redeploy → curl checks.
