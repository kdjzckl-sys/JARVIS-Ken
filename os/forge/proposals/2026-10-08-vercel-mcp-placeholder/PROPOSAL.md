# Vercel MCP 403: fix staged, needs Kenneth to land it

> **ULTRON GATE: SHIP** (2026-10-08, audits/2026-10-08-vercel-mcp-placeholder.md). No P0, P1 or P2 findings; the one P3 comment fix is folded in. Ready to apply: `git apply os/forge/proposals/2026-10-08-vercel-mcp-placeholder/jarvis-mcp-vercel.patch`, then `node jarvis-mcp-vercel/selftest.mjs` (expect 40 passed / 0 failed).

From: ANVIL · 2026-10-08 · Routed by PRISM (os/altego/routed/2026-10-08-vercel-mcp-unexpanded-slug.md)

## Root cause (confirmed)
Claude Code passes an unset `${VAR}` in `.mcp.json` `env` through **literally**, not as empty. Boot line of the live server as shipped, with the placeholder env:

    [vercel-mcp] ready (stdio). token: set | team: ${VERCEL_TEAM_SLUG} | project: ${VERCEL_PROJECT_ID} | writes: dry-run

So every request carries `slug=${VERCEL_TEAM_SLUG}` and 403s. Reproduced in this session (`vercel_whoami` → 403). The token is fine.
`VERCEL_ALLOW_WRITE` was already fail-closed (`writeGate` requires the exact string "1"), so the placeholder never armed writes. The selftest now pins that.

## What's staged (nothing applied outside os/forge)
- `jarvis-mcp-vercel.patch`: `git apply --check` is clean against HEAD. Full patched files are in `patched/`.
  - `lib/shape.mjs`: `envValue(raw)` reads empty, whitespace, non-string, `${...}`, `$VAR` and `%VAR%` as unset. `isPlaceholder(raw)` is added too.
  - `index.mjs`: TOKEN, TEAM_ID, TEAM_SLUG, PROJECT_ID and ALLOW_WRITE all go through `envValue`. At boot the server logs the NAMES (never the values) of any vars left unexpanded.
  - `selftest.mjs`: adds 4 cases, including "a literal ${VERCEL_ALLOW_WRITE} never enables writes". The result is 40 passed / 0 failed (36 before).
- `probe.mjs`: a stdio harness that boots a server dir with the literal placeholder env and calls one tool.

## Verified on the patched copy (same env Claude Code gives it)
| check | original | patched |
|---|---|---|
| `vercel_whoami` | 403 | 200 (personal account, dry-run) |
| `vercel_list_deployments project=altego-pulse` | 403 | 2 deployments, both READY production, latest 2026-10-08 04:05Z |

## Needs Kenneth
1. **Apply the patch.** `jarvis-mcp-vercel/` is owned by no OS (`registry.py who` reports "owned by nobody"), so it sits outside ANVIL's write walls. From the repo root run `git apply os/forge/proposals/2026-10-08-vercel-mcp-placeholder/jarvis-mcp-vercel.patch`, then `node jarvis-mcp-vercel/selftest.mjs`. **Ultron gate: SHIP** (audits/2026-10-08-vercel-mcp-placeholder.md): no P0, P1 or P2 findings, and the one P3 comment fix is already folded into the patch. Ultron accepted the one loosening: `" 1 "` (trimmed) now enables writes, which also fixes the false-off from cmd's `set X=1 && ...`.
2. **`.mcp.json` (kernel).** Drop the three unset lines. The patch makes them harmless, but leaving a literal placeholder in config is a trap for the next server that doesn't normalize:
   ```json
   "env": { "VERCEL_TOKEN": "${VERCEL_TOKEN}" }
   ```
   `${VAR:-}` defaults would also work, but dropping the lines is simpler. A var that's set in the user env is inherited anyway.
3. **Ownership (manifest, kernel).** Claim `jarvis-mcp-vercel/` in `os/forge/os.json`. It's MCP infra, and ultron gates MCP. That stops the next fix from needing this round trip.
4. **Restart Claude Code**, then: `vercel_whoami` → 200, and `vercel_list_deployments project=altego-pulse` → deployments.

## Notes
- The memory line "Vercel MCP token 403s since 10-04" has this root cause. It was never the token.
- `whoami` reports the personal scope. altego-pulse still resolves because the token can see the alt-ego team's project by name. If a future call needs team scope, set `VERCEL_TEAM_ID=team_fOFI45DjL9IdXKbtyxu3k1cK` for real, not as a placeholder.
