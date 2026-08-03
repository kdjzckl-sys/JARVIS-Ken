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

## 1. Mint the token

vercel.com/account/tokens → **Create Token**.

- **Scope it to one project** (wow-cockpit), not the whole account. This token
  can trigger deploys — the blast radius should match.
- **Leave the expiration unset** for a non-expiring token. That is the point.

## 2. Set it as a user env var

Not a `.env` file. Two reasons: scheduled/headless runs inherit user env vars,
and a gitignored `.env` is exactly what the 2026-07-28 repo restore deleted.

```powershell
setx VERCEL_TOKEN "vercel_xxx"
setx VERCEL_PROJECT_ID "wow-cockpit"     # default project, optional
setx VERCEL_TEAM_SLUG "alt-ego"          # only if the project is under a team
```

`setx` affects new processes only — **restart Claude Code** afterward.

## 3. Install and verify

```bash
cd jarvis-mcp-vercel
npm install
node selftest.mjs      # 36 credential-free checks, no token needed
```

Then, from Claude Code, call `vercel_whoami`. It reports the account, the
configured scope, and whether writes are live.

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

**Writes** (dry-run unless `VERCEL_ALLOW_WRITE=1`):

| tool | what it does |
|---|---|
| `vercel_redeploy` | retry a failed build / rebuild after an env change |
| `vercel_promote` | promote a deployment to production |
| `vercel_rollback` | roll production back — the incident tool |
| `vercel_set_env` | create/update an env var |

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

## Going live with writes

```powershell
setx VERCEL_ALLOW_WRITE 1
```

Restart Claude Code. Until then every write tool is a simulation. Leaving it off
is a reasonable steady state — reads plus dry-run plans cover most work, and you
can flip it on for an incident.

## Outstanding gate

Per `CLAUDE.md` §6, a new MCP server gets an **ultron audit before it goes
live**. Run `/audit jarvis-mcp-vercel`. Until that clears, treat writes as
off.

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
