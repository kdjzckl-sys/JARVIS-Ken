# Work log

Append-only, JARVIS-authored session summaries. The morning brief
(`bin/agents/daily-brief.ps1`) surfaces entries dated within the last few days
under **## Recent work**, so the first brief of the day tells Kenneth what's been
built / fixed / debugged. Newest entries at the top of their date. One `##` header
per date (YYYY-MM-DD); bullets underneath.

---

## 2026-07-13

- **WOW cockpit sign-in — root-caused + fixed (code/config).** The real Next.js
  cockpit (`Downloads/wow-cockpit`) was never booted with credentials — no
  `.env.local`, so every Google/magic-link attempt died at `createClient()` and
  `requireUser()` returned misconfigured 500. Wrote `.env.local` with the real
  Supabase URL + anon key (pulled via connector). Verified live on :3038:
  `/`→307 /login, `/login`→200, `/api/leads`→401 (was 500). One blocker left:
  Kenneth pastes the `service_role` secret (connector can't hand out secrets).
- **Discovered two cockpits:** the thing running on :3037 is a stale legacy HTML
  server (`bin/wow-cockpit.js`) that now shows an empty queue post-RLS; the real
  multi-tenant app is separate and wasn't running.
- **Lead-gen loop validated end-to-end** against the live DB via connector:
  first-login provisioning (15) + "Get new leads" fulfill (10) = 25 leads, 0
  dupes, master pool intact at 61, **zero cross-tenant leakage**, RLS enforcement
  proven (impersonated a 2nd user → 0 rows). Test data cleaned; DB pristine.
- **Found gap:** the WOW lead fulfiller cron was never scheduled — "Get new
  leads" requests would queue with nothing draining them. Flagged to fix once the
  service-role key is in.
- **Morning brief now auto-fires on the first JARVIS invocation of the day**
  (orchestrator `_maybe_prime_auto_brief` + `_finalize` prepend; once/day marker;
  7 new tests green). Takes effect on next daemon restart.
- Dispatched **Extro** (internship monitor: Fall'26/Spring'27/Summer'27 S&T→IB +
  save named roles) and **Ferrari** (Auctus/Alt.Ego video status + non-AI-look
  plan) — running in background.
- (earlier, prior session) bolt `/train` readiness-variant cockpit tab; WOW
  allowlist set to 5 team emails + 5 auth users pre-created (fixed "signups not
  allowed for otp" on magic-link).

## 2026-07-12

- Four-loop launch groundwork + JARVIS iterations (see goals/*.md, nightly
  goal-runner). Harness + context-engineering hardening pass (verify-by-default,
  per-agent tool trim, eval-everywhere rubrics).
