# Use Codex as the JARVIS terminal

In PowerShell, open your local JARVIS checkout, then start Codex and sign in with ChatGPT.

```powershell
codex --sandbox workspace-write --ask-for-approval on-request
```

Codex reads the repository's `AGENTS.md`. Say “Resume JARVIS and read the latest handoff.” For another project, open that project's checkout and use the same launch command. Close Codex when done. This workflow needs no changes to system-wide defaults.

## The five OS consoles

The existing `torque`, `prism`, `outcry`, `anvil`, and `ballast` launchers use read-only Codex when they point to this revision of `bin/agents/fleet.py`. Each console opens its OS brief and memory. ANVIL still uses the venture wheel. The JARVIS entry on the OS wheel opens general Codex with repository write access and approval prompts.

The OS consoles use a separate Codex home and require a native `codex.exe` on PATH. Sign in once for all five from a fresh PowerShell window, then close that window to return to your usual Codex profile.

```powershell
$env:CODEX_HOME = Join-Path $HOME '.jarvis\codex-consoles'
codex.exe login
```

Keep this Codex home free of MCP registrations. The five consoles keep edits and outbound actions in draft form for now. They need verified scoped write enforcement before they can edit OS files directly. Scheduled jobs and specialist fleet seats still use their existing launchers.

## Calendar

From the JARVIS root, install the calendar server's locked dependencies and register it in your local Codex profile with writes in dry-run mode.

```powershell
npm ci --prefix .\jarvis-mcp-calendar
if ($LASTEXITCODE -ne 0) { throw "Calendar dependency installation failed" }
$node = (Get-Command node -CommandType Application | Select-Object -First 1).Source
$calendar = (Resolve-Path .\jarvis-mcp-calendar\index.mjs).Path
codex mcp add jarvis-calendar --env CALENDAR_ALLOW_WRITE=0 -- $node $calendar
codex mcp list
```

For the four ICS slots, add `env_vars = ["CAL_ICS_SCHOOL", "CAL_ICS_PERSONAL", "CAL_ICS_BUSINESS", "CAL_ICS_CALENDLY"]` under `[mcp_servers.jarvis-calendar]` in the general profile. Follow [calendar account setup](../jarvis-mcp-calendar/SETUP.md) for the private feed URLs and Google and Microsoft account authorization.

Restart Codex and ask it to call `calendar_accounts` to confirm dry-run mode and report account availability. The cloud test verified server initialization, tool discovery, and dry-run mode. Verify account access under the Windows account that owns the existing calendar configuration. Remove this registration with `codex mcp remove jarvis-calendar` when you switch back.

## Stage the other nine MCP integrations

Use [the Codex MCP template](codex-mcp.template.toml) from this branch. Copy the desired tables into the general Codex profile's `config.toml`. If a server is already registered, update its existing table to avoid duplicate definitions. Keep the calendar registration above and keep the read-only consoles' separate profile free of MCP registrations. Set each stdio server's `cwd` to your checkout path.

Install the locked Node dependencies from the JARVIS root.

```powershell
foreach ($package in @('mcp-servers', 'jarvis-mcp-calendly', 'jarvis-mcp-linkedin', 'jarvis-mcp-instagram', 'jarvis-mcp-vercel')) {
    npm ci --prefix $package
    if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed for $package" }
}
```

The template starts with all nine servers disabled. Set the named environment variables through your existing credential setup and start Codex from a session that inherits them. Enable one server at a time, restart Codex, and check tool discovery and the corresponding smoke test. For the JARVIS HTTP server, use the existing bearer token as `JARVIS_MCP_TOKEN`. For Neon, enable the entry and use `codex mcp login neon` under the Windows account that will use it.

| Server | Smoke test |
| --- | --- |
| Playwright | Open a benign public page in an isolated session and verify the blocked-origin policy with a controlled local address. |
| Stripe | Verify tool discovery and a list operation with a restricted test-mode key. |
| Calendly | Call `calendly_whoami` and confirm that the scheduling-link write tool is absent. |
| Supabase | Confirm that the `--read-only` argument is active and list the expected projects or schemas. |
| LinkedIn | Call `linkedin_whoami` and confirm that posting tools are absent. |
| Instagram | Call `instagram_whoami` and confirm that publishing tools are absent. |
| JARVIS | Start the existing local server and verify authenticated tool discovery. Review the catalog before invoking tools. |
| Vercel | Call `vercel_whoami` and confirm that promote, rollback, redeploy, and environment writes are absent. |
| Neon | List the expected projects after OAuth and leave database writes untested during this pass. |

Use the narrowest available credentials when a server also exposes write tools. The template preserves Playwright isolation and its blocked-origin list and Supabase's read-only flag. Calendly link creation, LinkedIn posting, Instagram publishing, and Vercel writes are filtered out in Codex. LinkedIn and Instagram posting flags and Vercel's write flag are pinned off. Inspect the effective tool catalog before using any migrated server.

### Windows OAuth alternatives

The Windows general profile uses the official hosted endpoints below for Stripe and Supabase. Use each table in place of its stdio entry. Run `codex mcp login stripe` and `codex mcp login supabase` from the general profile. Select a Stripe sandbox for the smoke test. Check `list_products` and `list_projects` after signing in. The Supabase URL requests read-only access.

```toml
[mcp_servers.stripe]
url = "https://mcp.stripe.com"
enabled_tools = ["get_stripe_account_info", "list_products"]

[mcp_servers.supabase]
url = "https://mcp.supabase.com/mcp?read_only=true&features=account,database,docs"
enabled_tools = ["list_projects", "list_tables", "list_extensions", "list_migrations", "search_docs"]
```

Playwright's host globs cover direct requests. Its upstream origin filter does not enforce network isolation across redirects. Keep the existing OS-level network controls where isolation is required.

## Remaining permission checks

- Complete the Windows smoke tests for each staged MCP server.
- Claude-hosted connectors need their Codex counterparts and separate account authorization. Keep email send, reply, and forward actions blocked as required by the Claude deny rules.
- Port and test the file, shell, and Vercel restrictions in `.claude/settings.json` before relying on equivalent enforcement. Check the agent dispatch guard, prompt handoff, and stop behavior separately. Instructions in `AGENTS.md` guide the agent.
- Interactive Codex setup leaves the Windows scheduled jobs on their existing launchers. Test a read-only job under its scheduled identity before migrating jobs with external effects.
