# JARVIS MCP — setup guide

## 1. Install dependencies

```powershell
cd jarvis-mcp
npm install
```

## 2. Configure

```powershell
copy .env.example .env
```

Edit `.env`:
- `JARVIS_MCP_TOKEN` — generate a random secret:
  ```powershell
  node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"
  ```
  Copy the output into `.env`.
- `JARVIS_REPO_ROOT` — **set this explicitly**, e.g. `C:\Users\lionelke\Downloads\JARVIS`.
  Not optional in practice. The fallback resolves the root relative to the running
  module, which is correct from `index.ts` but one level short from `dist/index.js`.
  Left unset, the compiled build points at `jarvis-mcp/` and every vault tool
  returns `(not found)` — with an HTTP 200 and nothing in the logs.

## 3. Run (dev)

```powershell
npm run dev
# → JARVIS MCP server running on http://localhost:3333
```

Verify: `curl http://localhost:3333/health -H "Authorization: Bearer <your-token>"`

## 4. Cloudflare Tunnel (one-time)

Exposes `localhost:3333` as a stable `https://` URL — no inbound firewall changes.

```powershell
# Install cloudflared
winget install Cloudflare.cloudflared

# Log in (opens browser)
cloudflared login

# Create the tunnel (one-time)
cloudflared tunnel create jarvis

# Route a subdomain (replace <ACCOUNT_ID> with what login gave you)
cloudflared tunnel route dns jarvis jarvis.<ACCOUNT_ID>.cfargotunnel.com

# Write the config file
$cfg = @"
tunnel: jarvis
credentials-file: $env:USERPROFILE\.cloudflared\<TUNNEL_ID>.json

ingress:
  - hostname: jarvis.<ACCOUNT_ID>.cfargotunnel.com
    service: http://localhost:3333
  - service: http_status:404
"@
$cfg | Out-File "$env:USERPROFILE\.cloudflared\config.yml" -Encoding utf8

# Install as Windows service (auto-starts on boot)
cloudflared service install
```

After installing the service, the tunnel starts automatically with Windows and survives reboots.

## 5. Add to claude.ai

1. Open `claude.ai` → Settings → MCP Servers
2. Add server URL: `https://jarvis.<ACCOUNT_ID>.cfargotunnel.com`
3. Add header: `Authorization: Bearer <your-token>`
4. Save — you should see the 5 tools listed

## 6. Add to Claude Code (local, no tunnel)

Claude Code reads `.mcp.json` at the repo root. The entry is already there:

```json
"jarvis": {
  "type": "http",
  "url": "http://127.0.0.1:3333/",
  "headers": { "Authorization": "Bearer ${JARVIS_MCP_TOKEN}" }
}
```

`${JARVIS_MCP_TOKEN}` resolves from the environment, so the token never lands in a
committed file. Set it once at User scope to match `.env`:

```powershell
$t = (Get-Content .env | Select-String '^JARVIS_MCP_TOKEN=').ToString().Split('=',2)[1].Trim()
[Environment]::SetEnvironmentVariable('JARVIS_MCP_TOKEN', $t, 'User')
```

Claude Code loads `.mcp.json` at startup — restart it to pick up the five tools.

## 7. Run as a service (survives logon + crashes)

Two pieces, both already installed:

**`JARVIS-MCP` scheduled task** — runs `install\mcp-launch.ps1` at logon, hidden,
no execution time limit, restart-on-failure 3× at 1-minute intervals. Same shape as
`JarvisCockpit`. The launcher is idempotent and self-healing: it exits early if the
port is already serving, frees a stale listener, and rebuilds `dist/` whenever
`index.ts` is newer, so the task can never silently serve stale code.

```powershell
Start-ScheduledTask -TaskName "JARVIS-MCP"      # start now
Get-Content install\mcp.log -Tail 20            # what the launcher did
```

**`JarvisWatchdog`** — covers the gap the logon-only trigger leaves: it checks every
5 minutes and relaunches the task if the process is gone. Registered in
`bin\jarvis-watchdog.ps1` under `$Services`, matched on the command line
`jarvis-mcp\dist\index.js`. The launcher spawns node with **absolute** paths so that
pattern matches — spawned with a bare `dist\index.js`, the command line carries no
project name, the match fails, and the watchdog restarts a healthy server every tick.

Restarts are logged to `runtime\watchdog.log`; a quiet tick logs nothing.

## Verification

From claude.ai browser, try:
- "Read my compass" → calls `read_compass`
- "What's in my alt-ego area state?" → calls `get_area_state`
- "Search my vault for 'RLS'" → calls `search_vault`
- "List the last 3 Vision briefs" → calls `list_briefs`
