# Goal: Alt. Ego beta - code hardened + ready, shippable by Aug 10
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/altego-smoke.ps1` exits 0
require_checklist: true
status: active
review: weekly

Repo: `C:\Users\lionelke\Downloads\Alt.-Ego-\`. Supabase: Alt-Ego (oinualxjxvyyysxypdfj).

The smoke gate (JS syntax + server boots + /api/health) makes this loopable WITHOUT
risking the app: every iteration must keep smoke green. Done = smoke green AND every
box below checked. Deliberately scoped to ADDITIVE / ANALYSIS work the loop can do
safely unattended - real auth/feature code changes go through reviewed `/build`
sessions (stark + ultron), NOT this overnight loop, because the smoke gate catches a
BREAK but not a bad-but-valid change. Kenneth scopes the weekly code task.

## Loop-doable this week (gated by smoke; these are the checklist)
- [x] ultron writes an RLS-prep audit to the wiki: every Supabase table + the policy it needs before beta
- [x] Expand the smoke surface: add a couple of additive health/route checks (no behavior change)
- [ ] <Kenneth scopes one concrete, low-blast-radius code task here>
  <!-- BLOCKED 2026-06-29: placeholder not filled in — Kenneth must replace this line with a concrete task before the loop can advance. Smoke gate is green (js clean, /api/health up, courses/health ok, native-courses ok). -->

## Hands-only deploy - Kenneth's, NOT loopable (plain bullets so they don't gate)
- Deploy server/ (Vercel/Render) + host alt-ego-app.html
- Set prod env vars (AUTH_MODE, SUPABASE_*, CORS_ORIGIN, CREDENTIAL_SIGNING_SECRET, ADMIN_TOKEN, ANTHROPIC_API_KEY, TRUST_PROXY_HOPS)
- Supabase Auth: enable Google provider + set Site URL / Redirect URLs
- Seed courses (npm run seed:courses) + schedule generate:course
- Browser smoke test the live beta (see DEPLOY_RUNBOOK.md)
