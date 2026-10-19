# jarvis-mcp-vercel — setup

Self-hosted Vercel MCP server. Token-authed, no OAuth, survives reboots, works
headless.

## Why this exists

Vercel's hosted MCP (`mcp.vercel.com`) will not stay logged in. Diagnosed
2026-08-03 from `~/.claude/.credentials.json` plus Vercel's own OAuth metadata:

- The protected resource advertises `scopes_supported: ["openid"]` and no
  `offline_access`.
- So the grant comes back with an access token, an `expiresAt`, and **no refresh
  token**. Claude Code has nothing to renew with.
- When the token lapses, the server exposes only `authenticate` /
  `complete_authentication` until you re-auth in a browser.
- Which also makes it **structurally unusable from a scheduled dispatch** — a
  cron run has no browser to complete the flow, so it will always find the
  server logged out.

Compare the `neon` entry in the same credential file: scope `read write` plus a
refresh token, and it stays connected. This is a Vercel-side limitation, not a
config bug — no `.mcp.json` change fixes it.

This server uses a long-lived **Vercel Access Token** instead. Vercel's
create-auth-token API treats `expiresAt` as optional, so a token can genuinely
never expire.

## 1. The token lives in a file, not the user environment

`%LOCALAPPDATA%\jarvis\vercel.token` holds the token and nothing else. The file
sits outside the repo, so a repo restore can't delete it, and the auto-commit
hook never sees it. `.mcp.json` passes only its path (`VERCEL_TOKEN_FILE`).

It is **not** a `setx` user env var any more. Anything in the user environment
is inherited by every process Kenneth's account starts, including the Vercel
CLI and the 32 headless agents (Ultron 2026-10-19 P1-3). Be honest about the
limit: a same-user process can still read the file. Moving the token off the
environment raises the cost of misuse; it is not a boundary.

The current token is **team-scoped (alt-ego) and never expires**, which was
Kenneth's call on 2026-10-19. Vercel can also scope a token to one project
(`projectId` at mint time), but this server needs to reach several projects.

To rotate: mint a new one (`POST /v3/user/tokens?teamId=…`, no `expiresAt`) and
write its `bearerToken` straight into the file without printing it. Confirm with
`vercel_whoami`, then revoke the old token (`DELETE /v3/user/tokens/{id}`).

The Vercel CLI no longer borrows this token. Give it its own login once:
`vercel login`.

## 2. Install and verify

```bash
cd jarvis-mcp-vercel
npm install
node selftest.mjs      # 50 credential-free checks, no token needed
```

Then, from Claude Code, call `vercel_whoami`. It reports the account, the
configured scope, whether writes are live, which projects are writable, and
where the token came from.

## Tools

**Reads** (always live):

| tool | what it answers |
|---|---|
| `vercel_whoami` | does the token work, and what is it scoped to |
| `vercel_list_projects` | what projects can this token see |
| `vercel_list_deployments` | did the last deploy succeed |
| `vercel_get_deployment` | full status of one deployment |
| `vercel_deployment_logs` | why the **build** failed |
| `vercel_runtime_logs` | why the **running app** is erroring |
| `vercel_list_env` | which env vars exist and where they apply |
| `vercel_list_domains` | domains attached to a project |

**Writes** (dry-run unless `VERCEL_ALLOW_WRITE=1`; projects in `VERCEL_WRITE_PROJECTS` only; every call asks Kenneth):

| tool | what it does |
|---|---|
| `vercel_redeploy` | retry a build / rebuild after an env change. Takes `project`, not a free-text name |
| `vercel_promote` | promote a READY deployment of that project to production |
| `vercel_rollback` | roll production back to a previous **production** deployment — the incident tool |
| `vercel_set_env` | **create** a new env var. Refuses an existing key; `target` is required |

## Security posture

- **Env var values are never returned.** `vercel_list_env` reports names, types,
  targets, comments, and timestamps only. There is no flag to override this.
  `decrypt` is pinned to `false` upstream *and* values are stripped again on the
  way out. An MCP that can dump production secrets into a transcript is not
  worth the convenience — read them in the dashboard.
- **No delete or cancel tools exist.** No delete deployment, no delete project,
  no delete env var. Destructive stays a human action. (Same rule as
  jarvis-mcp-calendly.)
- **Writes fail closed.** Only the literal string `1` in `VERCEL_ALLOW_WRITE`
  enables them; `"true"`, `"yes"`, `1` (number) all stay dry-run. Dry-run returns
  the exact payload it would have sent and writes nothing — and `set_env`'s
  dry-run withholds the value too.
