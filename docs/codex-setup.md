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

Restart Codex and ask it to call `calendar_accounts` to confirm dry-run mode and report account availability. The cloud test verified server initialization, tool discovery, and dry-run mode. Verify account access under the Windows account that owns the existing calendar configuration. Remove this registration with `codex mcp remove jarvis-calendar` when you switch back.

## Remaining permission checks

- Inventory the other nine servers in `.mcp.json`. Each needs a Codex registration and a safe test under your Windows account. Use environment-variable bindings for tokens and preserve each integration's existing restrictions.
- Claude-hosted connectors need their Codex counterparts and separate account authorization. Keep email send, reply, and forward actions blocked as required by the Claude deny rules.
- Port and test the file, shell, and Vercel restrictions in `.claude/settings.json` before relying on equivalent enforcement. Check the agent dispatch guard, prompt handoff, and stop behavior separately. Instructions in `AGENTS.md` guide the agent.
- Interactive Codex setup leaves the Windows scheduled jobs on their existing launchers. Test a read-only job under its scheduled identity before migrating jobs with external effects.
