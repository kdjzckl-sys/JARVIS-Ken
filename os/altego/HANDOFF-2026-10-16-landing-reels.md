# Handoff 2026-10-16: simple landing, reel stress test, UI libraries

PRISM session, 2026-10-16. Parked by Kenneth: "we will comeback to this, save the chat and the outcome and think how we could've got to the outcome faster". Full transcript: https://claude.ai/code/session_01Bi3TbbRCiyedDPK9MfFdKy

## What Kenneth asked (his words, in order)

1. "do some type of stress testing on the reels we have for alt.ego ... to see which format works that can generate traffic to the actual web app for testing, make the landing page real simple like my auctus landing page. I'll get anvil on expanding his frontend design/ux library"
2. "pull the landing page up, no hardcoded numbers I'll do the test and see how long it takes"
3. "add aspects of the old landing page and see if there are any ui/ux libraries that will look good for alt.ego"
4. "ok do that" (hand the shortlist to ANVIL, start Motion)
5. "pull it up local host"

## Outcome

| Thing | State | Where |
|---|---|---|
| Simple landing | BUILT, NOT PUSHED. Auctus structure (sticky nav, hero + facts, cards, 3 steps, FAQ, close) in Alt. Ego's own skin. No hardcoded numbers. Brings back from the long page: constellation, "Self-help grows you sideways", world SVGs + questions, receipts + "debt" quote, manifesto. Telemetry, ?via=, ?c= card hero and data-ae-cta ids kept verbatim. | Alt.-Ego- `feat/landing-simple` @ 0cdc35b (commits 28a5b96 -> 50b06ef -> 0cdc35b), worktree `Downloads/altego-wt/landing` |
| Landing checks | v1 (28a5b96): probe 390/1440 no hscroll, contrast OK, via / card / allowlist / CTA beacons PASS, 0 page errors. **v2 (0cdc35b) is only static-checked** (HTML balanced, inline JS parses). It has not been rendered by a browser yet: C: was at 60-219 MB. | `os/altego/landing-lab/runs/2026-10-16-simple*` |
| Reel stress test | DONE, all PRE-POST predictions. Rank: A identity quiz (which-one) > C identity + product angle (angle-b-magician, best cut) > B meme card (caregiver, baseline). 10-day @altdotego test with one `?via=altdotego-epN` per post; decide on pooled link taps per 1k reach. | `os/altego/marketing/2026-10-16-reel-stress-test/REPORT.md` + scores.json + captions/ |
| Attribution | `?via=` capture is LIVE on www.alt-ego.org (verified 10-16) | `os/altego/attribution/` |
| UI libraries | Shortlist: CSP blocks CDN scripts, so vendor only. Motion first, GSAP only for a scroll story, Lenis on the landing only, Web Awesome for the app later. React kits are out. | `os/altego/landing-lab/UI-LIBRARIES-2026-10-16.md` |
| ANVIL hand-off | DELIVERED, QUEUED (ANVIL-trading-floor is on the Trading Floor). The Motion pre-clear goes through ultron. | `os/altego/routed/2026-10-16-ui-library-altego-section.md` |
| Motion in the app | NOT STARTED. Waits on disk space plus ultron's ruling. | n/a |

## Open findings (decide before acting)

- **"47 active members" is hardcoded in the LIVE /app HTML** (2 hits). It's unverified whether real users see it. Check before `receipts` posts or anything claims Brotherhood numbers.
- **The app still says "About 10 minutes"** on entry. Kenneth is timing the test himself; afterwards either set the real number or remove it.
- `gym-split`'s "which one are you?" line is about 8px at feed scale. Enlarge it if format A wins.
- **The box:** pagefile 23 GB, C: swung between 4.4 GB and 0.06 GB, RAM about 0.5 GB free. The chrome / claude / msedgewebview2 / pythonw / TiWorker processes hold most of it. A restart is the fix.

## Resume, in order

1. Kenneth restarts the box.
2. PRISM render-checks v2: serve the worktree with `python -m http.server 3078` from `altego-wt/landing`, run `node os/altego/landing-lab/probe.mjs --base http://127.0.0.1:3078 --label simple-v2` and the landing behaviour check, then look at the phone + desktop shots.
3. Kenneth pushes: `git push origin feat/landing-simple:beta/friends-2026-10-05` from `altego-wt/landing`, then a live check.
4. Kenneth times the test, and PRISM fixes the app's time claim to match.
5. Reel test day 1: `which-one`, bio link `?via=altdotego-ep1`, 12:00 ET, then the `/posted` line from REPORT section 5.
6. Once ANVIL/ultron rule on Motion, PRISM vendors it under `assets/vendor/` and wires the archetype reveal and card taps. Use the new `ui-libraries` skill (it appeared at the end of this session) before choosing anything.

## How we could have got here faster

The session took 5 asks and about 4 landing revisions to reach a page Kenneth wanted to look at. The work itself was small; most of the time went to rework and to a starved machine.

1. **Check the box first, not last.** C: was at 4.4 GB on the first command, and MEMORY already logged the pagefile pattern (10-07). A 39-minute ferrari run and every Chromium render then fought for the same space. Ferrari lost 6 measurements to it, two renders failed, and the preview server got killed. One `Get-PSDrive` / free-RAM check at the start, followed by "restart before we start", would have saved about an hour.
   **Rule:** check resources before any render or long subagent. Under 5 GB free or under 2 GB RAM, ask for a restart first.
2. **Show the keep/cut list before building the landing.** Kenneth's "add aspects of the old page" and "no hardcoded numbers" were both predictable. MEMORY says he kept the manifesto, the receipts line and the debt quote through the 10-04 de-slop, and that the "10 minutes" claim measured about 25 min. One message with "keeping: X, cutting: Y, no numbers until you time it" would have turned 3 landing commits into 1.
   **Rule:** when simplifying something Kenneth has already curated, put the cut list in front of him first. Never carry a claim that MEMORY flags as unmeasured.
3. **Scope the stress test to what can be known with 0 posts.** Two of ferrari's four gates (IG-proxy SSIM, the muted scroll test) did not separate any cuts, and they were the compute-heavy part. The answer that mattered was the posting test design plus the "does it leave a question only the app answers" judgment. A 10-minute brief for the design and that judgment alone would have given the same ranking.
   **Rule:** when there is no audience data, design the experiment first and add only the cheap gates.
4. **Subagents can't write deliverable files here.** The harness refused ferrari's REPORT.md, so PRISM re-typed about 300 lines from the hand-back. **Rule:** brief subagents to return the report as text and have PRISM save it, or tell them which file writes are allowed. (In MEMORY 10-16.)
5. **Small tool misses, about 4 retries:**
   - The probe takes a base URL, not a page path.
   - A Python heredoc with `\n` trips the escape guard. Write the script to a file first.
   - Assembling via script, then using Edit, needs a Read in between.
   - "Pull it up" meant the localhost URL he had already seen, not file:// or screenshots.

   **Rule:** reuse the exact surface Kenneth already used.
6. **Library research: the CSP check came first, and that was right.** The CSP turned a broad survey into a short vendor-only list. A `ui-libraries` skill now exists, so next time, start there instead of web searches.

**The fast path in hindsight:**
1. Resource check, then restart.
2. One landing build from an approved keep/cut list, with no numbers.
3. Ferrari scoped to the posting-test design.
4. CSP check plus the `ui-libraries` skill for libraries.
5. Hand Kenneth the localhost link.

That is roughly 4 steps against the 5 asks and 3 revisions this session took.
