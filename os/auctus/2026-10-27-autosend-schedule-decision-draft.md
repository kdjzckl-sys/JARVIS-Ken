# DRAFT for JARVIS to file as decisions/2026-10-27-auctus-email-autosend-schedule.md

> **HOLD, 2026-10-27 16:40:** don't file this yet. Its own kill condition tripped the same afternoon: 5 of 7 sends hard-bounced. KILLSWITCH is down. Re-file after mailbox-level verification (os/auctus/2026-10-27-bounce-kill.md).

**Status:** drafted by TORQUE. Kenneth gave the instruction in chat on 2026-10-27; JARVIS files it, because TORQUE is walled out of decisions/.
**Supersedes, in part:** the TORQUE seat hard rule "Nothing auto-sends. Every channel agent drafts; the send verb is Kenneth's." That rule now holds for every channel EXCEPT email through the send gate. **Builds on:** decisions/2026-09-28-auctus-email-auto-send.md (auto-send ratified, run by hand until now) and os/auctus/2026-10-21-autosend-proposal.md (the schedule, staged).

## Kenneth's words
2026-10-27: "I want it to be fully autonomous so add permissions where it can send by itself etc"

## Decision
Auctus cold email may send on a schedule with no human at the keyboard. `bin/outbound/autosend_daily.py` runs Mon-Thu at 09:20 ET from the scheduled task `TORQUE-Auctus-Autosend`. Each run:
1. triages the Auctus inbox (`auctus_mail_triage.py --apply`), so replies freeze leads first;
2. sends up to `daily_cap` from the first outbox in `bin/outbound/autosend-queue.json`.

A second task, `TORQUE-Auctus-Triage`, runs Mon-Sat at 17:45 ET and only reads. Both tasks are installed by `bin/outbound/install-autosend-task.ps1`. The installer refuses until Ultron's audit pins the current hashes of all four files on the send path.

## What does NOT change
- **LinkedIn stays manual, permanently.** There's no API, and scripting the logged-in session risks the account. That's the kernel rule in CLAUDE.md §6. LinkedIn-opened leads ran 89/213 vs 0/66 for cold email, so it's the best channel and the one to protect.
- **SMS stays manual and consent-gated** (TCPA).
- **Replies stay human.** lambo owns every reply, and nothing auto-replies to a lead. A human reply moves the lead to `replied` and out of every outbound queue.
- **Every message still clears** the send gate (provenance, suppression, CAN-SPAM, human-voice), the per-message inbox reply guard, the exact-recipient check, and Sent-folder reconcile.
- **`daily_cap` stays 10** until the deliverability review. Raising it is Kenneth's call.
- **A batch folder holding DO-NOT-SEND.md is never sent.** A new batch joins the queue only after its dry run shows ALLOW.

**Kill condition:** hard-bounce rate above 3% of sent addresses, OR 0 replies after 200 sends, OR any Google account warning or spam complaint. On the first two, `autosend_daily.py` writes `bin/outbound/KILLSWITCH` itself and the lane goes back to drafts. The third is Kenneth's to drop.
**Kill check:** 2026-11-10

## Open risk accepted with this decision
- **P1-3 (Ultron 10-21):** the sending identity's mailbox is reachable by any local process running as Kenneth. The separate-Windows-user fix isn't built (ANVIL plan: os/forge/proposals/2026-10-26-sender-principal.md; every step is an admin action). Text: os/auctus/2026-10-21-send-identity-admin-risk.md.
- **Box availability:** the tasks run only while Kenneth is logged on. A sleeping box skips the day (StartWhenAvailable catches up; outside the window the runner skips).

## Kernel edits this implies (JARVIS's pen)
- The auctus manifest / TORQUE seat hard rule: change "Nothing auto-sends" to "Nothing auto-sends except Auctus email through bin/outbound (decisions/2026-10-27-...)". Keep "No headless-scheduled LinkedIn actions" verbatim.
- No `.claude/settings.json` change is needed. The scheduled task runs Python directly, outside Claude's permission layer. The deny on shell commands naming the sender stays, so no agent session can trigger a send.
