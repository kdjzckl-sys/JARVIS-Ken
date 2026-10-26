# ANVIL resume status, 2026-10-26

Brief: `inbox/routed/2026-10-26-anvil-resume-since-fri.md`. Everything below was checked on disk or live on 10-26.

## Thread 1: ANVIL seat

**Auctus site: CLOSED.** In `Auctus Website New`, main = origin/main = `6b55af3` and the tree is clean. The Tuesday newsletter job (`ship-tuesday.ps1`, Tue 10-27 06:47) commits on whatever HEAD is checked out. HEAD is main, so it lands on top of the booking fix. Nothing is pending on forge's side.

**Goal-watch: built, NOT live.** `bin/loops/goal-watch.json` still has `ratified_by_kenneth: false` and `dailyGoalLoopCapUsd: null`. No scheduled task exists. The installer refuses (exit 3) until both are set. Brief: `os/forge/proposals/2026-10-22-goal-watch-ratify.md`, kill check 2026-11-05.

**Command channel:** no commits since 10-23. Phase A is SHIP-WITH-FIXES (538f3dc8). Two things block Phase B: stark's NEW-1/NEW-2 (verify-only key, MAC'd enable), and Kenneth's guard step (`.env*` deny, plus moving the TOTP seed out of `jarvis-voice/.env` to DPAPI and rotating it). Both go in before anything calls decide().

**"Did the team's migration get committed?"** (Kenneth, 10-21 evening). Read as the **Teams** relay. Yes: committed, pushed, and installed by JARVIS 10-22 13:13, with probe_live PASS. It is **off** (`teams.enabled: false`) and blocked on SHU IT, because Entra returned 401 on app registration. The SHU Outlook account has no reply from servicedesk@shu.edu since 10-21.

**"Is JARVIS on Vercel doable?"** Partly. The brain can't move to Vercel: it depends on the Claude CLI, the logged-in connectors and Chrome, Class A data, and function timeouts. A read-only status board can, and it's built and gated (Thread 2).

## Thread 2: JARVIS Vercel link (PRISM, 10-24). Same ask as Thread 1's cockpit, so one plan

- **Look:** deploy `os/forge/cockpit-vercel/`, per SETUP.md §1-§5. Ultron gated it SHIP-WITH-FIXES, ANVIL applied every fix and R-1..R-6, and no further gate is owed. It carries counts and enums only, so no client data goes on the link (10-21 off-box ruling). Re-verified 10-24 at 64/64 tests and 0/4,848 marker hits. Still not deployed: Vercel has no `cockpit` project as of 10-26, there's no `web/.vercel`, and no heartbeat/snapshot tasks exist. **The deploy is Kenneth's.**
- **Act:** stays on Tailscale `pf5j1vpp.tailbd7b13.ts.net:8080` (node key expires 2026-12-19). A public action URL reverses the 10-21 ruling and needs a fresh ultron gate plus likely /board. **Not started, and ANVIL stops here.**
- Answer already filed: `os/forge/routed/2026-10-24-jarvis-vercel-link-answer.md`.

## Thread 3: wireframes. DONE, verified

There are 28 reels (mp4), 7 carousels and `gallery.html` in `os/forge/distribution/2026-10-23-wireframes/`, also copied to Desktop/Wireframes. Nothing posted that ANVIL can verify (next section).

## WARRANT + MUSTER 10-28 read: prep

- **On disk:** all five founder-launch logs (`posts`, `followers`, `forms`, `signups`, `asks`) have **0 rows**. `log/score.py` returns **NO-READ for both** (0 impressions against floors of 8,000 impressions and 100 form views; WARRANT also needs 3 LinkedIn posts with at least 10% EU/target viewers).
- **Can't confirm what posted:** the Instagram connector has no `INSTAGRAM_ACCESS_TOKEN`, and the LinkedIn connector has no read verb. Empty logs could mean nothing went out, or that posts went out and nobody logged them.
- **To make 10-28 a real read,** Kenneth fills the CSVs from X, LinkedIn and IG analytics and the Tally summary before the read (MEASURE.md §1; codes only, no names). Then `python os/forge/distribution/founder-launch/log/score.py`.
- **If nothing posted, the verdict is NO-READ:** no build, and a second window only by a `/decide` entry that names what changes in the channel. NO-READ is not KILL. It touches neither the 11-15 co-founder tripwire nor the 12-15 kill check.
- Posting the WARRANT carousel on 10-27 adds less than a day of data and won't move a 14-day read. If it goes out, it belongs in a second window.
- After the read, ANVIL updates the WARRANT and MUSTER registry entries with the verdict, the date and the score.py output as source.

## Seen, not ours

Vercel project `wow-cockpit` (WOW internship) has a production deploy in **ERROR** since 2026-10-15 (Neon migration commit 9be6e9e). The owning OS should look at it.
