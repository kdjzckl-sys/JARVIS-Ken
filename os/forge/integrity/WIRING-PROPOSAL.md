# Config integrity alarm: wiring proposal (rev 2, post-Ultron audit)

Status: **staged, not applied.** `.claude/**` and the `os/*/walls.settings.json` files are outside the forge
walls, so Kenneth applies this by hand. Tool: `bin/lib/config_integrity.py`. Tests: `bin/tests/test_config_integrity.py`.
Rev 2 implements Ultron's P1-1..P1-3 and P2-1..P2-5 (`AUDIT-2026-10-02.md`) and **needs Ultron's re-audit before
Kenneth relies on it.**

## Design calls (unchanged from rev 1)

- **The gate runs inside auto-commit.ps1, not as a second Stop entry.** Claude Code runs all matching hooks for
  an event in parallel, so a separate entry would race the commit. `.claude/settings.json` needs no hook change.
- **On a hit, skip the whole commit.** Everything the attacker touched stays dirty and visible in `git status`.

## What changed in rev 2

| Audit item | Change |
|---|---|
| P1-1 fail-open | Any error, timeout, unreadable file or bad baseline is now **exit 2 (hold)** once a baseline or the pin exists. Exit 3 is only the first-run state (neither exists). Unreadable files and `RecursionError` are HIGH findings, not crashes. The `kw.*URL` rules are now linear two-step checks (the 60 KB ReDoS line scans in milliseconds). Lines over 4096 chars are flagged `overlong-line` (HIGH in exec files, WARN in markdown). The scan runs in a **child `-I -S` interpreter that the parent kills** at the deadline. The old in-process timer could not interrupt a GIL-holding regex. |
| P1-2 skipped gate | The snippet runs the gate **first, before any git call, unconditionally**. A missing script or interpreter holds the commit with a message. Anything except exit 0/1 holds. Every git call in the script gets `core.fsmonitor=false` via `GIT_CONFIG_*` env. |
| P1-3 hermes venv | The interpreter is pinned to `C:\Users\lionelke\AppData\Local\Python\pythoncore-3.14-64\python.exe` and run with `-I -S`. **This deviates from the audit**, which named the pymanager redirector `...\Python\bin\python.exe`. The redirector resolves to an install at runtime; `pythoncore-3.14-64` is the concrete, non-venv install (no `pyvenv.cfg`, `sys.prefix == sys.base_prefix`, 3.14.3). The coordinator accepted this pending Ultron's re-audit. |
| P2-1 bless | bless needs a **real console** (Windows `GetConsoleMode` on stdin; this fails on NUL and pipes, which are what agent tool calls get) **plus a typed count** of the changes being accepted. The first gate run after any bless emits a one-time `systemMessage` naming who blessed, when and why (stamp file: `<pin>.seen`). The deny rules are below. |
| P2-2 frontmatter | A `hooks:` block in any watched `.md` frontmatter is hashed; adding or changing it is HIGH. `` !`...` `` lines in `.claude/commands/**` are scanned as exec lines. The watch is widened to `.claude/skills/**`. |
| P2-3 loop guard | `bin/loops/guard.ps1`, `bin/loops/agent-loop.ps1` and `bin/agents/route.py` are watched at HIGH class. |
| P2-4 broad allow | Interpreter-wide allows (`Bash(node:*)`, `Bash(python:*)`, `PowerShell(pwsh:*)`, `Bash(npm run:*)`, ...) are HIGH. |
| P2-5 git config | Any `.git/config` change is HIGH. A section-aware rule flags `program/helper/driver/command/path` under `[gpg]`, `[credential]`, `[diff "x"]`, `[merge "x"]`, `[include]` and `[includeIf]`. |
| P3-2 junctions | Junctions are detected by reparse tag and recorded, never walked (Python 3.11 reports them as plain dirs). A real `mklink /J` test replaces reliance on the skipped symlink test. |

### Rev 2 re-audit fixes (R2)

