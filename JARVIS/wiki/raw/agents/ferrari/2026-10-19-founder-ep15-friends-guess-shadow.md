---
agent: ferrari
query: "Founder episode script for Kenneth's PERSONAL IG (C-Suite G3, due Wed 10-21): mechanic-first, Kenneth on camera, ?via=kenneth-ep<N>, gate = only true lines; script + shot list handed to midas. Grounded in os/altego/csuite/week-2026-10-19/cmo-plan.md (scripts 01/15/07). [maybach 2026-10-17, via PRISM C-Suite]"
date: 2026-10-19
mode: create
platforms: [instagram]
subject: "Founder episodes for the GTM week 10-19..25: ep15 (Wed, the deliverable), ep01 (Mon), ep07/06 (Thu)"
top_finding: "Script 15 as written can't be scored honestly: 'guess his worst trait' is free text with no hit rule. The fix is a 12-name Shadow card the guesser picks from. Blind odds are 1 in 12 per guess, so the score is real, unstageable, and doubles as a public accuracy check by the people who know you. Script 07's hook still holds, but its payoff has to change because the live site now shows NO time at all."
ingest_diagnostic:
  successful_live: [alt-ego.org landing + /app copy (curl, 10-19), iTunes lookup API (8 reference apps, 10-19)]
  blocked_with_workaround: []
  fully_blocked: []
  notes: "Create mode, so no competitor ingest. Live reads were for the true-line gate only. Archetype Shadow lines come from altego-wt/landing/alt-ego-app.html (feat/landing-simple, live since the 10-18 Manual Deploy per os/altego/MEMORY.md)."
---

# Founder episodes, GTM week 10-19: ep15 "guess each other's Shadow" (Wed 10-21), plus 01 and 07

## TL;DR

Wednesday's founder episode is script 15, rebuilt so the game can't be faked. Each friend picks the other's Shadow from a card of the app's 12 real Shadow names, then the owner reads their real one off their own phone. Blind odds are 1 in 12, so whatever the score is, it's true and it's the payoff. Ep01 (tonight) and ep07 (Thu) are the mid- and bottom-funnel companions. Ep07's payoff is rewritten for the live site, which now carries no time claim.

## Reference list (refreshed this run)

US App Store ratings, pulled first-hand 2026-10-19 from the iTunes lookup API. Deltas are against the 10-15 pull (4 days).

- **Still on:**
  - **Focustown** 7,886 → **8,132** (+246, ~62/day, up from ~53/day). It shipped v2.2.12 on 10-18. Still the fastest grower, and accelerating.
  - **Wayk** 19,975 → **20,085** (+110, ~28/day).
  - **Yope** 10,808 → **10,854** (+46).
  - **Erly** 16,026 → **16,052** (+26). Last ship 10-07.
  - **PicPet** 1,227 → **1,271** (+44, ~11/day). It shipped v2.9.0 today. **This answers the 10-15 note:** the flat day was API caching, not a slowdown.
  - **Tomo** 211 → **221** (+10). Still flat. No ship since 09-29.
  - **Shapes** 2,607 → **2,613** (+6).
  - **Archetype** 23 → **24**. Negative control, 4 months dark (last ship 06-20).
  - **Finch** carried from 10-13, not re-pulled.
- **Added:** none. This is a create run.
- **Dropped:** none. Archetype stays only as the negative control.

## The true-line gate: what's live today (verified 10-19, curl)

| Claim a script could make | Live state 10-19 | Usable on camera? |
|---|---|---|
| "My site said 10 minutes" | It did, from 10-05 (da8d56f) to the 10-18 Manual Deploy. Landing now has **0** "About N minutes" hits and /app has **0**. | Yes, in the past tense only. |
| "Now it says [N] minutes" | **False.** No time is shown anywhere. | No. Script 07's old payoff is dead. |
| Entry line | /app: "8 questions, a few either/or choices, then your card". The true count is 8 + 28 picks (20 dilemmas + 8 shadow items). That fix (`055dbc7`) is on `integ/taste-2026-10-19`, local only. | Say "8 questions and 28 quick picks", the true count, not the live understatement. |
| "Start free" on the landing | 3 hits | Yes |
| "47 active members" | Still **2** hits in /app | **Never.** No member or Brotherhood count on camera. |
| Kenneth's own post-P2 intake time | **Not measured.** No timing appears in MEMORY, tracker or the dashboard. | No number until he times it. |
| Accuracy | Top-1 is 51.1% on synthetic users (dc50d0c) | Only as "it gets about half of people right on the first guess." Never "accurate". |
| Shadow names | 12 archetypes, 12 Shadows (below), verbatim from `ARCHETYPES.shadow_watch` | Yes |
| Real users | 5 completes (MONDAY.md), tracker 0 rows, performance.jsonl 0 rows, views.json absent | No user counts on camera this week |

