---
agent: vision
query: Where a guardrail is enforced versus where an agent can run - a fence wired into one launcher does not cover the others; inventory every process that can act as you and put the control at the layer they all share (OS principal, settings deny, file ACL)
date: 2026-11-20
mode: concept
domain: llm-security
top_finding: "On this box a guard covers only the processes that load the layer it lives in, and the layers nest - argv flag (1 launcher) < project .claude/settings.json (EXECUTED on Claude Code 2.1.330 - loads only when cwd is exactly the repo root; one directory down a project allow rule was DENIED and no project hook fired) < user settings (agent-writable) < managed settings at C:/Program Files/ClaudeCode/ (every Claude process, any cwd, any flag; ABSENT today; that the agent cannot write there is EXECUTED - Medium-IL write DENIED - but that it would bind all launchers is docs-stated, UNVERIFIED on the box) < the OS principal (every process, Claude or not). guard.ps1 is wired into 1 of 11 bypassPermissions launchers (static read); 74 of 74 JARVIS scheduled tasks run as the same lionelke/Limited principal, so today only the last layer is shared and it grants everything."
applies_to: [jarvis]
connects_to: [ambient-authority-vs-capability-scoping, fail-open-guard-hooks-onfailure, os-sandboxing-agent-tool-execution-windows, threat-modeling-dfd-stride-attack-trees, agent-runtime-data-at-rest-ephemeral-runs]
---

# Where a guardrail is enforced versus where an agent can run

VERIFY: (1) that a `managed-settings.json` placed in `C:/Program Files/ClaudeCode/` binds `_runner.ps1`, `_autoresearch.ps1` (neutral cwd) and a `--setting-sources user` child alike - docs-stated, not executed, because deploying it needs one elevated write that is Kenneth's call; (2) that no unattended Medium-IL process can reach High IL on this box - the account is a local admin under UAC, and Microsoft does not treat UAC as a security boundary; (3) the 1-of-11 guard count, which is a static read of launcher argv, not a run of each launcher.

## Mode
concept - the topic is a design principle (complete mediation applied to an agent fleet), so the brief explains the principle, then measures it on the real box: which layer each guard lives in, which processes load that layer, and one executed probe of the layer boundary that matters most.

## Answer
A guardrail protects exactly the set of processes that pass through the layer it is installed in. "Wired into `agent-loop.ps1 --settings`" means "covers agent-loop runs" - not the 29 `_runner.ps1` scheduled tasks, not `claude -p` started by any other script, not an interactive session in a subfolder, and not Hermes or the voice orchestrator, which are not Claude Code at all. The fix is not to wire the same flag into launcher number 12; it is to move the control down to a layer every actor must cross and none of them can edit. On this box the candidates, in order of coverage, are: managed settings (every Claude Code process on the machine, above `--settings` in precedence, in a directory a non-elevated process cannot write), then a separate Windows user for unattended agents with file ACLs on the gate files (every process of any kind). Today the managed layer is empty and every unattended task runs as Kenneth, so the only layer all actors share is the one that grants everything.

## How it works

**The principle: a reference monitor has to be always invoked and tamperproof.** Anderson's 1972 reference-monitor concept requires the mediation mechanism to be (a) invoked on every access, (b) tamperproof, (c) small enough to verify [8]. Saltzer and Schroeder named (a) "complete mediation": every access to every object is checked [9]. A guard in one launcher fails (a) for every other launcher. A guard script in the repo fails (b) when the guarded agent can write the repo - which is exactly Ultron's RG5-P1-1 today: `cp -r payload/. bin/loops/` replaces `guard.ps1` without naming it [10]. A pile of per-launcher argv flags fails (c): nobody can verify coverage without re-inventorying every script, as RG5 had to (its own words: "covers two launchers out of at least nine") [10].

**The method: enumerate principals and entry points before placing a control.** The question is not "which program is the agent" but "which processes can produce the effect I am fencing (a send, a write to the gate, a credential read)". Each one is an entry point into the same object; the control belongs at the narrowest layer they all cross. This is the data-flow-diagram step of threat modeling applied to your own fleet [see wiki: threat-modeling brief 2026-11-07].

