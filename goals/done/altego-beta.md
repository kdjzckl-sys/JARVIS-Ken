# Goal: Alt. Ego beta - code hardened + ready, shippable by Aug 10
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/altego-smoke.ps1` exits 0
require_checklist: true
status: done
completed: 2026-07-10
gate_last_verified: 2026-07-10 exit0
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
- [x] Dependency security fix: `npm audit fix` in server/ â€” bumped undici+express+qs to patched versions (2026-07-01)
  <!-- DONE 2026-07-01: Option A executed by Stark. Smoke re-verified green post-fix.
       Before: 1 high CVE (undici 7.0â€“7.27.2: TLS bypass, HTTP header injection, WebSocket DoS, cross-origin routing, Set-Cookie issues) + 2 moderate (qs/express).
       After: 0 vulnerabilities (removed 1 package, changed 6 packages, 105 packages audited).
       Smoke: js clean, /api/health up (dataLayer=flat-file hasKey=False), courses/health ok (catalog=54), native-courses/all ok (count=6).
       Note: Option B (Supabase TS types) was attempted first â€” blocked because Supabase project is paused ("project must be active and healthy").
             Kenneth needs to unpause oinualxjxvyyysxypdfj in Supabase dashboard to enable Option B in a future pass.
  -->

## Hands-only deploy - Kenneth's, NOT loopable (plain bullets so they don't gate)
- Deploy server/ (Vercel/Render) + host alt-ego-app.html
- Set prod env vars (AUTH_MODE, SUPABASE_*, CORS_ORIGIN, CREDENTIAL_SIGNING_SECRET, ADMIN_TOKEN, ANTHROPIC_API_KEY, TRUST_PROXY_HOPS)
- Supabase Auth: enable Google provider + set Site URL / Redirect URLs
- Seed courses (npm run seed:courses) + schedule generate:course
- Browser smoke test the live beta (see DEPLOY_RUNBOOK.md)
