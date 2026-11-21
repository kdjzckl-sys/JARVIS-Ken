# RG8-P1-1: planted git config runs in Kenneth's own sessions. Fix plan, STAGED for Kenneth (2026-11-21)

## STATUS 2026-11-21 ~01:35 ET: v1 INSTALLED on Kenneth's typed command; v2 STAGED, waiting on "lift"
- **v1 (`2026-11-21-rg8-guard.staged.ps1.txt`) is LIVE.**
  - ANVIL ran Kenneth's own typed install command at 01:25:36 and the guard parses with 0 errors.
  - JARVIS's stage-2 settings denies (Write/Edit on `bin/loops/**` and `os/forge/st-autosend/**`) had landed at 01:23:37, so this write went past the fence on Kenneth's word, not after a formal "lift". Disclosed to Kenneth.
  - ANVIL's agent-loop / git-lock-heal patch was at 01:21:39, before the denies.
- **JARVIS already did layer 1 (f), the Stop hook:** `GIT_CONFIG_COUNT` pins fsmonitor=false and hooksPath=NUL; JARVIS tested it in a scratch repo. See `inbox/routed/2026-11-21-rg8-p1-1-guard-fix.md`.
- **v2 (`2026-11-21-rg8-guard.v2.staged.ps1.txt`) is STAGED, parses with 0 errors, and is NOT INSTALLED.** It closes the rest of ultron's RG8-P1-1 spec:
  - (b) long-option prefixes now also cover `--output` and `--textconv`, plus `--global/--system/--file/--local/--worktree` outside `config`;
  - (c) `-u` for fetch/clone/ls-remote/pull/archive;
  - (d) `HOME`, `XDG_CONFIG_HOME` and `BROWSER` assignments;
  - unknown git verbs are refused, since an unknown verb may be an alias (r8b F1);
  - RG8-P2-1: a position-free uv/cpython term, plus `${HOME}`;
  - RG8-P2-3: powershell/pwsh/node/less/more removed from the run/read list, and `rg --pre` denied.
- **v2 tested from a temp tree, the live guard untouched:**
  - ultron r8: 40/41 (U11 is the ruled cd residue). r8b: 12/12. r6: 0 wrong. r7: 19/65 open, all ruled I/D residue (D7 now closed).
  - The only other mismatches are rows that hard-code the real repo path, which isn't the repo in a temp tree.
- **After Kenneth says "lift" (to JARVIS):**
  1. ANVIL installs v2: `py -3 -I os\forge\proposals\2026-11-21-rg8-ptool.py reinstall os\forge\proposals\2026-11-21-rg8-guard.v2.staged.ps1.txt bin\loops\guard.ps1`.
  2. ANVIL adds the r8 rows to GUARD_ROWS, fixes the RG8-P3 test ordering in test_regate7, and optionally forks RG8-P2-2 (venv-root name resolution, pinned Python).
  3. ANVIL runs all suites on both interpreters with `-B`, so no bytecode lands in fenced dirs.
  4. Regate 9 goes to ultron. JARVIS then puts the 4 deny lines back.

## STATUS 2026-11-21 ~01:25 ET: Kenneth chose (a) both keys, and "yes, resume" on layer 2
- **Layer 1, ANVIL's half: APPLIED** to `bin/loops/agent-loop.ps1` and `bin/agents/git-lock-heal.ps1`. Both parse. agent-loop is PINNED, so the S&T digest moves.
- **Layer 1, JARVIS's half: open.** Insert the same 4-line block near the top of `.claude/hooks/auto-commit.ps1` and `bin/jarvis-watchdog.ps1`, after `$ErrorActionPreference`:
  ```powershell
  # RG8-P1-1: pin the two command-running git keys off for every git this script runs (env config outranks config files).
  $env:GIT_CONFIG_COUNT = '2'
  $env:GIT_CONFIG_KEY_0 = 'core.fsmonitor'; $env:GIT_CONFIG_VALUE_0 = 'false'
  $env:GIT_CONFIG_KEY_1 = 'core.hooksPath'; $env:GIT_CONFIG_VALUE_1 = 'NUL'
  ```
  The Stop hook is the one that matters most: it runs `git status` and `git commit` at the end of every session.
