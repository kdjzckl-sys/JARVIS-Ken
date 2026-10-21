---
agent: vision
query: Ambient authority versus capability scoping in an agent fleet — why an env-var "allow write" flag is not a security boundary when the credential sits in the same user environment as a Bash-capable agent, and what per-process credential scoping looks like on a single-user Windows box
date: 2026-10-21
mode: concept
domain: llm-security
top_finding: A flag and a credential readable by the same process are one trust domain — the boundary is wherever the OS or a remote server enforces scope against you, so fix the credential's reach (scope, expiry, owning principal), not the code that promises to check a flag
applies_to: [jarvis]
connects_to: [jarvis, ambient-authority]
---

# Ambient authority vs capability scoping in an agent fleet

## Mode
concept — this is a security-architecture idea Kenneth needs for retention and reuse, originating from a real Ultron P1 on the JARVIS surface (2026-10-19 mcp/vercel audit), so the application section is concrete, not hypothetical.

## Answer

**Ambient authority** is authority a program exercises just by running — it never has to name or present the permission, because the permission is lying in its environment: user-level env vars, HKCU registry, files in the user profile, a logged-in browser profile. **Capability scoping** is the opposite discipline: authority travels only as an explicit, unforgeable token handed to the specific process that needs it, bundled with the designation of what it may touch [1][2]. An env-var "allow write" flag is not a boundary because the flag and the credential it supposedly guards sit in the same trust domain: any Bash-capable agent that can read the flag can also read the token and call the vendor API directly, skipping the code that checks the flag. The check is advice; the token is the authority. On a single-user Windows box, real per-process scoping means the credential lives under a *different Windows principal* (separate account + DPAPI + ACLs, job launched via Task Scheduler as that principal) or is scoped/expired server-side by the vendor — the two places where enforcement doesn't depend on code the agent can route around.

## How it works

**The theory, from the primary sources.** Hardy's 1988 confused-deputy story: a compiler with its own privileges wrote a debug file wherever the caller named, letting an unprivileged user overwrite the billing file — a less-privileged party supplies the *designation*, the deputy supplies the *authority*, and the two were never bound together [2]. Miller/Yee/Shapiro (SRL2003-02) generalize: in identity-based (ACL) systems every process a user runs wields the user's full authority ambiently, and they show capability systems fix this by making the permission and the designation the same unforgeable reference [1]. The agent-fleet translation is exact: a Bash-capable agent processing untrusted web text is the deputy; injected content supplies the designation ("set this env var", "curl this endpoint"); the ambient token in HKCU supplies the authority. Nothing in that chain ever checks that the *request's origin* was entitled to the authority being spent.

**Why the env-var flag fails, mechanically.** Three separable facts compose into the bypass:

