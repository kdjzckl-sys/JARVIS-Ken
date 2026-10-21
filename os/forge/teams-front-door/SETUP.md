# Teams front door: setup, in order

Nothing here is public until step 9, and step 9 waits for an ultron SHIP and
every item on the checklist below. Each step says what proves it worked. Do
them in order. Steps 1 through 5 are Microsoft account facts that only you can
see. The build cannot infer them, so don't skip ahead on a guess.

## Must be true before `tailscale funnel` runs

From ultron's audit (`os/forge/audits/2026-10-21-teams-front-door.md`). All
eight, no exceptions:

1. **P1-1 decided.** Either the remote-channel capability floor is merged in
   the orchestrator (Teams already sends `channel="teams"`; the floor itself is
   JARVIS's change in `orchestrator.py`), or a `decisions/` entry ratifies that
   Teams equals remote agent dispatch with Bash, with a kill condition.
2. **P1-2.** An owned tenant, not SHU (the code refuses the SHU tenant GUID).
   Security defaults on, phishing-resistant MFA (Authenticator with number
   matching, or a passkey, no SMS fallback), a single global admin, no guests,
   and the Teams app locked on the phone.
3. **P2-1, P2-2 and P2-3 fixed** in `src/teams_channel.py`, with P3-1, P3-2 and
   P3-3 folded in, tests added, the suite green, MANIFEST re-frozen, and the
   **new hashes re-pinned by a short ultron re-verify**. The original audit's
   pins were for the build before the fixes.
4. You check `apply.py` and `MANIFEST.sha256` with `Get-FileHash` (step 5), not
   with apply.py's own output.
5. The Azure Bot's channels other than Microsoft Teams are deleted (step 2). The
   client secret expires in 6 months or less, with a calendar reminder.
6. `tailscale serve status` was recorded **before** Funnel, noting which port the
   cockpit is on (2026-10-21: tailnet-only `:8080 / -> 127.0.0.1:3001`). After
   Funnel, `tailscale funnel status` shows exactly one handler:
   `:8443 /api/teams -> 127.0.0.1:8771/api/teams`.
7. The kill switch is written down as `tailscale funnel --https=8443 off`. Never
   `tailscale funnel reset`.
8. A `/decide` records Teams in the owned tenant as an approved transport for
   Class A replies, with a retention period (recommended: a Teams retention
   policy that deletes chats after 30 days).

---

## 1. Pick the tenant (DESIGN.md section 0, your call)

The bot and your Teams user have to be in **one tenant you control**. Since
2025-07-31, new Azure Bots are single-tenant, so a bot in your own tenant
can't talk to your SHU account.

- **Recommended:** a Microsoft 365 Business Basic seat (it includes Teams; check
  the price at checkout). You're the global admin, so turning on custom-app upload is up to you.
  Teams mobile allows several signed-in accounts, so SHU stays where it is.
- Developer Program sandbox: eligibility is restricted. Confirm you qualify first.
- **SHU tenant: refused by the code.** The channel won't start if
  `teams.tenant_id` is Seton Hall's tenant (`51f07c22-53b7-44df-b97c-a13261d71075`,
  any case, with or without braces). SHU admins can reset the account that
  controls JARVIS, and every reply would land in the university's
  retention/eDiscovery.

In the owned tenant, before anything else: turn on **Security defaults**
(enforces MFA). Use Microsoft Authenticator with number matching, or a passkey,
and no SMS fallback. Keep a single global admin (you) and no guest users. Turn
on a sign-in alert, or check the Entra sign-in log weekly. On the phone, lock
the Teams app (Teams > Settings > Privacy > App lock, where available): the
phone holds a live session.

Before you spend anything, check the lid-closed power behaviour (DESIGN.md
section 1). A box in Modern Standby answers nothing.

**Proof:** you can sign in to https://entra.microsoft.com as an admin of the
tenant, and Security defaults shows Enabled.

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
- On the same Channels page, **delete every channel except Microsoft Teams**:
  Web Chat, and Direct Line if it's listed. They come enabled by default. The
  code already rejects them (`bad_channel` / `endorsement_missing`, 403), but
  each one left on is another route into the Connector. Don't use "Test in Web
  Chat".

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

Then go to Certificates & secrets > New client secret. Set the expiry to
**6 months or less**, not the 24-month maximum. Copy the **Value**, not the
Secret ID. It is shown only once. Put its expiry date in your calendar: when it
lapses, replies stop, and the log says
`token endpoint HTTP 401 (invalid_client)`.

**Proof:** the bot resource's Channels page shows Microsoft Teams as healthy,
and it's the only channel listed.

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

When the channel is built, both variables are **removed from the process
environment** right after they're read, so the agents and app_bridge children
JARVIS spawns don't inherit the secret. That only happens when
`teams.enabled: true`. With the channel disabled, nothing reads them, they stay
in the environment, and every child inherits them. So add these lines only
when you enable the channel, and delete them from `.env` if you disable it.

## 5. Install the code (dry-run first)

From the JARVIS root:

```
jarvis-voice\.venv\Scripts\python.exe -I -B os\forge\teams-front-door\apply.py
```

Read the output.

- It prints `apply.py sha256 = ...` and `MANIFEST.sha256 = ...`. **Don't trust
  those lines.** A tampered apply.py can print whatever hash it likes. Compute
  them yourself, in PowerShell from the JARVIS root, before you run anything:
  ```
  Get-FileHash -Algorithm SHA256 os\forge\teams-front-door\apply.py, os\forge\teams-front-door\MANIFEST.sha256
  ```
  Both must equal the hashes pinned in ultron's **re-verify** brief
  (`os/forge/audits/`), the one written after the 2026-10-21 fix pass. If
  either differs, stop.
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

Expected: `200`, `401`, `404`. The log shows
`Teams rejected (latest authorization_header_count, 401; 0 more since the last line): totals {...}`.
Reject lines are throttled to one per 60 s, so a second rejected request
within a minute adds no line. Its count shows up in the next line's totals.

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

## 9. Go public, only after an ultron SHIP and the checklist at the top

First, **before** Funnel, record what's served today:

```
tailscale serve status
```

Write down the cockpit's line. On 2026-10-21 it was tailnet-only
`:8080 / -> 127.0.0.1:3001`. If yours says another port, use that port in
the checks below, and make sure nothing else is already on :8443.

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
- `serve status` still shows the cockpit line you recorded
  (`:8080 / -> 127.0.0.1:3001`) as **tailnet only**. The cockpit must not
  appear under Funnel.
- From a phone on **cellular with Tailscale off**:
  `https://<node>.<tailnet>.ts.net:8443/api/teams` gives `ok`,
  `https://<node>.<tailnet>.ts.net:8443/` gives `not found`, and
  `https://<node>.<tailnet>.ts.net:8080/` (the cockpit) does not load.

## 10. Smoke test

Close the lid. On cellular, send `status` to the JARVIS app in Teams. You
should see a typing indicator, then a reply. Record the latency. The egress
screen adds about 2 s per reply, and the first reply after a wake adds about
300 ms for the token.

## Kill switch

```
tailscale funnel --https=8443 off
```

Then set `teams.enabled: false` in config.yaml, delete the two
`JARVIS_TEAMS_*` lines from `.env` (step 4), and restart (step 6). The first
command alone closes the public door within seconds.

**Never use `tailscale funnel reset`.** Funnel and serve share one serve
config. Reset clears all of it, the cockpit's tailnet serve included (ultron
inferred this from the shared help and config model; nobody has run it).

## What the log tells you

All lines are in `jarvis-voice\runtime\jarvis.log`. The channel's own lines
never contain message text or tokens: inbound and outbound are logged as
lengths only (`teams <- (N chars)`, `teams -> (N chars, clean)`).

**The log does contain message text, written by code outside this channel.**
`orchestrator.py:375` logs the first 120 characters of every inbound message
(`orchestrator <- '...' (channel=teams)`). `orchestrator.py:1323` logs 80
characters of every reply. `orchestrator.py:1191` logs 120 characters of a
refused shell command, and `app_bridge.py:128` logs 100 characters of an
app_query task. The log is local and gitignored. Cutting those lines to
lengths only on remote channels is an orchestrator change. It belongs to
JARVIS, alongside the P1-1 capability floor.

Reject and drop lines are **throttled**: at most one line per 60 s per kind (10 s
for 404s), each carrying the number of events it stands for. A flood of
unauthenticated requests can't rotate the log away. The exact counts are in the
channel's `stats` and in each line's totals.

| Line | Meaning |
|---|---|
| `Teams rejected (latest <reason>, 401/403; N more since the last line): totals {...}` | failed JWT check (`bad_signature`, `expired`, `bad_audience`, `endorsement_missing`, ...); totals are cumulative per reason |
| `Teams auth raised; rejecting (N more ...)` | an unexpected error inside the JWT check; it fails closed with a 401 |
| `Teams connection cap (32) hit; refused a connection (N more ...)` | 32 connections were already open: a slow or flooding client. Each connection is cut at 15 s |
| `Teams handler error: <ExceptionType> (N more ...)` | a connection died mid-request (often the 15 s deadline cutting a slow client) |
| `Teams drop: sender aadObjectId=<guid> (N more ...)` | someone in the tenant who isn't on the allowlist. If the guid is yours, fix `allowed_aad_object_ids` |
| `Teams drop: tenant` / `not_personal` / `duplicate` / `rate_cap` | identity, replay or volume gate |
| `Teams serviceUrl host X is not in teams.service_url_hosts` | Microsoft sent a reply host outside the pin. Add it only after checking it's a Microsoft host |
| `Teams channel NOT starting: teams.tenant_id is the Seton Hall tenant; refused ...` | the config points at SHU. Use the tenant you own |
| `Teams reply withheld: egress guard ...` | the reply had a credential pattern, or the guard (node) couldn't run |
| `Teams reply token: token endpoint HTTP 401 (invalid_client)` | the client secret is wrong or expired |
