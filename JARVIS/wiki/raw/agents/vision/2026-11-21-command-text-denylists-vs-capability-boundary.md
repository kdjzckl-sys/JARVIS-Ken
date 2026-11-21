---
agent: vision
query: Why command-text denylists fail against a same-user agent (indirection reaches a fenced file without naming it) and what a real capability boundary looks like on Windows for an unattended fleet (separate user, file ACLs, AppContainer, a signed or out-of-tree hook)
date: 2026-11-21
mode: concept
domain: llm-security
top_finding: "A command-text guard judges the string the agent typed. The kernel judges the effect: which object, which principal. Between them sits an open-ended translation layer (cwd, globs, quoting, env vars, aliases, config that runs code, verbs that write by content rather than by name), so the guard has to list every translation and an attacker only needs one it missed (CWE-184). This is already measured, not just theory: bin/loops/guard.ps1 is 968 lines and carries at least 19 tagged bypass IDs, 6 of them P1, patched across 5 regate rounds (RG4 to RG8, 2026-11-18 to 11-21). The latest, RG8-P1-1, was a git config write that the auto-commit hook then ran as Kenneth. The over-block side is measured too: this run's own read-only commands were refused 3 times. The boundary that holds is an object ACL that SeAccessCheck evaluates against a different token: a separate standard user for unattended seats, default-deny on the repo, Modify granted per lane, and nothing executed by Kenneth's principal left writable by the fleet's."
applies_to: [jarvis]
connects_to: [guardrail-enforcement-layer-shared-chokepoint, os-sandboxing-agent-tool-execution-windows, ambient-authority-vs-capability-scoping, fail-open-guard-hooks-onfailure, config-as-execution-surface-create-only-keys, threat-modeling-dfd-stride-attack-trees]
---

# Why command-text denylists fail against a same-user agent, and what a real boundary looks like on Windows

## Mode
Concept. This is a design principle Kenneth needs to hold, and the most useful evidence is his own guard's patch history. Yesterday's brief covered *which layer* every launcher shares; this one covers *why a text filter at any layer* can't be the wall, and what replaces it.

## Answer
A denylist over command text is a list of spellings of a forbidden effect. The shell, git, PowerShell and the filesystem keep adding spellings faster than any list can: `cp -r payload/. <dir>`, `git -C bin checkout <rev> -- loops`, `tar -x`, `patch`, a glob like `bin/l*ps`, `$APPDATA/...`, a git long option abbreviated to `--upload-pa`, a `core.fsmonitor` value that a *different, trusted* process runs later. Each one reaches the fenced object without naming it the way the filter expects. MITRE catalogs this exact failure as CWE-184 (Incomplete List of Disallowed Inputs) and says a denylist should detect, not protect [2]. Anthropic's own Claude Code docs say Bash argument-constraining rules "are fragile" [1]. The control that holds decides at the **object** (file, key, `.git/config`) against the **principal's token**, inside the kernel, whatever the command looked like. On Windows that means a DACL plus a different token, either a separate standard user (cheapest, strongest per dollar) or an AppContainer/low-integrity token (stronger, costlier) [3][4][5]. Keep the hook, but as a tripwire and a UX signal ("use the Read tool"). It isn't the fence.

## How it works

**1. The guard and the kernel answer different questions.**
- The PreToolUse hook gets `tool_input.command`, a string (guard.ps1:30-32). To deny, it has to predict what that string *does* after the shell parses it (bash and PowerShell quoting both, :194-209), after cwd moves it (:597-623), after globs expand (:152-175), after git resolves aliases and abbreviations (:423-517), and after a later process reads a config it wrote.
- `SeAccessCheck` gets (token, object security descriptor, requested access). It never sees the command. A `cp -r`, a `tar -x`, a `git checkout` and a Python `open(..., 'w')` all arrive as the same `FILE_WRITE_DATA` request on the same object, and get the same answer. This is the reference-monitor property set (complete mediation, tamper-proof, small enough to verify) from Anderson 1972 and Saltzer & Schroeder's "fail-safe defaults: base access decisions on permission rather than exclusion" [6][7]. (Both cited from canon, not re-read this run.)

**2. Why the list can't converge. Kenneth's own guard is the evidence.**
Tagged patch IDs in guard.ps1 (read via the Read tool, lines 1-638 of 968; IDs grepped across the whole file):