**Claude Code's own layer stack** (docs, Claude Code 2.1.330, accessed 2026-11-20):
- Precedence, highest first: managed settings, command line (`--settings`), project local, shared project, user [1]. "Nothing in your own settings files or `--settings` overrides a managed" value [1].
- Project settings are cwd-keyed: "Hooks and other `.claude/settings.json` keys load from the current working directory's `.claude/` folder with no parent-directory fallback" [2]. `--setting-sources` lets a caller pick which of `user`, `project`, `local` load - managed is not on that list [3], and the settings page says managed settings "apply wherever Claude Code runs on this machine" [1].
- Windows managed delivery: `C:\Program Files\ClaudeCode\managed-settings.json` (plus `managed-settings.d/` and `managed-mcp.json`), or an HKLM `Settings` value under `SOFTWARE\Policies\ClaudeCode`. The HKCU value "is user-writable and isn't" an admin source, and is used only when no admin document is present [4].
- Deny rules "block in every mode, including `bypassPermissions`" [5]; a PreToolUse hook's "allow" does not override a deny or ask rule [2]. Hooks from managed policy run alongside user/project hooks unless `allowManagedHooksOnly` is set [6].
- `permissions.disableBypassPermissionsMode: "disable"` blocks bypass mode from any settings file, and is "most useful in managed settings" [2].

**Why a Program Files ACL is strong but not a boundary on this account.** A non-elevated process runs at Medium integrity with the Administrators SID marked deny-only, so it cannot write `C:\Program Files` [executed below]. But Kenneth's account is a local admin, and Microsoft treats admin-to-kernel and same-desktop UAC elevation as outside its security-boundary servicing; Microsoft declined to service CVE-2024-6769 as a UAC bypass on exactly that ground (it "requires membership in the Administrator group") [11][12][13]. A different logon session, a different user, is a boundary [12]. So managed settings close the always-invoked and tamperproof gaps against an agent that does not hunt for a UAC bypass; only a separate standard user closes them against one that does (inference, based on [11][12][13]).

## How this applies to Kenneth's stack

**This lands on JARVIS's unattended fleet - the surface Ultron flagged P1 on 2026-11-18 (RG4-P1-1) and restated today as RG5-P1-1 [10].**

### 1. Executed probe: the project layer vanishes one directory down

Entry point: `claude` 2.1.330, `-p --model claude-haiku-5-5 --permission-mode dontAsk --no-session-persistence --output-format json`, no `--allowedTools`, child env with `CLAUDECODE`/`CLAUDE_PROJECT_DIR` unset. Prompt: run `curl -s http://localhost:8501/vision-probe`, which is permitted only by the project allow rule `Bash(curl -s http://localhost:8501*)`.

| cwd | result | permission_denials | UserPromptSubmit hook (handoff pulse text) | Stop hook (auto-commit.log) |
|---|---|---|---|---|
| `JARVIS/` (repo root) | RAN | 0 | fired (pulse text in reply) | fired (19:45:36 commit) |
| `JARVIS/bin/` | DENIED | 1 (the curl call) | absent | no new entry |

So from `bin/` the child loaded none of `.claude/settings.json`: not its 61 allow rules, and by the same file, not its 24 deny rules (the Gmail/Outlook send denies, `*ST_AUTO*`, `confirmed-claims.json` Write/Edit) and not its six hooks (compass-protect, escape-guard, the Agent guard, the Vercel write gate with `onFailure: block`, the handoff pulse, auto-commit). The probe tested the allow direction; deny loss follows because both live in the same file that did not load (inference, one step). Cost of 4 haiku runs: about $0.065.

What the probe did not establish, stated separately (les-00034): (a) the first pair used `git status`, which ran from both directories because Claude Code auto-approves a built-in set of read-only commands [2] - discarded as confounded; (b) the very first attempt never ran, because this session's own project deny `Bash(*ST_AUTO*)` matched the canary string in my command text - which is also a live demonstration that a text deny binds whoever has the text, not whoever has the intent (tomorrow's queued topic); (c) no managed-settings file was created, so the managed row below is docs-stated.