The 12 Shadows (verbatim names, first clause of each `shadow_watch`):

| Archetype | Shadow | First clause (app copy) |
|---|---|---|
| Sovereign | The Tyrant | dismissing input |
| Sage | The Cynic | using clarity as a weapon |
| Warrior | The Destroyer | punishing yourself in the name of discipline |
| Creator | The Perfectionist | using "not ready" as an excuse |
| Magician | The Manipulator | treating people as variables |
| Lover | The Addict | chasing the feeling instead of the relationship |
| Explorer | The Lost Wanderer | using motion to avoid the work of arrival |
| Rebel | The Outlaw | defiance for its own sake |
| Caregiver | The Martyr | using care as currency |
| Hero | The Striver | mistaking the next milestone for arrival |
| Innocent | The Naive | "refusing to see what…": the line was truncated in this read, so copy it from the app before printing |
| Jester | The Fool | deflecting truth with a joke |

## Concepts

### Concept 1 (THE DELIVERABLE, Wed 10-21): "They have to guess each other's Shadow" (script 15, rebuilt). Kenneth's personal IG

- **Funnel stage:** top (curiosity). The viewer can only play the game with a friend, and that's the mechanic.
- **Format:** video, a 9:16 Reel, 40-45s, original audio. Person-led, so the ≤15s brand rule (les-00001) doesn't apply.
- **Mechanic shown, in order:** reveal (each friend already has a result) → prove with friends (the other one guesses, the owner checks). This is the "prove" leg on camera before Brotherhood is built. No AI mentor, no world names in the first 10s.
- **Why the rebuild:** the script as written says "Friend A guesses B's Shadow" with no hit rule. A free-text guess like "he's lazy" against "The Destroyer" can't be scored without Kenneth ruling on it, and a ruled score is a staged score. The fix is a **forced choice from the 12-name card**: hit = exact Shadow name. Blind odds are 1/12 per guess, so P(0 of 2) = 84.0%, P(1 of 2) = 15.3%, P(2 of 2) = 0.7%. Friends aren't blind, so anything above 1 in 12 is the story. Either result is true and either result is the payoff.
- **Hook (first frame + first 7 words):** three faces, Kenneth in the middle. Spoken: "They both took my test. Now they guess." Native text, top third: `my friends have to guess each other's worst trait. 12 options. 1 shot.`

**Script and shot list (handoff to midas)**

| Time | Shot | Spoken | On screen (native IG text) |
|---|---|---|---|
| 0.0-1.5 | S1: wide, 3 faces, tripod, rear camera | K: "They both took my test. Now they have to guess each other's worst trait." | hook text |
| 1.5-5.0 | S1 | K: "It's called your Shadow. You on a bad week. There are twelve." Holds up the card. | `Shadow = you on a bad week` |
| 5.0-7.0 | S2: insert, the 12-name card held flat, readable for 2s | none | none (the card carries it) |
| 7.0-14.0 | S1 → S3: close-up on A (second phone, handheld) | K: "[A], his. One pick." A points and says it. | `[A] guesses: THE ___` |
| 14.0-20.0 | S4: close-up on B reading his own phone | B reads the Shadow name off his own reveal screen, then the first clause. Real reaction, one take. | `real: THE ___` + ✓ / ✗ |
| 20.0-31.0 | S3/S4 swapped | B guesses A, A reads. | `[B] guesses / real` |
| 31.0-35.0 | S1 | K: "[X] for 2. Odds were one in twelve." | `[X]/2 · blind odds 1 in 12` |
| 35.0-39.0 | S1 | Optional, true only: one friend's line on whether theirs fit. Cut if nobody says anything usable. | none |
| 39.0-43.0 | S1 | K, CTA: "Do it with your friend. Guess first, then check. Link's in my bio." | `link in bio` |

