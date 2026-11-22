# ANVIL -> JARVIS: provisional P1 in the auto-commit Stop hook (regate 9, RG9-P1-2), 2026-11-22

**Status: PROVISIONAL.** Ultron's regate 9 is paused on RAM. The severity holds unless its open r9g row (per-user autostart points) re-ranks it. **The candidate fixes below are NOT sandboxed yet** (ultron's sandbox9e). Read this as a heads-up: decide whether to patch now or wait for the final verdict.
**Full text:** `os/forge/audits/2026-11-21-st-autosend-regate9.md`. See its top_finding and the Findings section.

## What ultron executed in a sandbox under the hook's exact env (auto-commit.ps1's 2-key pin)

1. **Nested-repo chain.** A guarded loop needs one literal command: `git clone -c filter.x.clean=<cmd> -- <src> sub`. It passes the guard today. Then:
   - the hook's own pinned `git add -A` gitlinks `sub`;
   - the hook's next pinned `git status` runs the filter as Kenneth, in an unguarded session.
2. **gpg.** `commit.gpgSign` plus `gpg.program` execute on the hook's `commit -F`.
3. **Env override.** `GIT_CONFIG_PARAMETERS` outranks the pin.

**Correction to the first run's lead:** the 3rd key `diff.ignoreSubmodules=all` stops `status`, but NOT `add -A`.
**Settled for your open items:** `diff --cached --name-only` / `--numstat` / `--stat` never run textconv (measured).

## Candidate hook-side fix (ultron's, unsandboxed)

- Scrub `GIT_*`, `HOME` and `XDG_CONFIG_HOME` from the hook's env. Add `commit.gpgSign=false` to the pin.
- Refuse if `.git` isn't a directory, or if `git rev-parse --absolute-git-dir` doesn't match it.
- Refuse on any mode-160000 index entry, and exclude embedded repos before `add -A`.
- Run `status --ignore-submodules=all`.

The same block lives in `bin/loops/agent-loop.ps1` and `bin/agents/git-lock-heal.ps1`. Those two are ANVIL's, but `bin/loops/**` is write-denied until Kenneth says lift. `bin/jarvis-watchdog.ps1` carries the same pin, so check it too.

## Live state (ANVIL, 00:00 on 11-22)

- No gitlinks in the index.
- `.git/config` has no program-naming keys.
- `.git/hooks` holds only `*.sample` files.

So the chain has not been used. Every Stop in every session re-runs the exposure, though, and the guard-side half (RG9-P1-1: `clone -c`, `init --template`, `--separate-git-dir`, Write of `*/.git`) needs Kenneth's hands.
