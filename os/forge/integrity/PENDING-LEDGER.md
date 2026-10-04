# Pending ledger lines (outside forge walls; Kenneth applies by hand)

Source: Ultron audit 2026-10-02, os/forge/integrity/AUDIT-2026-10-02.md. `areas/learning/**` is denied to ANVIL and its roster, so these wait here.

## Append to `areas/learning/security-ledger.md`, under `## Open risks`
Status updated by Ultron's rev-2 re-audit (same brief, "Rev 2 re-audit" section). The three rev-1 P1s are fixed in code and verified, so they go under `## Confirmed vuln classes`, not `## Open risks`. The one new P1 goes under `## Open risks`.

### Append under `## Confirmed vuln classes`
- 2026-10-02 | jarvis (config-integrity alarm, pre-wiring) | fail-open exit 3 attacker-forceable (RecursionError / ReDoS / unreadable .git/hooks file / GIL-starved deadline) | fixed | rev 2: any failure holds (exit 2) once a baseline or pin exists; isolated -I -S child with a real kill; linear rules; unreadable/RecursionError become HIGH findings. Verified by Ultron re-audit 2026-10-02, brief os/forge/integrity/AUDIT-2026-10-02.md
- 2026-10-02 | jarvis (config-integrity wiring) | gate skipped when script missing or tree clean; fsmonitor runs before gate | fixed (staged, not yet wired) | rev 2 snippet: gate runs first, unconditionally; missing script/interpreter holds; only exit 0/1 commits; GIT_CONFIG_* env forces core.fsmonitor=false (verified equivalent to -c, scope=command, 0 fsmonitor runs). Becomes live when Kenneth applies the snippet.
- 2026-10-02 | jarvis (config-integrity wiring) | python from PATH = hermes venv, .pth runs inside gate | fixed (staged, not yet wired) | rev 2 pins %LOCALAPPDATA%\Python\pythoncore-3.14-64\python.exe with -I -S (deviation from the audit's redirector path, accepted: the redirector's __target__ file is user-writable). Becomes live with the snippet.

- 2026-10-03 | jarvis (config-integrity alarm rev 2) | removal of a guard file / settings.json / .git redirect was WARN | fixed (staged, not yet wired) | R2-P1 confirmed by Ultron R2-confirm: git mv of guard or settings.json -> exit 2 with semantic diff vs {}; empty .git dir -> HIGH .git/config removed.
- 2026-10-03 | jarvis (config-integrity alarm rev 2) | frontmatter hooks detector missed explicit-key / flow-mapping YAML | fixed (staged) | R2-P2 confirmed: non-simple frontmatter HIGH; 0 false positives on 154 real files.
- 2026-10-03 | jarvis (config-integrity alarm rev 2) | bless announcement keyed on forger-chosen fields | fixed (staged) | R2-P3 confirmed: keyed on baseline sha256; forged re-bless keeping blessed_at/by is announced.

- 2026-10-03 | jarvis (config-integrity alarm rev 3) | .git/commondir redirect unwatched (pre-commit ran from outside dir, check CLEAN) | fixed (staged) | R3-P1a confirmed by Ultron R3-confirm: exit 0 -> 2, HIGH gitdir redirected + commondir added; worktrees/ unwatched accepted.
- 2026-10-03 | jarvis (config-integrity alarm rev 3) | disableAllHooks:true was WARN | fixed (staged) | R3-P1b confirmed: HIGH in settings.json and new settings.local.json.
- 2026-10-03 | jarvis (config-integrity alarm rev 3) | guard hook neutralized by attribute (async / tiny timeout) | fixed (staged) | R3-P2a confirmed: full-object sha256 key, HIGH removed+added on guard events.
- 2026-10-03 | jarvis (config-integrity alarm rev 3) | frontmatter scanner stopped at `...` | fixed (staged) | R3-P2b accepted on read: `...` line = non-simple (HIGH).

### Append under `## Open risks`
(Supersedes the four R3 open-risk lines from the R2-confirm pass; those are now under Confirmed above.)
- 2026-10-03 | jarvis (config-integrity alarm rev 3) | settings env keys the guards read as an off switch (JARVIS_GUARD_PROTECTED replaces guard.ps1's protected list; CLAUDE_SLASH_COMMAND=compass bypasses compass-protect) are WARN | open | P1 must-fix before wiring, XS: add CLAUDE_.*|JARVIS_.* to DANGEROUS_ENV. AUDIT-2026-10-02.md, R3c-P1.
- 2026-10-03 | jarvis (.claude/hooks/compass-protect.ps1) | deny path exits 1 (Write-Error under EAP=Stop throws in try AND catch), never 2, so the hook has never blocked a compass.md edit in interactive sessions | open | P1, XS: [Console]::Error.WriteLine + exit 2, add exit-code test, re-bless. Loops unaffected (guard.ps1 blocks). R3c-P1b.

## Append to `areas/learning/vision/queue.md`, under `## From Ultron audits`
- Hook exit-code semantics across shells: why exit 1 is allow in Claude Code, how PowerShell's ErrorActionPreference=Stop turns Write-Error into an uncaught throw, and how to test a guard's deny path end-to-end.  [ultron jarvis 2026-10-03 P1]
- Environment variables as a control plane: when a guard reads env to decide, every config file that can set env becomes part of the guard's trust boundary.  [ultron jarvis 2026-10-03 P1]
- Git indirection surfaces: gitfile, commondir, worktrees, alternates, includeIf -- every path by which config and hooks can be loaded from outside .git.  [ultron jarvis 2026-10-03 P1]
- Fail-open vs fail-closed for security gates: choose by what "closed" costs the caller; how attackers turn error paths into an off switch.  [ultron jarvis 2026-10-02 P1]
- Python interpreter startup as attack surface: .pth execution, site, venv inheritance, why `-I -S` / absolute interpreters matter for a security tool.  [ultron jarvis 2026-10-02 P1]
- Claude Code hook execution model: all matching hooks for an event run in parallel, not in array order (stark assumed order).  [stark jarvis 2026-10-02]