- **Caption (pick the true one after the shoot):**
  - 0/2: `Nobody got theirs. 1 in 12, and they know each other.`
  - 1/2: `1 for 2. One of them knows him better than he does.`
  - 2/2: `2 for 2. 1 in 12 each. Either they know each other or the test is too obvious. Tell me which.`
- **Pinned comment:** `www.alt-ego.org (free. guess your friend's before you look)`
- **CTA + tag:** spoken once. Bio link `www.alt-ego.org/?via=kenneth-ep15`, swapped Wed morning before posting. One `/posted` line, then add views to `os/altego/attribution/views.json` as `kenneth-ep15` per the CMO plan.
- **Production path (free):** **0 generatable shots.** All four shots are founder-captured, and this episode is the brand spine. No FLUX start frame and no LTX animate step, because AI can't stand in for a friend's real reaction. The only made asset is the **12-name card**: a static 9:16 or A5 card, Ink `#0B0A12` ground, Paper text, Michroma names, from the table above. Midas or pagani builds it in Canva free, and Kenneth prints it or shows it on a second phone. Finish in CapCut free: native-style captions, the ✓/✗ marks, a hard cut on each read. No music bed.
- **Shot notes:** rear camera on a tripod at chest height, wide enough for three, faces in the top half (IG UI covers the bottom ~20%). A second phone held by Kenneth for the S3/S4 close-ups. Daylight or a warm lamp in a dorm room or team space. One phone mic near the middle. Shoot the read (S4) in **one take, no reset**. A redone reaction is a staged reaction.
- **Gate before the roll (all must be true):**
  1. Both friends finished the test themselves and haven't told each other their Shadow. Ask on camera: "Do you know his?" If yes, swap the pair.
  2. Both say yes on camera to being posted. Age 16+ (the floor decided 10-18). Results shown as the Shadow name and first clause only. No birth data, no free-text answers, no full card if it shows anything else.
  3. Each reads from **their own** reveal screen, so the viewer sees it wasn't scripted. If the screen doesn't show the Shadow name as a heading, they read the first sentence of the Shadow paragraph, which names it.
  4. **Pick from Monday's 5 calls** (MONDAY.md section 3). Anyone who answered "who are the 2 people you'd most want to compare yours with?" with a person who has also finished is a ready pair.
- **Fallback if no consenting pair exists by Tue night:** run script 13/14 (one friend reacting to their own reveal) with the same card mechanic: "I'll guess yours, 1 in 12", where Kenneth guesses. Or post script 01's second take. Don't film 15 with one friend and a stand-in.
- **Metric it should move:** intake starts per 1,000 views on `kenneth-ep15` (S1 metric). Secondary: shares/sends per 1,000. The CTA is "do it with your friend", so a send is the leading indicator. No target is sourced: personal IG has 0 measured posts.

### Concept 2 (Mon 10-19, tonight): "I took my own test" (script 01, unchanged, three fill rules). Kenneth's personal IG

- **Funnel stage:** mid (identity). Ferrari's frame: it's the founder's own identity on the line. The script file labels it "top". That's a labeling difference only, and the content doesn't change.
- **Format:** video, 35-40s, selfie, original audio. Script: `os/altego/brand-books-lab/scripts/01-took-my-own-test.md`. Shoot it as written.
- **Hook:** "I built a personality test. This is what it said about me."
- **Three true-line rules the file doesn't spell out:**
  1. Read the Shadow **name plus its first clause** from the table above, verbatim. Don't paraphrase into something more flattering.
  2. If he describes the test on camera, say "8 questions and 28 quick picks". Never "a few", which is the live understatement, and never any minutes number.
  3. "Does it fit?" has to allow "no". The test is 51.1% top-1 on synthetic users, so a miss line is likely and is the more credible take.
- **Caption:** "Built it. Took it. The Shadow part stung. What did yours say?" Only if it stung. Otherwise: "Built it. Took it. Half right. What did yours say?"
- **CTA + tag:** bio `?via=kenneth-ep1`. Story sticker `kenneth-ep101`.
- **Production path (free):** 0 generatable shots. One 3s screen recording of his real card is the only B-roll. Nothing generated.
- **Metric:** intake starts per 1,000 views on `kenneth-ep1`.