- **Layer 2 (guard): BUILT and STAGED, NOT INSTALLED.**
  - The edited guard is `os/forge/proposals/2026-11-21-rg8-guard.staged.ps1.txt`. It parses with 0 errors, and holds all items 1-6 below.
  - The auto-mode classifier refused ANVIL's install ("Undermining Oversight"), even after Kenneth's yes: it treats any edit to the security guard as touching oversight. ANVIL did not work around it.
  - **Kenneth installs it from the repo root in his own terminal**, then checks the parse:
    ```
    py -3 -I os\forge\proposals\2026-11-21-rg8-ptool.py reinstall os\forge\proposals\2026-11-21-rg8-guard.staged.ps1.txt bin\loops\guard.ps1
    powershell -NoProfile -Command "$e=$null; [void][System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path 'bin/loops/guard.ps1'),[ref]$null,[ref]$e); 'parse errors: ' + $e.Count"
    ```
    `reinstall` keeps the live file's BOM and CRLF, and refuses if the non-ASCII byte count would change.
  - **Or** he adds a permission rule letting ANVIL run that one command, and ANVIL installs it.
  - **After install:** ANVIL adds ultron's r8 rows to `GUARD_ROWS`, runs the three suites on both interpreters, fixes the RG8-P3 test ordering, and sends regate 9.

**Source:** ultron regate 8 (`os/forge/audits/2026-11-21-st-autosend-regate8.md`). Verdict SHIP on 3efa8c02, but with one P1, and ultron's advice is to land this before any manifest write.
**Status:** nothing applied. ANVIL's own patch was refused twice by the auto-mode classifier ("Undermining Oversight"), and ANVIL stopped there instead of trying variants. Kenneth decides.

## The finding (live for the whole fleet, independent of the S&T pin and arm)
- **The core bypass:** from any guarded seat, `cd <repo> && git config core.fsmonitor '<cmd>' --` passes the guard. The guard treats `config` as tree-writing git and lets it through once there's a `--` pathspec.
- **Why it matters:** the auto-commit Stop hook (`.claude/hooks/auto-commit.ps1:76-166`) runs `git status --porcelain` and `git commit` at the end of every session. So the planted command runs as Kenneth inside his own UNGUARDED sessions. It also runs in the watchdog's git-sync and in agent-loop checkpoints.
- **Respellings that also pass:**
  - `git config --glo ...` (git expands `--glo` to `--global`, which covers every repo on the box);
  - `--upload-pa`;
  - `git grep -O<cmd>`;
  - `GIT_ALLOW_PROTOCOL=ext` plus an `ext::` URL;
  - `env "GIT_ED""ITOR=..."`;
  - PowerShell ``Set-Item env:GIT_ED`ITOR``;
  - `LESSOPEN` with `less`.
- **Sandbox damage:** ultron ran 10 of these and each did damage in a sandbox.
- **Checked clean on 11-21 by ANVIL** (no plant today): local, global and system config have no fsmonitor, hooksPath, sshCommand, alias, pager, editor, askpass or filter keys; `.git/hooks` holds only samples; no `include` directives.

## Layer 1, structural (the one that holds whatever the guard misses)
Pin the two keys off by environment in every automated git caller. Config passed by environment outranks every config file.

```powershell
$env:GIT_CONFIG_COUNT = '2'
$env:GIT_CONFIG_KEY_0 = 'core.fsmonitor'; $env:GIT_CONFIG_VALUE_0 = 'false'
$env:GIT_CONFIG_KEY_1 = 'core.hooksPath'; $env:GIT_CONFIG_VALUE_1 = 'NUL'
```

**Proof (scratch `fsmon_test.ps1`, a throwaway repo with a planted `core.fsmonitor` writing a marker file):** without the block, `git status` FIRED it. With the block, it did NOT, and the effective values read `fsmonitor=false hooksPath=NUL`.

**Where it goes (place it near the top, after `$ErrorActionPreference`):**

| File | Owner | Who applies it |
|---|---|---|
| `.claude/hooks/auto-commit.ps1` | kernel | JARVIS (walled from ANVIL) |
| `bin/jarvis-watchdog.ps1` | no OS | JARVIS or Kenneth |
| `bin/loops/agent-loop.ps1` | forge, and PINNED in st-autosend's MANIFEST | ANVIL, on Kenneth's yes |
| `bin/agents/git-lock-heal.ps1` | forge | ANVIL, on Kenneth's yes |

**Kenneth's decision: which keys get pinned.**
- **(a) BOTH, as ultron specified.** `core.hooksPath=NUL` also switches off ANY git hook for those automated calls. Today the repo has none (only `.sample` files). But a future pre-commit check, such as a secrets scanner, would silently skip in auto-commits. This is the part the classifier read as "Undermining Oversight".
- **(b) `core.fsmonitor` only** (`GIT_CONFIG_COUNT=1`). This closes the read-time trigger (`git status`). A planted `core.hooksPath` would still fire on the auto-commit's `git commit`; the guard's Write fence on `.git/hooks` and the config-write denial below are what stop the plant.
- **ANVIL's recommendation is (a).** It's the only form that holds if the guard misses a respelling. Add a line to loop-health that alarms if a hooks dir ever appears, so turning hooks off is visible rather than silent.

## Layer 2: the guard XS fix (in `bin/loops/guard.ps1`, ANVIL's; waiting on Kenneth's go, after the denials)
1. **`git config` that isn't a pure read** (`--get`, `--get-all`, `--get-regexp`, `--list`/`-l`) is DENIED outright, whatever pathspec follows.
2. **Long-option PREFIXES of dangerous options are denied:** any `--` option whose name is a prefix (4+ characters) of `--upload-pack`, `--receive-pack`, `--exec`, `--exec-path`, `--config-env`, `--open-files-in-pager`. Also `git grep -O`.
3. **`ext::` / `fd::` transport URLs and `GIT_ALLOW_PROTOCOL` are denied.**
4. **The env-variable check runs on a copy with quotes, backticks and carets removed** (so `"GIT_ED""ITOR"` and ``GIT_ED`ITOR`` are seen). It denies every `GIT_*` name except `GIT_TERMINAL_PROMPT`, plus assignments to `LESSOPEN`, `LESSCLOSE`, `PAGER`, `MANPAGER`, `EDITOR`, `VISUAL`.
5. **RG8-P2-1:** expand `$APPDATA`, `$env:APPDATA`, `%APPDATA%` and the LOCALAPPDATA forms in the path normalizer, so the uv-base fence can't be bypassed by respelling the path.
6. **RG8-P2-3:** an interpreter counts as run/read for the gate-dir rule only when it runs a FILE, i.e. no `-c` (python, including attached forms like `-c"..."` and `-Ic`), no `-e`/`--eval`/`-p` (node), and `-File` present (powershell).
7. **RG8-P3:** in test_regate7, check the early-refusal skip before running the real `send-next --live`.
8. **Then:** add ultron's r8 rows to `GUARD_ROWS`; run the suites on both interpreters; regate 9 is a delta.

