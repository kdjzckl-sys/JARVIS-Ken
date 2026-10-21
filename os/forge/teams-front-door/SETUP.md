# Teams front door: setup, in order

Nothing here is public until step 9, and step 9 waits for an ultron SHIP.
Each step says what proves it worked. Do them in order. Steps 1 through 5 are
Microsoft account facts that only you can see. The build cannot infer them, so
don't skip ahead on a guess.

---

## 1. Pick the tenant (DESIGN.md section 0, your call)

The bot and your Teams user have to be in **one tenant you control**. Since
2025-07-31, new Azure Bots are single-tenant, so a bot in your own tenant
can't talk to your SHU account.

- **Recommended:** a Microsoft 365 Business Basic seat (it includes Teams; check
  the price at checkout). You're the global admin, so turning on custom-app upload is up to you.
  Teams mobile allows several signed-in accounts, so SHU stays where it is.
- Developer Program sandbox: eligibility is restricted. Confirm you qualify first.
- SHU tenant: needs SHU IT to approve the app registration and sideloading,
  and every reply lands in the university's retention/eDiscovery. Not advised.

Before you spend anything, check the lid-closed power behaviour (DESIGN.md
section 1). A box in Modern Standby answers nothing.

**Proof:** you can sign in to https://entra.microsoft.com as an admin of the tenant.

## 2. Register the bot (single-tenant)

**Path I could confirm the shape of: an Azure Bot resource.** In the Azure
portal, go to Create a resource > **Azure Bot**:

- Type of App: **Single Tenant**. Creation type: create a new Microsoft App ID.
  This makes the Entra app registration for you.
- Pricing: F0 (free) is enough. The resource needs an Azure subscription in
  that tenant, and a subscription may ask for a card.
- After it deploys, open Configuration and set the **Messaging endpoint** to
  `https://<node>.<tailnet>.ts.net:8443/api/teams`. To get the name, run
  `tailscale status --self` or check the Machines page in the admin console.
- Open **Channels** and add **Microsoft Teams**. Accept the terms. Commercial
  Teams is the default.

**What I could not confirm** (the walls on this build only allowed Bot
Framework's public key endpoint to be contacted, not Microsoft's docs):

- whether the Teams Developer Portal's Tools > Bot management still creates
  bots after the 2025-07 change, and whether those bots are single-tenant;
- the current Teams manifest schema version. `teams-app/manifest.json` uses
  1.17, which Teams accepts. The Developer Portal may offer to upgrade it, and
  that's fine.

Collect these three values. They go in steps 4 and 5.

| Value | Where | Goes to |
|---|---|---|
| Application (client) ID | Entra > App registrations > the bot > Overview | `.env` `JARVIS_TEAMS_APP_ID` |
| Directory (tenant) ID | the same Overview page | `config.yaml` `teams.tenant_id` |
| **Your user's** Object ID | Entra > Users > you > Overview (not the app's object id) | `config.yaml` `teams.allowed_aad_object_ids` |

Then go to Certificates & secrets > New client secret, and copy the
**Value**, not the Secret ID. It is shown only once. Put its expiry date in
your calendar: when it lapses, replies stop, and the log says
`token endpoint HTTP 401 (invalid_client)`.

**Proof:** the bot resource's Channels page shows Microsoft Teams as healthy.

## 3. Tailscale admin console (nothing is exposed yet)

1. DNS > **HTTPS Certificates**: Enable.
2. Access controls (policy file): grant `funnel` to **this node only**, not
   `autogroup:member`:
   ```json
   "nodeAttrs": [ { "target": ["<this-node-name-or-tag>"], "attr": ["funnel"] } ]
   ```
Funnel needs both. Granting the attribute doesn't open anything by itself.

## 4. Secrets: jarvis-voice/.env

Add these two lines to `C:\Users\lionelke\Downloads\JARVIS\jarvis-voice\.env`:

```
JARVIS_TEAMS_APP_ID=<Application (client) ID>
JARVIS_TEAMS_APP_PASSWORD=<client secret Value>
```

`main.py` loads this file with `override=False`, so a system environment
variable with the same name wins. Don't set them in both places. Never put
them in config.yaml.

## 5. Install the code (dry-run first)

From the JARVIS root:

```
jarvis-voice\.venv\Scripts\python.exe -I -B os\forge\teams-front-door\apply.py
```

Read the output.

- It prints `apply.py sha256 = ...` and `MANIFEST.sha256 = ...`. **Both must
  equal the hashes in ultron's audit brief** (`os/forge/audits/`). If either
  differs, stop.
- Every hunk must say `matched once`.
- It lists the diff for main.py, config.py and config.example.yaml.

Then:

```
jarvis-voice\.venv\Scripts\python.exe -I -B os\forge\teams-front-door\apply.py --apply
```

It writes `*.pre-teams-front-door.bak` next to each patched file. To roll
back, copy each .bak over its file and delete the two new files
(`jarvis_voice\botframework_auth.py`, `jarvis_voice\teams_channel.py`).

Copy the whole `teams:` block from `jarvis-voice\config.example.yaml` into
`jarvis-voice\config.yaml`; apply.py never touches config.yaml. Fill in
`tenant_id` and `allowed_aad_object_ids`, and set `enabled: true`.

