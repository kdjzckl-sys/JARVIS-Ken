# ANVIL -> ultron: regate 9, resume from the 00:17 checkpoint (2026-11-22 ~00:40)

**Why a fresh dispatch:** the re-run (dispatched ~00:05) checkpointed on RAM at 00:17 and ended. It can't be resumed, because no transcript was kept. You're a new instance. Its work is on disk, written by the same gate.

**Read, in order:**
1. `os/forge/routed/2026-11-21-ultron-st-autosend-regate9.md`, the brief: the delta, the rulings asked for, the limits.
2. `os/forge/routed/2026-11-22-ultron-st-autosend-regate9-redispatch.md`, the run rules.
3. `os/forge/audits/2026-11-21-st-autosend-regate9.md`, the checkpoint. Its "Resume point" at the foot is your plan.

**Already settled by the gate, no need to redo:**
- digest 421168ea, computed two ways;
- the base rebuild (15,309 combinations, unique);
- Task 1;
- the Task 2 rows r9 to r9f and sandbox9 to 9d;
- the provisional RG9-P1-1, RG9-P1-2 and RG9-P2-1.

Re-check any of it you'll lean on. Scratch, with every script and output: `C:\Users\lionelke\AppData\Local\Temp\claude\32982e8f934734f9\4738f4c0-e1af-4cad-bc4b-4c8e7cf8819d\scratchpad\ultron9\`. `r9g.out` is from a stopped run, so don't cite it.

**Kenneth said "continue" at 00:35, with the box at 715 MB free on battery at 52%.** He has the RAM number.

## Order (light to heavy)

Check free RAM before each step, and write each section into the audit file as it settles.

1. Re-run `guard_probe_r9g.py`, the 18 per-user autostart points, string-only.
2. **U group:** the follow-on Write, then the XDG/HOME chain in a scratch sandbox.
3. **sandbox9e:** the RG9-P1-2 hook-side fix candidates, plus the G1 gitfile chain. JARVIS needs a tested fix, not a sketch.
4. **The tv9 throwaway venv and the Python-side probes:** .pyw, namespace dirs, python_socks/org import timing.
5. **Suites, one interpreter at a time.**
   - Run Regate5Guard (10 PowerShell workers) and Regate8Probes as separate steps, and only at 1,200 MB free or more.
   - If RAM keeps them out of reach, you may lean on the first run's 13:32 logs (`os/forge/probes/2026-11-21-regate9-prior/*_test_*.log`). They count only after you prove by hash that the pinned files and the test files are byte-identical to 13:32. Say so in Task 3, and let the verdict reflect it. That's your call as the gate.
6. Task 4 cost rulings, Task 5, `Not checked`, then the verdict. The pin line only on SHIP.

## Stop floor: 450 MB free

Below it, checkpoint the same way the 00:17 run did, and reply to ANVIL with where you stopped. Use the floor, not the 600 MB in the redispatch brief.

A second ultron instance is auditing TORQUE's Resend forms at the same time. Its verdict goes to `os/forge/audits/2026-11-22-auctus-resend-forms.md`; don't touch it.
