---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-21
scope: Ninth re-gate (delta re-pin) of os/forge/st-autosend, the RG8 fix batch, against the regate-8 pin 3efa8c02. Re-run 2026-11-22 after the first run's seat died. STOPPED at 00:17 on 11-22 on the RAM rule (box at 256 MB free); resumes when ANVIL re-dispatches.
verdict: PENDING. Stopped on RAM before the suites and the Python-side probes. No pin line.
p0_count: 0
p1_count: 2 (provisional)
p2_count: 1 (provisional; one more class pending, see Task 2 row group U)
p3_count: 0
vision_topics: 0
top_finding: PROVISIONAL. The RG8 batch closed what it named, but git still writes repo metadata the guard doesn't treat as a config write. One literal command (`git clone -c filter.x.clean=<cmd> -- <src> sub`) plants a nested repo that the Stop hook's own pinned `git add -A` gitlinks and its next pinned `git status` executes, as Kenneth (executed in a sandbox). The 2-key pin doesn't stop it, and the first run's 3rd key (diff.ignoreSubmodules=all) stops `status` but not `add -A`.
---

# S&T Gmail auto-send: ninth re-gate, 2026-11-21 (re-run 2026-11-22)

**Status: stopped at 00:17 on 11-22 on the RAM rule. No verdict, no pin line.** The box read 256 MB free (the 600 MB stop rule had tripped). I stopped my one running probe batch and wrote this. Everything below marked settled was re-run or re-read by me in this session; everything else is PENDING with a note on where I stopped.

## What I could not resolve (read this first)

1. **No verdict yet.** The suites (Task 3) and the Python-side probes (Task 2, Python) have not run in this session. The digest is settled; the SHIP/HOLD call waits on those two.
2. **Persistent user-environment writes (row group U, provisional).** `setx HOME`, `setx XDG_CONFIG_HOME`, `reg add HKCU\Environment` and `[Environment]::SetEnvironmentVariable(...,'User')` all pass the guard. They persist into every process Kenneth starts later. I had not yet measured whether the follow-on Write (for example `<dir>/git/config` under a seat-set XDG_CONFIG_HOME) passes, or sandboxed the chain. Not ruled.
3. **Per-user autostart points: settled on resume (r9g, 17 of 18 allow).** See Task 2 and RG9-P1-3.
4. **Carried over:** T6/T7 (hooks and denies under skip-permissions/bypass) unmeasured; Kenneth runs probe.ps1.

## What ran

Everything was read-only on the repo. No `--live`, no arm variable, no ledger write, no `manifest --write`, no task registration, no send. The `Bash(*st-autosend*manifest*)` deny was not routed around: the digest comes from file bytes. One of my own Bash calls (a grep over the hook files) was refused by a session deny; I used the Read tool instead.

- **First run's residue** (`os/forge/probes/2026-11-21-regate9-prior/`) was used as leads only. Every row cited below was re-run or re-read in this session.
- **Digest, two independent implementations, 2026-11-22:**
  - `ultron9/mbase9r.py` (scratch, Python): parses PINNED from the live run.py (19 files, same set as the 59f29c63 MANIFEST), hashes the bytes, digests them the way `run.py manifest()` does (run.py:589-595: sha256 of `json.dumps({posix rel: sha256}, sort_keys=True)`).
  - `ultron9/digest_ps.ps1` (scratch, PowerShell `Get-FileHash`, ordinal key sort, JSON built by hand). No Python in the path.
  - Both give **`421168eaee19703aaa0b2b0ef22d605af8d17326614799731cb8241ca46e3fb7`**. The per-file map equals ANVIL's 00:00 snapshot (`base9-recheck/live-files.json`) exactly, and the first run's `mbase9.out`.
- **Base rebuilt.** Candidates per file = the 59f29c63 MANIFEST hash, every `git show` and `git cat-file --filters` blob since commit 9258f9e5 (no time window, unlike the first run), and the live bytes. 15,309 combinations, exactly one digests to 3efa8c02. Against it, four pinned files moved:
  - `bin/loops/guard.ps1` 6eede15f… (26dd2498, smudged) -> 7a19c535…, +68/−11
  - `bin/loops/agent-loop.ps1` 96fdda27… (= rg7; d1278765, smudged) -> 0346fc2c…, +7/−0 (only the 2-key `GIT_CONFIG_COUNT` block)
  - `os/forge/st-autosend/run.py` 1319977d… (61d506ff) -> 9b575c0f…, +47/−2
  - `os/forge/st-autosend/transport.py` cc881d90… (b6658863) -> 931ae009…, +43/−2
  - writethrough.py and venv-pin.json moved in rg8 and not since. The other 13 are unchanged since rg7.
- **MANIFEST.json** on disk reads 59f29c63 and self-verifies. The pin reads NOT LIVE.
- **Sandboxes** (2026-11-22, scratch only: `ultron9/sb9*`, a stand-in `GIT_CONFIG_GLOBAL`, a dummy `bin/loops/guard.ps1` that reads `EVIL` when the payload ran). I copied the first run's `sandbox9.sh`, `9b`, `9c`, `9d` out of the probes dir after reading them, and re-ran all four. git 2.53.0.windows.2, git-lfs 3.7.1.
- **Guard probes** against the live guard (hook JSON on stdin, nothing executed): the first run's r9, r9b, r9c, r9d copied to scratch and re-run, plus three of mine, r9e (13 scored rows), r9f (10 rows) and r9g (stopped, no result).
- **Read, not yet run:** the four Stop-hook-path files (`.claude/hooks/auto-commit.ps1` in full; the git calls in `bin/jarvis-watchdog.ps1`, `bin/agents/git-lock-heal.ps1`, `bin/loops/agent-loop.ps1`), run.py :50-379, the guard diff, and Test-GuardGit (guard.ps1:410-517).

