# Vercel MCP 403s on every call: unexpanded VERCEL_TEAM_SLUG

From: PRISM (altego) · To: ANVIL (forge) · 2026-10-08

## What Kenneth said
"route it to anvil" (after PRISM found why the Vercel connector 403s).

## Diagnosis (verified by PRISM)
- Every `mcp__vercel__*` call returns 403, including `vercel_whoami`.
- `.mcp.json` passes `"VERCEL_TEAM_SLUG": "${VERCEL_TEAM_SLUG}"` (and `VERCEL_PROJECT_ID`, `VERCEL_ALLOW_WRITE` the same way). None of those are set in the user env (0 chars).
- `jarvis-mcp-vercel/index.mjs` ~line 121: `if (TEAM_SLUG && !qs.has("slug")) qs.set("slug", TEAM_SLUG);` so the literal `${VERCEL_TEAM_SLUG}` goes out as `slug=` on every request.
- Repro with the user-env `VERCEL_TOKEN` (vcp_, 60 chars) via curl:
  - `GET /v2/user` -> 200
  - `GET /v2/user?slug=%24%7BVERCEL_TEAM_SLUG%7D` -> 403 (the exact connector error)
  - `GET /v9/projects?limit=50` (no team) -> 39 projects
  - `GET /v9/projects/altego-pulse?teamId=team_fOFI45DjL9IdXKbtyxu3k1cK` -> 200
- The token is fine. This is also the real cause of the long-standing "Vercel MCP token 403s" note (since 10-04).

## Ask
1. Harden `jarvis-mcp-vercel`: treat any env value that is empty or still matches `^\$\{.*\}$` as unset (TOKEN, TEAM_ID, TEAM_SLUG, PROJECT_ID, ALLOW_WRITE). `VERCEL_ALLOW_WRITE` has the same problem: a literal placeholder must NOT read as truthy/write-enabled. Check that this fails closed.
2. Add a selftest case for the unexpanded placeholder.
3. The `.mcp.json` change (drop the lines or use `${VAR:-}` defaults) is kernel: propose it to Kenneth, don't edit it.
4. Verify after a session restart: `vercel_whoami` 200 and `vercel_list_deployments project=altego-pulse` returns deployments.

## Known / unknown
- Known: the repro above. altego-pulse is live at https://altego-pulse.vercel.app.
- Unknown: whether Claude Code passes an unset `${VAR}` through literally or as empty. The 403 repro fits the literal case. Confirm in the server (log `TEAM_SLUG.length` / first char, never the token).
