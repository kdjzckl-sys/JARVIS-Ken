---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-13
scope: Pre-adoption gate for the Base44 MCP server (https://app.base44.com/mcp) and the Base44 Docs MCP (https://docs.base44.com/mcp), covering provenance, capability surface, OAuth scopes, injection surface, placement in JARVIS and Class A fit. Server NOT added; no config changed.
p0_count: 0
p1_count: 3
p2_count: 3
p3_count: 2
vision_topics: 1
top_finding: Do not add Base44 until the fleet deny covers it. The default `claude mcp add` (local scope) run from the JARVIS root loads it into every headless bypassPermissions dispatch, and the Neon MCP already sits there unfenced in write mode.
---

# JARVIS / Base44 MCP: pre-adoption security gate, 2026-10-13

**Verdict: GO with conditions.** The endpoint is authentic and first-party, and the OAuth implementation is current: PKCE S256, a public client and dynamic registration. The tool surface is the problem. Base44 adds a write sink, a cloud shell (`run_command`), a generic platform-API dispatcher (`execute_api`) and a source of untrusted text, all in one server. It would land in a session that already holds Gmail, M365, Drive, Notion and Neon in write mode. Five conditions (C1–C5) must be in place **before** Kenneth runs the OAuth. They are listed in the last section.

## Scope

**In scope:** Base44's own documentation, fetched as raw markdown from docs.base44.com: `developers/backend/overview/mcp-server`, `developers/app-code/sandbox/overview`, `developers/app-code/sandbox/bring-your-own-agent`, `developers/backend/overview/base44-docs-mcp`, `Integrations/app-mcp` and `llms.txt`. I also sent the live endpoint one unauthenticated `initialize` POST and fetched its OAuth discovery metadata (`.well-known/oauth-protected-resource/mcp` and `.well-known/oauth-authorization-server`). On the JARVIS side I read `.mcp.json`, `.claude/settings.json`, `.claude/settings.local.json`, `~/.claude.json` (MCP scope keys only), `~/.claude/.credentials.json` (key names only, no values read), `bin/lib/fleet-deny.{ps1,json}`, and the headless `claude -p` call sites in `bin/` and `jarvis-voice/`. I also checked the `claude mcp add --help` output from CLI 2.1.296.

**Not in scope / no access:** I did not use a Base44 account or sign in with OAuth, so the live tool list, the consent screen and `list_api_catalog` were not observed. See "Not checked".

**Correction to the request:** `https://docs.base44.com/documentation/integrations/mcp-connections` returns **404**. The canonical page is `/developers/backend/overview/mcp-server`, and the third-party directories quoted its contents correctly.

## Threat model

1. **An injected instruction in data JARVIS reads.** This could be a Base44 entity row written by a public user of one of Kenneth's published apps, a scraped page in the Rev Engine funnel, or an inbound email. It steers an agent into a Base44 write: `create_entities` carrying Gmail or CRM content, which moves Class A data to a third party, or `run_command` with a `curl` out of Base44's cloud. This is the realistic adversary, and it needs no access to Kenneth's box.
2. **Base44 itself, as a remote and unpinnable dependency.** The vendor can change tool names, descriptions and behavior at any time. `base44_readme`, `describe_api` and the tool descriptions are vendor-authored text that goes straight into model context. Base44's own docs already include "Agent Instructions" blocks addressed to agents. They are benign today, but they show the channel exists.
3. **An unattended fleet agent with Bash under `--dangerously-skip-permissions`.** Its threat is not the Base44 tools. It can read `~/.claude/.credentials.json` and use the Base44 refresh token directly against `app.base44.com`, which bypasses every tool-name permission rule.

## Provenance (question 1)

**Authentic, first-party.** `https://app.base44.com/mcp` is published on Base44's own docs domain (docs.base44.com, hosted on Mintlify), with config `{"type":"http","url":"https://app.base44.com/mcp"}`. The bring-your-own-agent page gives the Claude Code command verbatim: `claude mcp add --transport http base44 https://app.base44.com/mcp`, then `/mcp` to sign in. The live endpoint agrees with the docs:

- `POST /mcp` returns 307 to `/mcp/`, which returns **401** with `WWW-Authenticate: Bearer error="invalid_token", resource_metadata="https://app.base44.com/.well-known/oauth-protected-resource/mcp"`. This is the standard MCP authorization flow.
- Protected-resource metadata: `resource: https://app.base44.com/mcp`, `authorization_servers: [https://app.base44.com]`, **`scopes_supported: ["apps:read","apps:write","sandbox:write","offline","app:mcp"]`**.
- Authorization-server metadata: issuer `https://app.base44.com`, `code_challenge_methods_supported: ["S256"]`, `token_endpoint_auth_methods_supported: ["none"]` (public client), dynamic `registration_endpoint`, plus `refresh_token` and **device_code** grants.
- Cloudflare-fronted, with `strict-transport-security: max-age=31536000`.

No typosquat. The directory listings (mcp.so, mcpservers.org) match the first-party docs.

**Version pinning cannot be done** for a remote HTTP server, the same as Vercel (2026-07-08) and Neon (2026-07-12). The trust anchor is the domain, TLS and OAuth. The compensating controls are:

- **(a)** Never write a wildcard allow for `mcp__base44`. Any tool not explicitly allowed prompts by default, so tools the vendor adds later (the Platform API set is described as "rolling out gradually") arrive gated.
- **(b)** Deny the generic dispatcher by name (C2).
- **(c)** Treat a change in the tool list as a version bump. Snapshot the tool names at connect time and diff them weekly, alongside `bin/modellab/pin-check.ps1`.
- **(d)** Grant the minimum at consent (C3). The grant, not the client, is the real boundary.

## Capability surface (question 2)

From Base44's own docs, read in full:

| Tool | Effect |
|---|---|
| `list_user_apps`, `list_branches`, `list_entity_schemas`, `query_entities`, `list_connectors` | read |
| `list_directory`, `read_file`, `grep` | read (sandbox, `apps:read`) |
| `get_app_status`, `get_app_preview_url` | read (internal polling) |
| `base44_readme`, `list_api_catalog`, `describe_api` | read (Platform API set, rolling out) |
| `create_base44_app` | **write**: new project; the prompt goes to Base44's builder AI |
| `edit_base44_app` | **write**: changes an app; the prompt goes to Base44's builder AI |
| `create_entity_schema` | **write** |
| `update_entity_schema` | **destructive write**: "Any field or constraint you don't include is removed" |
| `create_entities`, `update_entities` | **write**: records |
| `import-claude-design-from-url` | **write + fetch**: pulls a public URL and starts a build |
| `initiate_connector_connection` | **write**: binds a third-party OAuth account to an app |
| `write_file`, `edit_file` | **write** to the sandbox; committed to `main` immediately, "no separate save, deploy, or push step" |
| `run_command` | **exec**: a shell in the app's cloud sandbox ("installing a package, running the build, or deleting a file") |
| `create_checkpoint` | write (restore point) |
| `execute_api` | **generic dispatcher**: "Call a platform API operation by its operation ID" |

**No delete tool is exposed directly.** `execute_api` is the exception that matters. The platform API catalog in `llms.txt` includes Delete app, Set and Delete secret, Deploy, Unpublish, Transfer ownership, Update MCP config, permanent record delete, Stripe integration removal, and Google Ads campaign create and delete. The docs do not say which subset `list_api_catalog` exposes to an MCP session. One tool name covers both reads and destructive operations, so no permission rule can separate them.

**Scopes and a read-only mode.** `apps:read` is granted by default. `sandbox:write` is opt-in at consent ("Without it, your assistant can read the app but can't change it"). That claim applies to the sandbox: per the sandbox page, `sandbox:write` gates `write`, `edit`, `run` and `checkpoint`. The docs do not say the project tools (`create_entities`, `update_entities`, `update_entity_schema`, `edit_base44_app`) need it. The metadata advertises a separate **`apps:write`** scope that the docs never mention. Whether the consent screen lets Kenneth decline `apps:write` is unverified until he sees it. If it does, declining both write scopes is a real server-side read-only mode. Otherwise the only server-side read-only option is connecting with a Viewer-role identity. Access is also bound to **one workspace**, chosen at consent ("the connection cannot reach any other workspace"), and that is the strongest scoping control Base44 offers.

Writes do **not** publish. Sandbox and builder changes go to the editor and live preview on `main`. Reaching the public site takes a separate publish step, unless `execute_api` exposes Deploy.

## Findings

### P0: fix before next deploy

None. The server is not added, so nothing is live.

### P1: fix this week (P1-1 and P1-2 are activation gates; nothing below applies until the server is added)

#### [P1-1] The proposed placement does not keep Base44 out of the headless fleet
- **Where:** `claude mcp add` defaults to `--scope local` (CLI 2.1.296 help: `(default: "local")`). Local scope is keyed to the **directory path** in `~/.claude.json`, not to interactive use. The headless paths all run from the repo root: `bin/agents/_runner.ps1:580` (`Push-Location $RepoRoot`), `bin/loops/agent-loop.ps1:80`, and the reflect loops via `reflect-all.ps1`. They all run under `--dangerously-skip-permissions` / `bypassPermissions` (`_runner.ps1:507`, `agent-loop.ps1:62`, `reflect.ps1:267`). The repo contains no `--strict-mcp-config`.
- **What:** The routing brief assumes "local or user scope = interactive JARVIS only." That is false here. Run from `C:\Users\lionelke\Downloads\JARVIS`, the default command makes every `claude -p` dispatch boot Base44, and bypass mode lets those dispatches call its write, exec and dispatcher tools with no prompt. User scope is broader still: every directory, every dispatch.
- **Why it matters:** The fleet ingests attacker-influenced text (the Rev Engine scrape funnel, spotter, mercedes, ferrari, inbound mail). One injected line turns into `create_entities` or `run_command` on Kenneth's Base44 account with no human in the loop. An `ask` rule is not a control here: bypass mode either skips it or a headless run cannot answer it. Only `deny` holds in every mode, as `bin/lib/fleet-deny.ps1:8` already documents.
- **Fix (before OAuth):** Add Base44 to the fleet deny, which every guarded headless path already loads:
  ```json
  // bin/lib/fleet-deny.json
  "deny": [
    "mcp__claude_ai_Higgsfield",
    "mcp__claude_ai_Higgsfield__*",
    "mcp__base44",
    "mcp__base44__*"
  ],
  "why": {
    "mcp__claude_ai_Higgsfield": "...unchanged...",
    "mcp__base44": "Ultron gate 2026-10-13: interactive-only. Write, cloud-shell (run_command) and generic platform-API (execute_api) tools; never callable from an unattended bypassPermissions run."
  }
  ```
  Also add `'mcp__base44','mcp__base44__*'` to `$global:JarvisFleetDenyFloor` in `bin/lib/fleet-deny.ps1:24`, so an unreadable JSON still fails closed for Base44. Then close P2-3 below, because three headless paths ignore this list.
- **Effort:** XS

#### [P1-2] Write, shell and dispatcher surface with no complete read-only mode; this one server completes the lethal trifecta
- **Where:** The tool table above, combined with the session it would join. Interactive JARVIS sessions already hold Gmail (create_draft, label and trash), M365 (`teams_send_chat_message` and `teams_send_channel_message` are **not** in the project deny), Drive (`share_file`), Notion, Neon (write mode), and repo write access.
- **What:** Base44 brings both halves of the attack. **Untrusted input:** `query_entities` rows (end-user-writable on any published app with a form), `read_file`/`grep` over builder-generated code, `run_command` output (npm postinstall output is third-party text), `/tmp/vite.log`, `import-claude-design-from-url` (any public URL), and vendor-authored `base44_readme`/`describe_api` text. **Exfiltration sink:** every write tool, plus `run_command` from a cloud box with at least package-registry egress. The docs do not say whether the sandbox has general egress or whether `run_command` can read `.agents/` (where the docs say "your app's secrets and repository credentials" live). `PROTECTED_PATH` is documented only for the *file* commands. Assume both are true.
- **Injection rating: HIGH as proposed. MEDIUM with C1–C5 in place** (interactive only, a human approves every write after seeing the payload, the dispatcher denied, sandbox write declined, a workspace with no live user-writable apps).
- **Fix:** Add to project `.claude/settings.json`. This binds interactive sessions and every headless run started in the repo, including the three reflect loops, and `deny` holds under bypass:
  ```json
  "deny": [
    "...existing 14 entries...",
    "mcp__base44__execute_api",
    "mcp__base44__initiate_connector_connection"
  ],
  "ask": [
    "mcp__base44__create_base44_app",
    "mcp__base44__edit_base44_app",
    "mcp__base44__create_entity_schema",
    "mcp__base44__update_entity_schema",
    "mcp__base44__create_entities",
    "mcp__base44__update_entities",
    "mcp__base44__import-claude-design-from-url",
    "mcp__base44__write_file",
    "mcp__base44__edit_file",
    "mcp__base44__run_command",
    "mcp__base44__create_checkpoint"
  ]
  ```
  `execute_api` is denied, not set to `ask`, because Kenneth would see only an operation ID and could not tell a read from Delete app. Connectors should be bound by hand in the Base44 UI. Read tools may be allowed **by name** for convenience. Never use `mcp__base44__*` in `allow`. `ask` outranks `allow`, so an accidental "always allow" cannot cover a write tool.
- **Effort:** XS

#### [P1-3] ADJACENT, LIVE TODAY: the Neon MCP runs in write mode and the headless fleet loads it unfenced, against the 2026-07-12 gate
- **Where:** `.mcp.json` declares `neon` as `https://mcp.neon.tech/mcp` (no read-only parameter). `.claude/settings.local.json` turns on `enableAllProjectMcpServers: true` and lists `neon` in `enabledMcpjsonServers`. A live Neon OAuth token is in `~/.claude/.credentials.json` under `mcpOAuth`. This session received the Neon server notice "Write mode active. Destructive tools are exposed." `bin/lib/fleet-deny.json` contains only Higgsfield.
- **What:** The 2026-07-12 Neon gate was GO only on C1 (authorize read-only) and C2 (interactive-only, never the funnel or goal-runner). Neither was carried into configuration. The gate's conditions existed only in a brief, never in a config file. Found while checking where Base44 would land, and it is the same failure Base44 would repeat without P1-1.
- **Why it matters:** Every bypass-mode dispatch from the repo root can call `delete_project`, `run_sql`, `reset_postgres_role_password` and `update_auth_config` across the whole Neon account. That account holds the Rev Engine leads DB, which is populated from scraped web text, and Alt. Ego's auth backend. Exploiting it needs an injection plus the model choosing the tool, which is a plausible chain, so this is P1, not P0.
- **Fix:** No agent file or loop config references `mcp__neon` (grep of `.claude/agents`, `bin/loops/configs`, `bin/agents`), so a full fleet deny costs nothing: add `"mcp__neon"` and `"mcp__neon__*"` to `fleet-deny.json`. Separately, re-authorize Neon read-only (log out of the server in `/mcp`, then choose read-only on Neon's consent page), or delete the `neon` entry from `.mcp.json` until a specific write task needs it.
- **Effort:** XS
- **Not run-verified:** I did not start a headless dispatch to watch Neon load. The evidence is the config, the stored token and this session's notice. The headless invocations add nothing that would exclude the server.

### P2: fix this month

#### [P2-1] Every Base44 write is an outbound channel for Class A data
- **Where:** The `edit_base44_app` and `create_base44_app` prompt text goes to Base44's builder AI. `create_entities`, `update_entities`, `write_file` and `edit_file` payloads are stored at Base44.
- **What:** CLAUDE.md §8 says Class A (client and prospect PII, Kenneth-identifying data, credentials, proprietary Alt. Ego and PropSignal source) never leaves Anthropic. Base44 is a third-party processor with its own model providers. Data at risk of leaving if JARVIS composes a Base44 write in a session that has already read it includes Auctus `deals.json` and lead CSVs, `areas/network/contacts/*`, Gmail threads, `.env` values, Alt. Ego server source and PropSignal code.
- **Fix:** Use Base44 only for apps built on non-sensitive or synthetic data: prototypes, marketing pages and demo seeds. Never seed real leads or contacts. Never let the agent set Base44 app secrets; type them into the Base44 UI by hand. Point the connection at a workspace that holds no client project (C3). With `ask` on, read the payload before approving. That approval is the egress check.
- **Effort:** S (discipline, no code)

#### [P2-2] The Base44 refresh token will sit in a plain file that every bypass-mode agent can read, so tool-name rules are not the boundary
- **Where:** `C:\Users\lionelke\.claude\.credentials.json` (2139 bytes, `mcpOAuth` already holds `neon` and `vercel`). Base44 advertises the `offline` scope and is a **public client** (`token_endpoint_auth_methods_supported: ["none"]`), so the refresh token alone mints access tokens. No client secret is needed.
- **What:** A fleet agent with Bash under bypass can read the file and call `app.base44.com` directly, bypassing the fleet deny and the settings deny. This class already exists for the Neon and Vercel tokens. Base44 adds one more account-level grant.
- **Fix:** The real control is the size of the grant: C3 (minimum scopes, one non-client workspace). Read and Bash deny patterns on the path are trivially evaded (`python -c open(...)`), so they are not worth relying on. Longer term this is the per-agent credential isolation gap Ultron flags in every JARVIS audit: the fleet runs as Kenneth's user with no separate identity.
- **Effort:** S (grant hygiene); L (real isolation)

#### [P2-3] The fleet deny is incomplete: three headless loops run in bypass mode without it
- **Where:** `bin/loops/reflect.ps1:267`, `bin/loops/reflect-gt.ps1:177` and `bin/loops/reflect-gt-decisions.ps1:226` run `& claude -p ... --permission-mode bypassPermissions --max-turns 4` with no `--disallowedTools` and no `--tools none`. Compare `optimize.ps1:350` (`--tools none`) and `_runner.ps1:545` (`--disallowedTools (Get-FleetDenyArg ...)`).
- **What:** These runs load every server in the repo, and the fleet-deny list never reaches them. The 2026-06-20 Higgsfield ban is unenforced there today, and the Base44 and Neon entries from P1-1 and P1-3 would be unenforced there too. Exposure is narrower: four turns, and inputs are lessons and journal text rather than raw scrape.
- **Fix:** Dot-source the helper once and pass the list. If the reflect steps need no tools at all, which their `| Out-String` capture suggests but I did not confirm, use `--tools none` instead:
  ```powershell
  . (Join-Path $PSScriptRoot '..\lib\fleet-deny.ps1')
  $out = $prompt | & claude -p --output-format text --permission-mode bypassPermissions `
           --max-turns 4 --model $Model --disallowedTools (Get-FleetDenyArg) 2>&1 | Out-String
  ```
- **Effort:** XS

### P3: backlog

#### [P3-1] The Base44 Docs MCP (`https://docs.base44.com/mcp`) is optional and adds little
- One read-only search tool, no auth. Low risk, but also low value: JARVIS already reads the same pages through WebFetch and the `.md` endpoints. The returned text is vendor-authored and addressed to agents. If Kenneth wants it, add it with the same `--scope local` and treat its output as data. Recommendation: skip.

#### [P3-2] A stale Vercel OAuth grant may still be in the credential store
- `mcpOAuth` holds a `vercel` entry, but `.mcp.json` now runs the self-hosted `jarvis-mcp-vercel` with `VERCEL_TOKEN`, which needs no OAuth. If that is a leftover account-level grant from the abandoned `https://mcp.vercel.com` setup, it is an unused full-account credential sitting in the file P2-2 describes. I did not check whether it is still valid, because that would mean using it. Revoke it from the Vercel dashboard (Account Settings, Authorizations) if it is unused.

## Placement and data-class fit (question 4)

- **Not** the project `.mcp.json`. It is committed, auto-enabled through `enableAllProjectMcpServers`, and boots in every dispatch.
- **Not** `--scope user`. It loads in every directory, including every headless dispatch.
- **`--scope local` from the JARVIS root is acceptable only after C1 and C2 land.** It still boots in headless runs from the repo root, with its tools stripped by the deny. The cost is one remote connect per dispatch.
- **Stricter alternative**, if Kenneth can work on Base44 outside the JARVIS context: run `claude mcp add` from a dedicated folder (for example `C:\Users\lionelke\base44-lane\`). Headless never runs there, and that session would not carry the `.mcp.json` servers (Neon, Vercel, Stripe, the Supabase PAT, LinkedIn, Instagram). That folder needs its own `.claude/settings.json` that copies the Gmail and M365 send denies and the Base44 rules above, because the JARVIS project deny does not follow him there. The claude.ai connectors (Gmail, M365, Drive, Notion) load in every directory regardless.

**Class A:** see P2-1. Treat a Base44 write as a send to a third party. Nothing Class A goes in.

## Conditions and command (question 5)

**Verdict: GO with conditions.** Do these in order. Nothing in C1–C2 needs the server to exist.

- **C1.** Add `mcp__base44` and `mcp__base44__*` to `bin/lib/fleet-deny.json` and to the floor in `fleet-deny.ps1`. While in the file, add `mcp__neon` and `mcp__neon__*` (P1-3). Patch the three reflect loops (P2-3).
- **C2.** Add the `deny` and `ask` entries from P1-2 to `.claude/settings.json`.
- **C3.** On the OAuth consent page: choose a workspace with **no client or prospect data and no live public app**. **Decline sandbox access (`sandbox:write`)** unless a specific coding task needs it, and decline `apps:write` if the page offers it. Reconnecting with more scope later is one click. Clawing back a token taken with too much scope is not.
- **C4.** Interactive only. Kenneth's sessions show **auto mode** active. After connecting, verify that an `ask` rule really prompts: have JARVIS call `update_entities` on a throwaway record in the test workspace. If it runs without a prompt, auto mode is approving it, so move every write tool from `ask` to `deny` and make writes in the Base44 editor.
- **C5.** Snapshot the tool names after the first connect. Paste them under this brief's "Next pass" or into `inbox.md`, and diff them in `/weekly`. A changed tool list counts as a version bump and triggers a re-gate.

**Command** (run from the JARVIS root, after C1–C2):
```
claude mcp add --scope local --transport http base44 https://app.base44.com/mcp
```
Then, in an **interactive** session: `/mcp`, select `base44`, Authenticate, and complete C3 in the browser. Base44 requires a **Builder plan or higher** for MCP access; without it, calls fail with `PREMIUM_REQUIRED`.

**Rollback:** `claude mcp remove base44 -s local`, then revoke the grant on the Base44 side. The docs do not name a "connected apps" page for a personal workspace (see Not checked).

## Not checked

- **The live tool list, the consent screen and the `execute_api` catalog.** These need Kenneth's OAuth. Two specifics are unknown until then: whether `apps:write` can be declined at consent, and which operations `list_api_catalog` exposes. If the catalog exposes Deploy, Delete or Secrets, the `execute_api` deny is mandatory, not optional. It is already in C2.
- **Whether `run_command` can read `.agents/` (app secrets and repo credentials) or reach arbitrary hosts.** `PROTECTED_PATH` is documented for file commands only. I assumed the worse case.
- **Base44's data retention and processing terms**, including which model providers the builder AI uses. This is not a security control, but it matters for any future Auctus client deliverable built on Base44.
- **Where a personal-workspace grant is revoked** on the Base44 side. The docs cover only SSO-enforced workspaces.
- **Whether `ask` rules prompt under auto mode and bypass mode** in CLI 2.1.296. C4 tests this empirically instead of my asserting it.
- **Dependabot, code-scanning and secret-scanning alerts** were not pulled. There is no repo change under review, and the surface is a remote service.

## For Vision (knowledge-gap topics)

- Where an MCP server's tools can actually run in Claude Code: how scope (local, project, user) combines with permission mode (default, auto, bypassPermissions) and with deny, ask and allow precedence, why local scope is keyed to a path rather than to interactive use, and why the OAuth grant stored in the credential file is the real boundary rather than the tool-name rules  [ultron jarvis 2026-10-13 P1]

## Next pass

1. After Kenneth connects: record the tool snapshot (C5), run the C4 auto-mode test, and call `list_api_catalog` once, read-only, to bound what `execute_api` can do. Then close or escalate the `execute_api` question.
2. Fleet-wide: sweep every headless `claude -p` call site for a missing `--disallowedTools` or `--tools none`. P2-3 found three, and the sweep regex in this audit was not exhaustive (`jarvis-voice/agent_bus.py`, `app_bridge.py` and `mail_triage_dispatch.py` use their own allowlists and were not traced end to end).
