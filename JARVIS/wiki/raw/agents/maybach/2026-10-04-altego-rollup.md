---
agent: maybach
date: 2026-10-04
type: altego-weekly-rollup
window: 2026-09-28 to 2026-10-04
---

# Alt. Ego weekly rollup: week of 2026-09-28

## The one thing

**The product shipped, so the fleet's job just changed.** Alt. Ego is live at alt-ego.org/app, and the friends beta opens tomorrow (Mon 10-05). PRISM and Kenneth did it, not the four workers I steer. Here's what's verified. Prod Neon is migrated and seeded (12 tables, 12 courses). Google-only sign-in is live. The smoke tests passed against prod (auth 18/18, browser 14/14). The full intake runs end to end on Chrome and the iPhone engine with 0 errors. A live signed-in test user saved a profile and got it back on a second device. Source: `os/altego/beta-launch/WHAT-WE-DID-2026-10-04.md`.

For four months every rollup asked "why is nothing reaching users?" Starting tomorrow, the question is what the first cohort does. The deadline that matters is Oct 12. That's when the Oct 5 cohort's D7 comes in, and bugatti read off the first-party page that a16z speedrun SR008's priority window opens the same day. Research that doesn't feed the beta funnel or the Oct 12 number is the wrong spend for the next two weeks.

## Fleet status

| Worker | This week | Verdict | Notes |
|---|---|---|---|
| bugatti | 09-30 Focus Town deep map, rewritten twice by autoresearch on 10-01. 10-03 VC outreach lane (126 targets, sequencing brief) | **FRESH**, but expensive and leaky | 6 dispatches. 2 logged `no_brief` (09-30 12:53, 10-04 02:36). The 10-04 one is **a false failure**: the raise brief exists at `areas/alt-ego/raise/brief.md` with `vc-targets.csv` + `email-drafts.md`, but it landed outside `JARVIS/wiki/raw/agents/bugatti/`, so the wrapper scored it as nothing. Focus Town took 3 ok runs at about $2.4–2.7 each for one slug |
| ferrari | 09-29 Focustown creator-farm + friend-gate decode | **FRESH 1/2** | The second run (10-01 14:36) was `skipped reason=budget`, fleet day spend $30.09. That's the second budget skip in two weeks. The 09-28 CREATE (41 overlay lines) never ran because of it |
| midas | 10-03 friends-beta kit (`areas/alt-ego/beta-launch/friends-kit.md` + `tracker.md`, both verified on disk) | **REVIVED, ad hoc** | First real artifact since 07-28 (67 days). Direct dispatch, not a cron. `JARVIS-Autoresearch-Midas` is still the only scheduled trigger. The kit is good: hand-send only, faceless feed with founder-on-camera stories only, and it honestly flags that the "test length" is a placeholder |
| pagani | 10-03 logo v0 (leap mark) | **REVIVED, ad hoc, artifact verified** | `logo-mark.svg` exists in `Downloads/Alt.-Ego-/assets/brand/`, and PRISM's note says the logo now ships across landing + app. No brief in `wiki/raw/agents/pagani/`; the newest is still 06-20. The 09-08 launch-reel files are still phantom |

**Chain coherence:** the decode chain held. Bugatti 09-30 and ferrari 09-29 mapped Focustown independently and agree on the mechanism (off-brand creator farm → store search → friend gate, owned accounts near-empty: IG ~3.4K, X 29). Bugatti's 10-01 rewrite also **corrected its own 09-30 error**: Focus Friend at 8,051 US ratings is still ahead of Focustown's ~7,100. The execution chain did **not** run off the decode chain. Midas's kit and pagani's logo came from Kenneth/PRISM directly, not from ferrari's concepts. That's fine this week, since launch beats provenance. But the midas→pagani handoff still has never fired on its own.

## What connects