### 2. The layer map, measured

| layer | what loads it | JARVIS today | who it covers |
|---|---|---|---|
| argv `--disallowedTools` fleet-deny | each launcher that passes it | 11 of 11 bypass launchers pass it (static read) | only that launcher's child |
| argv `--settings` guard.ps1 | each launcher that passes it | 1 of 11 bypass launchers (`agent-loop.ps1`); plus non-bypass `spawn.py`, `subagent_client.py` (bus) | only that launcher's child; script is repo-writable (RG5-P1-1) |
| argv `--settings` walls | `route.py` seats | 5 walls files, 62-68 denies each, 0 hooks, bypass not disabled | OS seats opened by route.py |
| project `.claude/settings.json` | cwd == repo root exactly (executed) | 24 deny, 61 allow, 6 hooks | `_runner.ps1` (Push-Location $RepoRoot), reel/wow-nightly, clipping-watcher, route.py seats. NOT `_autoresearch.ps1`/`_score.ps1` (neutral cwd), NOT `agent-loop.ps1` loops on other repos (Set-Location $ProjectDir), NOT any session started in a subfolder, NOT a child launched with `--setting-sources user` |
| user `~/.claude/settings.json` | every Claude process as lionelke | 1 allow (`Bash(taskkill:*)`), 0 deny | everyone - but the agent can edit it, so it fails tamperproof |
| managed `C:/Program Files/ClaudeCode/` | every Claude process on the machine | ABSENT (no directory, no HKLM or HKCU policy key) | would be every Claude launcher; not Hermes, voice, python |
| OS principal + file ACL | every process | 74 of 74 enabled JARVIS scheduled tasks run as `lionelke`, RunLevel Limited | everything, Claude or not - and today it allows everything |

Scheduled-task weight (Get-ScheduledTask, enabled only): 29 tasks call `_runner.ps1` (bypass, fleet-deny, project layer, no guard), 11 call `_autoresearch.ps1` (its scoring call runs bypass at a neutral cwd: fleet-deny plus a Bash/PowerShell/Write/Edit/NotebookEdit deny, no project layer, no guard), 1 `clipping-watcher.ps1`, 1 reflect, 1 goal-runner (its downstream launcher not traced). Static-read launchers whose cwd I did not confirm: `reflect.ps1`, `reflect-gt.ps1`, `reflect-gt-decisions.ps1`, `eval-gate.ps1`.

Non-Claude actors that act as Kenneth and load none of the Claude layers: the voice orchestrator's `shell` action (`config.yaml` `shell.enabled: true`, voice-channel-only, confirm-before-run, allowlist - `orchestrator.py:1269-1307`), and Hermes (`%LOCALAPPDATA%/hermes/config.yaml:159-160`, `terminal.backend: "local"`, 16 profiles; which profiles enable the terminal toolset was not checked). Any agent with Bash can also start one of these, or plain `python`, and leave every Claude layer behind.

### 3. What to do, in order

