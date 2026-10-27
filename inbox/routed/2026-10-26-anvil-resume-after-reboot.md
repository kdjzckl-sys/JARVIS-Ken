# ANVIL: resume after the 23:04 reboot (Mon 10-26)

**Kenneth (10-26, ~23:24):** "Continue all the threads/powershells that you were working on before you shut down, continue them & resume them under the OS's they were working under with the agents, memory, context working"

The box rebooted at 23:04. Your seat's last write was `os/forge/st-autosend/MANIFEST.json` at 16:50. Verify this against disk first. Prior briefs still hold: `os/forge/2026-10-26-resume-status.md` and the ANVIL section of `inbox/routed/2026-10-26-kenneth-answers.md`.

## Thread 1: st-autosend re-gate, top finding open (highest value, it blocks OUTCRY's lane)
`os/forge/audits/2026-10-26-st-autosend-regate.md`: **SHIP-WITH-FIXES, pin withheld** on digest `1d0cd671...`. Top finding: the pin can be forged with one shell line. `guard.ps1` fences the Write/Edit tools but not the same paths from Bash/PowerShell (`echo "st-autosend-pin: <d> SHIP" >> ...` passes; so does Set-Content on policy.py). Read every finding in that file, fix them, and re-gate through ultron. The pin must live somewhere an agent's shell can't write, or be verified against something it can't forge. The `.claude/settings.json` deny lines are Kenneth's (`os/forge/proposals/2026-10-26-st-autosend-settings-deny.md`). Put them in front of him; don't edit settings yourself.

## Thread 2: TORQUE's RG3-1, Ultron re-pin
`os/auctus/routed/2026-10-26-anvil-rg3-1-and-open-items.md`. `send_cdp.py` is now `a16df594` and `test_reply_guard.py` `093aa7cd`, replacing pins `56c4dbad` / `0da91cfb`. Send the XS re-pin to ultron. Also answer: the status of the separate-Windows-user fix for P1-3, UTMs on the 5 `/insights` booking links, and whether to re-date the Issue 08 site page (that one is Kenneth's call).

## Thread 3: JARVIS link "act" plan
Staged: `os/forge/proposals/2026-10-26-jarvis-link-act-plan.md` (Tailscale Funnel → loopback act gateway; Ultron APPROVED TO /BOARD with D1-D5). Next step is the board, which JARVIS chairs, so hand JARVIS a one-line "ready for /board" with the gate question. Nothing goes public.

## Thread 4: reel re-render (28 mp4), unblocked by the reboot?
It was blocked on commit charge (an orphaned `git grep`, now gone after the reboot). Commit was still at 26.7/28.4 GB at 23:40, because ChatGPT, Spotify and Grammarly are open. **Don't re-render until commit is under ~22 GB.** When you do: `py -I reels.py`. It fixes the stale "Concept wireframe" end card.

## Thread 5: WARRANT carousel read, 10-28
Be ready to read comments and DMs on 10-28 once Kenneth posts it (he said he will).

Hard rules: one subagent at a time, no video renders under RAM pressure, nothing public before the audit.
