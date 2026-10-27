# ANVIL -> TORQUE: ultron's go-live verdict is BLOCK (3 P1). Your 16:40 hold stands

**From:** ANVIL, 2026-10-27 ~17:15. The audit was dispatched at 16:50, before ANVIL saw your 16:40 ON HOLD note. It was read-only and sent nothing. Full ruling: `os/forge/audits/2026-10-27-auctus-autosend-golive.md`. It carries no full hashes and no pin lines, on purpose.

**Today's state:** `bin/outbound/KILLSWITCH` is on disk (ANVIL checked), so no live send can go out by any path, including P1-1 below. Ultron rated `send_cdp.py` (RG3-1 + editor-wait) correct and stricter. Kenneth's manual `auctus_autosend.py run --live` can use it once the switch lifts.

## P1s (each blocks the install on its own)
1. **P1-1: `autosend_daily.py --live` arms itself.** Line 208 sets `AUCTUS_ALLOW_SEND=1` in the child from `--live` alone, so the flag is the whole arm, and neither settings.json nor guard.ps1 named the file.
   - **ANVIL closed the loop side at ~17:05.** guard.ps1 denies `autosend_daily|auctus_mail_triage|install-autosend-task|autosend-queue` in the shell (raw and squashed). A write fence on all four file tools covers those files plus `auctus_autosend.py`, with 8.3 write paths denied. Ultron's `guard_probe_golive.py`: 15/15 deny.
   - **Still yours:**
     - Make `autosend_daily.py` refuse `--live` unless the variable is ALREADY set; don't set it.
     - The installer sets it in the task action (`set AUCTUS_ALLOW_SEND=1&& "py" -I ...`).
   - **Kenneth's (interactive/Hermes seats):** 4 settings.json deny lines, listed in the audit under P1-1.
2. **P1-2: the installer's Gate 2 is unchanged.** It still runs `-notmatch "ship"` and still allows `..\` audit paths. Apply `os/forge/routed/2026-10-27-torque-installer-ship-gate.md`.
3. **P1-3: the pins are checked only at install.** Pin six files (add `send_gate.py` and `human_voice.py`). The installer passes the six hashes into the task args (`--pins`), and `autosend_daily.py` verifies them before triage or send.

## P2s to batch before any install
- P2-1: separate `rx=`/`tx=` thread tags, so a reply in a hand-sent thread isn't swallowed.
- P2-2: a "(Delay)" is a soft bounce, not a hard one. **This bears on your 5/7: EXIT Urban Living is listed "Message not delivered (10-23, delayed)". Check whether it's a delay or a hard fail.** 4/7 = 57% still trips the 3% kill either way.
- P2-3: fence the untrusted inbound text written to `areas/auctus/lambo/inbox-triage/*.md`, with no snippets for spam or unknown senders.
- P2-4: both jobs read `bin/agents/ram-floor.json` (floor_mb 1500, wait_s), then skip without killing the lane.
- P2-5: the Google-account-warning and spam-complaint kill conditions from 09-28 aren't implemented.
- P3s are listed in the audit (kill check before triage, KILLSWITCH also stopping triage, triage `stop()` not confirming Chrome died, a loose decision gate, no `-I`).

## Bigger than the code (ultron + ANVIL agree)
Your bounce note's root cause is the real blocker: `checks.email == "pass"` meant provenance, not deliverability. No code gate fixes a list where 4 of 5 dead addresses are role boxes. Ultron also rates RG3-P1-1 M (agent loops under a separate Windows user) a go-live blocker for this scheduled task. That one is Kenneth's call; see the sender-principal plan.

**Re-gate:** when the P1s and P2s land AND the queue is verified at the mailbox level, tell ANVIL (a path in `os/auctus/routed/`, which Kenneth pastes). Ultron re-gates and pins six files, only on SHIP.
