---
description: Stark builds or extends an auth flow on Supabase Auth — signup/login/session/JWT/reset/OAuth — then hands the flow to Ultron's audit before it ships.
---

# /auth [flow]

Auth is the highest-stakes surface in the app, so it's the clearest case of the pairing: Stark builds, Ultron audits. Point this at a flow — email/password signup+login, session handling, password reset, OAuth provider, or protecting a route — and Stark implements it on Supabase Auth to production discipline, then routes the whole flow to Ultron's `/audit` as a required gate. No auth flow ships on Stark's word alone.

## Read

- The repo's existing auth — middleware, server-component session reads, the Supabase client setup (server vs browser client), any existing protected routes.
- Supabase Auth config (providers enabled, JWT settings — HS256 on Alt. Ego), and the RLS policies that key on `auth.uid()`.

## Steps

1. Dispatch the `stark` subagent (`[build]`) with the named flow and the world (prototype auth is rare — confirm this is production).
2. Stark implements: session in httpOnly cookies (not localStorage), auth check at the top of every protected route/action, server-side validation, OAuth with state + PKCE where applicable, reset tokens with entropy + expiry. RLS policies that depend on the session get written/verified in the same pass.
3. Stark runs it — exercises signup→login→protected-route→logout end to end, shows the actual behavior.
4. Stark hands the complete flow to Ultron via `/audit` (surface: the auth layer). Ultron threat-models session fixation, token leakage, middleware bypass, missing auth checks.
5. Report: flow built + run output + Ultron's verdict. A P0/P1 from Ultron means not shipped.

## Rules

- Required Ultron gate — auth is never "done" on Stark's certification. If Ultron flags it, fix and re-audit.
- httpOnly cookies over localStorage for tokens; `service_role` key never reaches the browser.
- No shortcut auth ("skip the check for the MVP") on routes touching user data — Stark pushes back and builds the secure version.
- No fabrication — if Stark can't verify a Supabase Auth setting it can't see, it says so rather than assuming.
- Don't apply auth-related schema/RLS changes to live Supabase without Kenneth's go-ahead.