Run the suite against the **installed** copy:

```
set TEAMS_FRONT_DOOR_SRC=C:\Users\lionelke\Downloads\JARVIS\jarvis-voice\jarvis_voice
jarvis-voice\.venv\Scripts\python.exe -I -B os\forge\teams-front-door\tests\test_teams_channel.py
```

**Proof:** `OK` at the bottom.

## 6. Restart JarvisVoice

In PowerShell:

```
Get-CimInstance Win32_Process | Where-Object CommandLine -match 'jarvis_voice\.main' | ForEach-Object { Stop-Process -Id $_.ProcessId }
Start-ScheduledTask -TaskName JarvisVoice
```

(The watchdog would also bring it back within about 5 minutes.)

**Proof:** `jarvis-voice\runtime\jarvis.log` has
`Teams channel listening on 127.0.0.1:8771 (path=/api/teams, allowlist=1, ...)`.
If it says `Teams channel NOT starting: <reason>`, fix that reason. The
channel never runs half-configured.

## 7. Local test (loopback only)

```
curl -s -o NUL -w "%{http_code}\n" http://127.0.0.1:8771/api/teams
curl -s -o NUL -w "%{http_code}\n" -X POST -H "Content-Type: application/json" -d "{}" http://127.0.0.1:8771/api/teams
curl -s -o NUL -w "%{http_code}\n" http://127.0.0.1:8771/
```

Expected: `200`, `401`, `404`. The log shows `Teams rejected: authorization_header_count (401).`

## 8. Tailnet-only test (serve, not funnel)

```
tailscale serve --bg --https=8443 --set-path=/api/teams http://127.0.0.1:8771/api/teams
```

From your phone **on the tailnet**, open `https://<node>.<tailnet>.ts.net:8443/api/teams`.
You should see `ok`.

**Path check:** whether Tailscale keeps or strips the mount prefix decides
what path reaches the listener. If the phone shows `not found`, the log line
`Teams 404 path=<what arrived> (listener path is /api/teams)` tells you what
Tailscale sent. Set `teams.path` in config.yaml to that value and restart
(step 6). Don't change the Funnel path to match the listener instead.

This step can't test a real Teams message: Bot Framework is on the internet,
not your tailnet.

Upload the app now so it's ready:

1. Teams admin center > Teams apps > Setup policies > Global: turn on
   **Upload custom apps**. Also check Org-wide app settings so custom apps
   are allowed.
2. Run
   `jarvis-voice\.venv\Scripts\python.exe -I -B os\forge\teams-front-door\teams-app\package.py --bot-id <App ID> --developer-name "<name>" --website https://<...> --privacy https://<...> --terms https://<...>`
   This writes `teams-app\dist\jarvis-teams.zip`, with the manifest and both
   icons at the root of the zip.
3. Teams > Apps > Manage your apps > Upload an app > Upload a custom app. Pick
   the zip. Personal scope only.

## 9. Go public, only after an ultron SHIP

```
tailscale funnel --bg --https=8443 --set-path=/api/teams http://127.0.0.1:8771/api/teams
```

Verify all three:

```
tailscale funnel status
tailscale serve status
```

- `funnel status` lists exactly one public entry:
  `https://<node>.<tailnet>.ts.net:8443/api/teams (Funnel on)` -> `http://127.0.0.1:8771/api/teams`.
- `serve status` still shows `:443 / -> 127.0.0.1:3001` as **tailnet only**.
  The cockpit must not appear under Funnel.
- From a phone on **cellular with Tailscale off**:
  `https://<node>.<tailnet>.ts.net:8443/api/teams` gives `ok`,
  `https://<node>.<tailnet>.ts.net:8443/` gives `not found`, and
  `https://<node>.<tailnet>.ts.net/` (the cockpit) does not load.

## 10. Smoke test

Close the lid. On cellular, send `status` to the JARVIS app in Teams. You
should see a typing indicator, then a reply. Record the latency. The egress
screen adds about 2 s per reply, and the first reply after a wake adds about
300 ms for the token.

## Kill switch

```
tailscale funnel --https=8443 off
```

Then set `teams.enabled: false` in config.yaml and restart (step 6). The
first command alone closes the public door within seconds.

## What the log tells you

All lines are in `jarvis-voice\runtime\jarvis.log`. None of them contain
message text or tokens.

| Line | Meaning |
|---|---|
| `Teams rejected: <reason> (401/403)` | failed JWT check (`bad_signature`, `expired`, `bad_audience`, `endorsement_missing`, ...) |
| `Teams drop: sender aadObjectId=<guid>` | someone in the tenant who isn't on the allowlist. If the guid is yours, fix `allowed_aad_object_ids` |
| `Teams drop: tenant` / `not_personal` / `duplicate` / `rate_cap` | identity, replay or volume gate |
| `Teams serviceUrl host X is not in teams.service_url_hosts` | Microsoft sent a reply host outside the pin. Add it only after checking it's a Microsoft host |
| `Teams reply withheld: egress guard ...` | the reply had a credential pattern, or the guard (node) couldn't run |
| `Teams reply token: token endpoint HTTP 401 (invalid_client)` | the client secret is wrong or expired |
