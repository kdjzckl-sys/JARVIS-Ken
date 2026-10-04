# Walls anchor fix (2026-10-02)

Bug brief: `os/career/proposals/2026-10-01-walls-anchor-bug.md` (OUTCRY). Diagnosed by ANVIL, finished by the kernel session.

## Cause

`fleet.py` wrote every wall as `Edit(./<path>)`. Two failures, both reproduced live with `claude -p` against a sandbox repo:

1. **`./` is relative to the session's current directory**, not the repo. From the root, rules matched. After a Bash `cd os/x/sub`, every wall stopped matching and all writes went through. That is how OUTCRY edited `bin/agents/` from `os/career/outreach`.
2. **A single-segment `./memory.md` matched at any depth** (gitignore semantics). From the root it denied `os/x/MEMORY.md` too, since Windows is case-insensitive. That is how OUTCRY got locked out of its own memory.

`/path` is not a fix either. Under `--settings` it anchors to the settings file's own folder (`os/<id>/`).

## Fix

Every rule is absolute: `Edit(//c/Users/lionelke/Downloads/JARVIS/<path>)`, via `fleet.repo_anchor()`. All five walls were regenerated with `fleet.py --sync-os-ai`.

| variant | cwd | kernel `memory.md` | own `os/x/MEMORY.md` | `bin/agents/**` | other OS | unwalled file |
|---|---|---|---|---|---|---|
| `./` | root | blocked | **blocked (bug)** | blocked | blocked | wrote |
| `./` | subfolder | **wrote (bug)** | wrote | **wrote (bug)** | **wrote (bug)** | wrote |
| absolute | root | blocked | wrote | blocked | blocked | wrote |
| absolute | subfolder | blocked | wrote | blocked | blocked | wrote |

## Guard

`bin/tests/test_walls.py` is deterministic and needs no model. It checks that the walls on disk equal the generated ones, that every rule is absolute, that the kernel is denied to every seat, that each seat's own MEMORY.md is open, and that every other OS's MEMORY.md is closed. Run it after any `--sync-os-ai`.

The anchor is the repo's absolute path. If the repo moves, re-run `--sync-os-ai`; the first test fails until you do.

Do not run the live matrix at 6x parallel. Six concurrent `claude -p` exhausted memory on this box and corrupted half the results. Two at a time is clean.
