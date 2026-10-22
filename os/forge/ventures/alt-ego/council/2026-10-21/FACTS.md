# FACTS: Alt. Ego GTM engine v2 (clerk, 2026-10-21)

Facts only. No opinion and no vote. Path refs are relative to the repo root. "SB" = `SCOREBOARD.txt` in this run dir. "GTM" = `os/altego/gtm-2026-10/GTM-ENGINE.md`.

## 1. Funnel numbers as measured

| Metric | Value | Window | n | Source |
|---|---|---|---|---|
| Landings | 13 (prior 7d: 16) | 7d to 10-21 | 13 **n<30** | SB lines 6 |
| Intake starts | 0 | 7d to 10-21 | 0 **n<30** | SB line 7 |
| Finishers | 1 | 7d to 10-21 | 1 **n<30** | SB line 8 |
| First prompt submitted/viewed | 6 of 11 | 30d | 11 **n<30** | SB line 10 |
| Card shares / generated / finishers | 0 / 0 / 1 | 7d | 1 **n<30** | SB line 11 |
| Tagged-channel traffic | none | 7d | 0 | SB line 14 |
| Reels registered as posted | 0 | all time | 0 | SB line 18 |
| Earlier 7-day funnel | 42 views, 15 starts, 6 completes | 7d to ~10-07 | 15 starts **n<30** | `os/forge/ventures/registry.json` alt-ego `status` (cites os/altego/MEMORY.md) |

- SB counts include founder/test sessions "until G-2 lands" (SB line 4). The 30-day prompt-1 data includes Kenneth's own run (`os/altego/csuite/findings/2026-10-18-intake-leak-is-prompt-one.md`, line 3).
- SB shows 1 finisher and 0 starts in the same 7-day window. No file explains the mismatch. The explanation is UNSOURCED.
- SB targets: finish rate 50%+, reported as counts until 50 finishers (line 9). Card shares 25%+ of finishers (line 11). 25 finishers from non-friend tags by Nov 1 (line 15).

## 2. Executed vs. not executed

- Three GTM plans in 14 days: 10-07 golden, 10-09 slate, 10-19 CMO week. GTM's own reading is "They aren't being run" (GTM §"Why a v2", lines 7–17).
- Reels posted: **0, ever** (SB line 18; GTM line 14).
- Tagged sends: 0 tagged traffic in 7 days (SB line 14). No send log was read. Whether any sends were made is UNKNOWN.
- Prompt-1 fix (cff68d6): **built, not deployed**. It is inside integ/beta-2026-10-20 and needs "one push + Render Manual Deploy. Kenneth's click" (GTM W4 line 28 and §4 line 69; `TEST-LENGTH-STATUS.md` line 12).
- Spec only, not built: the W5 mid-intake teaser, the W7 friend-challenge button and the W8 friend landing copy. W6 adaptive stop is "simulate first" (GTM lines 29–32).
- Drafted, not sent: the founding-creator email (GTM line 45). The @altdotego 10-day reel test is "ready… Post it" (GTM line 44).
- YC/speedrun drafts are DRAFTED. The leave decision comes first (`os/altego/csuite/LEDGER.md` C10, line 111). On 10-18 C5 was marked "GO: applying, would take the leave". The speedrun residency is Feb 1–Apr 16 2027 in SF (LEDGER line 75).
- Ratified kill checks dated **2026-10-25**. Condition (a) of `decisions/2026-10-08-altego-unflinching-and-three-lane-daily.md` (line 57) is met if fewer than 34 of 42 planned reels are posted. `decisions/2026-10-09-altego-founder-lane-personal-account.md` (lines 28, 35) carries (a) over unchanged. Posted to date: 0 (SB line 18).
- The 10-09 decision lists a blocker: Kenneth's personal IG must be a Professional account before reels yield insights (line 39). Its current status is UNKNOWN.
- A prior Pitch Council on Alt. Ego (2026-10-08) returned **KILL, 1-6** (registry.json alt-ego `council`). Per COUNCIL.md §3, a council KILL on a live venture is an input to `/board`, not an action.

## 3. The prompt-1 leak

- 30 days to 10-18: 15 intake starts. 11 viewed prompt 1 and **6 submitted**, so 5 of 11 were lost there (2 logged abandons, the rest left). At prompt 2, 6 viewed and 5 submitted. At prompts 3–8, 5 viewed and 5 submitted. 5 reached the reveal (findings file, table lines 7–17). **n=11; the reveal count is n=5.**
- "Everyone who got past prompt 2 finished all 37 screens" (line 19).
- Prompt 1 is the heaviest free-text question, at up to 80 words (line 24).
- The fix moves p8 ("I feel most like myself when I'm ___") to first place and changes the placeholder to "One honest sentence is enough" (lines 31–32). Pass rule: the next 10 people to reach prompt 1 submit at 8 of 10 or better. Revert if the result doesn't beat 6 of 11 (lines 41–42).
- TEST-LENGTH-STATUS line 15 says the finding "holds on n=11, which is thin".
- Share events were 0. Every finisher predates the card-share ship, so shares are "Unmeasured, not zero" (findings line 17).

## 4. Channel evidence