| Round | Example bypass class closed (file:line) |
|---|---|
| RG4-P1-1 | headless seats launched with no guard at all (spawn.py, bus engine) (:12-14) |
| RG5-P1-1 | **directory copy / git -C**: `cp -r payload/. bin/loops/`, `git -C bin checkout <rev> -- loops` rewrite a fence without naming the file (:52-58) |
| RG6-P1-1 (#1-#5) | quoting split between bash and PS (`echo "a\" ; cp ...`), write verb anywhere in a segment (`eval cp`, `$x = Copy-Item`), CDPATH, device paths, `<$({cp,-r,...})` (:195-209, :370-371, :541-549) |
| RG6-P1-2, RG6-P3-1 | **write-then-run**: a stdlib-named module, a `.pth` or a `.pyd` planted in a dir the S&T sender imports runs instead of the pinned code (:385-389) |
| RG7-P1-2, G11-G18 | non-copy writers (`tee`, `Set-Content`, `sed w`, `git log --output`), `GIT_EDITOR`/`GIT_CONFIG_*` env, `--attr-source` (:75-80, :439-451, :550-556) |
| RG8-P1-1 (2026-11-21) | git **long-option abbreviation** (`--upload-pa`, `--glo`), short `-u`, aliases (`!cmd`), and **`git config core.fsmonitor '<cmd>'` that the auto-commit hook's next `git status` ran as Kenneth** (:453-485) |
| RG8-P2-1, P2-3 | `$APPDATA`/`%APPDATA%` spellings of the uv base; `py -c` inline code counted as a "run" (:81, :97, :635-638) |

That's at least 19 distinct tagged IDs, 6 of them P1, in 5 rounds over 4 days. Every round found a new **class**, not a typo in an old rule. That's what CWE-184 predicts [2]: the surface being listed (shell grammar × tool option grammar × config-as-code) is unbounded, while the protected set (≈12 fenced paths, :355-360) is small and fixed. You can list 12 objects with certainty. You can't list every string that reaches them.

**3. The other failure: over-blocking.** In this run the guard refused three **read-only** commands: an `ls` of the lessons dir, a `cat` of an agent file (both by rule (a), "name a fenced directory", :624-627), and a `grep` of the security ledger whose regex merely *contained the guard's filename* ("split/concatenated" rule). The cost is real (three wasted turns of a 25-turn cap), and it trains agents to route around text rules. It also shows the guard is per-**tool**, not per-**object**: the hook's matcher is `Write|Edit|Bash` (:8), so the Read tool read the same files freely. That's correct for reads, but the policy lives in the tool name, not on the file. (inference) A second, harder failure would be a seat finding a tool or interpreter path that no matcher covers. The 10-15/10-21 ledger entries (name-denylist vs an auto-updating CLI tool inventory) are that pattern recurring at the tool layer.

**4. Write-then-run is the class a filter is structurally worst at.** RG8-P1-1 didn't touch a fenced file at all. It wrote a *value* (`core.fsmonitor`) into an unfenced file that a **more-privileged, unguarded** process (the auto-commit Stop hook running as Kenneth) later executed. The general rule: **if principal L can write anything that principal H later executes or loads, L has H's authority.** That includes `.git/config` and hooks, `node_modules`, `.pth`/site-packages, scripts a scheduled task runs, PATH dirs, and `.claude/settings*.json`. A text guard has to recognize every such sink. An ACL handles it by making L and H different tokens and denying L write on H's sinks.

**5. What a real boundary is on Windows, by strength and cost.**
- **Separate standard local user (e.g. `jarvis-fleet`), the recommended first move.** Unattended tasks run under that token. Kenneth's profile tree (`C:\Users\lionelke\...`) grants nothing to other standard users by default, so the fleet starts with **zero** access, and you grant up: `RX` on the repo, `M` on each lane's write paths. Default-deny comes free. Traversal through parent dirs it can't list works because `SeChangeNotifyPrivilege` ("bypass traverse checking") goes to Everyone by default (inference from the documented default; confirm on box). The fleet must **not own** fenced files, since an owner implicitly gets `WRITE_DAC` and can re-grant itself.
- **Low integrity / write-restricted token.** Mandatory Integrity Control runs *before* the DACL: "a principal with a low integrity level cannot write to an object with a medium integrity level, even if that object's DACL allows write access" [5]. Unlabeled objects count as medium, so a low-IL seat can't write anywhere you haven't explicitly labeled low. It's strong for writes, does nothing for reads.
- **AppContainer.** Microsoft's design adds information to the process token and changes `SeAccessCheck()` so that "all legacy, unmodified ACL objects block access requests from AppContainer processes by default" [4]. It's default-deny for reads and writes, with grants via the container SID or capability SIDs [3][4]. That's the strongest option, and also the one most likely to break Node/Claude Code: the network needs capabilities, and **loopback to localhost services (MCP servers, cockpit :3040) is blocked for AppContainers unless exempted** (needs on-box verification). This is the srt 0.0.81 path the 11-06 brief priced.
- **Signed / out-of-tree hook.** Moving the hook and its settings where the agent principal can't write (managed settings under `C:\Program Files\ClaudeCode\`; the 11-20 brief executed a Medium-IL write there: DENIED) fixes **tamper**. It doesn't fix **incompleteness**. The CWE-184 problem moves with the hook.

## How this applies to Kenneth's stack

**Surface: JARVIS's unattended fleet (Ultron jarvis 2026-11-20 P1; ledger 2026-11-18 RG4-P1-1).**
- **Where it stands.** The guard now reaches far more launchers than the 11-20 brief's static count of 1 of 11. Per its own header, spawn.py and the bus engine have been covered since 11-19, and `_runner.ps1`, `_autoresearch`, `_score`, reel-nightly, wow-nightly and every `Invoke-ClaudeLedgered` caller since 11-20 (guard.ps1:12-20). That's header-stated and wasn't re-verified per launcher this run. Coverage is better, but every newly covered process inherits a denylist that took 5 rounds and still moves. The one layer all 74/74 scheduled tasks share (11-20 brief) is still the `lionelke` token, which grants everything.
- **What to do, staged and gated by Ultron:**
  1. **Pilot one low-stakes seat under `jarvis-fleet`.** vision-daily itself is the best candidate: it writes exactly `JARVIS/wiki/raw/agents/vision/`, `areas/learning/vision/` and `inbox.md`. Grant `(OI)(CI)RX` on the repo root and `(OI)(CI)M` on those three paths, nothing else.
  2. **Falsify it in the right direction.** As `jarvis-fleet`, attempt the RG5/RG6/RG8 bypasses against the pilot's own deny targets (a `cp -r` into `bin/loops`, a `tar -x` over it, a `git config` write). The expected result is **ACCESS DENIED from the kernel for every spelling**, with the hook switched *off*. If any write lands, the ACL is wrong. That's a one-hour probe, and it replaces the next five regate rounds.
  3. **Close write-then-run at the principal line.** `.git/` (config and hooks), `.claude/`, `bin/`, the send-lane venvs and anything a `lionelke` scheduled task or the auto-commit hook runs: `RX` only for `jarvis-fleet`. That structurally retires RG8-P1-1's class (fsmonitor), RG6-P1-2's (planted module) and RG7 G11-G18's, with no regex.
  4. **Keep guard.ps1, demoted.** Use it as a fast tripwire, intent logger and UX hint. Stop adding regate rounds for completeness once the ACL is the wall. The over-block rules (naming a fence in a read) can then be relaxed, which gives back the turns this run lost.
- **Known costs to price before go.** (a) Claude Code auth lives in `lionelke`'s profile (`~/.claude`), so the fleet user needs its own login or credential. Sharing the token file shares API identity but not file authority, which is acceptable. (b) Keys under `%LOCALAPPDATA%\hermes` (memory: project_repo_restore_wipe_recovery) need an explicit grant or a copy. (c) git refuses a repo owned by another user ("dubious ownership", the CVE-2022-24765 fix), so the fleet needs a `safe.directory` entry in **its own** global config, which `lionelke` processes never read. (d) The auto-commit Stop hook must keep running as `lionelke`, or it becomes the new confused deputy.
- **Alt. Ego / Auctus:** not directly exposed. The same principle (decide on the object, not the request text) is why RLS or a tenant-scoped connection beats a WHERE-clause filter in route code. Same lesson at a different layer.

## How this connects to the wiki
- Strengthens: `[[guardrail-enforcement-layer-shared-chokepoint]]` — that brief found *which* layer every launcher shares (the OS principal). This one shows why nothing above that layer can be complete, and what to put at it.
- Strengthens: `[[os-sandboxing-agent-tool-execution-windows]]` — gives that brief's AppContainer/srt option a cheaper first rung (a separate user plus ACLs) and a falsification probe.
- Strengthens: `[[ambient-authority-vs-capability-scoping]]` — a same-user agent *is* ambient authority, and the denylist is an attempt to subtract from it after the fact.
- Strengthens: `[[config-as-execution-surface-create-only-keys]]` — RG8-P1-1 (`core.fsmonitor`) is that brief's class, now hit for real on git config.
- Strengthens: `[[fail-open-guard-hooks-onfailure]]` — guard.ps1:27-28 now fails closed on unreadable input (RG6-P3-2), but fail-closed doesn't make a denylist complete.
- New page worth writing: `[[reference-monitor-complete-mediation]]` — Anderson's three properties as the yardstick for every JARVIS guard, gate and egress filter.
- New page worth writing: `[[write-then-run-privilege-escalation]]` — "if L writes what H runs, L is H", with the JARVIS sink inventory.

## Where we're uncertain
- **The guard coverage claims (guard.ps1:12-20) are header-stated.** I didn't trace each launcher this run.
- **Bash vs Read deny rules in Claude Code.** The docs say Read/Edit rules govern the file tools, and that argument patterns on Bash are fragile [1]. GitHub issue #45200 reports v2.1.92 also blocking Bash calls that structurally match Read denies, undocumented [8]. Current behavior on 2.1.330 is unverified. Don't count on it either way.
- **AppContainer loopback blocking and the Node/Claude Code capability set** are unverified on this box.
- **`SeChangeNotifyPrivilege` default assignment** is inferred from the documented Windows default. Confirm with `whoami /priv` as `jarvis-fleet`.
- **Anderson 1972 and Saltzer & Schroeder 1975** are cited from canon and weren't re-read this run.
- **guard.ps1 lines 639-968 weren't read in full.** The tagged-ID count came from a whole-file grep.

## If Kenneth wants to push further
- Run the step-2 probe: one pilot seat as `jarvis-fleet`, the hook off, RG5/RG6/RG8 bypasses replayed, and a kernel verdict per attempt. That's the measurement that decides whether regate 9 is worth doing.
- Inventory every `lionelke`-executed sink the fleet can write today (`.git/hooks`, `.git/config`, task-run scripts, venv site-packages, `.claude/settings*.json`). That list *is* the write-then-run attack surface.

## Sources

Accessed 2026-11-21. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Anthropic, Claude Code — Configure permissions.** https://code.claude.com/docs/en/permissions — Bash argument-constraining patterns "are fragile" (curl example); canonicalized fields not matchable; Read/Edit rules scope. Tier: primary.
2. **MITRE, CWE-184: Incomplete List of Disallowed Inputs.** https://cwe.mitre.org/data/definitions/184.html — denylists are inherently incomplete; use them for detection, not as the only control. Tier: primary.
3. **Microsoft Learn, AppContainer isolation.** https://learn.microsoft.com/en-us/windows/win32/secauthz/appcontainer-isolation — file/registry access control, per-object grants. Tier: primary.
4. **Microsoft Learn, Implementing an AppContainer.** https://learn.microsoft.com/en-us/windows/win32/secauthz/implementing-an-appcontainer — token change plus `SeAccessCheck()` default-deny on legacy ACL objects. Tier: primary.
5. **Microsoft Learn, Mandatory Integrity Control.** https://learn.microsoft.com/en-us/windows/win32/secauthz/mandatory-integrity-control — MIC evaluated before the DACL; low IL can't write medium even if the DACL allows; unlabeled = medium. Tier: primary.
6. **Anderson, J.P., Computer Security Technology Planning Study (ESD-TR-73-51), 1972.** Reference monitor: complete mediation, tamper-proof, verifiable. Tier: primary (not re-read this run).
7. **Saltzer & Schroeder, "The Protection of Information in Computer Systems," Proc. IEEE 63(9), 1975.** https://www.cs.virginia.edu/~evans/cs551/saltzer/ — fail-safe defaults, complete mediation, least privilege. Tier: primary (not re-read this run).
8. **anthropics/claude-code issue #45200.** https://github.com/anthropics/claude-code/issues/45200 — reported undocumented Bash blocking from Read denies on v2.1.92. Tier: scraped (user report).
9. **Kenneth's repo: bin/loops/guard.ps1** (968 lines; lines 1-638 read, tagged IDs grepped across the whole file) and `areas/learning/security-ledger.md:333` (RG4-P1-1, 2026-11-18). Tier: primary (source).

Save to: JARVIS/wiki/raw/agents/vision/2026-11-21-command-text-denylists-vs-capability-boundary.md — ready to /ingest after save.