1. **Put the fleet floor in managed settings (S, needs one elevated write by Kenneth).** Create `C:/Program Files/ClaudeCode/managed-settings.json` with the deny floor that must hold for every Claude process, interactive included: the `fleet-deny.json` entries, the send denies now in project settings, and Write/Edit denies on the gate files (`bin/loops/guard.ps1`, `bin/agents/_runner.ps1`, `spawn.py`, `fleet.py`, `subagent_client.py`, `os/career/outreach/confirmed-claims.json`). This binds the 29 `_runner` tasks, the 11 neutral-cwd scoring calls, subfolder sessions and `--setting-sources` children in one place, and the file cannot be edited from Medium IL (executed: write DENIED). Then re-run the probe above with a deny canary from both directories and from `--setting-sources user` to turn VERIFY (1) into a measurement.
2. **Move guard.ps1 out of the tree (S).** Copy it to `C:/Program Files/ClaudeCode/hooks/guard.ps1` and point every launcher's `--settings` hook at that path, with `onFailure: "block"` (per the 10-26 fail-open brief). That closes RG5-P1-1's swap (`cp -r` into `bin/loops/` no longer replaces the file the hook runs) without waiting for wider coverage. Keep the guard per-launcher rather than managed for now: it is loop-scoped by design and would also fence Kenneth's interactive sessions.
3. **Phase out bypass, then forbid it (M).** `spawn.py` already shows the pattern: `dontAsk` plus an allowlist. Move the 11 bypass launchers to it, then set `permissions.disableBypassPermissionsMode: "disable"` in managed settings so a new script cannot opt back in.
4. **Separate principal for unattended agents (M, the actual boundary).** A standard non-admin local user (`jarvis-fleet`) that the 74 tasks run as, with ACLs that give it write on its working dirs and read-only on gate files, secret stores denied. This is the only row in the table that covers Hermes, voice-launched shells and plain python, and the only one that survives a UAC bypass. It is the "M: separate Windows principal" fix already in the RG4 ledger entry and the 11-06 sandboxing brief; this brief's contribution is the count of what it covers that nothing else does.

## How this connects to the wiki
- Strengthens: `[[ambient-authority-vs-capability-scoping]]` - the shared principal is ambient authority at the OS level; every launcher inherits all of Kenneth's rights.
- Strengthens: `[[fail-open-guard-hooks-onfailure]]` - a guard that never loads is the purest fail-open: no error, no log, the run just proceeds.
- Strengthens: `[[os-sandboxing-agent-tool-execution-windows]]` - that brief counted 34 bypass flags across 17 files; this one maps which guard layer each launcher actually loads, and adds the measured cwd boundary.
- Strengthens: `[[threat-modeling-dfd-stride-attack-trees]]` - "list every process that can reach the object" is the DFD step; RG4 missed `_runner.ps1` for lack of it.
- New page worth writing: `[[complete-mediation]]` - Anderson's three reference-monitor properties as a checklist for any JARVIS guard (always invoked? tamperproof? verifiable?).
- New page worth writing: `[[claude-code-settings-layers]]` - the precedence stack, cwd-keyed project loading, managed paths on Windows, which keys hold under bypass.

## Where we're uncertain
- The managed row is docs-stated for Claude Code 2.1.330 (accessed 2026-11-20) and not executed. Settings semantics have shifted between releases (the docs now mention mods that can approve calls a hook blocked when no managed settings exist [2]), so re-probe after deploy and after major CLI updates.
- The probe exercised the allow direction and two hook events. That deny rules and PreToolUse hooks vanish too is an inference from them sharing the same unloaded file, not a separate run.
- The UAC conclusion rests on Microsoft's servicing position as reported in [11][12][13]; the MSRC criteria page itself returned an Akamai "Access Denied" to curl, so it was read via search results, not directly. Whether a scheduled unattended agent here can actually reach High IL was not tested and should not be.
- Launcher counts are a static read of argv-building code (comment lines excluded). A launcher that builds its argv indirectly, or a new script added after today, is not in the count, which is the point of moving the control down a layer.
- Hermes terminal-toolset enablement per profile and Codex (Astra lab, outside the repo) were not inventoried.

## If Kenneth wants to push further
- Next queued topic (already in the queue, Ultron 2026-11-20 P1): why command-text denylists fail against a same-user agent - which is why step 1 still is not a boundary on its own; probe 1(b) above is a first data point.
- A one-page runbook for step 4: create the `jarvis-fleet` user, re-register the 74 tasks under it, ACL the gate files, and a canary suite that proves each of the table's rows from that principal.

## Sources