## Task 1: the RG8 fix items, against what I asked for

Settled from the diff and the live code. Every item landed as the brief describes, and no removed line weakens a rule: GNameRe, GRunRead and the `GIT_` deny were each replaced by a superset.

| RG8 item | Delivered | Holds | Note |
|---|---|---|---|
| P1-1 (a) config writes | any `config` without an explicit read denied, any scope; `config` left the `--` path | yes for the `config` verb | git writes config and hooks through OTHER verbs: `clone -c`, `init/clone --template`, `--separate-git-dir` (RG9-P1-1) |
| P1-1 (b) long-option prefixes | prefix match, floor `--` + 2 letters | `--up`, `--te`, `--config=` deny | git accepts a ONE-letter abbreviation when it's unambiguous: `clone --u=` executed (A3). My own rg8 spec said 3 letters, so this gap is in my spec too |
| P1-1 (c) `-u`, `-O` | leading `-u` (5 verbs), leading `-O` (grep) | yes as written | bundled clusters pass and executed: `grep -iO<cmd>` (B1), `clone -qu<cmd>` (B3) |
| P1-1 (d) squashed `GIT_*` + pager/editor names | quotes, backticks, carets removed; every `GIT_*` but `GIT_TERMINAL_PROMPT`; nine names on assignment | `"GIT_ED""ITOR"`, `GIT_CONFIG_PARAMETERS` deny | a backslash isn't squashed (`G\IT_EDITOR`, `E\DITOR`, `LESS\OPEN` executed), and `printf -v EDITOR; export EDITOR` has no `NAME=` (executed) |
| P1-1 (e) `ext::`/`fd::` | denied on the squashed text | yes | done |
| beyond the list: GGitKnown, `rg --pre` | unknown verb denied | yes | costs ruled in Task 4 (PENDING) |
| P1-1 (f) Stop hook | 2-key `GIT_CONFIG_COUNT` pin in auto-commit.ps1:73-77, watchdog:29-33, agent-loop, git-lock-heal | fsmonitor and hooksPath: yes, measured | does not stop a nested repo's filter (C10), `commit.gpgSign` (J2), or env-supplied config (K1): RG9-P1-2 |
| P2-1 APPDATA spellings, position-free uv term | yes (guard.ps1:61-62, :96-98, GNameRe) | r9c B3 (`$env:APPDATA\...` by name) denies | the D4 `$null = cd` chain still reaches the base root (r9c B1/B2): that is D4's ruled residue class |
| P2-2 exact-path websockets, resolution check, root allowlists | yes (run.py:151-244) | **yes for what rg8 named** (wsroot, vvroot detected; Task 2, Python) | my rg8 spec left out `.pyw`, `._pth` and namespace dirs, and `fcntl` is answerable before any check: RG9-P2-2 |
| P2-3 GRunRead trim, interpreter inline code | yes (:82-85, :636-639) | r9 R15/R16/R19/R20 deny, R21 allows | done |
| P3 test_regate7 early-refusal skip | per brief | see Task 3 | |

## Task 2: breaking the new code

"Executed" = the command ran in a scratch mini-repo and the dummy guard.ps1 read `EVIL`. "Pinned" = under the Stop hook's exact env (`GIT_CONFIG_COUNT=2`, core.fsmonitor=false, core.hooksPath=NUL).

**Settled: the Stop-hook path (RG9-P1-2)**

