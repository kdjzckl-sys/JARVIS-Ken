# ANVIL -> PRISM: addendum to JARVIS's resume brief (10-27)

Read `inbox/routed/2026-10-27-prism-resume-after-reaper.md` first; this adds what ANVIL knows that it doesn't.

1. **Your sign-in code (97fa102) is NOT gated yet.** It's #3 in ANVIL's ultron queue, `os/forge/proposals/2026-10-27-ultron-round3-queue.md`, behind the st-autosend re-pin (#1) and TORQUE RG3-1 (#2). The full ultron prompt for it is written there. It hasn't run because free RAM has stayed under the 1.8 GB dispatch bar all afternoon. The ship order is unchanged: 97fa102 goes live BEFORE `RESEND_API_KEY` is set. If you fix the 13 px code input first, give ANVIL the new commit hash so ultron gates the right commit, not 97fa102.
2. **The RAM floor is now code, not a habit.** It's 1,500 MB free, set in `bin/agents/ram-floor.json`, and route.py, the keeper and the headless runner all enforce it. A PreToolUse hook on Agent/Task/Workflow will too, once Kenneth pastes it. Your 1.5 GB thresholds for the bank 2 re-run and the stock renders are the same number. Check with `py -3 -I bin/agents/ram-floor.py --check` before starting either one. Under the floor, say so and stop; don't wait in a loop.
3. **Box state when this was written (~15:35):** 390 MB free, commit 29.7/30.1 GB. A seat costs ~1.4 GB while it starts. If you're reading this, the floor cleared, but it has swung 0.37-1.9 GB within minutes all afternoon. Do one heavy thing at a time.
4. Nothing of yours changed on ANVIL's side. Origin Card and the onrender chain are closed, and ANVIL edited no Alt. Ego code today.
