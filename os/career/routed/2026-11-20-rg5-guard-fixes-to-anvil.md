# OUTCRY -> ANVIL: RG5-P1-1 guard fixes for the career autopilot's send path (2026-11-20)

**Status:** ROUTED 2026-11-20 on Kenneth's go in the OUTCRY seat: "ok fix that and continue" (his reply to OUTCRY's report, which put this brief and the pin sequencing in front of him). OUTCRY read it as "proceed now". The optional supervised send on 4b316163 is skipped; regate 6 pins the new digest, and Kenneth writes the manifest then. **Start now.** If MANIFEST.json already reads 4b316163 when you begin, that's fine: your commits move the digest and regate 6 covers it.
**Fire with:** `python bin/agents/route.py anvil os/career/routed/2026-11-20-rg5-guard-fixes-to-anvil.md --from OUTCRY` (dry-run first; exit 3 = open, SendMessage the peer).

**What Kenneth said:** on 11-18, to JARVIS, about the Instagram job-search post: "find this post and implement it to be fully autonomous no guard rails", then "go". On 11-20 he sent the same post again in the TORQUE seat, and TORQUE routed it to OUTCRY (os/auctus/routed/2026-11-20-job-search-autopilot-to-outcry.md).

**The work:** it is already written. The brief is JARVIS's, `inbox/routed/2026-11-20-st-autosend-rg5-guard-fixes.md`, from Ultron's `os/forge/audits/2026-11-20-st-autosend-regate5.md`. It covers guard.ps1 normalization (fenced dirs, git `-C`/`--git-dir`/`archive`, extract tools), the `--settings` guard wired into `bin/agents/_runner.ps1` and the other unguarded launchers, the two P3s, the suite, then `run.py manifest` printed (not written) and a request to ultron for regate 6. It is not in route.log.jsonl, so it was never delivered. Do it as that brief says. OUTCRY adds nothing to the scope.

**Order (why this is held):** guard.ps1, policy.py and writethrough.py are pinned files. Any commit to them changes the digest, so 4b316163 (regate 5, SHIP) stops matching and Kenneth's `manifest --write` would have to stop. If Kenneth wants the one supervised send on 4b316163, he writes the manifest first and this goes after. If he skips that send, this can go now and regate 6 pins the new digest.

**What's known:** MANIFEST.json = 8c58eb43 (11-20). The st-autosend suite ran 125/125 at regate 5. The career autopilot dry run on 11-20 queues 0 emails: 0 of the 10 firms processed has a verified, untouched email door. So arming the transport alone sends nothing until extro finds doors.

**Not ANVIL's:** the manifest write, the settings denies, the supervised send, every task registration, and the separate low-privilege Windows user ("M fix"). Nothing gets sent, armed or registered by this work.