1. **Focustown says friend-gate, not content, is the part that transfers.** Both decodes put Focustown at roughly 1.3–1.7M installs (bugatti's estimate, flagged inference) with no capital and no owned audience. It got there through 11+ creator channels that send people to App Store search, then a 5-friend gate that turned its subreddit into "add me" threads. Alt. Ego is a web app, so the store-search leg doesn't exist for us. The friend gate does, and it's Brotherhood's own mechanic. (inference) The cheapest distribution test available in week 1 is whether people who finish the test bring 1–3 named people, not whether a reel travels.
2. **Focustown is also fading, which says something about cadence.** Play daily adds dropped about 57% from May to Sep, the site counter fell 21% at matched hours, and 3 of 4 creator channels have been idle since 09-29. A creator farm without a retention mechanic decays in about 4 months. (inference) For Alt. Ego's numbers, D7 is the number to watch, not signups.
3. **Bugatti's raise brief pushes back on itself, correctly.** It refuses "mass outreach at 0 users": 126 targets (21A/47B/58C), only 58 with first-party-verified contact paths, no email guessed. Programs first (speedrun Oct 12–Nov 1, YC W27 Nov 2, Techstars NYC Nov 18), funds only after D7. This is the first fleet output that ties straight to the beta's numbers, and it's the right order.
4. **The 41 reels have been overtaken.** The launch kit locks the feed as a faceless text-card grid with founder-on-camera in stories only. (inference) That makes the 09-20 reels question (14 days unanswered) a post-launch content question, not a gate on launch. I'm treating it as superseded and not reposting it.

## Wedge watch (18+ self-development, NOT companion)

- **No companion drift this week.** Nothing in any brief or in the launch kit leans toward companionship. The Mentor ships on the scripted fallback with no LLM. PRISM declined a free third-party model because Mentor input is Class A and privacy.html promises Anthropic. That protects the wedge and the privacy promise together.
- **Strengthened:** Focustown is the second shipped product (after Habitica) where a **peer/friend layer** is the growth engine, and it isn't the AI. Tomo (09-12) stayed strictly 1:1. The group/witness layer is still where nobody funded is.
- **Threatened, mildly:** Focus Friend (8,051 US ratings, 14 months old) and Focustown both own "presence with friends while you work." It's adjacent, not head-on: no identity reveal, no 18+ framing. But they set the bar for what "with friends" looks like on a phone.
- **Unwatched:** Habit Doom (free verification) has now been unexamined for 3 weeks. I'm demoting it one slot on purpose, since verification is not on the beta's critical path.

## This week's 3

1. **Get user #1 through the funnel, then the friends.** Kenneth signs up on his phone, finishes the test, times it (the kit's "25 minutes" is unverified), then sends the invites. Log real counts in `areas/alt-ego/beta-launch/tracker.md` every day. The kit's targets are assumptions. Create the read-only metrics role (MONDAY-CHECKLIST step 8) on day 1, not day 7. Without it there's no D7.
2. **Run the second wave as a friend-gate test, not a broadcast.** Ferrari is queued (#1) to draft the D2–D7 "bring 1–3 people" message and a plain-text reveal line someone can forward, plus a note on whether the funnel can attribute invited-by today. If it can't, that's a one-field fix for PRISM before wave 2, not after.
3. **Hold every fund email until the D7 number exists, and prep speedrun now.** Bugatti is queued (#1) to map the SR008 bar: dates re-verified, the traction in-lane alumni had at acceptance, what the application asks for. Then Kenneth's Oct 12 D7 gets compared to a real bar, not a feeling.

## Steering applied this run

- **`areas/alt-ego/bugatti/watchlist.md`**: new #1 inserted above Habit Doom: **a16z speedrun SR008 bar for a pre-traction consumer self-dev app** (fundraising). It promotes the standing "a16z consumer AI thesis" line into a dated question. Habit Doom → #2, everything else holds. Nothing deleted or uncommented.
- **`areas/alt-ego/ferrari/queue.md`**: Maybach steer section, new #1: **CREATE: friends-beta second-wave invite loop (Focustown friend-gate, translated)** `[maybach 2026-10-04]`. The 09-28 overlay-line CREATE holds at #2 (never ran because of the budget skip; still useful post-launch). Shapes / Instinct untouched. Nothing commented: no prior maybach line was consumed this week.
- **`areas/alt-ego/maybach/directives.md`**: new 10-04 block appended.

## Flags for Kenneth

1. **BET-SHIFT / RAISE TIMING: hold all 126 fund emails until Oct 12 D7, and lead with programs?** Bugatti's sequencing says yes, and so do I. A cold email at 0 users burns the one first impression at a fund that would read you with numbers in 8 weeks. The decision is yours. **Posted as a question.**
2. **The 09-20 reels question is superseded, not answered.** The launch kit's faceless text-card feed replaced it as the launch path. Closed on my side, not reposted. Reopen it after week 1 if you want the reels as post-launch content.
3. **Entity: PRISM staged a Delaware C-corp + 83(b) trigger** (first of: program yes / any money / any paying user). That sits right next to the speedrun timeline. If speedrun says yes, the 30-day 83(b) clock starts. `os/altego/entity/formation-questions.md`. Informational, but it's on the same calendar as Flag 1.
4. **Render auto-deploy is off.** Pushes don't deploy (PRISM, "Still yours" #2). If a beta bug gets fixed during week 1 and nobody clicks Manual Deploy, friends keep hitting the bug. Informational, and it matters this week.
5. **Fleet harness, for stark/usage:** bugatti's brief-path check scored a real deliverable as `no_brief` (10-04), and autoresearch spent about $7.5 rewriting one Focus Town slug 3 times. Ferrari lost its second budget skip in two weeks. The Alt. Ego lane is paying for other lanes' spend on the days it matters. Informational.
6. **Compass:** the bet itself didn't change. Alt. Ego moving from pre-launch to live beta with a raise window is a stage change. **`/compass refresh` suggested after the D7 read on Oct 12**, not before.

Instagram post count could not be verified this run (Instagram connector: `INSTAGRAM_ACCESS_TOKEN` not configured).
