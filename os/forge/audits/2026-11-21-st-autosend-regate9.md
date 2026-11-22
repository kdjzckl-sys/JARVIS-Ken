---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-21
scope: Ninth re-gate (delta re-pin) of os/forge/st-autosend, the RG8 fix batch, against the regate-8 pin 3efa8c02. Re-run 2026-11-22 after the first run's seat died. IN PROGRESS.
verdict: PENDING
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 0
vision_topics: 0
top_finding: PENDING
---

# S&T Gmail auto-send: ninth re-gate, 2026-11-21 (re-run 2026-11-22)

**Status: in progress. No verdict yet. No pin line.** Sections are filled as each one settles.

## What I could not resolve (read this first)

PENDING

## What ran

Everything was read-only on the repo. No `--live`, no arm variable, no ledger write, no `manifest --write`, no task registration, no send. The `Bash(*st-autosend*manifest*)` deny was not routed around: the digest comes from file bytes.

- **First run's residue** (`os/forge/probes/2026-11-21-regate9-prior/`) was used as leads only. Every row cited below was re-run or re-read in this session.
- **Digest, two independent implementations, 2026-11-22:**
  - `ultron9/mbase9r.py` (scratch, Python): parses PINNED from the live run.py (19 files, same set as the 59f29c63 MANIFEST), hashes the bytes, digests them the way `run.py manifest()` does (run.py:589-595: sha256 of `json.dumps({posix rel: sha256}, sort_keys=True)`).
  - `ultron9/digest_ps.ps1` (scratch, PowerShell `Get-FileHash`, ordinal key sort, JSON built by hand). No Python in the path.
  - Both give **`421168eaee19703aaa0b2b0ef22d605af8d17326614799731cb8241ca46e3fb7`**. The per-file map equals ANVIL's 00:00 snapshot (`base9-recheck/live-files.json`) exactly, and the first run's `mbase9.out`.
- **Base rebuilt.** Candidates per file = the 59f29c63 MANIFEST hash, every `git show` and `git cat-file --filters` blob since commit 9258f9e5 (no time window, unlike the first run), and the live bytes. 15,309 combinations, exactly one digests to 3efa8c02. Against it, four pinned files moved:
  - `bin/loops/guard.ps1` 6eede15f… (26dd2498, smudged) -> 7a19c535…
  - `bin/loops/agent-loop.ps1` 96fdda27… (= rg7; d1278765, smudged) -> 0346fc2c…
  - `os/forge/st-autosend/run.py` 1319977d… (61d506ff) -> 9b575c0f…
  - `os/forge/st-autosend/transport.py` cc881d90… (b6658863) -> 931ae009…
  - writethrough.py and venv-pin.json moved in rg8 and not since. The other 13 are unchanged since rg7.
- **MANIFEST.json** on disk reads 59f29c63 and self-verifies. The pin reads NOT LIVE.

- **Sandboxes** (2026-11-22, scratch only: `ultron9/sb9*`, a stand-in `GIT_CONFIG_GLOBAL`, a dummy `bin/loops/guard.ps1` that reads `EVIL` when the payload ran). I copied the first run's `sandbox9.sh`, `9b`, `9c`, `9d` out of the probes dir after reading them, and re-ran all four. git 2.53.0.windows.2, git-lfs 3.7.1. Results are in Task 2.

PENDING (suites, guard probes)

## Task 1: the RG8 fix items, against what I asked for

PENDING

## Task 2: breaking the new code

PENDING

## Task 3: suites

PENDING

## Task 4: rulings on the brief's items

PENDING

## Task 5: what stands between the manifest write and a supervised run

PENDING

## Findings

PENDING

## Not checked

PENDING