**Reel-lab effects** (`os/altego/startup-reels-lab/hypotheses.md`; `os/altego/brand-books-lab/PLAYBOOK.md` §0):
- Identity hooks run 7.88x vs 2.12x "the account's normal": n=14 reels across 8 accounts, H01 holding (hypotheses.md line 10).
- Within person-led accounts identity hooks run 5.22x, n=6 across 4 accounts, medium confidence (line 20).
- Founder on camera runs 3.09x vs 1.02x, n=113 vs 66 across 20 accounts. H12 ("founder lags") was killed at P=0.017 (line 30). On founder-personal accounts it is 4.13x vs 0.75x, n=15 vs 5 across 3 accounts (PLAYBOOK line 16).
- 15+ words on frame 1 runs 6.17x. That is n=9 across 6 accounts, all *product showcase* reels (PLAYBOOK line 22). GTM W1 cites this 6.17x. GTM §2 cites 7.88x.
- Question hooks: H03 at 2.07x, "flat" next to identity at 7.88x. On that basis PRISM chose declarative hooks over questions (`os/altego/ig-saves-2026-10-12/SERIES-PICK.md` line 40). GTM specifies "identity-question" hooks (lines 25, 40).
- **Caveats:** "All external (TikTok + YouTube Shorts, other accounts)… Alt. Ego has posted 0 reels… Instagram… has no data at all" (PLAYBOOK line 9). Effects measure views, not conversion (decision 10-08, line 54). A reach-only 5v5 hook test has about 60% power and about 27% false positives (GTM §6 line 100).

**Ferrari's 2026 sweep** (`RESEARCH-solo-founder-gtm.md`):
- The consumer apps scaling now run "fleets of small accounts". One 10-10 to 10-17 review of tracked apps found no founder accounts (line 5).
- Founder video is how pre-traction founders reach their first few hundred users (line 5). The examples are graded [R]/[A]: Breezy ~5,000 waitlist signups from one video [R]; Moonjar 15 to 490 [A]; Massive 40–50K waitlist, ~0.5% converted [A] (lines 8–13). "No 2026 founder cadence + revenue pair verified" (line 14).
- No founder-reported quiz k-factor was found. A 10–25% card-post rate is an inference (line 31). Wrapped posting: 14% (CivicScience 2022) [R] (line 29).
- Ferrari puts 5 founder reels a week at **~5–6 h** (line 45). GTM budgets 10 min of filming a day (line 58).
- Trial Reels eligibility is UNVERIFIED. IG has no first-party multi-variant hook test (lines 41–42).

## 5. Product truth status

- The live intake is still 36 answers: 8 prompts, 20 dilemmas, 8 shadow items. The last timing was ~25 min on 10-03, and the live build hasn't been re-timed since (TEST-LENGTH-STATUS lines 4).
- Synthetic benchmark top-1 is 51.1% over 100k runs, against 8.3% chance. This "checks scoring consistency" and "is not evidence that the result is true for a real person" (line 21). Chart-off top-1 is 54.2% and secondary-right is 21.5% (lines 22–23).
- Real-user fit-check labels: **0** (line 24).
- 12 archetypes "is not a validated psychometric construct" (line 27).
- The test-retest and Big Five anchor are staged, not built (lines 36–37).
- Adaptive stop (E-1) is waiting on a box restart. The last 100k run died at 25k on low RAM (line 32). SB line 2 shows 1.8 GB RAM and 3.7 GB disk free, against a 2 GB / 5 GB restart line.

## 6. Comparable identity/quiz apps: how they reached their first users

- **Instafest (2022).** A USC student built it. He had expected to use ads. Instead he posted to his own story and friends reposted. He self-reports 16M+ users about a week after launch, per Google Analytics (https://today.usc.edu/instafest-usc-student/). TechCrunch reports 5M+ posters per the founder (https://techcrunch.com/2022/11/28/instafest-app-lets-you-create-your-own-festival-lineup-from-spotify). Input was a Spotify login rather than typed answers (TechCrunch, same link).
- **16Personalities (NERIS Analytics).** A free test with no registration. Its own page says it has been taken "nearly 100 million times" in 49 languages (https://www.16personalities.com/articles/our-theory). Its first-user channel was not found. A directory lists it as founded in 2013 (https://craft.co/16personalities), which is a secondary source.
- **Co-Star (launched Oct 2017).** It raised a $5.2M seed after a $750K pre-seed (https://techcrunch.com/?p=1814185). Its first-user channel was not found in primary sources. Ferrari reports it was acquired by Midjourney in 2026 with ~4.3M MAU [R] (RESEARCH line 30).

## 7. The founder (compass.md)

- Compass was refreshed 2026-06-20. Its next refresh was due 2026-09-18 and is **overdue** (compass lines 3–4).
- The bet is to compound on Alt. Ego (the biggest bet), Auctus (the cashflow engine), "a 4.0 sophomore year" and a high-performance body, all at once (line 7).
- The 90-day markers are: not burned out; Auctus on its ramp toward 15 qualified calls a week **and** Alt. Ego's Instagram reach climbing; and protected personal time held every week (lines 32–34).
- Non-negotiables: 8+ h sleep, gym at least 4 days a week, reading at least 15 min a day, family and friends time, and diet (lines 24–29).
- His career target is an S&T internship at JP Morgan or JPMAM (line 14).
- Compass gives no hours-per-week budget, so the total time budget is UNKNOWN. The engine assumes 30 min a day (GTM line 17, §3).
- A speedrun acceptance implies a leave of absence for a Feb–Apr 2027 SF residency (LEDGER line 75).

## 8. Deadlines

- The speedrun SR008 priority window closes Nov 1, 23:59 PT. YC W27 closes Nov 2, 20:00 PT (SB line 21; LEDGER line 75).
- The engine's kill check is 2026-11-01, and the same numbers are meant to go into the applications (GTM line 93).
- Separately, the ratified reel-cadence kill checks fall on **2026-10-25** (§2).

## 9. Open unknowns

Five things are unknown: the sends made to date, whether the personal IG is a Professional account, Trial Reels eligibility, Kenneth's weekly hour budget, and why SB shows 1 finisher with 0 starts. No primary source was found for how 16Personalities or Co-Star got their first users.

Sources: 22 cited, 3 UNSOURCED/UNKNOWN-marked.