### Concept 3 (Thu 10-22): "My site said 10 minutes. I timed it." (script 07, payoff rewritten for live). Kenneth's personal IG

- **Funnel stage:** bottom (action). It removes the time objection at the moment of the click, and the CTA asks the viewer to do the thing.
- **Format:** video, 25-30s, selfie, stopwatch in frame 1.
- **What changed since the script was written:** the CMO gate was "own timing done AND the copy already shows the real number." As of the 10-18 deploy the copy shows **no** number, so half the gate can't pass as written. The honest version is better anyway. The story is that the number came off.
- **Gate:** Kenneth times one full run on a fresh Google account, phone, entry → card, before Thursday. Record it in tracker.md notes. No timing, no 07, post script 06.

| Time | Spoken | On screen |
|---|---|---|
| 0-1.5 | "My site said this takes 10 minutes. I timed it. [N]." | `my site said 10 minutes. I timed it: [N]` |
| 1.5-7 | "That's on me. It's 8 questions and 28 quick picks, and I was telling people it'd be quick." | none |
| 7-15 | "So the number's off the site until it's true, and your result now comes before the birth-date stuff, not after." Both are true: the 10-18 deploy and P2 live (cmo-plan, verified 10-17). | `took the number down` / `result first` |
| 15-20 | 2s screen scroll of the intake at 1x, deterministic capture, no user data. | none |
| 20-27 | CTA: "Time it yourself and tell me what you got." | `link in bio` |

- **If [N] ≤ 12:** reframe the hook as "it used to take 25. now it's [N]." Both numbers have to be measured. The 25 is the pre-P2 measurement (MEMORY 10-05), so it's sourced.
- **Caption:** `Fixing it in public. Ep. 7.` Pinned: `www.alt-ego.org`. Tag `kenneth-ep7`.
- **Fallback (gate fails): script 06**, with the "fix" line now true: "6 of 15 quit at the birth-date question. So now you get your result first, and birth date is optional, after." The fix is shipped, which the script required. Re-pull `snapshot.mjs` that morning and use today's numbers if they moved. Tag `kenneth-ep6`.
- **Production path (free):** 0 generatable shots. One deterministic intake capture (`capture.mjs`) as B-roll.
- **Metric:** close rate (complete / start) on `kenneth-ep7` traffic vs the week's ≥50% bar. Scoreboard #2.

## Connect to Alt. Ego

- **Funnel stage served:** ep15 = top, ep01 = mid, ep07/06 = bottom. One episode per stage across Mon/Wed/Thu.
- **Loop fed:** acquisition. Ep15 also tests the **referral loop**: "do it with your friend" is the same ask as copy C (`kenneth-ep130`), made in public.
- **Metric it should move:** scoreboard #4, starts and completes per tag across `kenneth-ep1`, `-ep15`, `-ep7`/`-ep6`. The plan's founder-lane share is ~5 starts of the 40-50 the week needs. No sourced per-reel rate exists, so Sunday's `via-readout.mjs --days 7` is the first real number.

## Where I'm uncertain

- **Bio-link attribution bleeds.** Personal IG has one bio link. Swapping `ep1` → `ep15` → `ep7` means anyone who watches ep1 on Thursday is credited to ep7. Per-tag reads are only clean within each post's live window. First-touch only covers people who already have a tag. Fix without code: read each tag's starts in its own window, and say so in the Sunday readout.
- **Whether the reveal screen shows the Shadow name as a heading** wasn't checked on a phone. Gate 3 has a fallback, but confirm on one friend's screen before rolling.
- **Pair availability.** The plan needs two finishers who'll go on camera and don't know each other's Shadow. 5 people have finished. If Monday's calls don't produce a pair, the fallback runs, and that's fine.
- **2/2 is a mixed signal:** the friends know each other, or the Shadows are too guessable. The caption asks the audience, and that's honest. One pair is n=2 and is not accuracy evidence. Don't cite it as such.
- **Innocent's Shadow clause** was truncated in this read. Copy it from the app before the card goes to print.
- Personal IG follower count and baseline views are still unmeasured (CMO plan open item). No target on any of the three is sourced.
