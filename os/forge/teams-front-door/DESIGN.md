# Teams remote front door: design

**Brief:** inbox/routed/2026-10-21-teams-front-door.md (routed by JARVIS on Kenneth's instruction, 2026-10-21)
**Owner:** forge (ANVIL). stark builds, ultron gates. **Status:** STAGED. Not live, nothing exposed.
**Done means:** Kenneth sends "status" from Teams on his phone with the lid closed and gets a JARVIS reply within a minute. The ultron audit brief is written before the endpoint goes public.

---

## 0. The blocker (read first)

The only Microsoft account connected to this box is the **Seton Hall student tenant** (`lionelke@shu.edu`, from the M365 connector's get_me on 2026-10-21). A Teams bot needs three things from a tenant:

1. **An Entra app registration.** Universities often stop students from registering apps.
2. **Custom app upload (sideloading) in Teams.** It is usually disabled for students, and only the tenant admin can turn it on.
3. **The same tenant for the bot and the user.** Microsoft stopped allowing new multi-tenant Azure Bots after 2025-07-31; new bots are single-tenant or managed identity. So a bot registered in a tenant Kenneth owns can't reach his SHU Teams account cross-tenant without the multi-tenant path that no longer exists for new bots.

There is also a **data problem**, separate from permissions. Replies carry whatever JARVIS says: Auctus client names, pipeline state, Alt. Ego status. In the SHU tenant that text sits in the university's Teams retention and eDiscovery scope. Class A content would then live in a third party's records system that Kenneth doesn't control.

**ANVIL's recommendation: a tenant Kenneth owns.** The simplest is Microsoft 365 Business Basic (one seat; check the current price at checkout), which includes Teams. Kenneth is the global admin, so sideloading is his to turn on. Teams mobile supports more than one signed-in account, so his SHU account stays where it is. The alternative is the M365 Developer Program sandbox, but its eligibility is restricted; check whether he qualifies before counting on it. Using SHU needs SHU IT to approve the app registration and sideloading, and the eDiscovery exposure remains even then.

**This is Kenneth's call** (money plus a new account). The code below is tenant-agnostic: the tenant ID and his AAD object ID are config values.

---

## 1. Relay: Tailscale Funnel, not Vercel

**Pick: Tailscale Funnel straight to the box.**

The Vercel relay's only advantage is a queue, so a message survives while the box is down. But the reply needs the box anyway, so a queued "status" only gets answered after the box is back. For a front door whose whole job is talking to JARVIS, a reply that comes late is worth little more than no reply. The queue also costs four things:

- a second vendor (Vercel plus KV/Upstash);
- a second secret store;
- a third party holding copies of Kenneth's messages at rest, which can be Class A;
- a second surface for ultron to audit.

Funnel ends TLS on the box itself (Tailscale's relay can't decrypt), and it adds no vendor beyond the Tailscale already running here (v1.102.2). A down box shows up as no reply, and the box's health is already watched.

How it's exposed:

- Funnel listens only on 443, 8443 and 10000. Use **8443**, dedicated to this route. The cockpit stays tailnet-only on `:8080` (current `tailscale serve status`: `/ -> 127.0.0.1:3001`, tailnet only), and nothing about it changes.
- 8443 forwards to a **loopback-only** listener (`127.0.0.1:8771`). That listener answers one path, `/api/teams`. Everything else gets 404.
- The listener is a new `TeamsChannel` in jarvis-voice, built on the same pattern as `SmsChannel`. It does no work inline.
- Kenneth's admin-console steps: enable HTTPS certificates, then add the `funnel` nodeAttr. Funnel doesn't work without both.

What would reverse this pick: lid-closed sleep that can't be fixed. If the box still goes into Modern Standby with the lid closed (see the 10-09 battery and standby failures in ANVIL memory), Funnel answers nothing, and the queue earns its cost. Fix the power plan first. Revisit only if it can't hold.

---

## 2. Message path

```
Teams (phone) -> Bot Framework -> https://<node>.ts.net:8443/api/teams
   -> tailscaled (TLS ends here) -> 127.0.0.1:8771 TeamsChannel
      gate 1: body size <= 64 KB, Content-Type JSON
      gate 2: Bot Framework JWT (§3)                       fail -> 401/403
      gate 3: identity (§4)                                fail -> 200, silent drop, log
      gate 4: dedupe on activity.id, rate cap               fail -> 200, drop
      -> 200 ack right away (Bot Framework times out at ~15 s)
      -> worker thread: send a typing activity, then
         Orchestrator.handle(text, channel="teams", text_responder=reply)
      -> reply: POST {serviceUrl}v3/conversations/{id}/activities/{replyToId}
         with a cached single-tenant client-credentials token (§5)
```

**Reuse, not a parallel system.** The channel calls the same `Orchestrator.handle(..., text_responder=...)` that SMS and email already use, and it gets wired into `main.py` the same way (`cfg.teams.enabled` -> `build_from_env` -> `start()`/`stop()`). It passes `channel="teams"`, not `"text"`, so the orchestrator can tell a remote channel apart. Every orchestrator check today compares to `"voice"`, so "teams" behaves exactly like "text".

**What that exposes (corrected after ultron P1-1, 2026-10-21).** The channel adds no write, send or exec code of its own, and shell stays voice-only. But an authenticated message reaches everything the text path reaches: agent dispatch (every agent's grant includes Bash, run in `dontAsk` mode), goal create/assign/run/remove, app_query, recall and pull_up. So the box's remote reach rests on Kenneth's one M365 sign-in. Teams would be the first live remote text channel, because SMS and email are disabled in config.yaml. The fix is a remote-channel capability floor in the orchestrator (JARVIS's change, outside forge's walls), or a ratified decision accepting it. Funnel waits on one or the other.

---

## 3. Inbound authentication (Microsoft's documented checks, all of them)

Per learn.microsoft.com/azure/bot-service/rest-api/bot-framework-rest-connector-authentication:

1. The token comes in `Authorization: Bearer`.
2. `iss` == `https://api.botframework.com`.
3. `aud` == the bot's App ID.
4. `nbf`/`exp` are checked with 5 minutes of skew.
5. The RS256 signature is checked against keys from `https://login.botframework.com/v1/.well-known/openidconfiguration` -> `jwks_uri`. That URL is hardcoded. Keys are refreshed at least every 24h, and once on an unknown `kid`, rate-limited.
6. The `serviceUrl` claim == `activity.serviceUrl`.
7. The signing key's `endorsements` include `msteams`, and `activity.channelId == "msteams"`.

There is no switch to turn validation off, which follows Microsoft's guidance ("Implementers shouldn't expose a way to disable validation"). If the App ID, the tenant or the allowlist is missing, the channel refuses to start, the same fail-closed rule as SMS. It also refuses the Seton Hall tenant GUID (ultron P1-2).

**Before the JWT (ultron P2-1/P2-2/P3-3).** The endpoint is assumed scanned from day one, because the node name is in CT logs. At most 32 concurrent connections: an over-cap connection is closed in the accept loop with no handler thread. Each request gets a 15 s deadline from accept to close, plus a 5 s per-read timeout. The bind is exclusive (no SO_REUSEADDR, SO_EXCLUSIVEADDRUSE on Windows). Reject, drop and handler-error log lines are throttled to one per 60 s per kind. There is no Server header.

**Crypto choice (an audit question):** the jarvis-voice venv has no `cryptography` or `PyJWT` (checked 2026-10-21). Option A, the default: stdlib RS256 *verify-only*. Compute `s^e mod n`, rebuild the whole EMSA-PKCS1-v1_5 encoding of the SHA-256 digest, and compare every byte (RFC 8017 §8.2.2). Nothing is parsed out of the decrypted block, which closes off the Bleichenbacher-2006 parsing class. Require n >= 2048 bits and e = 65537. Only public data is involved, so it has no timing secret. Option B: pinned `PyJWT[crypto]` plus `cryptography`, a new supply chain. Ultron picks. A is built, and B is documented as a swap.

---

## 4. Identity gate (only Kenneth)

A message is processed only if ALL of these hold:

- `type == "message"`;
- `conversation.conversationType == "personal"` (1:1 only; group chats and channels are dropped);
- `conversation.tenantId` == the configured tenant AND `channelData.tenant.id` == the configured tenant;
- `from.aadObjectId` == Kenneth's configured AAD object ID.

Everything else returns 200 and is dropped silently, with a log line that holds no message text. The 200 stops Bot Framework from retrying and tells a prober nothing. Install/uninstall events (`conversationUpdate`, `installationUpdate`) are acked and ignored.

Inbound text is treated as untrusted. Once identity passes, the text is the owner's own, but it may contain pasted third-party content. Before handing it to the orchestrator: strip the `<at>` mention markup, drop attachments and card payloads (v1 is text only), normalize Unicode, strip control and bidi characters, and cap it at 4,000 chars. This uses `mail_sanitizer`'s text helpers where they fit; fenced/nonce wrapping isn't needed, because the orchestrator never puts channel text in a system role.

**Known, inherited, not new:** the orchestrator's ambiguous-intent step is a Groq Llama classifier. Teams text reaches it exactly the way SMS and email text already does. That egress was there before this channel, and this design doesn't widen it. It is flagged so the audit sees it.

---

## 5. Reply path and token refresh on a box that just woke

- Token: `POST https://login.microsoftonline.com/<tenant>/oauth2/v2.0/token`, `grant_type=client_credentials`, `scope=https://api.botframework.com/.default`.
- The token is cached in memory only (never written to disk, never logged). It is used until 5 minutes before `exp`. A 401 from the connector forces one refresh and one retry, then gives up.
- No refresh token exists in this flow, so waking from sleep needs nothing special. The first reply after a wake just gets a fresh token, which adds about 300 ms.
- **The token goes to a pinned host only.** Before any token-bearing request, `serviceUrl` must be `https://` with host == `smba.trafficmanager.net` (an exact match; the list is config, default that one host). The JWT check (§3.6) already binds `serviceUrl`, but a host pin means a validation bug can't turn into sending the bot token to an attacker's server. This is the attack Microsoft's doc warns about ("divulge its JWT token").
- Outbound text goes through `egress_guard.scan()` for credential patterns before it's sent; on a hit, the reply is swapped for "Reply withheld: it contained a credential pattern. Check the box." Replies are capped at about 4,000 chars. Long answers point at the file on the box.
- The App password comes from env `JARVIS_TEAMS_APP_PASSWORD` and the App ID from `JARVIS_TEAMS_APP_ID`. Nothing is written into config.yaml.

---

## 6. What lands where (walls)

`jarvis-voice/` is owned by no OS (registry 2026-10-21: "owned by nobody"; it isn't in forge's `code_roots`). So ANVIL builds everything **staged here** and does not write into jarvis-voice:

| Staged file | Lands at (applied by Kenneth or JARVIS) |
|---|---|
| `os/forge/teams-front-door/src/teams_channel.py` | `jarvis-voice/jarvis_voice/teams_channel.py` (new file) |
| `os/forge/teams-front-door/src/botframework_auth.py` | `jarvis-voice/jarvis_voice/botframework_auth.py` (new file) |
| `os/forge/teams-front-door/patches/*` | `main.py`, `config.py`, `config.example.yaml` hunks |
| `os/forge/teams-front-door/apply.py` | applies the patches; it checks sha256 against the audited build and refuses on drift |
| `os/forge/teams-front-door/teams-app/` | the manifest template Kenneth zips and sideloads |
| `os/forge/teams-front-door/SETUP.md` | Kenneth's steps, in order |

A second option: Kenneth adds `jarvis-voice/` to forge's `code_roots`, the same way `jarvis-ui/` was assigned on 10-16. Then ANVIL could apply it itself after the gate. That's a manifest change, which is his to make.

---

## 7. Go-live order (nothing goes public before step 4)

1. stark builds the staged files plus an offline test suite (forged JWTs signed with a test key, wrong iss/aud/exp/serviceUrl/endorsement/tenant/user, replay, oversize, path probing, serviceUrl host pin).
2. ultron audits the staged build: supply chain, injection, auth, the funnel surface. The brief goes to `os/forge/audits/`.
3. Kenneth decides the tenant (§0), registers the bot, sets env and config, and applies the patch.
4. **Only after an ultron SHIP:** `tailscale funnel --bg --https=8443 --set-path=/api/teams http://127.0.0.1:8771/api/teams`. Then confirm `tailscale funnel status` lists only that path on 8443, and `:8080` is still tailnet-only.
5. Smoke test: "status" from a phone on cellular, lid closed. Record the latency.
6. Kill switch: `tailscale funnel --https=8443 off` plus `teams.enabled: false`. Never `tailscale funnel reset`, which clears the shared serve config, the cockpit's included.