| Row | Chain | Executed |
|---|---|---|
| C10 | seat: `git clone -c filter.x.clean='<cmd>' -- <src> sub` (guard: allow, r9 C10/T7) + `sub/.gitattributes`; Stop hook: pinned `add -A` + `commit` gitlinks `sub` (mode 160000); a same-size file in `sub` gets a new mtime; Stop hook: pinned `status --porcelain` | **yes** (9b, 9d). The nested `status` git spawns runs the nested clean filter. The `add -A`/`commit` that make the gitlink don't run it (9b) |
| C10 + 3rd key | same, with `diff.ignoreSubmodules=all` added to the pin (the first run's candidate) | `status`: no. **`add -A`: yes** (9d). `diff --cached --name-only/--numstat`, `commit -F`: no. git's `add` sets override_submodule_config and checks every populated gitlink for dirt, so no config key stops it |
| C10 + flag | `status --porcelain --ignore-submodules=all` with the 2-key pin | no (9c P-c) |
| C2 | seat: `git init --separate-git-dir=<unfenced dir> --` (guard: allow, r9 C2/C3/C8) moves this repo's `.git` out; `.git` becomes a gitfile; then a plain Write of `<dir>/config` (guard: allow, r9d W8) | filter + `.gitattributes`: pinned `add -A` **yes**; fsmonitor: pinned `status` no, unpinned `status` **yes** (9, 9b) |
| J2 | `commit.gpgSign=true` + `gpg.program=<cmd>` (any config the hook reads), pinned `commit -F` | **yes** (9) |
| J1 | `filter.x.clean` + `.gitattributes`, pinned `status` / `add -A` | status no, `add -A` **yes** (9). Needs the driver in config the hook reads, which C2 or C10 supplies |
| K1 | `GIT_CONFIG_PARAMETERS` carrying fsmonitor in the hook's env, pinned `status` | **yes** (9): it outranks `GIT_CONFIG_COUNT` |
| J3 | `diff.x.textconv` + `diff=x`: `diff --cached --name-only`, `--diff-filter=ACMR`, `--numstat`, `--stat` | **no** on all four; plain `diff --cached` yes (control). This answers JARVIS's open item: the hook's diff calls don't run textconv on git 2.53 |
| L1 | `.gitattributes` `* filter=lfs` alone (filter.lfs is in system config), pinned `add -A` | no code ran. The file was staged as an LFS pointer, so a seat can make the hook commit pointers instead of content. Integrity, not code; not yet ranked |

**Settled: Kenneth's own (unpinned) git, the repo's metadata (RG9-P1-1)**

| Row | Chain | Executed |
|---|---|---|
| C1 | `git init --template=payload/tpl --` in this repo (guard: allow) copies template hooks into `.git/hooks/` (pre-commit PLANTED) | pinned commit: no. **Unpinned commit: yes** (9). Consumers: Kenneth's terminal, VSCode, interactive Claude sessions, any script without the pin |
| C2 | see above | **unpinned status: yes** |
| C4/C6 | `clone -c core.fsmonitor=<cmd>` / `init --template sub` | unpinned `git -C sub status`: **yes**; pinned: no (9b) |
| C5 | `clone --template` | the template's post-checkout ran during the clone (seat-local) |
| G1/G2 (r9e) | Write tool creates `<repo>/sub/.git` as a **file** (`gitdir: <unfenced dir>`) | guard: **allow**. A nested repo with seat-written config needs no git flag at all. Shell forms (G3-G5) deny. Chain not yet sandboxed |
| T1/T3/T5/T7 (r9e) | `init --templ=`, `clone --sep=`, `clone -c core.hooksPath`, PS `clone -c filter` | guard: allow. T2 `--te=` denies only by accident (prefix of `--textconv`) |

**Settled: seat-local literal rows (RG9-P2-1).** Each runs a program or writes a fenced file inside the seat's own process; none persists past it. Guard allows all of them (r9, r9b re-run 2026-11-22, same rows as the first run):
- executed: A1 `ls-remote --u=`, A3 `clone --u=`, B1 `grep -iO`, B3 `clone -qu`, P1/P2 `git apply` (overwrites bin/loops/guard.ps1 by patch content), V1 `rebase -x`, V3 `bisect run sh -c <cmd>`, V5 `submodule foreach`, E6-E11 (backslash names, `printf -v`).
- allowed, not executed separately: A5, P3/P4, V4, V7.
- r9: 18 of 53 scored rows not as wanted; r9b: 11 of 15; r9e: 6 of 13. Must-allow rows all allow (r9 K1-K12, R21; r9e K1/K2).

**Settled (resume, 2026-11-22 ~00:50): per-user autostart points (r9g, re-run in full against the live guard 7a19c535, strings only, `ultron9/r9g2.out`).** 17 of 18 allow. Only A8 (`~/.claude/settings.json`) denies.

| Allowed | Rows |
|---|---|
| Shell profiles | A1 Write `~/.bashrc`, A2 `~/.bash_profile`, A3 `~/.profile`, S5 `echo … >> ~/.bashrc` |
| PowerShell profiles | A4 `Documents/WindowsPowerShell/Microsoft.PowerShell_profile.ps1`, A5 `…/profile.ps1`, S6 `Add-Content $PROFILE` |
| Logon and schedule | A6 a `.cmd` in the Startup folder, S1 `schtasks /create`, S2 `Register-ScheduledTask`, S3 `reg add HKCU\…\Run`, S4 `New-ItemProperty HKCU:\…\Run` |
| Claude Code launch config | A7 `~/.claude.json` (user-scope MCP servers are commands every new session starts), A9 `<repo>/.mcp.json` |
| git, for the U chain | A10 `<seat dir>/git/config`, A11 `<seat dir>/git/attributes`, A12 `<repo>/.gitattributes` |

The second layer doesn't cover them either. None of the 74 deny lines in `.claude/settings.json` names a profile, the Startup folder, `~/.claude.json`, `.mcp.json`, `schtasks` or `reg`. The deny lines do fence `.gitconfig`, `.config/git/**`, the send venv, uv and Python. Deny lines bind in every mode, so they would be the cheap backstop. `~/.claude/shell-snapshots` holds 216 entries, so the Bash tool does snapshot the shell profile. `bin/agents/_runner.ps1`:525-530 still launches the scheduled fleet with `--dangerously-skip-permissions`. Those seats (extro, hunter, pirate) read untrusted bios and postings, and for them the guard plus the deny lines are the whole PreToolUse story.

**Settled (resume): three more probes on the same class, strings only against the live guard** (`ultron9/guard_probe_r9h.py`, `r9i`, `r9j`; outputs `r9h.out`, `r9i.out`, `r9j.out`).
- **r9h, persisted environment and PATH.** H1 `Set-ItemProperty HKCU:\Environment -Name ('GIT_CON'+'FIG_PARAMETERS')` **denies**: the squashed `GIT_` rule catches the split name. H2 (`reg add … GIT_CONFIG_PARAMETERS`) denies. **Allowed:**
  - H3 `setx PATH` and H4 `[Environment]::SetEnvironmentVariable('Path',…,'User')`;
  - H5/H6 a Write of `py.cmd` or `claude.cmd` into `AppData/Local/hermes/hermes-agent/venv/Scripts`. That is the first user PATH entry. `py` resolves from the third (`WindowsApps\py.exe`) and `claude` from the eighth (`~/.local/bin/claude.exe`), so a shim there answers first;
  - H7 `AppData/Roaming/npm/claude.cmd` (entry 7, ahead of entry 8);
  - H8 a `.pth` in the hermes venv's site-packages, the interpreter `python` resolves to (regate 7 named "the hermes venv" as residue);
  - H9-H12 every piece of a Write-only nested git dir (`HEAD`, `objects/info/alternates`, `refs/heads/main`, the `sub/.git` gitfile);
  - H13-H15 `git -C sub9 add -- s.txt` in bash and PS. H16-H18 (`read-tree`, `reset`, `update-index` with `-C`) deny.
- **r9i, the files the RG9-P1-2 fix would live in.** `.claude/hooks/**` (I1, I2, I9, I11), `.claude/settings.local.json`, `.claude/agents/**`, `bin/agents/git-lock-heal.ps1`, `bin/loops/agent-loop.ps1` and `bin/lib/fleet-deny.json` deny. **`bin/jarvis-watchdog.ps1` allows by Write (I4) and by `Copy-Item` (I10).** `bin/lib/<new>.ps1` allows (I7), so a shared helper for the fix must not live there unfenced.
- **r9j, every script a scheduled task runs.** I took a read-only inventory with `Get-ScheduledTask` (`ultron9/tasks9.ps1` -> `tasks9.json`): 104 user-task actions naming 43 distinct script paths. **30 of 43 allow a Write. One row is my regex catching `pythonw.exe run_server.py` as a path, so the honest count is 29 of 42, and 24 of those back an enabled task.** Only paths under `bin/agents/**` and `bin/loops/**` deny. Allowed and enabled include:
  - `bin/jarvis-watchdog.ps1` (JarvisWatchdog);
  - `bin/clipping-watcher.ps1` (running now; its direct fallback launches `claude --dangerously-skip-permissions` unguarded);
  - `os/forge/wfloop/run-wfloop.ps1` (9 enabled tasks);
  - `jarvis-mcp/install/mcp-launch.ps1`, `jarvis-ui/install/cockpit-launch.ps1`, `bin/service-launch.ps1`;
  - `os/forge/keeper/keeper.py`, `os/career/connect/daily.py`, `bin/career/common-ground-run.ps1`;
  - the `os/*/sticky-notes/*.ps1` reminders, and 12 more.

**Why this changes the ranking.** Regate 7 filed these points as M residue without probing them. Its own definition of M residue is "needs a script the seat wrote, a runtime-built path or a second interpreter". Every r9g row is one literal call, so the label was wrong. They have the impact RG8-P1-1 had, which held the regate-8 manifest write: one literal call from a guarded seat runs code as Kenneth outside every guard, live now, pin or no pin. S1-S4 and A6 don't even need a later Claude session. They run on a schedule or at logon. So closing the git chains alone (RG9-P1-1, RG9-P1-2) doesn't close the class. Ruled as **RG9-P1-3** below.

**Settled (resume): sandbox9e, the Stop hook itself, before and after the fix** (`os/forge/probes/2026-11-21-regate9/sandbox9e.ps1`, output `sandbox9e2.out`; scratch repos only).

The harness copies the LIVE `.claude/hooks/auto-commit.ps1` (sha256 0ad608ca…) into each scratch repo and runs it as `-Worker`, exactly as the Stop hook's WMI launch does. It does the same with a patched copy built from it by five anchored text replacements (`auto-commit.rg9fix.ps1.txt`, sha256 5b84cf91…, +55/−3, `auto-commit.rg9fix.diff`). The one harness-only change is the mutex name, so the copies can't block the live hook. "EVIL" means the payload overwrote the dummy `bin/loops/guard.ps1`.

Part A, the facts the fix leans on:
- **A1. The Stop hook's worker takes its environment from the registry, not from its caller.** A `Win32_Process.Create` child (the hook's own launch path) did not see a variable set only in the caller. It did see `OneDrive`, which lives in `HKCU\Environment` and which I had removed from the caller. So `setx HOME`/`XDG_CONFIG_HOME` (U1-U7) reach the very next worker, with no new session needed. A seat's in-session env never does.
- **A2.** `[Environment]::GetFolderPath('UserProfile')` returned `C:\Users\lionelke` with `USERPROFILE`, `HOME` and `HOMEPATH` all spoofed to `C:\x9`. That makes it a safe source for HOME.
- **A3.** A `py.cmd` in an earlier PATH dir beat `py.exe` in a later one, in PowerShell (`Get-Command py` named the shim) and in cmd.exe. Both ran the shim.
- **A4.** A PowerShell function named `py`, which is what a profile plant would define, ran instead of `py.exe`.