| Item | Change |
|---|---|
| R2-P1 removal | A removed HIGH-class or JSON file is HIGH. A removed JSON file is diffed against `{}`, so its deny list and hooks report as removed. Removing a `PreToolUse`, `UserPromptSubmit` or `Stop` hook entry is HIGH; other events stay WARN. A `.git` that is not a real directory (a gitfile or a link, or a missing `.git` when the baseline watched files inside it) is HIGH "gitdir redirected". |
| R2-P2 frontmatter | The detector is inverted: any frontmatter beyond column-0 `key: value` lines (explicit `?` key, flow `{...}`, `&anchor`/`*alias`, `<<:` merge) is HIGH when added or changed. Text under a block scalar (`key: |`) is skipped. Real tree: 170 agent/skill/command files scanned, 154 with frontmatter, **0 flagged**. |
| R2-P3 announcement | The one-time "re-blessed" message is keyed on the baseline's sha256 (what the pin holds), not on `blessed_at`/`blessed_by`. Any baseline swap is announced. |

### R2 confirm-pass fixes (R3, 2026-10-03)

| Item | Change |
|---|---|
| R3-P1a commondir | `.git/commondir` and `.git/objects/info/alternates` are watched at HIGH class (any add or change is HIGH). `gitdir_check` also reports HIGH "gitdir redirected", with the target path, **whenever `.git/commondir` exists**, even if blessed: a main checkout never carries one. Ultron's harness case 3 went from exit 0 to exit 2. `.git/worktrees/*` is deliberately not watched: a linked worktree's metadata doesn't change which hooks or config the main checkout runs, and watching it would make every `/worktree` session HIGH. |
| R3-P1b disableAllHooks | A change to `disableAllHooks` is HIGH when the new value is truthy, in any watched JSON, including a newly created `settings.local.json`. Turning it off stays WARN. Harness 4a and 4b went from exit 1 to exit 2. |
| R3-P2a hook attributes | Each hook is keyed on a sha256 of the whole hook object (`json.dumps(h, sort_keys=True)`), so any attribute change (`async`, `timeout`, ...) reads as removed + added. On a guard event, that's HIGH removal. The finding's detail shows `ATTRS: async=true` or `timeout=0.001`. Structured attributes (`headers`) show the key only. The baseline stores the hash, never the object, so a header token can't land in the repo. Harness 4c and 4d went from exit 1 to exit 2. |
| R3-P2b frontmatter `...` | The frontmatter scan ends only on a `---` line, matching Claude Code's extractor. A `...` line inside frontmatter makes it non-simple (HIGH when added or changed). A `hooks:` block below it is still hashed. Real tree: 0 non-simple out of 189 watched files. |

Tests: 66 passed, 1 skipped (the symlink test needs Developer Mode). 11 new tests. 10 of them fail against the pre-fix rev 2; the 11th is the no-regression case (turning `disableAllHooks` off stays WARN). Real-tree `gate` under the pinned `-I -S` interpreter, against a scratch baseline: 0.95 to 0.97s, exit 0. **The real baseline must be blessed after this change.** The WATCH list grew, so a baseline blessed under rev 2 would show "watch list differs", and every hook would re-key as removed + added. No real baseline exists yet, so nothing has to migrate.

## Exit-code contract

| gate exit | meaning | auto-commit |
|---|---|---|
| 0 | clean | commits |
| 1 | watched files changed, nothing high-risk | commits; report on stderr |
| 2 | high-risk change, **or** the gate could not reach a verdict (timeout, crash, unreadable baseline, deleted baseline with a live pin) | **holds**; `systemMessage`; HIGH hits appended to `os/forge/integrity/alerts.log` |
| 3 | first run only: no baseline and no pin | **holds** (the wrapper treats anything but 0/1 as hold) |
| script or pinned python missing / PowerShell can't launch it | (snippet) | **holds**; `systemMessage` |

Holding never blocks a turn: auto-commit still exits 0, and the work stays on disk for the next commit.

## The diff: `.claude/hooks/auto-commit.ps1`

Insert **immediately after `Set-Location $repo`**, before the `git rev-parse` work-tree check:

```diff
     $repo = Resolve-Path (Join-Path $PSScriptRoot '..\..')
     Set-Location $repo

+    # Config integrity gate (bin/lib/config_integrity.py). Runs FIRST and unconditionally: a change
+    # to .git/hooks, .git/config or settings.local.json leaves `git status` clean, and a planted
+    # core.fsmonitor would run on the very next git call. Fail-closed: only gate exit 0 (clean) or
+    # 1 (warn) lets the commit proceed. Pinned non-venv interpreter, -I -S: no site, no .pth, no
+    # PYTHON* env (a poisoned venv package cannot run inside the gate).
+    $env:GIT_CONFIG_COUNT = '1'; $env:GIT_CONFIG_KEY_0 = 'core.fsmonitor'; $env:GIT_CONFIG_VALUE_0 = 'false'
+    $gate = Join-Path $repo 'bin\lib\config_integrity.py'
+    $py   = 'C:\Users\lionelke\AppData\Local\Python\pythoncore-3.14-64\python.exe'
+    if (-not (Test-Path $gate) -or -not (Test-Path $py)) {
+        [Console]::Out.WriteLine('{"systemMessage":"CONFIG INTEGRITY: gate script or pinned python MISSING - auto-commit SKIPPED"}')
+        exit 0
+    }
+    $gateCode = 2
+    try {
+        $gateOut = & $py -I -S $gate gate --hook-json
+        $gateCode = $LASTEXITCODE
+        if ($gateOut) { [Console]::Out.WriteLine(($gateOut -join "`n")) }
+    } catch {
+        [Console]::Out.WriteLine('{"systemMessage":"CONFIG INTEGRITY: gate could not run - auto-commit SKIPPED"}')
+        exit 0
+    }
+    if ($gateCode -ne 0 -and $gateCode -ne 1) {
+        if ($DryRun) { Write-Output "DRY RUN: config-integrity gate = $gateCode, commit would be SKIPPED" }
+        exit 0
+    }
+
     # Must be inside a work tree.
     if ((& git rev-parse --is-inside-work-tree 2>$null) -ne 'true') { exit 0 }