1. `setx` writes user variables to `HKCU\Environment`, and every process subsequently started in that user's session inherits them — a child process gets a copy of its parent's environment block by default (`CreateProcess` with `lpEnvironment = NULL`) [6][7][8]. So "arm the write flag" is not a per-run decision; it arms *every* process the user ever starts, including all 32 bypass-mode scheduled agents in this repo.
2. The flag check lives in code inside the same trust domain (the MCP server's `index.mjs`, a hook script in `.claude/`). An agent with Bash doesn't need the MCP tool: `curl -H "Authorization: Bearer $VERCEL_TOKEN" https://api.vercel.com/...` spends the same authority with zero flag consulted. Tool-name deny rules constrain the *name*, not the *authority* — the ledger already states the law: "tool-name deny rules are not the boundary, the grant scope is" (2026-10-13 credentials.json entry).
3. The guard itself is same-domain state: a hook without `onFailure: "block"` fails open on crash/timeout, and the hook file is editable by the agents it polices (2026-10-19 N-1). A control that the constrained party can edit or crash is a convention, not a control. This is the same inverted shape as `ratified_by_kenneth: false` before the digest check existed — a document with the costume of a control.

**What a real boundary is.** A boundary is enforced by a layer the constrained process cannot edit, crash, or route around: the OS kernel (ACLs, tokens, separate principals) or a remote server (token scope, expiry, audience). The practical ladder on a single-user Windows box, cheapest first:

- **Scope and expire the credential server-side.** Shortest-lived, narrowest-scope token the vendor offers; if the vendor can't scope below "whole team" (Vercel offers no per-project token — per the 2026-10-19 Ultron brief, unverified against Vercel docs), move the blast radius instead: put the sensitive project in its own team so the token's maximal reach is acceptable. This is capability thinking applied upstream: shrink what the token *designates*.
- **A second Windows principal owns the privileged lane.** Create a dedicated local account; the credential lives in that account's profile. DPAPI (`CryptProtectData` without `LOCAL_MACHINE`) derives its keys from the owning user's logon credentials, so processes under Kenneth's everyday account cannot decrypt it [3]; NTFS ACLs on the directory add the coarse layer. The privileged job runs as a Task Scheduler task registered with that principal (`New-ScheduledTaskPrincipal -UserId <acct> -LogonType Password`; the password is supplied at registration, never stored in the task XML; S4U stores no password at all but loses network-credential and EFS access) [4][5]. Now the *only* path to the authority is the task's own code path — the fleet can read the flag all day and it buys nothing. This is exactly the ledger's R-1 fix (separate Windows user owns the send-only Chrome profile, DPAPI-bound cookies, runner scheduled as that user).
- **Per-process injection, honestly labelled.** A launcher reads the secret from a protected store at spawn and passes it in the child's own environment block (`CreateProcess` `lpEnvironment`) instead of `setx` [6]. This stops *inheritance by everything* — a real improvement — but it is not a same-user boundary: any process under the same account can still read another's memory or the store the launcher reads. Use it to narrow accident surface, never to claim isolation.
- **Restricted tokens / AppContainer / job objects** — the OS-sandboxing tier. Deliberately not expanded here: it's its own queued Vision topic ("OS-level sandboxing for agent tool execution") and deserves the full pass.

**The audit heuristic.** Count who can *reach* the credential, not who is *supposed* to use it. If the set of processes that can read it exceeds the set that should spend it, you have ambient authority, and every flag, hook, and deny rule downstream of that fact is advisory. Corollary for review: when a fix adds a check, ask "who enforces this against whom?" — if the answer is "the same user's code against the same user's code," the finding isn't closed, it's documented.

## How this applies to Kenneth's stack

This topic *is* the open P1 cluster on the jarvis surface — four live instances of one class:

- **HKCU `VERCEL_TOKEN` (2026-10-19, open P1).** A non-expiring team-owner `vcp_` token inherited by every process, including 32 bypass-mode scheduled agents at repo root. The MCP write flag, the `VERCEL_WRITE_PROJECTS` allowlist, and the vercel-write-gate hook are all same-trust-domain checks — useful against *accidents*, nothing against a prompt-injected Bash agent that curls the API. The ledger's fix list is the capability ladder above in order: token off HKCU, auctus-portal into its own Vercel team, 90-day expiry, and only then the hook hardening (`onFailure: "block"`, exec-form interpreter) as the accident layer.
- **`~/.claude/.credentials.json` (2026-10-13, open P2).** OAuth refresh tokens (neon, vercel; base44 next with `offline` scope on a public client — refresh token alone mints access) in a plain user-profile file. Same law: minimum-scope grants now; the named real fix, per-agent credential isolation, is the second-principal pattern.
- **R-1: the logged-in Chrome profile is the send capability (2026-09-28, open P1).** `reverify()` binds the transport, not the capability — 23 CDP scripts and a monkeypatch route around it. The ledger's fix M is literally this brief's second rung: separate Windows user, DPAPI-bound cookies, ACL'd profile dir, runner scheduled as that user.
- **The setx-gate class, three instances (calendar 08-04, auctus send 09-28, vercel 10-19).** The recurring shape is "arm a privileged mode via user-global env var" — each one converts a per-run decision into standing ambient authority for the whole fleet. Standing rule worth adopting fleet-wide: an "enable" env var may only ever be set *inside a scheduled task's action* (session-scoped `$env:`), never `setx`, and anything it gates must assume the flag is world-readable and worthless as a secret.

Related but distinct: `revolver`'s `loadKeys()` 113-entry over-read (08-17) is the same law applied *inside* one process — least-privilege loading — already covered in the 2026-09-22 brief. This brief is the between-process version.

## How this connects to the wiki

- Strengthens: `[[jarvis]]` — names the open ambient-credential class on the fleet and the enforcement ladder for closing it.
- Strengthens: prior Vision briefs `2026-09-22-least-privilege-secret-loading-in-process` (in-process scope of the same law) and `2026-10-05-mcp-authorization-audience-binding-token-passthrough` (the confused deputy at the MCP protocol layer — audience binding is capability thinking for tokens).
- Strengthens: `2026-09-17` scheduled-task least-privilege brief — this brief supplies the *why* (principal separation as the only same-box boundary) for that brief's *how*.
- New page worth writing: `[[ambient-authority]]` — concept page uniting Hardy 1988, SRL2003-02, the confused deputy, and the fleet's four ledger instances; Ultron cites this class more than any other.
- New page worth writing: `[[windows-process-security-model]]` — tokens, DPAPI, ACLs, principals; prerequisite for the queued OS-sandboxing topic.

## Where we're uncertain

- "Vercel offers no project-scoped token" comes from the 2026-10-19 Ultron brief's SETUP note, not re-verified against current Vercel docs — vendors add scoping; re-check before paying the separate-team cost. (unverified)
- DPAPI protects across *users*, not against same-user malware or an attacker who obtains the owning account's logon credentials; master-key derivation details were not re-read from primary docs this pass. Domain-joined and roaming scenarios differ.
- S4U (`-LogonType S4U`) limitation (no network credentials, no EFS) is from Microsoft's LogonType reference via search summary, not full-page read — confirm before choosing it over Password logon for a lane that needs network auth.
- Several Microsoft Learn pages ([4][5][6][7]) were read via search-result summaries rather than full text; the claims used are stable, versioned OS behavior, but the pages themselves weren't fully fetched this run.
- `ReadProcessMemory` same-user readability of another process's memory is standard Windows behavior stated from training knowledge, not cited to a fetched doc. (unverified — but not load-bearing: the recommendation already treats same-user injection as a non-boundary)

## If Kenneth wants to push further

- Run the queued "OS-level sandboxing for agent tool execution" topic next — it's the missing fourth rung (restricted tokens, AppContainer, job objects, filesystem/network allowlists) and the queue already holds it.
- A worked lab: actually create the second local account, move one credential (the Vercel token is the obvious candidate), register one task as that principal, and then *prove the wall* — from the everyday account, attempt the DPAPI decrypt and the curl, and keep the failing transcript as the regression evidence. The ledger's recurring lesson is that a fix isn't closed until it's been attacked.

## Sources

Accessed 2026-10-21. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Miller, Yee, Shapiro — "Capability Myths Demolished" (SRL2003-02, Johns Hopkins, 2003).** https://classpages.cselabs.umn.edu/Fall-2024/csci5271/papers/SRL2003-02.pdf — the canonical ambient-authority vs capability framing; Equivalence/Confinement/Irrevocability myths. Tier: primary.
2. **Hardy, N. — "The Confused Deputy (or why capabilities might have been invented)", ACM SIGOPS OSR 22(4), 1988.** https://www.cs.utexas.edu/~witchel/S25-380L/papers/hardy88confused.pdf — the original deputy story; designation must travel with authority. Tier: primary.
3. **Microsoft Learn — CryptProtectData function (dpapi.h).** https://learn.microsoft.com/en-us/windows/win32/api/dpapi/nf-dpapi-cryptprotectdata — DPAPI session key derived from the user's logon credentials; LOCAL_MACHINE flag widens to all users on the box. Tier: primary.
4. **Microsoft Learn — Principal.LogonType (Task Scheduler).** https://learn.microsoft.com/en-us/windows/win32/taskschd/principal-logontype — Password logon supplied at registration; S4U stores no password but limits network/EFS access. Tier: primary.
5. **Microsoft Learn — New-ScheduledTaskPrincipal.** https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/new-scheduledtaskprincipal — registering a task to run under a distinct principal regardless of logon state. Tier: primary.
6. **Microsoft Learn — Changing Environment Variables (Win32 ProcThread).** https://learn.microsoft.com/en-us/windows/win32/procthread/changing-environment-variables — child inherits a copy of the parent's environment block by default; only the creator can supply a different block. Tier: primary.
7. **Microsoft Learn — Inheritance (Win32 ProcThread).** https://learn.microsoft.com/en-us/windows/win32/procthread/inheritance — environment variables listed among inherited process state. Tier: primary.
8. **Microsoft Learn — setx command reference.** https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/setx — setx persists user variables to the registry (HKCU\Environment), affecting future processes session-wide. Tier: primary (not full-read this pass).
9. **Wikipedia — Ambient authority; Confused deputy problem.** https://en.wikipedia.org/wiki/Ambient_authority , https://en.wikipedia.org/wiki/Confused_deputy_problem — orientation only. Tier: scraped.

Save to: JARVIS/wiki/raw/agents/vision/2026-10-21-ambient-authority-vs-capability-scoping.md — ready to /ingest after save.
