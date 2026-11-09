# ANVIL-KEEL resume pointer (2026-11-09)

For the next keeper revive of the **ANVIL-KEEL** seat. Check `~/.claude/sessions/<pid>.json` "name" first: if it says ANVIL (not ANVIL-KEEL), you are the main seat and this file is not your thread. The main seat's pointer is `2026-11-09-anvil-resume.md`.

Session chain: df4e0a6e (died 14:17, battery) -> 3824f472 (revived 14:55:30 from RAM-WAIT, pid 29176).

## The thread: Keel re-pitch, Pitch Council round 2

- Kenneth's standing instruction (11-08 01:25 ET): "ok make there is enough space and ram do the repitch to the council". Plan and rules: `os/forge/ventures/keel/council/2026-11-07/RUN.md`.
- Round 1 (PITCH v2) is DONE: 7/7 sealed and unsealed together, CROSSREAD.md written. The key is in `os/forge/2026-11-07-keel-council-seals.md`.
- Round 2: **graham DONE**, sealed 11-07 19:33. **Six left, in this order: thiel, bezos, jobs, andreessen, hoffman, musk.** One at a time, each sealed as it lands.
- Seat prompt, ready to fill in: `os/forge/ventures/keel/council/R2-PROMPT-2026-11-07.md` (graham's verbatim, `{seat}` placeholder, with the PRODUCT.md isolation clause added). subagent_type `pitch-seat`.
- Gate before EACH seat: preflight GO, commit < 88%, >= 2,600 MB free, two clear reads in a row.
- After musk: tally.py, then VERDICT.md. Its procedure disclosure must say: sequential seats with sealing, and that PITCH v2 was judged, NOT PRODUCT.md. Then update the keel entry in the registry with the date and the source.

## Box at 15:15 (why nothing ran)

- preflight HOLD: free 658 MB, commit 85.8%, **C: 571 MB** (under 1 GB, so the pagefile can't grow).
- The pagefile is 17.4 GB allocated / 1.9 GB used. OUTCRY's Opus startup-programs workflow started 14:58 (~25 min on 11-08).
- The 11-08 disk-clean.py (df4e0a6e scratchpad) now finds only about 370 MB (`claude/` 362 MB). The auto-mode classifier blocks even its dry run. It is Kenneth's to run.
- Gate watcher (`scratchpad/gate-wait.sh`, 2-min poll, 3 h cap) was armed 15:2x. Claude Code's memory-pressure reaper killed it (902 MB free, commit 89%). Do NOT re-arm it unless Kenneth asks. No seat has run.
