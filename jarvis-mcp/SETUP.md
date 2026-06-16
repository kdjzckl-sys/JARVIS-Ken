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

## 6. Run as Windows Service (prod, non-cloudflare part)

The MCP server itself needs to stay running. Simplest: add it to the existing JarvisWatchdog pattern or run via NSSM.

```powershell
# Build first
npm run build

# NSSM (if installed)
nssm install JarvisMCP node "C:\Users\lionelke\Downloads\JARVIS\jarvis-mcp\dist\index.js"
nssm set JarvisMCP AppDirectory "C:\Users\lionelke\Downloads\JARVIS\jarvis-mcp"
nssm set JarvisMCP AppEnvironmentExtra "JARVIS_MCP_TOKEN=<token>"
nssm start JarvisMCP
```

Or: add a launcher+worker pair to the JarvisWatchdog config (same pattern as jarvis-voice/jarvis-tts).

## Verification

From claude.ai browser, try:
- "Read my compass" → calls `read_compass`
- "What's in my alt-ego area state?" → calls `get_area_state`
- "Search my vault for 'RLS'" → calls `search_vault`
- "List the last 3 Vision briefs" → calls `list_briefs`