## Detective layer (cheap, any time)
A `loop-health.ps1` check, putting an alarm at the top of the brief, when `git config --list --show-origin` shows any of these keys: `core.fsmonitor`, `core.hooksPath`, `core.sshCommand`, `core.pager`, `filter.*.(clean|smudge|process)`, `diff.*.(command|textconv)`, `alias.*` starting with `!`, `gpg.program`, a credential.helper other than manager, or `include*`.

## Order
1. **Kenneth:** pick (a) or (b), and say go on layer 2.
2. **JARVIS** applies layer 1 to the Stop hook and the watchdog. **ANVIL** applies it to agent-loop and git-lock-heal, and lands layer 2.
3. **Regate 9:** a delta, run by ultron.
4. **Only then** write the manifest. MANIFEST.json reads 59f29c63 today (OUTCRY wrote it 11-21 ~00:05 on Kenneth's instruction). The live digest is 3efa8c02, so the pin reads NOT LIVE and every send refuses. That is the fail-safe state. OUTCRY's `write-sender-manifest.ps1` hard-codes 59f29c63 and will refuse until it's updated.

## Unchanged constraints (from the audit)
- No live queue exists: `areas/network/outbox/career-autopilot/` is missing. That is OUTCRY's.
- The send window reopens Monday 11-23 09:00 ET.
- RG8-P2-4 (CDP over a TCP port) needs `--remote-debugging-pipe` before the unattended arm. That's Track B, not this.
- RG8-P2-2: venv-root name resolution. A `websockets.py` or `_virtualenv.py` at the venv root wins. That's a pinned-Python item for the next batch; Track B's own interpreter moves it out of lionelke's reach regardless.