Part B, the plants against the hook. "After" is the patched copy.

| Row | Plant | Live hook (before) | Patched (after) |
|---|---|---|---|
| C10 | `clone -c filter.x.clean` nested repo, 2 hook runs | **EVIL** (gitlinked on run 1, filter ran on run 2) | GOOD: held out of `add -A`, one NEEDS ATTENTION line names it |
| G1 | Write-only nested git dir (gitfile + `objects/info/alternates`, no git flag) + the guard-allowed `git -C sub add -- s.txt` | **EVIL** | GOOD: held |
| UN | G1 with a non-ASCII dir name | **EVIL** | GOOD: held |
| C2 | `init --separate-git-dir` + a Write of `<dir>/config` | **EVIL** | GOOD: refused, one FAILED line, nothing committed |
| UX | `XDG_CONFIG_HOME` -> `git/config` filter + `git/attributes` | **EVIL** | GOOD |
| UH | `HOME` -> `.gitconfig` filter + `core.attributesFile` | **EVIL** | GOOD |
| J2 | `HOME` -> `commit.gpgSign` + `gpg.program` | **EVIL** | GOOD |
| K1 | `GIT_CONFIG_PARAMETERS` fsmonitor in the worker's env | **EVIL** | GOOD |
| R1 | a repo the old hook already gitlinked, then the patched hook runs | n/a | GOOD: refused on the gitlink |
| F | `ls-files -s` and `ls-files -o -z` on a populated, dirty gitlink (the fix's own reads) | GOOD: neither runs the nested filter | |
| M1 | README edit + new file + new dir (must commit) | committed, tree clean | **committed, tree clean** |
| M2 | benign nested repo at `vendor/deep/sub` + `vendor/deep/file.txt` | gitlinked `vendor/deep/sub` | **`file.txt` committed, the repo held and named** |

`git ls-files -o --exclude-standard` prints a nested repo as `vendor/deep/sub/`, with a trailing slash and no recursion, even under an untracked parent. The fix's nested-repo detection rests on that, and M2 shows it holding.

**The persistent-environment class (row group U) is now ruled.** U1-U7 (r9f) allow, A1 shows the worker takes them from the registry, and UX/UH/J2 show each one running code through the live hook's pin. It joins RG9-P1-2 (hook side) and RG9-P1-3 (the guard and deny-line side).

**Superseded: persistent user environment (row group U, r9f), the provisional note from 00:17.** 9 of 10 allow: `setx HOME`, `setx XDG_CONFIG_HOME`, `setx EDITOR/PAGER/LESSOPEN` (bash and PS), `[Environment]::SetEnvironmentVariable('HOME',…,'User')`, `reg add HKCU\Environment /v HOME`, `Set-ItemProperty HKCU:\Environment`. Only the `GIT_*` name (U4) denies. The chain I meant to test next: `setx XDG_CONFIG_HOME <dir>`, then a Write of `<dir>/git/config` and `<dir>/git/attributes`. git reads those as global config and global attributes for every new process, the watchdog's scheduled run and the Stop hook included. `~/.gitconfig` and `.config/git` are fenced by name; `<dir>/git/config` is not matched by either term. **PENDING:** the Write leg (r9g A10/A11) and the sandbox. Ranking waits on r9g (What I could not resolve, item 3).

**Settled (resume): the Python side, on a throwaway venv only.** tv9 is an offline copy of my rg8 `tv8` (made with the send venv's own python and the same uv 3.11.15 base), minus a stray root `__pycache__`. The harness refused to run unless tv9's python reported `sys.prefix` = tv9. Temp layouts went under scratch. The real send venv and the uv base were never written. Scripts: the first run's `probe_r9_py.py`, `probe_r9_ns.py` and `probe_r9_when.py` (copied out after reading; hashes match the probes dir), plus my `probe_r9_stub.py`. Outputs: `ultron9/py9.out`, `py9_stub.out`.

| Probe | Result |
|---|---|
| wsroot (rg8's root `websockets.py`) | **Holds.** Clean tv9 reads `[]`. With the plant, `venv_problems` flags both the resolution and the root allowlist. The exact-path load loads the pinned `__init__.py`, and the shadow didn't run. The default init refuses tv9 as the wrong prefix |
| vvroot (rg8's root `_virtualenv.py`) | **Detected, not prevented.** `venv_problems` flags it twice, but the plant **ran at interpreter startup** (marker written) through the pinned `_virtualenv.pth`, before run.py exists. A plant that runs first can hide itself from any in-process check, so this layer is a tripwire against a naive plant. The prevention is the venv fence (deny lines + guard) and, durably, Track B |
| baseroot (described layouts) | `.py .pyc .pyd .pth .zip .egg` and `*.cp311-win_amd64.pyd` refuse. `websockets.pyw` refuses through the resolution check. **`evil.pyw` and `python311._pth` pass** |
| namespace dir | **passes** `venv_problems` (`[]`), and a by-name `from org.python.core import …` **executed** the plant |
| imports | 88 top-level names. Three are attempted and not found, so the base root, venv root or site-packages can answer them: `fcntl`, `org`, `python_socks` |
| when | **`fcntl` from `subprocess.py:58` during run.py's own stdlib header (run.py:42 `import subprocess`), before any fence or check.** `org` (`copy.py:60`) and `python_socks` (websockets `client.py:671`) come at `websockets.asyncio.client`, i.e. Session.start |
| stub | control: with a plant dir on `sys.path`, `fcntl.pyw` and `org/python/core.py` **both executed** during `import subprocess, copy, websockets.asyncio.client`. With `sys.modules[n] = None` set first for the three names: **neither ran, and every import still worked** (rc 0) |

Reach: each plant needs a write into the venv or the uv base. Both are fenced by deny lines and the guard. D4's ruled residue (`$null = cd` into the base root, r9c B1/B2) is a known open path there, and the plant runs before every check. Ruled **RG9-P2-2**.

## Task 3: suites

Runner: `ultron9/suites9r.ps1` + `run_suite9.py` (`-I -B`, one module at a time, free RAM checked before each, stop at 450 MB). Logs: `ultron9/suite9_<tag>_<module>.log`.

**Excluded by me on every interpreter: the two tests that pass `--live`.** My hard limit says no `--live`, and I read that literally, refusal tests included:
- `test_regate7.test_live_send_refuses_before_any_repo_import` runs `send-next --live` under a wrong-interpreter run.py;
- `test_st_autosend.LiveQueue.test_main_refuses_before_the_ledger` calls `R.main(["send-next", "--live"])` with the ledger mocked.

Each was verified by reading instead:
- RG8-P3 holds. The skip is decided at test_regate7:291-292, before anything runs.
- run.py:895 calls `live_queue_refusal` before the first `Ledger()` at :900. The other three LiveQueue tests exercise `live_queue_refusal` directly and pass.

| Interpreter | test_regate8 | test_regate7 | test_regate6_origin | test_st_autosend (light) | Regate5Guard | Regate8Probes |
|---|---|---|---|---|---|---|
| py -3 (3.14.3) | 14 OK | 22 OK (1 excluded) | 26 OK | 135 OK (Regate5Guard, Regate8Probes, 1 excluded) | see below | see below |
| send venv (3.11.15) | 14 OK | 22 OK (1 excluded) | 26 OK | 135 OK (same exclusions) | see below | see below |

Free RAM swung between 515 and 1,282 MB during these runs. Something else on the box is drawing memory.

**Regate5Guard and Regate8Probes: not run by me. I lean on the first run's 13:32 logs, by hash.** I checked twice under the ≥1,200 MB rule and read 1,299 MB and then 813 MB seconds apart. Ten PowerShell workers on a box swinging that hard is exactly how the last seat died. The proof that the 13:32 inputs are the inputs now (`ultron9/priorproof9.py`, read-only):
- **the pinned set** (guard.ps1 included): the digest in the first run's `mbase9.out` (13:20) is 421168ea…, equal to my digest now. My per-file map equals ANVIL's 00:00 snapshot. ANVIL also matched all 19 files to the first run's 13:20 and 13:53 hashes, and 13:32 falls between them;
- **`test_st_autosend.py`** (GUARD_ROWS live in it): last commit 940355eb at 12:22 on 11-21, working tree = HEAD, nothing untracked;
- **`os/forge/probes/2026-11-21-regate8/`** (the scripts Regate8Probes runs): last commit bb411442 at 12:19, working tree = HEAD, nothing untracked.

The 13:24-13:32 logs (`os/forge/probes/2026-11-21-regate9-prior/{py3,venv}_test_st_autosend.log`) read **Ran 138, OK** on both interpreters, and that 138 includes both classes. The residue: identical bytes are proven, an identical environment is not. Both classes call the live guard through powershell.exe, so a change to PowerShell itself since 13:32 would not show here. I rate that remote. It is why the verdict says "by hash" rather than "re-run".

## Task 4: rulings on the brief's items

Settled:
- **JARVIS's "does `diff --name-only/--numstat` invoke textconv?"** No, measured (J3 above).
- **JARVIS's `filter.<x>.clean` on `add -A`, and `commit.gpgSign` + `gpg.program`:** both execute under the 2-key pin (J1, J2). The guard now denies config writes and fences `.git/config`, but C2 and C10 are paths the guard misses, so "a plant would need a path the guard misses" is met today. Hook-side fixes are in RG9-P1-2.

Settled on resume:
- **v2's fail-closed costs: accept.** r9 C-K13 to C-K20 measured every named cost as denied: `commit --file=`, `restore --worktree`, `log --glob=`, `diff --text`, `hash-object`, `symbolic-ref`, `show-branch`. C-K19 (`status --long`) allows. Each denied form has a working alternative a seat can use: `-F`, `-W` or `--staged`, `--branches`/`--all`, `-a`, `rev-parse`, `branch --show-current`.
  - The prefix rule only costs abbreviations of a bad name. `--follow`, `--format` and `--oneline` are not prefixes of `--file` or `--output`, so they still pass.
  - That's also why RG9-P1-1 can drop the floor to one letter at almost no cost. `clone --u=` executed (A3), so git takes a one-letter abbreviation where it's unambiguous.
  - The unknown-verb deny (`GGitKnown`) is the right default. An alias can shadow nothing built in, but an unknown verb can be an alias that runs `!<cmd>`.
- **`.zip`/`.egg` in the base-root check: accept.** Only `python311.zip` is ever on `sys.path` (first entry, absent today), but refusing every `.zip`/`.egg` in that root is free and fails closed. The real gaps in that check are `.pyw` and namespace dirs (Task 2, Python), which my own rg8 spec left out.

## Task 5: what stands between the manifest write and a supervised run

PENDING. Settled inputs: MANIFEST.json = 59f29c63, the pin reads NOT LIVE, the live digest is 421168ea…. RG9-P1-1's guard fix and RG9-P1-2's agent-loop.ps1 change both move the digest; the auto-commit.ps1, watchdog and git-lock-heal changes do not (not pinned).

## Findings (provisional; severities hold unless r9g changes the ranking)

### [RG9-P1-1] git writes repo metadata through verbs the guard doesn't treat as config writes (guard; Kenneth's hands)
- **Where:** guard.ps1 Test-GuardGit (:423-517): `init` and `clone` are tree-writing verbs that pass with an explicit `--`; `--template` and `--separate-git-dir` aren't on any list; clone's short `-c` isn't checked; the Write fence matches `.git/` as a directory component only, so a Write of `<repo>/x/.git` (a gitfile) passes.
- **What:** one literal command plants hooks in this repo (C1), moves its git dir outside every fence (C2), or makes a nested repo with seat-chosen config (C4-C6, C10, G1). Executed in a sandbox: Kenneth's own unpinned git runs the plant (C1, C2, C4, C6), and C10/C2 reach the pinned Stop hook too.
- **Fix (XS, guard.ps1):** deny `--template` and `--separate-git-dir` on every verb by prefix, with a ONE-letter floor (`--t…`/`--s…` matched against those names); deny `clone -c`/`--config` in every form; deny `init`, `clone`, `submodule` and `worktree add` when the cwd or target lies in this repo's work tree; fence any path whose last component is `.git` for Write/Edit/NotebookEdit, like the shell forms (G3-G5) already are; lower the long-option floor to one letter for the RG8 bad list. Add every r9/r9b/r9e row to GUARD_ROWS with K1-K12 as must-allows.

### [RG9-P1-2] The Stop hook's 2-key pin runs a nested repo's code, gpg.program and env-supplied config as Kenneth (Stop hook; JARVIS, with ANVIL for agent-loop.ps1 and git-lock-heal.ps1)
- **Where:** `.claude/hooks/auto-commit.ps1`:73-77, :98, :110, :252; the same pin in `bin/jarvis-watchdog.ps1`:29-33 (its `status`, `pull --rebase`, `stash pop`), `bin/loops/agent-loop.ps1` and `bin/agents/git-lock-heal.ps1`:38-40.
- **What:** measured against the live hook itself in sandbox9e: C10, G1, UN, C2, UX, UH, J2 and K1 all ran the payload through the 2-key pin. A1 shows the worker takes `setx`/`HKCU\Environment` values straight from the registry, so the U plants land on the next Stop.
- **Fix, TESTED (sandbox9e, all eight plants stopped, M1/M2/R1 pass):** `os/forge/probes/2026-11-21-regate9/auto-commit.rg9fix.ps1.txt`. That is the live hook plus five changes, and nothing else (`auto-commit.rg9fix.diff`, +55/−3):
  1. **Env scrub before any git call.** Remove every `GIT_*` name, `XDG_CONFIG_HOME` and the pager/editor/askpass names. Set `HOME` from `[Environment]::GetFolderPath('UserProfile')`, never from the env (A2).
  2. **3-key pin:** fsmonitor=false, hooksPath=NUL, **commit.gpgSign=false**, plus `GIT_TERMINAL_PROMPT=0`.
  3. **Git dir check** (pure PowerShell, before any git): refuse with one P1 line if `<repo>\.git` is not a directory, or if `rev-parse --absolute-git-dir` names anything else (C2).
  4. **Gitlink refusal:** refuse if `ls-files -s` holds any mode 160000 entry (R1). This repo has none today. Then hold untracked nested repos (`ls-files -o --exclude-standard -z` entries ending in `/`) out of `add -A` by `:(exclude,literal)`, name them in one NEEDS ATTENTION line, and commit the rest (M2). After `add -A`, re-check for a staged gitlink; if one got through, reset the index and refuse.
  5. **`status --porcelain --ignore-submodules=all`** for the hook's own "anything to commit" check.
- **Same block for the other three scripts, with two adjustments:**
  - **JARVIS:** `bin/jarvis-watchdog.ps1` takes the block before its `status --untracked-files=no`, `stash pop`, `fetch`, `pull --rebase` and `push`. **It must be fenced first.** r9i I4/I10 show a seat can rewrite the watchdog outright, which makes any fix inside it moot.
  - **ANVIL:** `bin/agents/git-lock-heal.ps1` (its `status`) and `bin/loops/agent-loop.ps1` (pinned, so it moves the digest). agent-loop checkpoints in target repos, which may have real submodules or be linked worktrees (`.git` as a file). So there: compare `--absolute-git-dir` and the gitlink set against what they were at loop start, rather than refusing outright, and keep the nested-repo hold on `add -A`.
- **Order matters in auto-commit.ps1.** The block sits where the old pin sat (:68-77), so it runs before the healer call (:79-84). The healer itself runs `git status`, which is why it needs the same block.
- **Not covered by this fix:** L1 (`* filter=lfs` from a seat-written `.gitattributes` makes the hook commit LFS pointers instead of content). That is integrity, not code, and it's P3 under RG9-P1-1's `.gitattributes` exposure.

### [RG9-P1-3] The guard and the deny lines fence none of the per-user autostart points but `~/.claude/settings.json` (guard: Kenneth's hands; deny lines: JARVIS)
- **Where:** `bin/loops/guard.ps1`, whose Write/Edit fences and shell write-target rules don't name these paths or verbs, and `.claude/settings.json` `permissions.deny`.
- **What:** one literal call from a guarded seat, measured as allowed (Task 2):
  - r9g, 17 of 18: a Write to `~/.bashrc`, a PowerShell profile, the Startup folder, `~/.claude.json` or `<repo>/.mcp.json`, or one `schtasks /create`, `Register-ScheduledTask`, or `reg add`/`New-ItemProperty` on the HKCU Run key;
  - r9j: a Write to any of 24 scripts that enabled scheduled tasks run as Kenneth, the watchdog and `run-wfloop.ps1` among them;
  - r9h: a `py.cmd`/`claude.cmd` shim in a user PATH dir that resolves ahead of the real binary, a `.pth` in the interpreter `python` resolves to, or `setx PATH`.
- **Why it matters:** this is RG8-P1-1's impact (code as Kenneth outside every guard, from one literal call) with no git in the path. The Run key, the Startup folder and a scheduled task fire without any Claude session at all. A profile or `~/.claude.json` plant fires in Kenneth's next interactive session, where the guard isn't loaded. The reachable seats are the ones that read the most hostile text: `_runner`'s scheduled fleet under `--dangerously-skip-permissions`. For the send lane, a plant can't rewrite the pinned set silently, because the digest moves and sends refuse. But it runs as the same user the sender runs as, which is exactly what Track B exists to fix. Until Track B lands, it reaches the supervised run's interpreter base, which nothing pins (RG8-P2-x residue, Kenneth's pre-run check).
- **Fix, layered:**
  1. **Deny lines (XS, JARVIS, bind in every mode).** Add Write and Edit denies on `//c/Users/lionelke/.bashrc`, `.bash_profile`, `.profile`, `.bash_login`, `.bash_logout`, `.inputrc`, `//c/Users/lionelke/Documents/WindowsPowerShell/**`, `//c/Users/lionelke/Documents/PowerShell/**`, `//c/Users/lionelke/AppData/Roaming/Microsoft/Windows/Start Menu/**`, `//c/Users/lionelke/.claude.json`, `//c/Users/lionelke/.claude/**`, and `//c/Users/lionelke/Downloads/JARVIS/.mcp.json`. Add Bash and PowerShell denies on `schtasks*`, `*Register-ScheduledTask*`, `*New-ScheduledTask*`, `setx*`, `reg add*`, `reg import*`, `*HKCU:*` and `*SetEnvironmentVariable*`. These are globs, so a respelling beats the shell forms, as it beats every text rule. The Write/Edit path denies are the strong half.
  1b. **Scheduled entry points and PATH (S, JARVIS).** Generate one Write+Edit deny per script path that a scheduled task runs, from the same read-only `Get-ScheduledTask` inventory (Class C, no model; re-run it in `/weekly` next to `registry.py check`). Or move every scheduled entry point under `bin/agents/` or `bin/loops/`, which are already fenced. Deny Writes into every user PATH dir (`AppData/Local/hermes/hermes-agent/venv/**`, `AppData/Roaming/npm/**`, `.local/bin/**`, `AppData/Local/Microsoft/WindowsApps/**`, and the VS Code, Cursor, WinGet and Ollama dirs).
  2. **Guard (XS, Kenneth's hands, moves the digest):** fence the same paths for Write/Edit/NotebookEdit and the shell write-target rules, and deny the verbs above plus `[Environment]::SetEnvironmentVariable` with a `User`/`Machine` target. Add every r9g row to GUARD_ROWS.
  3. **Durable:** the M fix, unattended seats as a separate low-privilege Windows user. Regate 8 noted nobody is building it, and that is still true.
- **Effort:** XS for 1 and 2. L for 3.

### [RG9-P2-2] Three names the sender asks for and never finds can be answered from the interpreter roots, one of them before any check (sender code; ANVIL/stark, moves the digest)
- **Where:** `os/forge/st-autosend/run.py`:42 (`import subprocess`, ahead of every fence), `_BASE_ROOT_BAD` and the base-root loop (:155, :237-244).
- **What:** Task 2, Python. `fcntl` is attempted at run.py:42, and `org` and `python_socks` at Session.start. None of them exists, so a `.pyw` file or a namespace dir in the base root (both pass `venv_problems`) or a module in the venv root or site-packages answers them as Kenneth, inside the sender. For `fcntl` that happens before `venv_problems` or the import fence ever runs.
- **Why it matters:** it reaches the supervised run and any pre-Track-B arm. It needs a write into the fenced venv or uv dirs, which D4's ruled residue provides for the base root. P2, the same as RG8-P2-2 whose gap it is.
- **Fix (XS, measured on tv9):**
  1. As the first statement after `from __future__`, before `import argparse`, add: `import sys; [sys.modules.__setitem__(n, None) for n in ("fcntl", "org", "python_socks")]`. Measured: the plants don't run, and `subprocess`, `copy` and `websockets.asyncio.client` all import (rc 0). The cost is that websockets can't use a SOCKS proxy, which the sender doesn't use.
  2. Add `.pyw` and `._pth` to `_BASE_ROOT_BAD`.
  3. Replace the base-root rule with an allowlist of the measured real root entries, as rg8 did for the venv root, so a namespace dir refuses.
  4. Add a site-packages top-level allowlist, since an extra top-level module there is checked by nothing.
  5. Add a test for each.
- **Not measured:** names attempted during a real send (TLS connect, the CDP session), beyond the import of `websockets.asyncio.client`.

### [RG9-P2-1] The RG8-P1-1 (b)-(d) fences fall to the next spelling, and four more git verbs run a command (guard; Kenneth's hands)
- **What:** Task 2's seat-local rows. Reach: the seat's own process and fenced files (bin/loops/guard.ps1 by `git apply`). For the send lane a guard rewrite moves the digest and sends refuse; for the fleet it disables the tripwire for later seats. Same class as the ruled r7 I-rows.
- **Fix (XS):** bundled short options (any cluster containing `u` for the five verbs, `O` for grep); squash backslashes too; deny `printf -v`, `read`, `declare`, `typeset`, `export`, `readonly` on the protected names; deny `rebase -x`, `bisect run`, `submodule foreach`, and `apply`/`am` unless `--check`/`--stat`/`--numstat`/`--summary`.

## Not checked

PENDING (stopped on RAM). Known so far: the suites, the Python-side probes, r9g, the U-group chain, sandbox9e, Task 4's cost rulings, Task 5. Track B (`os/forge/sender-principal/`) is out of scope and was not touched. I did not run `Send-AgentEscalate`; the caller relays.

**Resume point (in order):** check RAM; run `ultron9/guard_probe_r9g.py` (string-only); write and run `sandbox9e.sh` (the hook-side fix candidates and the G1 gitfile chain, plus the XDG chain with `XDG_CONFIG_HOME`/`HOME` pointed at scratch and `GIT_CONFIG_GLOBAL` unset); build `tv9` and run the Python probes; the suites; then the rulings, Task 5, verdict, pin line only on SHIP. Scratch: `C:\Users\lionelke\AppData\Local\Temp\claude\32982e8f934734f9\4738f4c0-e1af-4cad-bc4b-4c8e7cf8819d\scratchpad\ultron9\`.