- **The token never leaves the process.** It is never placed in tool args or
  results, and a redactor strips it from any upstream error that echoes it back.
- **Path segments are validated** against a strict charset *and* rejected if
  they are dot-only (`..` survives naive path-stripping and silently retargets
  the endpoint — caught by the stdio probe during the build, regression-tested
  in `selftest.mjs`).
- **Log output is capped** at 200 lines / 500 chars per line, keeping the
  newest lines (build failures print the reason last) and reporting the drop
  rather than truncating silently.

## Writes: five walls (Ultron 2026-10-19, conditions C1-C5)

Ultron's audit (`JARVIS/wiki/raw/agents/ultron/2026-10-19-jarvis-mcp-vercel.md`)
put writes at NO-GO until these were built. They were built the same day.

1. **A human confirms every write.** `.claude/hooks/vercel-write-gate.py` is a
   PreToolUse hook on the four write tools. Under `bypassPermissions` or
   `dontAsk` (how the headless fleet runs) it **denies**. In every other mode,
   auto mode included, it **asks**, showing the full arguments, including
   set_env's value. The hook entry carries `"onFailure": "block"` (Claude Code
   2.1.295+): a crash, a timeout, a missing file or a missing Python blocks the
   write rather than letting it run (Ultron re-verify N-1).
2. **The headless fleet can't call them at all.** The four tools are in
   `bin/lib/fleet-deny.json`, in both built-in floors (`fleet-deny.ps1`,
   `jarvis_voice/subagent_client.py`), in the inline fallbacks of
   `usage-ledger.ps1` and `agent-loop.ps1`, and on the raw `claude -p` fallback
   paths of reflect*.ps1, eval-gate.ps1 and clipping-watcher.ps1.
3. **Project allowlist.** `VERCEL_WRITE_PROJECTS` in `.mcp.json`. Empty means
   nothing is writable. Deliberately off it: **auctus-portal** (LIVE client
   portal on Stripe LIVE; its incidents go through the dashboard by hand) and
   **wow-cockpit** (an employer's project).
4. **Preflight on every deploy action.** The deployment must belong to the
   project and be READY; a rollback target must have been production. Write
   paths use the resolved `dpl_` id, never a caller-supplied hostname.
   `set_env` is create-only (an overwrite of a `sensitive` var is a delete), it
   refuses control keys on every target (`NODE_OPTIONS` runs code at build;
   npm config redirects installs; an "enabled-when-present" admin flag opens
   routes), and it creates production vars only for keys named in
   `VERCEL_PROD_ENV_KEYS`, which is empty by default. A paginated env listing
   is refused, because a clash check over page 1 proves nothing.
5. **Write log.** Every attempt, dry-run or live, appends one JSONL line to
   `%LOCALAPPDATA%\jarvis\vercel-mcp-writes.jsonl` (the value's length, never
   the value). A live write is refused if that line can't be written.

Writes are armed with `"VERCEL_ALLOW_WRITE": "1"` in the `vercel` entry of
`.mcp.json`, which reaches this server's process only. **Never `setx` it**:
a user env var arms every process on the account. To take writes down, delete
that line and restart Claude Code.

## Endpoint provenance

Every path and parameter came from Vercel's published OpenAPI spec
(`openapi.vercel.sh`), not from memory:

| tool | endpoint | operationId |
|---|---|---|
| whoami | `GET /v2/user` | `getAuthUser` |
| list_projects | `GET /v10/projects` | `getProjects` |
| list_deployments | `GET /v7/deployments` | `getDeployments` |
| get_deployment | `GET /v13/deployments/{idOrUrl}` | `getDeployment` |
| deployment_logs | `GET /v3/deployments/{idOrUrl}/events` | `getDeploymentEvents` |
| runtime_logs | `GET /v1/projects/{projectId}/deployments/{deploymentId}/runtime-logs` | `getRuntimeLogs` |
| list_env | `GET /v10/projects/{idOrName}/env` | `filterProjectEnvs` |
| list_domains | `GET /v9/projects/{idOrName}/domains` | `getProjectDomains` |
| redeploy | `POST /v13/deployments` | `createDeployment` |
| promote | `POST /v10/projects/{projectId}/promote/{deploymentId}` | `requestPromote` |
| rollback | `POST /v1/projects/{projectId}/rollback/{deploymentId}` | `requestRollback` |
| set_env | `POST /v10/projects/{idOrName}/env` | `createProjectEnv` |
