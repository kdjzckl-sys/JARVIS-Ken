---
agent: vision
query: OS-level sandboxing for agent tool execution - Windows job objects, AppContainer and restricted tokens, WSL/containers, filesystem and network allowlists, and why a prompt-level tool restriction is not a sandbox
date: 2026-11-06
mode: concept
domain: llm-security
top_finding: Every JARVIS fleet control is a tool-NAME policy evaluated inside a process that runs with Kenneth's full Windows token; on native Windows, Claude Code 2.1.319 runs every command unsandboxed, so 6 of 6 secret stores present on disk are openable by any bypass-mode dispatch and 4 secret env vars ride into every child - the only Windows primitive that removes that reach without per-file work is a separate principal (separate user SID or AppContainer), which is exactly what sandbox-runtime 0.0.81's Windows alpha does.
applies_to: [jarvis, auctus, alt-ego]
connects_to: [llm-agent-isolation-taxonomy, subagent-context-isolation, mcp-tool-poisoning, mcp-agent-evaluation]
---

# OS-level sandboxing for agent tool execution (Windows-first)

VERIFY: (1) "on native Windows Claude Code runs commands unsandboxed" holds for 2.1.319 as installed (docs read 2026-11-06, not re-tested with `/sandbox` on this box); (2) sandbox-runtime's Windows alpha can host a full `claude -p` run (Schannel limitation, OAuth token location) - nothing here executed srt; (3) whether `processmodel.dll` 10.0.26100.9444 on this box actually exports `Experimental_CreateProcessInSandbox` (file presence checked, exports not).

## Mode
concept - this is a technique Kenneth needs to reason with (what a sandbox is, which Windows primitive does what), and the payoff is in applying it to a fleet the ledger already shows is guarded only at the tool-name layer.

## Answer
A sandbox is a property of the process's security context (token, SIDs, job, network filter) that the kernel checks on every file open and every socket connect, whatever code runs. A prompt-level or harness-level tool restriction (`--disallowedTools`, a deny rule, a hook, "you may only use Read") is a policy evaluated by the same program the attacker is steering, and it is written in tool names, so it fails the moment the model reaches the same resource through a different name: `Read(**/.env)` denied but `Bash(type .env)` allowed, or a new tool shipped by an auto-updating CLI that no denylist mentions. On Windows the useful primitives are, in order of strength for this problem: a separate principal (a dedicated local user, or an AppContainer) which removes the agent from Kenneth's file ACLs entirely; a restricted or write-restricted token which narrows what the existing principal can write; a job object which bounds lifetime, process tree and memory but is not a file/network boundary by itself; and WFP (Windows Filtering Platform) egress filters keyed on the sandbox SID for the network half. WSL2 is not a boundary from the Windows host by default (interop + `/mnt/c` automount), and containers/VMs are the only option that put Claude Code's own Read/WebFetch tools, MCP servers and hooks inside the wall too.

## How it works

### Why a tool restriction is not a sandbox
- **Same principal, same reach.** Every headless `claude -p` the runner starts inherits Kenneth's primary token. Windows access checks compare that token against each object's DACL; the token is what decides, not the tool name. Claude Code's own docs say the Bash sandbox does not cover the built-in tools: "A `denyRead` entry doesn't stop the Read tool, and `allowedDomains` doesn't limit WebFetch", and hooks, local MCP servers and the status line "run with your full access" [1].
- **Escape hatches are in the policy layer too.** When a sandboxed command fails, Claude may retry with `dangerouslyDisableSandbox`; under `bypassPermissions` "the retry runs without a prompt", and any matching allow rule also approves the unsandboxed retry [1]. Strict mode (`allowUnsandboxedCommands: false`) plus `failIfUnavailable` is required to make it fail closed; the default when the sandbox cannot start is to warn and run unsandboxed [1].
- **Anthropic's own guidance:** "Always run `--dangerously-skip-permissions` sessions inside a container, a VM, or the sandbox runtime, so that file tools, MCP servers, and hooks are also inside the boundary." The sandboxed Bash tool alone "is not sufficient for fully unattended runs" [2].
- OWASP's LLM06 Excessive Agency names the same root: excessive functionality, permissions and autonomy, with "execute extensions in the user's context" and least-privilege downstream identities as the mitigations [9] (not re-fetched this run; cited from the 2025 list).