Accessed 2026-11-20. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Claude Code docs - Settings files and precedence.** https://code.claude.com/docs/en/settings.md - precedence stack; `--settings` sits below managed; managed applies wherever Claude Code runs on the machine. Tier: primary.
2. **Claude Code docs - Permissions.** https://code.claude.com/docs/en/permissions.md - project `.claude/settings.json` loads from cwd with no parent fallback; read-only commands auto-approved; hook allow does not override deny; `disableBypassPermissionsMode`; `blockWritesOutsideWorkingDirectories` does not limit shell or MCP. Tier: primary.
3. **Claude Code docs - CLI reference.** https://code.claude.com/docs/en/cli-reference.md - `--setting-sources` accepts `user`, `project`, `local`. Tier: primary.
4. **Claude Code docs - Managed settings.** https://code.claude.com/docs/en/managed-settings.md - Windows file path `C:\Program Files\ClaudeCode\`, HKLM `SOFTWARE\Policies\ClaudeCode`, HKCU is user-writable and not an admin source. Tier: primary.
5. **Claude Code docs - Permission modes.** https://code.claude.com/docs/en/permission-modes.md - deny rules block in every mode including bypassPermissions. Tier: primary.
6. **Claude Code docs - Hooks.** https://code.claude.com/docs/en/hooks.md - hook locations incl. managed policy; `allowManagedHooksOnly`; hooks run inside subagents. Tier: primary.
7. **Claude Code docs - Settings reference.** https://code.claude.com/docs/en/settings-reference.md - `allowManagedPermissionRulesOnly`, `denyInsteadOfPrompting`, `disableBypassPermissionsMode` scopes. Tier: primary.
8. **Anderson, J. P. - Computer Security Technology Planning Study (ESD-TR-73-51), 1972.** - reference monitor: always invoked, tamperproof, verifiable. Not re-read this session. Tier: primary.
9. **Saltzer, J. and Schroeder, M. - The Protection of Information in Computer Systems, Proc. IEEE 63(9), 1975.** - complete mediation, least privilege. Not re-read this session. Tier: primary.
10. **Ultron - st-autosend regate 5 audit, 2026-11-20.** `os/forge/audits/2026-11-20-st-autosend-regate5.md` (RG5-P1-1, supersedes RG4-P1-1 in `areas/learning/security-ledger.md`). Tier: primary (own audit).
11. **Microsoft Security Servicing Criteria for Windows.** https://www.microsoft.com/en-us/msrc/windows-security-servicing-criteria - administrator-to-kernel is not a serviced boundary; UAC is a feature, not a boundary. Page refused curl; read via search snippets. Tier: primary (indirect read).
12. **Russinovich, M. - PsExec, User Account Control and Security Boundaries (Microsoft blog archive).** https://learn.microsoft.com/fr-fr/archive/blogs/markrussinovich/psexec-user-account-control-and-security-boundaries - UAC elevations do not define new security boundaries; a different session/user does. Tier: trade.
13. **Dark Reading - exploit chain / Windows UAC bypass (CVE-2024-6769).** https://www.darkreading.com/vulnerabilities-threats/exploit-chain-windows-uac-bypass - Microsoft declined to service a UAC bypass because it needs Administrators membership. Tier: trade.
14. **Google Project Zero - Windows Administrator Protection, 2026-02.** https://projectzero.google/2026/02/windows-administrator-protection.html - the newer attempt at a UAC boundary, bypassed pre-release. Orientation only, not read in full. Tier: trade.
15. **On-box evidence (executed 2026-11-20 19:44-19:46 ET):** `claude --version` 2.1.330; 4 probe runs (section 1); `Get-ScheduledTask` 74 enabled JARVIS tasks, all `lionelke`/Limited; `whoami /groups` Medium Mandatory Level, Administrators deny-only, `EnableLUA=1`; write to `C:\Program Files\` DENIED; `Test-Path` HKLM/HKCU `SOFTWARE\Policies\ClaudeCode` both False. Static reads: `bin/agents/_runner.ps1:525-572`, `bin/agents/spawn.py:93-194`, `bin/loops/agent-loop.ps1:34-101`, `bin/lib/neutral-cwd.ps1:1-21`, `bin/agents/route.py:112-123`, `.claude/settings.json`, `os/*/walls.settings.json`. Tier: primary (own measurement).

Save to: JARVIS/wiki/raw/agents/vision/2026-11-20-guardrail-enforcement-layer-shared-chokepoint.md - ready to /ingest after save.
