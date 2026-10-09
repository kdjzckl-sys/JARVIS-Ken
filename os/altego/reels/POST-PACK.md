# @altdotego post pack v1 (2026-10-08)

Everything here gets posted by hand. Nothing is scheduled or posted by an agent. Files: `Downloads/altego-post-pack/` (numbered in posting order).

**Gate: post after the web deploy is live** (integ/gtm @ 3225d8d). The bio link sends people to the test, so the test has to be the new one: birth step optional, Origin Card, `?via=` counting.

## The routine for each post (about 3 min)

1. Swap the bio link to that reel's tag: `www.alt-ego.org/?via=altdotego-ep<N>`. The newest reel owns the bio; older reels keep pulling views but stop getting credit. That's fine for week-over-week reads.
2. Upload the file. **Cover:** pick the frame given below. Every hook frame sits inside the 3:4 grid crop.
3. Paste the caption. Audio: keep the original track (original audio ran 2.99x vs trending 1.02x, STRATEGY v2 H14).
4. **Optional, gives clean per-reel numbers:** post a Story with a link sticker to the same tag.
5. Run `/posted` at the keyboard so the reel enters the ground-truth store.

Read the results with `ALTEGO_ADMIN_TOKEN=... node os/altego/attribution/via-readout.mjs --days 30`. Put views from IG insights into `os/altego/attribution/views.json` to get starts per 1,000 views.

## Order (3 weeks, about 4 a week on the brand account; founder episodes run Mon/Wed/Fri on Kenneth's own account)

| # | File | Why it's in this slot | Cover |
|---|---|---|---|
| 1 | `01-launch-interactive.mp4` (39.5s) | Anchor: what this account is. **Pin it to the profile.** | 0:01 |
| 2 | `02-which-one.mp4` (18s) | Quiz plus "comment your number, tag your 3": the strongest share mechanic in the pack | 0:00.6 |
| 3 | `03-sage-and-innocent.mp4` (17s) | Tag-a-friend pair | 0:00.6 |
| 4 | `04-receipts.mp4` (15s) | Light grade, sells the Brotherhood idea | 0:00.6 |
| 5 | `05-rebel-texts.mp4` (17s) | Text-thread format, light | 0:00.6 |
| 6 | `06-creator-unfinished.mp4` (15s) | First dark-grade cut, placed after the light ones (dark ran 0.37x in the showcase lab) | 0:00.6 |
| 7 | `07-sage-research.mp4` (16.8s) | Counter beat, light | 0:00.6 |
| 8 | `08-chasing-greatness.mp4` (12s) | L3 brand film, once a fortnight | 0:00.5 |
| 9 | `09-shadow-pairs.mp4` (15s) | Shadow explainer | 0:00.6 |
| 10 | `10-jester-quiet-car.mp4` (15s) | | 0:00.6 |
| 11 | `11-sovereign-plan-changes.mp4` (15s) | | 0:00.6 |
| 12 | `12-explorer-stay.mp4` (22s) | Longest of the memes; goes last until the data says length doesn't matter | 0:00.6 |
| 13 | `13-gym-split.mp4` (15s) | Archetype x training, dark | 0:00.6 |

Not in the pack: **launch-brag**. Its end card shows the URL (rule since 10-07: "Link in bio", never the URL), and it says "about 10 minutes". Its source assets are gone, and launch-interactive carries the same message. **Do not post it.**

## Captions (paste as is; no em dashes; the hashtags are optional)

**1. launch-interactive**
three worlds. one read on who you are.
know yourself. build yourself. prove it with others.
the first wave is open and free. link in bio.

**2. which-one**
four kinds of people who still haven't started. be honest: which number are you?
comment it. tag the three friends who are a 4.
the free read tells you which one you are, not which one you'd pick. link in bio.

**3. sage-and-innocent**
one says it won't work. one says it can't fail. you know exactly who they are.
tag them both.
find out which one you are. link in bio.

**4. receipts**
"starting monday" hits different when your House can see it.
you don't post highlights. you post receipts.
link in bio.

**5. rebel-texts**
the fastest way to stop a rebel from doing something is to tell them to do it.
send this to the friend who'd never admit it.
link in bio.

**6. creator-unfinished**
4,000 ideas started. zero finished. sound familiar?
the fix isn't more ideas. it's day 1: finish one small thing.
find your archetype. link in bio.

**7. sage-research**
41 hours of research. 0 days started.
what did you understand today that you haven't acted on yet?
link in bio.

**8. chasing-greatness**
chasing greatness. your own.
link in bio.

**9. shadow-pairs**
every archetype has a shadow. it's who you become when you're tired, stressed, or losing.
which one showed up for you this week?
link in bio.

**10. jester-quiet-car**
funniest in the room, quietest in the car after.
if that's you, there's a name for it. link in bio.

**11. sovereign-plan-changes**
the plan changed at 9:04am. you've already rebuilt the whole week in your head.
send this to your most organized friend.
link in bio.

**12. explorer-stay**
three cities in your head this month. unpacked in none.
move toward what calls. then stay.
link in bio.

**13. gym-split**
every archetype as a gym split. which one are you?
comment yours.
link in bio.

Hashtags (pick 3 at most): #personality #archetypes #selfimprovement #discipline #mindset

## Changes made today (2026-10-08, PRISM)

- **Claims fixed** (re-rendered; old cuts are in each reel's `old/`):
  - jester: "reads how you behave, not how you describe yourself" was false, because Astra scores written answers and dilemma choices. Now "reads the pattern, not the label you'd pick."
  - creator: "a plan with dates" became "as a week-by-week plan", which is what Higher-Self builds.
  - sovereign: "placed in a House with people built like you" became "Your archetype has a House. Standing there is earned." The old line leaned on the app's fake "47 active members" (see the app bug below).
- **Loudness:** the 10-08 batch played at -16.0 to -16.7 LUFS. All five are now -14.1 to -14.2 LUFS with true peak -2.8 to -3.0 dBTP, matching the 08b batch. Video stream copied untouched.
- **App bug found (not fixed here):** every Brotherhood House card in the app tells real users "47 active members. House standing: rising." (alt-ego-app.html ~6190 and ~12111). That's fabricated social proof. It needs its own fix and gate.
