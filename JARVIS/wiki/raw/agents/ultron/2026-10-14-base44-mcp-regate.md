---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-14
scope: Re-gate of the Base44 remote MCP (https://app.base44.com/mcp) for Kenneth's request to connect his Base44 account to Claude Code. Delta on 2026-10-13-base44-mcp-gate.md. Covers the claude.ai-connector vs Claude Code-local choice, the current state of yesterday's conditions, today's docs, the privacy policy and the live OAuth metadata. Nothing installed or configured; no OAuth.
p0_count: 0
p1_count: 2
p2_count: 1
p3_count: 1
vision_topics: 0
top_finding: Do not connect through the claude.ai connector directory. It loads Base44 into every headless claude -p run and every directory under a different tool namespace (mcp__claude_ai_*) that none of the planned deny rules match. Use a Claude Code local entry, and none of the 2026-10-13 conditions have been applied yet.
---

# JARVIS / Base44 MCP: re-gate, 2026-10-14

**Verdict: PASS WITH CONDITIONS, unchanged from 2026-10-13.** This pass adds two things. First, the claude.ai connector route is a **FAIL** placement. Second, **as of this pass none of yesterday's conditions are in config**. The connection itself is fine. The danger is the gap between the brief and the config, which is how the Neon gate failed (2026-07-12 conditions, found never enforced 2026-10-13).

## Scope

**Verified today (primary sources):**

- `docs.base44.com/developers/backend/overview/mcp-server.md`
- `docs.base44.com/developers/skills/base44-remote-dev.md`
- `claude.com/connectors/base44`
- `base44.com/privacy-policy`
- Live unauthenticated OAuth discovery: `/.well-known/oauth-protected-resource/mcp` and `/.well-known/oauth-authorization-server`

**JARVIS state read today:**

- `bin/lib/fleet-deny.json`
- the `.claude/settings.json` deny list
- `.claude/settings.local.json`
- the `~/.claude.json` MCP keys (none at user or local scope)
- the `~/.claude/.credentials.json` `mcpOAuth` key names (neon, vercel x2; no base44; no values read)

**Not done:** OAuth, the live tool list, the consent screen, `list_api_catalog`.

## Threat model

Same as 2026-10-13:

1. **Injected text** in data the fleet reads, steering an agent into a Base44 write.
2. **Base44 as an unpinnable remote vendor** whose tool text lands in context.
3. **A bypass-mode fleet agent** reading the refresh token from the credentials file.

This pass adds one point. **Base44 is a Class-A-unsafe processor by default**, because its privacy policy makes no training, provider or retention commitment (P2-1).

## Research claims, checked

| Claim | Verdict |
|---|---|
| Endpoint, Streamable HTTP, OAuth with PKCE, device code | **Confirmed live.** `code_challenge_methods_supported: [S256]`, `token_endpoint_auth_methods_supported: [none]` (public client), grants `authorization_code`, `refresh_token`, `device_code`. The docs themselves only say "standard OAuth flow". |
| No package, so no version pin | **Confirmed.** Compensating controls are listed below. |
| "Anthropic verified", publisher Base44 | **True, but not a security review.** The listing itself says Anthropic "does not control which tools developers make available and cannot verify that they will work as intended or that they won't change." It lists 5 tools. The server documents about 27. |
| One workspace, acting with Kenneth's role | **Confirmed.** The workspace is fixed for the connection's life, and membership is re-checked per request. |
| `apps:read` default, `sandbox:write` opt-in | **Confirmed for sandbox tools.** `apps:write` exists and gates `initiate_connector_connection`. The docs do **not** say which scope gates `create_entities`, `update_entities`, `update_entity_schema`, `edit_base44_app`, `create_base44_app` or `execute_api`. |
| `execute_api` reaches deploy, secrets, domains, analytics | **Confirmed and broader.** It is now described as "call a platform API operation by its **method and path**". It covers deploys, checkpoints, published/preview URLs, analytics, secrets, custom domains, workflows, SEO and Google Ads. Scope gating is undocumented. |
| `update_entity_schema` drops omitted fields; connector scopes replaced | **Confirmed verbatim.** Also: no delete tool exists. `rm` goes through `run_command`. Restore/revert discards everything after the last checkpoint. |
| New since yesterday's brief | `start_checkpoint` (rolling out), plus `base44_readme`, `list_api_catalog` and `describe_api` are now documented. |

## Findings

### P0

None. Nothing is connected.

### P1 (activation gates; nothing is live)

#### [P1-1] The claude.ai connector route is the worst placement, and the planned deny rules would not match it
- **Where:** The claude.ai connector directory (`claude.com/connectors/base44`). The claude.ai connectors load into Claude Code in every directory, and into headless runs. `bin/lib/fleet-deny.json` `_what`: "a headless claude -p keeps the claude.ai connectors". They also load in claude.ai web and mobile, where no JARVIS project settings apply.
- **What:** A connector-attached Base44 surfaces as `mcp__claude_ai_<Name>__*` (compare `mcp__claude_ai_Higgsfield__*`), not `mcp__base44__*`. Every deny and ask rule in the 2026-10-13 brief and below would silently match nothing. The connector also has user-wide reach, which is broader than `--scope user`.
- **Why it matters:** One click in the claude.ai UI gives every bypass-mode fleet dispatch Base44's write, shell and dispatcher tools with no rule in front of them. That is the exact Neon failure, reached through a different door.
- **Fix:** Connect **only** through Claude Code with an explicit local entry (command below). Do not enable Base44 in claude.ai Settings → Connectors. As a belt-and-braces guard against an accidental connector enable, also add `mcp__claude_ai_Base44` and `mcp__claude_ai_Base44__*` to `fleet-deny.json`. The exact connector server name is **unverified**. Confirm it if one ever appears.
- **Effort:** XS

#### [P1-2] None of the 2026-10-13 conditions are in config; status re-check, not a new finding
- **Where:** `bin/lib/fleet-deny.json` holds only Higgsfield. The `.claude/settings.json` deny holds only the Gmail/M365/send rules, with no Base44 and no `ask` block. `settings.local.json` still has `enableAllProjectMcpServers: true`. Neon is still unfenced (ledger 2026-10-13, open).
- **What:** If Kenneth runs the documented `claude mcp add` from the JARVIS root today, every bypass-mode headless run from the repo root loads Base44 with no deny. The gate exists only in a brief, again.
- **Fix:** Use the dedicated-folder placement below. It is safe by construction, because headless never runs there, so it does not depend on C1 landing. Root placement stays allowed only after C1 (fleet deny) and C2 (settings deny/ask) are committed.
- **Effort:** XS

### P2

#### [P2-1] Base44 has made no processing commitment, so it is a Class-A-forbidden destination (stronger evidence for 2026-10-13 P2-1)
- **Where:** `base44.com/privacy-policy`. The policy does not say whether input is used for model training. It names no LLM providers ("third-party vendors"). It sets no retention period ("as long as it is necessary"). It shares data with unnamed "subsidiaries and affiliated companies" (footer © Wix.com Ltd). `create_base44_app` and `edit_base44_app` prompts go to Base44's own builder AI.
- **What:** Any Base44 write is egress to an unknown model chain. Under CLAUDE.md §8 that is Class A egress, which is forbidden.
- **Fix:** This is a standing rule, not code. **Nothing Class A goes into any Base44 tool argument.** That covers client or prospect names, emails and phones, `deals.json` and lead CSVs, `areas/network/*`, Gmail, M365 or Drive content, any `.env` or secret value, and Alt. Ego or PropSignal source or schema. Use synthetic or seed data only. Do not paste JARVIS context into create/edit prompts. Set Base44 app secrets by hand in the Base44 UI. The `ask` prompt on every write is the human egress check. Read the payload before approving.
- **Effort:** S (discipline)

### P3

#### [P3-1] Inbound data from Base44 is untrusted
- `query_entities` rows that end users write, sandbox file and log content, and vendor-authored `base44_readme`/`describe_api` text all enter Claude's context. Flowing into Anthropic is fine under Class A. The risk is injection steering a later write, and the `ask` gates cover that. Keep `query_entities` **off** the allow list so each read of end-user rows is a visible step.

## Conditions (the install recipe)

1. **Placement: Claude Code local entry in a dedicated folder. Never the claude.ai connector, never `--scope user`, never `.mcp.json`.**
   ```
   mkdir C:\Users\lionelke\base44-lane
   cd C:\Users\lionelke\base44-lane
   claude mcp add --scope local --transport http base44 https://app.base44.com/mcp
   ```
   Then start `claude` interactively there: `/mcp` → base44 → Authenticate. Base44 needs a Builder plan or higher.
2. **`C:\Users\lionelke\base44-lane\.claude\settings.json` must exist before the first session:**
   ```json
   {
     "permissions": {
       "deny": [
         "mcp__base44__execute_api",
         "mcp__base44__initiate_connector_connection",
         "mcp__claude_ai_Gmail__send_message",
         "mcp__claude_ai_Gmail__forward",
         "mcp__claude_ai_Gmail__reply",
         "mcp__claude_ai_Microsoft_365__outlook_send_mail",
         "mcp__claude_ai_Microsoft_365__outlook_send_draft",
         "mcp__claude_ai_Microsoft_365__outlook_forward_mail",
         "mcp__claude_ai_Microsoft_365__teams_send_chat_message",
         "mcp__claude_ai_Microsoft_365__teams_send_channel_message"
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
         "mcp__base44__start_checkpoint",
         "mcp__base44__create_checkpoint",
         "mcp__base44__query_entities"
       ],
       "allow": [
         "mcp__base44__list_user_apps",
         "mcp__base44__list_branches",
         "mcp__base44__list_entity_schemas",
         "mcp__base44__list_connectors",
         "mcp__base44__list_directory",
         "mcp__base44__read_file",
         "mcp__base44__grep",
         "mcp__base44__base44_readme",
         "mcp__base44__get_app_status",
         "mcp__base44__get_app_preview_url"
       ]
     }
   }
   ```
   Never add `mcp__base44__*` to `allow`. `execute_api` is denied, not set to ask, because one tool name spans GET analytics through DELETE app, set secret and deploy. Do deploys, secrets, domains and connectors in the Base44 UI. If a specific read via `list_api_catalog`/`describe_api` is ever needed, approve it one call at a time.
3. **Consent screen:** choose a workspace with **no client data and no live public app with real users**. **Decline `sandbox:write`.** **Decline `apps:write` if the screen offers a choice.** Grant `apps:read` (+ `offline`, `app:mcp` as required). Add scope later by re-authenticating. Do not over-grant now, because the refresh token sits in `~/.claude/.credentials.json`, readable by any bypass-mode agent with Bash (ledger 2026-10-13 P2).
4. **Auto-mode test (2026-10-13 C4):** after connecting, ask Claude to `update_entities` on a throwaway record. If it runs without a prompt, auto mode is approving `ask` tools. Move the whole `ask` list to `deny` and write in the Base44 editor.
5. **Tool snapshot (C5):** record the tool names on first connect and diff them in `/weekly`. A new tool counts as a version bump and triggers a re-gate. New tools are unlisted, so they prompt by default.
6. **If Kenneth wants Base44 inside the JARVIS root instead:** first commit C1 (`mcp__base44`, `mcp__base44__*`, `mcp__claude_ai_Base44`, `mcp__claude_ai_Base44__*`, plus the overdue `mcp__neon`, `mcp__neon__*`, in `fleet-deny.json` and the `fleet-deny.ps1` floor) and C2 (the deny/ask above in `.claude/settings.json`).
7. **Never route a scheduled loop, goal-runner or bus dispatch to Base44.** It is interactive-only.

**Rollback:** `claude mcp remove base44 -s local` (from the folder). Then revoke the grant in Base44 account settings (location unverified for personal workspaces).

## Not checked

- Which scope gates the project write tools and `execute_api`. Only the consent screen and a live call answer this. Condition 3 assumes the worse case.
- The exact tool namespace of a claude.ai-attached Base44 connector (assumed `mcp__claude_ai_Base44__`).
- Whether `run_command` can read `.agents/.env` or reach arbitrary hosts (file tools are blocked from `.agents/`; the docs are silent on the shell).
- Base44 DPA / sub-processor list beyond the public privacy policy.
- GitHub alerts are not applicable to a remote service with no repo change.

## For Vision

None new. The root cause (MCP placement × permission mode × namespace) is the 2026-10-13 topic. This pass's connector-namespace finding is an instance of it, not a new gap.

## Next pass

1. After connect: record the tool snapshot, the granted scopes and the auto-mode test result. Run one approved `list_api_catalog` to bound `execute_api`.
2. Close the Neon fleet-deny gap independently. It is live today and needs no Base44 decision.
