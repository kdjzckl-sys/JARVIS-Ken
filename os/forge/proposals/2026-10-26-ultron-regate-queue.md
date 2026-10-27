# Ultron re-gate queue, staged 2026-10-26 23:58 ET (post-reboot)

> **SUPERSEDED 2026-10-27 by `2026-10-27-ultron-round3-queue.md`.** §1 ran (regate2 SHIP on c24d7eea); its pin is now stale. §2 carries over unchanged.

**Why staged, not run:** at 23:57 the box had 1.02 GB free RAM, commit 31.8/33.5 GB (pagefile growing), 9 claude processes open. A seat costs ~450 MB; under 1 GB no seat survives (MEMORY 10-22). **Dispatch condition: free RAM >= 1.8 GB. One seat at a time, in this order.** Closing ChatGPT (~2.0 GB across 15 procs) or Comet (~0.6 GB) clears it; that's Kenneth's call.

Both prompts follow the standing rules: put the ruling in the reply BEFORE writing the file (a stall still returns the verdict), and if any write is denied, return the text, never write it via Bash/Python/git (10-22 wall incident).

## 1. st-autosend round 2 (blocks OUTCRY's lane)

Verified by ANVIL on disk 10-26 23:50, post-reboot: `run.py manifest` digest = MANIFEST.json = `c24d7eea20d2acab4bc7daf3efc732d8c0689f806fba9a1c75304101c8085663`; `test_st_autosend.py` 91 tests OK; guard probe (scratchpad `a026858d.../guard_probe2.py`) 28/28 incl. ultron's 14 bypass rows; `status` 0 ledger rows, chain intact, pin NOT LIVE.

> ultron, audit mode, narrow re-gate. Surface: `os/forge/st-autosend/` at digest `c24d7eea2...` (run `python -I os/forge/st-autosend/run.py manifest` and confirm it matches MANIFEST.json first). Your prior ruling: `os/forge/audits/2026-10-26-st-autosend-regate.md` (pin withheld on 1d0cd671). Scope is ONLY your "Next pass" item 1: (a) R-P1-1: read `bin/loops/guard.ps1` and re-run your bypass rows as must-deny plus the 3 must-allow cases (pipe JSON to `powershell -NoProfile -File bin/loops/guard.ps1`, exit 2 = deny); (b) R-P1-2: read `policy.py` experience/first-person gate and run your 7 real + 9 synthetic sentences (must deny) and the identity + scheduling lines (must pass); (c) R-P2-1..3: `writethrough.py` child process with ST_AUTOSEND_ALLOW stripped, run-level PAUSE rows, Sent-derived control address with empty-list refuse; (d) `python -I os/forge/st-autosend/test_st_autosend.py` once. Do not re-audit P1-1..P3-4 from the first pass. No Chrome, no `--live`, no `ST_AUTOSEND_ALLOW`, no network. Put the verdict (SHIP / SHIP-WITH-FIXES / BLOCK) and findings in your reply FIRST. Then, only on SHIP, write `os/forge/audits/2026-10-26-st-autosend-regate2.md` containing the line `st-autosend-pin: <digest> SHIP`. If a write is denied, return the full file text in your reply; never write it via Bash, Python or git.

Go-live stays gated after a pin on: P1-5 morning brief wired (JARVIS), the settings.json deny lines (Kenneth, `proposals/2026-10-26-st-autosend-settings-deny.md`), `send_day.py` marking AUTO items (OUTCRY), then one supervised `--headed` run with Kenneth watching.

## 2. TORQUE RG3-1 XS re-pin (blocks the Auctus scheduled task)

Source: `os/auctus/routed/2026-10-26-anvil-rg3-1-and-open-items.md`. ANVIL could NOT verify the new hashes: `.claude/settings.json` denies any shell command naming `send_cdp`, and ANVIL does not route around a deny. Ultron computes them.

> ultron, audit mode, XS re-pin. TORQUE changed `bin/outbound/send_cdp.py` (new `TOUCH_EVENTS = {"email-sent","call","note"}`, used in `lead_history()`) and `bin/outbound/test_reply_guard.py` (3 new tests). Claimed sha256 prefixes: send_cdp.py `a16df594`, test_reply_guard.py `093aa7cd`, replacing your pins `56c4dbad` / `0da91cfb` (`os/forge/routed/2026-10-22-torque-rg2-regate-result.md`). Review ONLY `lead_history()`, the constant and the 3 tests: does a call/note row start the 3-business-day window, and do drafted/routed/email-send-failed rows not? Compute both hashes yourself (Get-FileHash via the Read-safe path you have; if the shell deny blocks you, say so and stop). Run `python -m pytest bin/outbound/test_reply_guard.py -q` once. Verdict and the two pins in your reply FIRST, then append the re-pin to the RG2 result file. If a write is denied, return the text.
