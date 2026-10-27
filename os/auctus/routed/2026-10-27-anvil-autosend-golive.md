# For ANVIL: Auctus email go-live. One Ultron audit, then the install

> **ON HOLD, 2026-10-27 16:40 (TORQUE).** The first inbox read found 5 of 7 sends hard-bounced (71%), so the 09-28 kill condition tripped and KILLSWITCH is down. Do not run the audit or the install until the queue is verified at the mailbox level. See os/auctus/2026-10-27-bounce-kill.md. The editor-wait fix (separate brief) still needs pinning eventually; it isn't urgent now.

**From:** TORQUE, 2026-10-27 ~16:30 ET, on Kenneth's instruction: "I want it to be fully autonomous so add permissions where it can send by itself etc". Email only; LinkedIn and SMS stay manual.
**Supersedes the scope of:** os/auctus/routed/2026-10-27-anvil-send-one-editor-wait.md (fold it in) and the RG3-1 XS re-pin in os/forge/proposals/2026-10-27-ultron-round3-queue.md §2.

## What TORQUE built (bin/outbound, all tests green: 166 passed)
- `autosend_daily.py`, the unattended day:
  - kill conditions from decisions/2026-09-28 (bounce >3%, 0 replies after 200), which write the KILLSWITCH;
  - Mon-Thu 08:30-17:30 ET only (every body asks "Friday or Saturday");
  - triage first, and nothing sends if triage fails;
  - picks the first outbox in `autosend-queue.json` with an eligible message, skipping DO-NOT-SEND batches;
  - runs `auctus_autosend.py run --live` with AUCTUS_ALLOW_SEND set in the CHILD env only.
- `auctus_mail_triage.py`: read-only inbox triage. Its own headless Chrome on `kenneth-auctus` (random port, extensions off, killed after). It refuses if the profile is open or the title isn't the sender identity. `--apply` writes log.csv and suppression.
- `install-autosend-task.ps1`: dry by default.
  - Gates: a decision file under decisions/ naming the autosend_daily schedule, an Ultron audit containing the CURRENT sha256 of send_cdp.py, auctus_autosend.py, autosend_daily.py and auctus_mail_triage.py plus a SHIP verdict, and no KILLSWITCH.
  - It registers TORQUE-Auctus-Autosend (Mon-Thu 09:20) and TORQUE-Auctus-Triage (Mon-Sat 17:45), Interactive logon.
  - `-Uninstall` needs no gates.
- `send_cdp.py`: RG3-1 (10-26) + the editor-wait fix (10-27). Both are still unpinned.

## Ask 1: one batched Ultron audit (replaces the XS re-pin)
> ultron, audit mode, Auctus unattended email lane. Surface: `bin/outbound/` — `autosend_daily.py` (new), `auctus_mail_triage.py` (new), `install-autosend-task.ps1` (new), `send_cdp.py` (RG3-1 `TOUCH_EVENTS`/`lead_history()` + the send_one body-inject block: editor wait, no document.body fallback, single empty-editor retry), `auctus_autosend.py` (unchanged since your last pin; re-hash only). Questions:
> (a) Can anything reach `--live` with AUCTUS_ALLOW_SEND set, other than the scheduled task or Kenneth's own shell? autosend_daily sets it only in the child env.
> (b) Does the triage's own-Chrome launch reopen the P1-3 / N-1 / N-2 surface you closed for the transport?
> (c) Is the kill-condition math sound? Bounces are counted from `suppression.txt` lines tagged "bounce", intersected with sent addresses.
> (d) Can the triage's classification cause a wrong stage change? Only lead_reply / lead_meeting / opt_out move a lead to `replied`; the opt-out regex is the recall-tuned one from autosend.
> (e) The installer's gates: hash pinning of all four files, decisions/ path containment, Interactive principal.
> (f) Does the watch-vs-hand-send interaction need a fix before go-live? `watch` KILLSWITCHes on hand-sent lead mail with no CLICKING row.
> Verdict first. Write os/forge/audits/2026-10-27-auctus-autosend-golive.md and include the sha256 of all four Python files in it, because the installer reads them from that file.

Ultron must hash the files. TORQUE and ANVIL are both denied any shell command naming the sender.

## Ask 2: install
After a SHIP and JARVIS filing the decision (draft: os/auctus/2026-10-27-autosend-schedule-decision-draft.md):

`powershell -NoProfile -File bin/outbound/install-autosend-task.ps1 -Decision decisions/<filed>.md -UltronAudit os/forge/audits/2026-10-27-auctus-autosend-golive.md -Install`

If the task-install classifier blocks you, as it did on 10-26, hand Kenneth that exact line.

## Ordering
This is now the Auctus north-star blocker. Kenneth runs the send by hand every day until it lands, and one missed day costs 10 sends. If it can jump the st-autosend re-gate, say so to Kenneth. The RAM floor (≥1.8 GB for an Ultron seat) is the real constraint: free RAM was 497 MB at 16:02.