### The Windows primitives, what each one actually bounds
| Primitive | Bounds | Does NOT bound | Source |
|---|---|---|---|
| Separate local user SID | Files (no inherent rights on the caller's profile), registry HKCU, surrogate spawns (Task Scheduler/COM children still carry the sandbox SID) | Anything ACL'd to Users/Everyone; needs a write-restricted token to stop group-held write rights | [3] |
| Restricted token (`CreateRestrictedToken`) | Removes privileges, makes SIDs deny-only, adds restricting SIDs so access needs BOTH checks to pass | Read-up is not blocked by integrity alone; MS says run it on a separate desktop or it can `SendMessage` unrestricted windows | [4] |
| AppContainer | Default-deny to most resources, no network without capabilities (`internetClient` etc.), file access only to granted paths, credential isolation ("the application cannot impersonate the user"); "Read-only access is less restricted" | Files ACL'd to `ALL APPLICATION PACKAGES` (much of System32); tools that need user-profile installs | [5][6] |
| Job object | Process tree as a unit: kill all, memory/working-set caps, priority, UI limits (clipboard, desktops, ExitWindows); association cannot be broken | File and network access - a job is resource/lifecycle containment, not an ACL boundary | [7][6] |
| WFP egress filter keyed on SID | Outbound connects made under that token | DNS through `Dnscache` (NETWORK SERVICE), SMB via the kernel redirector, a thread that impersonates the anonymous token or derives its own restricted token before `socket()` | [3] |

- **The new agent-shaped API.** Windows 11 now documents `Experimental_CreateProcessInSandbox` (exported from `processmodel.dll`): one call composes AppContainer + Low integrity + job UI limits + Win32k syscall disable + Bound File System read/write path grants + a mandatory proxy URL. Example identities are literally "MyAgent_Sandbox_001". It fails closed on an unresolvable capability ("does not silently degrade the sandbox") and refuses callers already in an AppContainer. It is experimental, spec version "0.1.0", header not public [6]. Watch item, not a build target.
- **What Anthropic shipped on Windows.** `@anthropic-ai/sandbox-runtime` 0.0.81 (npm, 2026-10-20) has a Windows **alpha**: a two-hop launch (`CreateProcessWithLogonW` as a dedicated `srt-sandbox` account, then the target under a write-restricted token inside a job object), a fresh environment with only `PATH` and the proxy variables, NTFS additive ACEs for `allowWrite`/`denyRead`/`credentials.files`, and a machine-wide WFP BLOCK for the `srt-sandbox` SID except loopback to the proxy port range [3]. Its README lists four honest holes: DNS exfil via the system resolver, SMB to this machine's own server, the anonymous-token and derived-restricted-token tricks that the WFP filter does not attribute to the sandbox SID, plus no Schannel TLS under the restricted token [3]. By default install also grants the sandbox read on most of your profile "except for credential stores" on a curated list; `--skip-profile-grant` turns that off [3].
- **WSL2.** Inside WSL2, a launch of `cmd.exe`, `powershell.exe` or anything under `/mnt/c/` is handed to the Windows host over a Unix socket, so whether a sandboxed command can escape to the host "follows the sandbox's Unix-socket settings: the optional seccomp filter has to be installed to block the socket in the first place" [1]. WSL `[interop] enabled` and `[automount] enabled` both default to on [8]. A WSL distro is not a boundary from the Windows host for the same user (wsl.dev security page, scraped tier; Microsoft Learn's own security URL returned no content this run).

## How this applies to Kenneth's stack

**Measured on this box today (executed, not inferred):**
- Claude Code **2.1.319**, Windows 11 Enterprise build **26100**, native Windows. Per [1] the built-in Bash sandbox does not run here at all; `.claude/settings.json` has **no `sandbox` key**, 61 allow / 14 deny / 0 ask rules, and all 14 denies are send-verb names (Gmail/M365 send, `*send_cdp*`, `*AUCTUS_ALLOW_SEND*`).
- **34 occurrences of `--dangerously-skip-permissions` / `bypassPermissions` across 17 files in `bin/`** (Grep count), including `_runner.ps1` (5), `agent-loop.ps1` (7), `reel-nightly.ps1`, `clipping-watcher.ps1`, `wow-nightly.ps1`, `reflect*.ps1`, `eval-gate.ps1`.
- The fleet floor is `bin/lib/fleet-deny.json`: **10 tool names** (Higgsfield, Base44 x4, four Vercel write verbs), passed comma-joined to `--disallowedTools` (`_runner.ps1:572`). It is a denylist of names; it cannot cover a resource reached through `Bash`, `PowerShell` or Read.
- **Secret stores reachable by a same-user process: 6 of 6 present** (opened for read and closed, no bytes read): `%LOCALAPPDATA%\hermes\.env`, `jarvis-voice\.env`, `~\.claude\.credentials.json` (the OAuth token the whole fleet runs on), `jarvis-ui\apps\web\.env.local`, `~\.ssh` (listable), repo `.mcp.json`. `.git-credentials` and `.npmrc` absent. Every bypass dispatch is that process.
- **User-scope environment carries 4 secret-named variables** (names only, values not read): `APOLLO_IO_API_KEY`, `JARVIS_MCP_TOKEN`, `SUPABASE_ACCESS_TOKEN`, `VERCEL_TOKEN`. Every `claude -p` child and every grandchild inherits them unless the runner scrubs its child environment.
- `_runner.ps1`: **0 hits** for `JobObject`, `taskkill`, `Stop-Process`. A run is not placed in a job, so killing `claude.exe` does not take its grandchildren, and no per-run memory cap exists (inference from Windows job semantics [7]; the box is at 92% commit today).
- WSL **Ubuntu, version 2**, installed and stopped. `/etc/wsl.conf` not read (would have started the VM under memory pressure) - interop/automount state **could not check**.
- `C:\Windows\System32\processmodel.dll` present, 10.0.26100.9444; exports not checked. `srt-sandbox` account: absent (srt not installed).

**The ledger already shows this class, five times, at the name layer:**
- 2026-06-27 reel factory P0: `claude -p --dangerously-skip-permissions`, full tools, inherits user-env secrets, reads web-influenced `state.md`. The proposed fix (`--allowedTools "Read"`, scrub env) is the right shape and still only half a boundary: Read alone reaches all 6 stores above.
- 2026-10-13 P1/P2: every headless run starts at the repo root under bypass with no `--strict-mcp-config`; Neon's destructive tools exposed; `reflect*.ps1` passes no `--disallowedTools` at all.
- 2026-10-15 P1 (Friday warm lane): "all built-in tools denied" was false because a name-denylist met an auto-updating CLI inventory (Workflow, ToolSearch, ScheduleWakeup, RemoteTrigger, CronCreate...). Fixed with `--tools ""` - an allowlist, which is the right direction.
- 2026-10-21 P1 (remote floor): Read + unscoped WebFetch is a write channel for `.env`. Fixed-staged with `--tools Read,Grep,Glob,WebSearch --strict-mcp-config`; the ledger itself notes "Pre-existing half (inbox loop bypassPermissions + Bash) still open".
- 2026-10-19 P1: the vercel-write-gate hook fails open and is "editable by a bypass agent" - a guard that lives in a file the guarded process can write is policy, not a wall.

**What to do, ranked by value per hour:**
1. **Allowlist, never denylist, on every untrusted-input lane (hours, no install).** The 10-15 and 10-21 fixes are the pattern: `--tools <explicit list>` + `--strict-mcp-config` for reel-nightly, clipping-watcher, the inbox loop, and anything that reads web, email or bus text. This is still harness policy, but an allowlist fails closed when the CLI adds a tool; a denylist fails open.
2. **Scrub the child environment in `_runner.ps1` and `agent-loop.ps1` (hours).** Build the child `ProcessStartInfo` from an allowlisted env (PATH, SystemRoot, TEMP, USERPROFILE, APPDATA, LOCALAPPDATA, plus the one key the run needs) instead of inheriting. This is OS-level for the env half: a secret not in the process block cannot be echoed. It does nothing for the 6 files.
3. **Wrap every run in a job object with `KILL_ON_JOB_CLOSE` and a job memory cap (half a day).** Not a security boundary; it is the lifecycle half (no orphaned grandchildren after a timeout) and a hard RAM ceiling per agent, which directly addresses the commit pressure the seat keeper fights.
4. **Pilot sandbox-runtime's Windows alpha on ONE lane - reel-nightly, the open P0 - with `--skip-profile-grant` (1-2 days, Ultron-gated first per CLAUDE.md sec 6).** It is the only on-box option that moves the run off Kenneth's SID, which is what closes the 6/6. Costs and unknowns to settle before it touches a schedule: a one-time UAC install that adds a machine-wide WFP filter set and a local account; `claude` installed per-user may be unreadable to `srt-sandbox` without the profile grant; the OAuth credential has to reach the sandboxed process somehow (which re-creates a secret inside the boundary - prefer a scoped API key for that lane); DNS exfil stays open by design [3]. Pin the version (0.0.81) - alpha.
5. **Untrusted repos and client code (Auctus deliverables someone else wrote): a VM or dev container, not WSL.** If WSL is used, set `[interop] enabled=false` and `[automount] enabled=false`, install the seccomp filter, and run the built-in sandbox with `allowUnsandboxedCommands: false` + `failIfUnavailable: true` [1][8].
6. **Alt. Ego:** no agent-exec surface in the product today; the relevance is the build fleet (stark/ultron dispatches) holding Neon and Vercel credentials through the same inherited env and `.env.local`.

## How this connects to the wiki
- Strengthens: `[[llm-agent-isolation-taxonomy]]` - adds the Windows OS row (separate SID / AppContainer / restricted token / job / WFP) under the taxonomy's process-isolation tier, with measured reach on this box.
- Strengthens: `[[mcp-tool-poisoning]]` - a poisoned tool description steers the model; only an OS boundary bounds what the steered model can then touch.
- Contrasts: `[[subagent-context-isolation]]` - context isolation (separate prompt windows) is not process isolation; two subagents with separate contexts still share one token.
- Builds on: the 2026-07-11 Vision brief `2026-07-11-lethal-trifecta-account-scoped-mcp-isolation.md` - the trifecta's "untrusted input + private data + exfil channel" maps onto: web text, the 6 stores, and WebFetch/DNS.
- New page worth writing: `[[policy-vs-capability-boundary]]` - "a control the guarded process can edit, bypass by another name, or retry around is policy"; four ledger instances already.
- New page worth writing: `[[windows-sandbox-primitives]]` - the table above as a reference page.

## Where we're uncertain
- Native-Windows "unsandboxed" is from the docs read today [1][2]; not re-tested with `/sandbox` on 2.1.319 here.
- srt Windows is **alpha** (0.0.81). Whether a full `claude` process runs under it (Bun runtime TLS vs Schannel, per-user install path, OAuth token placement) is unverified - nothing executed srt on this box.
- The AppContainer "dual check blocks profile reads" reasoning is from the ACL model in [4][5] (inference); not demonstrated with a launched AppContainer process this run.
- Low integrity blocks write-up but not read-up by default (Mandatory Integrity Control `NO_WRITE_UP`) - from prior knowledge, not re-fetched this run (needs primary source re-read).
- The job-object orphan claim for `_runner.ps1` rests on a 0-hit grep plus documented job semantics; no timeout-kill was executed to watch for surviving grandchildren.
- `Experimental_CreateProcessInSandbox` export on this box's `processmodel.dll` not verified; API is experimental and may change.
- OWASP LLM06 cited from the 2025 list, not re-fetched.

## If Kenneth wants to push further
- A measured pilot: run reel-nightly once under srt-win with `--skip-profile-grant`, then re-run this brief's 6-store open test and the env-name count from INSIDE the sandbox, and report N-of-6 reachable (target 0) plus a DNS-exfil probe (expected open).
- Agent-runtime data at rest (next in queue, Ultron P2) is the write-side twin of this: where `claude -p` persists transcripts outside the cwd, which a sandbox's `allowWrite` must either include or the run cannot finish.

## Sources

Accessed 2026-11-06. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Claude Code docs - Sandboxing.** https://code.claude.com/docs/en/sandboxing - native Windows runs unsandboxed; built-in tools, hooks and MCP outside the Bash sandbox; `dangerouslyDisableSandbox` retry runs unprompted under bypassPermissions; `failIfUnavailable`, `allowUnsandboxedCommands`, `credentials`; WSL2 Unix-socket escape note. Tier: primary.
2. **Claude Code docs - Sandbox environments.** https://code.claude.com/docs/en/sandbox-environments - "Always run --dangerously-skip-permissions sessions inside a container, a VM, or the sandbox runtime"; Bash sandbox alone not sufficient for unattended runs; native Windows -> container/VM or WSL2. Tier: primary.
3. **anthropics/sandbox-runtime README (main) + npm registry 0.0.81, 2026-10-20.** https://github.com/anthropics/sandbox-runtime - Windows alpha: `srt-sandbox` account, `CreateProcessWithLogonW` two-hop, write-restricted token, job object, NTFS ACEs, WFP SID fence, profile grant, and the Known limitations list (DNS, SMB, anonymous token, derived token, Schannel). Tier: primary (source repo).
4. **Microsoft Learn - Restricted Tokens.** https://learn.microsoft.com/en-us/windows/win32/secauthz/restricted-tokens - deny-only SIDs, restricting SIDs and the two access checks; run on a separate desktop. Tier: primary.
5. **Microsoft Learn - AppContainer isolation.** https://learn.microsoft.com/en-us/windows/win32/secauthz/appcontainer-isolation - credential, device, file, network, process, window isolation; read-only access less restricted. Tier: primary.
6. **Microsoft Learn - Create Process in Sandbox (Experimental_CreateProcessInSandbox).** https://learn.microsoft.com/en-us/windows/win32/secauthz/createprocessinsandbox - composable AppContainer + BFS paths + proxy policy + job UI limits; fail-closed on unresolvable capability; experimental, processmodel.dll. Tier: primary.
7. **Microsoft Learn - Job Objects.** https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects - processes managed as a unit, limits, terminate-all, association cannot be broken, nesting. Tier: primary.
8. **Microsoft Learn - Advanced settings configuration in WSL (wsl.conf).** https://learn.microsoft.com/windows/wsl/wsl-config - `[interop] enabled`, `appendWindowsPath`, `[automount] enabled`, defaults on. Tier: primary (read via search extract, not full page).
9. **OWASP Top 10 for LLM Applications 2025 - LLM06 Excessive Agency.** https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ - excessive functionality/permissions/autonomy; least privilege. Tier: primary (not re-fetched this run).
10. **wsl.dev - Security.** https://wsl.dev/security/ - WSL is not a sandbox for untrusted code; a distro is not a boundary from the host for the same user. Tier: scraped (ownership not verified; Microsoft Learn's /wsl/security URL returned no content).
11. **Security ledger** `areas/learning/security-ledger.md` entries 2026-06-27, 2026-10-13 (x3), 2026-10-15, 2026-10-19, 2026-10-21. Tier: primary (Kenneth's own audit record).

Save to: JARVIS/wiki/raw/agents/vision/2026-11-06-os-sandboxing-agent-tool-execution-windows.md - ready to /ingest after save.
