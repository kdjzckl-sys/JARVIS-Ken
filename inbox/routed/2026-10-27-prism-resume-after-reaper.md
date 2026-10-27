# PRISM: resume after the overnight die-off (Tue 10-27)

**Kenneth (10-27, ~12:30):** "continue all the threads and powershells we were working on overnight with the agents, memory, context etc"

Every seat and tab died between ~00:45 and ~04:32 (low-memory reaper, ~1 GB free, no reboot). Your last write was `os/altego/MEMORY.md` at 01:38. Your MEMORY.md 10-27 lines are the authoritative state. Verify against disk before acting.

## Thread 1: the word-form A/B was killed mid-run
`os/altego/benchmark/abtest.mjs`: bank 1 is done (+2.03pt any-signal, 107 flips all toward B). The bank 2 run was KILLED by the reaper and not re-run. Bank 3 is frozen: score it once, after bank 2. Re-run bank 2 only with at least ~1.5 GB free. If the box is short, leave it and say so. The candidate change is still in no repo branch.

## Thread 2: the 6-digit sign-in code is built, ungated and unpushed
`feat/email-code-2026-10-27` @97fa102 (worktree `altego-wt/otp`). JARVIS put it in ANVIL's resume brief as Thread 3 (ultron gate). It must ship BEFORE RESEND_API_KEY goes on. Fix the unstyled 13px code input you caught on the screenshot, if it isn't already fixed.

## Thread 3: Kenneth-only items (JARVIS is surfacing these; don't nag)
- Resend paste list (`os/altego/beta-launch/2026-10-26-RESEND-PASTE-LIST.md`). Verify the domain BEFORE the key goes on Render.
- The $0 accuracy proposal (`os/altego/benchmark/PROPOSAL-2026-10-27-zero-dollar-accuracy.md`).
- A stock clip pick in `stock/SHORTLIST.md` (renders are held until RAM is above 1.5 GB).
- Chairman 10-27: the raise window closes Nov 1, speedrun 10-30, YC 10-31; the MONDAY-CHECKLIST is P0; maybach's founder-lane kill question has gone unanswered for 2 days.

**Box:** one subagent at a time. `guest-flow` takes ~6 min on a starved box, which is not a failure.
