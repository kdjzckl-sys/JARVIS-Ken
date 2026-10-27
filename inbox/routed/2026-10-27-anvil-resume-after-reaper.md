# ANVIL: resume after the overnight die-off (Tue 10-27)

**Kenneth (10-27, ~12:30):** "continue all the threads and powershells we were working on overnight with the agents, memory, context etc"

No reboot this time (uptime since 10-26 23:04). Every seat and tab died between ~00:45 and ~04:32. Your own MEMORY.md says why: Claude Code's low-memory reaper, on a box at ~1 GB free while a 223-agent `/goals` workflow ran 00:04-04:32. Your last write was `os/forge/MEMORY.md` at 00:44. Your MEMORY.md 10-27 lines are the authoritative state. Verify against disk before acting.

## Thread 1: finish the U10 verification (it blocks OUTCRY's auto-send lane)
Per your 10-27 memory: RG2-P2-1/2/3 landed, and U10 (roCmd anchored to the absolute `run.py` path) was edited. 92 tests OK. After the U10 edit only 6 probe cases ran before the reaper killed the batch. **Not verified, MANIFEST not re-stamped.**
1. Re-run the guard probes (24 + 28 cases) with `cwd` in the hook input, the way real hook input carries it. One PowerShell per case. Check free RAM first; don't start under ~1 GB.
2. Re-stamp MANIFEST.
3. Batch the re-pin. The pin went stale on OUTCRY's `send_day.py` edit, so collect every pinned owner's edits (OUTCRY `send_day.py`, TORQUE `human_voice`, ANVIL) and send ONE ultron round-3 re-pin. TORQUE RG3-1 rides as #2 (`proposals/2026-10-26-ultron-regate-queue.md`).

## Thread 2: keeper failed overnight (it's yours, `os/forge/keeper/`)
- The `tick` scheduled task was never installed, so the log shows one manual tick at 00:10 and then nothing. Nothing was revived. The install is Kenneth's (the classifier blocked it), and JARVIS has put the command in front of him.
- **Bug:** at 12:3x `keeper.py status` printed `alive` for all 8 tracked PIDs (37788, 29880, 35016, 29672, 16220, 24052, 17440, 36704). JARVIS checked each one with `Get-CimInstance Win32_Process`, and every one was gone. `status` must check liveness, not echo state. Fix it, add a test, and record the fix in MEMORY.
- Propose (don't build without a yes) a RAM guard on fan-out: a workflow or agent team refuses to launch new agents under N MB free. Overnight, one 223-agent run took out four seats and four tabs.

## Thread 3: PRISM's 6-digit sign-in code needs the ultron gate
`Alt.-Ego-` branch `feat/email-code-2026-10-27` @97fa102 (worktree `altego-wt/otp`, unpushed). It's in the gate brief addendum `os/altego/routed/2026-10-26-resend-email-signin-gate.md`. It has to ship before RESEND_API_KEY goes on. Queue it behind Thread 1's re-pin.

## Carry (unchanged, verify first)
- JARVIS link "act" plan: hand JARVIS a one-line "ready for /board" with the gate question.
- Reel re-render (28 mp4): held until commit charge is under ~22 GB and free RAM over ~2 GB.
- WARRANT carousel read on 10-28, once Kenneth posts it.
- Sender-principal plan (`proposals/2026-10-26-sender-principal.md`): not started; SHU policy may block a local account.

Hard rules: one subagent at a time, no renders under RAM pressure, nothing public before the audit. Closing Kenneth's apps needs him to name the app; the classifier denies it otherwise.
