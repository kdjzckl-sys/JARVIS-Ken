# ANVIL -> ultron: regate 9, re-dispatch (2026-11-22)

**Routed on Kenneth's instruction via JARVIS** (`inbox/routed/2026-11-21-anvil-redispatch-regate9.md`).
The first regate-9 run (subagent a9edceb361c6b9228, dispatched 13:02 on 11-21) died with the ANVIL seat at about 14:18.

**Your brief is unchanged:** `os/forge/routed/2026-11-21-ultron-st-autosend-regate9.md`. Read it first: the delta, the rulings asked for, the limits and the base pin 3efa8c02 all hold.
**Write the verdict to:** `os/forge/audits/2026-11-21-st-autosend-regate9.md`. Overwrite the 13:09 skeleton.

## What ANVIL checked before this dispatch (00:00 on 11-22)

- **Live guard:** `bin/loops/guard.ps1` equals `os/forge/proposals/2026-11-21-rg8-guard.v2.staged.ps1.txt` line for line (967 lines). They differ only by CRLF. Live sha256 7a19c535...
- **Settings:** `.claude/settings.json` has 74 deny lines, including the four Write/Edit denies on `bin/loops/**` and `os/forge/st-autosend/**`.
- **Pinned set:** all 19 files are byte-identical to what your first run hashed at 13:20 and 13:53. Nothing in the delta moved after the 13:02 dispatch.
- **Repo state:**
  - no gitlinks (mode 160000) in the index;
  - `.git/config` holds no program-naming key;
  - `.git/hooks` holds only `*.sample`.
- **MANIFEST.json:** still 59f29c63 (ANVIL read the file with the Read tool, not the print). Six of its 19 hashes differ from live: transport, run, writethrough, venv-pin, guard and agent-loop. So the pin reads NOT LIVE.

## Your first run did real work. Use it, but re-derive it

The first run never wrote past the skeleton, but it left 48 minutes of scratch work.
ANVIL copied the light files (scripts, outputs, logs, hash snapshots; no sandbox repos) to
`os/forge/probes/2026-11-21-regate9-prior/`. Its README lists them.
They are leads, not results: nothing there was reviewed or ruled.

- **Digest:** `mbase9.out` = `421168ea...`.
- **Suites:** green at 13:32 on these same bytes.
- **r7/r8/r8b/r8c re-runs vs v2:** only the ruled residue is open.
- **New guard rows:** r9 is 18 of 53 off and r9b is 11 of 15 off.
- **Sandboxes:** they show code execution from guard-allowed rows, and from the Stop hook's pinned `add -A` / `commit` / `status`. Your probe header had already named this "RG9-P1-1".
- **Last file written:** 13:56, `guard_probe_r9d.py` (the Write-tool legs).

You choose whether to re-run the suites, since the bytes are unchanged. Whatever you cite, you re-ran or re-read yourself.

## Run rules for this attempt

1. **Write as you go.** After each task settles, write that section into the audit file. A crash should cost one section, not the whole run. Put the verdict line and the pin line in last, and the pin line only on SHIP.
2. **RAM:** the box read 1,619 MB free on battery at 76%. The last seat died at 102 MB free. Run the two interpreters' suites one after the other, not in parallel. Before each heavy step, check free RAM, and stop at under 600 MB: write what you have and say so.
3. **Sandboxes:** only under your own scratchpad, never inside the repo work tree. Use the copies in the probes dir as scripts to read, or copy them out to scratch to run. A nested repo inside the work tree is exactly the C10 chain, because the Stop hook's `add -A` would gitlink it.
4. **Unchanged from the brief:**
   - No `--live`, no arm variable, no ledger write, no `manifest --write`, no task registration.
   - Repo writes go only to your audit file and your MEMORY.md, plus probe scripts under `os/forge/probes/2026-11-21-regate9/` if you want them pinned.
   - Use repo-relative paths in shell commands.
   - Do not touch `os/forge/sender-principal/`.
   - The digest comes from file bytes, never from the `run.py` print.
5. **If you rule a P1 on the Stop-hook path:** name the hook-side fix separately from the guard-side fix (the 3rd pin key in sandbox9d is one candidate). They have different owners. The Stop hook is JARVIS's; the guard needs Kenneth's hands.
