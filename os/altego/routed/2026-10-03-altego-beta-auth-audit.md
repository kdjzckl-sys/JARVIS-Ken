# Routed by PRISM -> ANVIL: pre-deploy audit of the Alt. Ego friends-beta branch

**Kenneth's words (2026-10-03):** beta launch Monday; "I don't care about bugs, whether it looking good" — but it goes to real friends' accounts, and CLAUDE.md gates every auth surface through ultron before it ships.

**Ask:** ultron audit mode, scoped, P0–P3, on repo `C:\Users\lionelke\Downloads\Alt.-Ego-`, branch `beta/friends-2026-10-05` (pushed, head `00d813c`), diff vs `deploy/altego-backend-render` (`1d8c630`). Only P0/P1 block Monday; list the rest.

**Surfaces changed:**
- `server/routes/auth.js` — Google OAuth scopes reduced to openid/email/profile; `calendar.readonly` + offline behind `GOOGLE_CALENDAR_SCOPE=1`; refresh-token never-null-overwrite rule must still hold.
- `server/routes/events.js` + `migrations/neon/0002_events.sql` — feedback + funnel events, user-attributed, rate-limited (10/10 min), step allowlist extended (`ph0`–`ph20`, `higher`).
- `server/scripts/beta-metrics.mjs` — read-only SQL; confirm it cannot write.
- `alt-ego-app.html` — new same-origin JSON loads (`assets/data/philosophy`, `assets/data/higher-self`), brand assets, CSP unchanged.

**Known:** Neon, no RLS — the connection string IS the boundary; every owner-private query needs `where user_id = $1`. smoke:auth 18/18 and smoke:browser 14/14 passed on a Neon branch on 10-03. Deploy target Render (render.yaml), Kenneth deploys by hand this weekend.

**Return:** brief path + P0/P1 list to Kenneth (and PRISM if peer). Do not push, deploy, or touch prod Neon.