```

Notes:
- **No `2>&1` on the python call.** Under PS 5.1 with `EAP=Stop`, redirected native stderr becomes a
  terminating error. Stderr passes straight through to the hook's stderr.
- `GIT_CONFIG_COUNT/KEY_0/VALUE_0` (git >= 2.31) overrides repo config for **every** later git call in
  the script, so the existing `rev-parse`/`status`/`add`/`diff`/`commit` lines need no edits.
- Verified in a scratch harness that copies this block verbatim (`powershell -File`, stdin from NUL, piped
  stdio), 2026-10-02. All cases behaved as specified: clean gives commit (effective `core.fsmonitor=false`);
  HIGH change, pin mismatch and forced deadline each hold at 2; a missing script and a missing interpreter
  each hold with the MISSING message; no baseline holds at 3; dry-run prints "commit would be SKIPPED".
- Parser-check after editing (expect `parse errors: 0`):
  `powershell -NoProfile -Command '$t=$null;$e=$null; [void][System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path .claude\hooks\auto-commit.ps1),[ref]$t,[ref]$e); "parse errors: $($e.Count)"'`
- Runtime is about 1.5-2 s wall per turn on this box (1.50-1.61 s over 5 runs after R2, with a parallel render;
  1.8-2.2 s at rev 2 under heavier load). That is two
  interpreter starts at about 0.5-0.7 s each plus a 0.5 s scan of 189 files. The child is killed at 10 s,
  well inside the Stop hook's 30 s `timeout`.

## Bless deny rules (P2-1): add to `permissions.deny`

Add both entries to the `deny` array in `.claude/settings.json` **and** in each of
`os/altego/walls.settings.json`, `os/auctus/walls.settings.json`, `os/career/walls.settings.json`,
`os/forge/walls.settings.json` and `os/self/walls.settings.json`:

```json
"Bash(*config_integrity*bless*)",
"PowerShell(*config_integrity*bless*)"
```

These are a speed bump for a casual prompt-injected agent; obfuscation gets past a pattern deny. The real
control is in the code: bless refuses without an interactive console and a typed count, and the next gate
run announces every bless. An attacker with code execution as Kenneth (Ultron's actor 3) is out of scope
for any of this.

Editing these files changes the watched set. With rollout order step 2 before step 4, that's covered by the
initial bless. If the baseline already exists, the next gate run reports the deny additions as WARN; they
are not removals, so they don't hold the commit.

## Rollout order (Kenneth). Order matters: bless BEFORE wiring

Exit 3 now holds the commit, so wiring the snippet before the first bless would pause auto-commit.

1. Review the current watched set, because whatever is on disk at bless time becomes trusted. Read
   `.claude/settings.json`, `.claude/settings.local.json`, `.mcp.json`, `.claude/hooks/*`, `.vscode/settings.json`,
   `.git/config`, `bin/loops/guard.ps1`, and `git diff -- .claude CLAUDE.md`.
2. Add the bless deny rules above to `.claude/settings.json` and the five walls files.
3. Ask Ultron to re-audit rev 2 (gate, tests, this snippet).
4. In **your own terminal** (bless refuses anywhere else):
   `C:\Users\lionelke\AppData\Local\Python\pythoncore-3.14-64\python.exe -I -S bin/lib/config_integrity.py bless --note "initial baseline after reviewing settings/hooks/mcp 2026-10-xx"`
   Type the file count when it asks. This writes `os/forge/integrity/baseline.json` and the pin
   `%LOCALAPPDATA%\jarvis\config-integrity.pin`.
5. Confirm with `... config_integrity.py check`, which should print `CLEAN` and exit 0.
6. Apply the `auto-commit.ps1` diff and parser-check it.
7. Dry-run the hook: `powershell -NoProfile -File .claude/hooks/auto-commit.ps1 -DryRun`. The first run shows the
   one-time "re-blessed" note; a second run should show neither a skip nor a message.

Day to day:
- `check` explains a change; `check --json` is for tooling.
- After reviewing a legitimate change (an MCP server you added, an edited hook), run `bless --note "<what + why>"`
  in your terminal. bless prints the diff it is accepting and asks for its count.
- Expect WARN (exit 1, commit proceeds) on routine agent/command/skill `.md` edits and on `settings.local.json`
  growing when you click "always allow". A broad or interpreter-wide allow is HIGH.
- A held commit with "gate could not reach a verdict" means the gate itself failed. Run `check` by hand; the work
  is safe on disk.

## R3 confirm fixes (2026-10-03, ANVIL)
| Finding | Fix | Evidence |
|---|---|---|
| R3c-P1: settings `env` can neuter guard.ps1 (`JARVIS_GUARD_PROTECTED`) and compass-protect.ps1 (`CLAUDE_SLASH_COMMAND`); only WARN | `DANGEROUS_ENV` now matches `CLAUDE_.*` and `JARVIS_.*` (was `CLAUDE_CODE_.*`) | `test_guard_disabling_env_is_high` x4 (both keys x settings.json / new settings.local.json); suite 70 passed, 1 skipped |
| R3c-P1b: compass-protect.ps1 exits 1, never blocks | outside forge walls: Kenneth applies os/forge/integrity/COMPASS-GUARD-FIX.md **before bless** | Ultron repro (exit 1); ANVIL read lines 9/39/45 |

Ultron's R3 confirm verdict: SHIP once these two land. No further confirm pass required.

## Final rollout order (supersedes earlier lists)
1. Apply COMPASS-GUARD-FIX.md and verify it prints 2.
2. Review the current config, including the uncommitted `.claude/agents/anvil.md` and `.claude/commands/fed.md`.
3. Add the bless deny rules to `.claude/settings.json` and the five `os/*/walls.settings.json` files.
4. In your own terminal: `& "$env:LOCALAPPDATA\Python\pythoncore-3.14-64\python.exe" -I -S bin\lib\config_integrity.py bless --note "<what you reviewed>"`
5. `check` must print CLEAN.
6. Apply the auto-commit.ps1 snippet; parser-check; run `auto-commit.ps1 -DryRun`.
