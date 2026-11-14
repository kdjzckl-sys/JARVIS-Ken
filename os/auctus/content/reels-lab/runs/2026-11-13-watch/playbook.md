# Eye-popping reel playbook (watch run 2026-11-13)

Aston, 2026-11-14. Built from the 14 breakdowns in `watch/`. The library is `os/auctus/content/reels-lab/techniques.json` (35 techniques) and the hook and structure recipes are in `patterns.json` (9 patterns). Draft-only: nothing here was posted, scheduled or sent.

## What this rests on

- **14 videos watched:** 10 short-form examples and 4 editing tutorials.
  - Six more were queued but not watched, because the box was out of RAM or the watch lock timed out: `tiktok-7669842211218935054`, `youtube-5ds2J1THdbY`, `youtube-G4i5sPJ1jDc`, `youtube-JQPWBHvS7lc`, `youtube-On_DVAjnkRY` and `youtube-niHtZBNaJ58`. Their stubs say how to rerun them.
- **How "outlier" is judged.** Views divided by channel subscribers, both as displayed logged out.
  - It's a rough proxy: Shorts reach non-subscribers, and channel size swamps it.
  - The run brief's account-median multiples (Zapier ~97x, Framer ~16x, Askins's most-viewed Short) were never re-checked, so nothing below leans on them.
- **What can't be checked.** watch.py deletes the audio after transcribing. So every claim about SFX or music in an example is unverified, and the four-layer sound method is tutorial-only for now.

| Tier | Video | Views / subs | Displayed |
|---|---|---|---|
| Top | Zapier lead automation `DwGtVdllKRo` | 0.97x | 76,102 views · 78,300 followers · 21 s |
| Top | Law Venture `XoafiS2iXEo` | 0.54x | 18,982 · 35,000 · 60 s |
| Top | Jason Staats CSV trick `rbvsItHn1YQ` | 0.50x | 26,831 · 54,100 · 54 s |
| Mid | Framer scroll transform `yszR2LFRqv0` | 0.29x | 103,906 · 360,000 · 33 s |
| Mid | Cody Askins $100/hour `OwoWJThEl0c` | 0.20x | 32,449 · 159,000 · 32 s |
| Mid | Jason Staats margin math `wx3i_p8nvU4` | 0.17x | 9,392 · 54,100 · 59 s |
| Low | Hormozi, who to hire `nm0rAOWyGtE` | 0.031x | 144,885 · 4,640,000 · 87 s |
| Low | Hormozi, $1.2M leak `qb10PdKMizM` | 0.029x | 136,269 · 4,640,000 · 144 s |
| Low | NBC 6 title fraud `VlUvrs0eknA` | 0.019x | 12,306 · 633,000 · 54 s |
| n/a | Jono Catliff WordPress `tiktok-7656899979834920212` | followers not visible | 31,400 views · 253 comments (0.81%, the run's highest comment rate) · 27 s |

Ten videos can't prove anything, and faces confound everything. Read what follows as "what the better ones did that the worse ones didn't", not as cause and effect.

## The one comparison worth trusting

Jason Staats posted both `rbvsItHn1YQ` and `wx3i_p8nvU4`: same channel, same branded template, same audience of accounting-firm owners.

| | Screen-led: `rbvsItHn1YQ` | Static card: `wx3i_p8nvU4` |
|---|---|---|
| Views | 26,831 | 9,392 |
| Longest shot | 7.26 s | 20.4 s, on a static table |
| How the screens are treated | Real tool screens, zoomed until legible, panned, spotlight reads, a whip into the result | One illustration card held 14.1 s, then 20.4 s, with cells too small to read |
| Where the payoff lands | On screen from 50.3 s of 54 | Zoomed only at 57.2 s of 59 |

The screen-led reel drew about 2.9x the views. That's one pair, not a rule. But it's the closest thing to a controlled test in the run, and it points the same way as everything else: **real screens doing a real job, with something moving every couple of seconds.**

## The short version

1. **Nothing sits still for more than about 2 seconds.**
   - Every screen gets a punch-in, a highlight, a cursor move or a cut.
   - The faceless and screen-led examples that did well all do this.
   - The static holds sit in the mid and low tiers.
   - A face can sometimes carry a long hold (Askins, Law). We don't have one.
2. **Show the chore, then whip to the fix.**
   - The top screen-led reels name the job the owner hates in sentence one and put its real screen behind the line.
   - A whip then marks the turn.
   - All three top-tier examples use a whip. None of the low tier does.
3. **Light up each thing as it's said.**
   - A highlight that hops step to step (Zapier), or a spotlight read on one sharp line (Staats), turns a spoken list into visual beats.
4. **Put text and a number on frame 0.**
   - This sample can't separate it, because every tier has text by 0.5 s.
   - The backing is lesson les-00027 (n=365), which already requires it.
5. **Close on a comment keyword.**
   - It's the only Instagram-native ask in the run, and it drew the highest comment rate.
   - It's also lesson les-00030.

## The rules, with the evidence

### 1. Something changes every 2 seconds (`motion-every-2s`, priority 92)

- **Framer** (`yszR2LFRqv0`): watch.json counts only 4 shots in 33 s, yet the frame changes every 1-2 s:
  - a push at 1.0 s;
  - glides across the editor from 1.5 to 4.5 s;
  - punch-ins at 10.0 and 17.0 s;
  - typing at 19-22 s;
  - a cut back at 25.33 s;
  - a zoom at 30.0 s.
- **Zapier** (`DwGtVdllKRo`): about 10 picture changes in 21 s, plus a highlight hop about once a second from 10 to 16 s.
- **Jono's TikTok**: 7.04 cuts per 10 s.
- **The low tier:**
  - Hormozi's leak video runs takes of 51.8 s and 33.5 s at 0.49 cuts per 10 s.
  - NBC holds 13.8 s on one screen.

reel.py today gives each shot one still with a 2% push, so b0's 4-6 s shots read as static. This is the biggest gap.

### 2. Punch in on what's being named (`punch-in-on-element`, 88)

- **In 5 of 10 examples:**
  - Framer at 10.0, 17.0 and 16.0 s (pull-back);
  - Zapier at 0:06.0;
  - Staats CSV at 0:12.1 and 0:18.5;
  - Staats margin at 0:57.2;
  - Law's jump reframe at 0:12.3.
- **Absent:** all three low-tier videos.
- **Tutorials:** CHwrHuEf3Jk (07:05.1) and ciAywjey0cY (00:00-00:02, 12:06) both teach it.

It does two jobs: it makes UI text legible on a phone, and it tells the eye where to go.

### 3. A highlight that hops with the voice (`highlight-hop`, 84) and the spotlight read (`spotlight-read`, 64)

- **Zapier's orange box (0:10-0:16)** jumps to each of five steps as they're named, and the canvas scrolls so the active step stays at the same height.
- **Staats** puts a highlighter swipe on the vendor's line at 0:14.8. He also runs three spotlight reads at 0:26.1, 0:31.2 and 0:37.8: the prompt is blown up, every line but one is blurred, and the frame pans along the sharp line as he reads it.

Both fit Auctus screens directly: Keel's queue cards, report sections and calculator rows.

### 4. Show the chore, not just say it (`pain-artifact-on-screen`, 80)

- **Zapier:** the lead spreadsheet is behind "I used to dread logging leads" by 0.8 s.
- **Staats CSV:** a 1,000-row sheet scrolls past while each column is named (3.6-8.8 s).
- **Jono:** seven fiddly screens in 2.2 s on "what used to take me 10 hours".

For us, the real screen is the blurred leads table or the Keel queue. Never stage a mess no real screen shows.

### 5. Whip from the problem to the fix (`whip-into-the-after`, 74)

- **Where it appears:**
  - Zapier at 2.2 s;
  - Jono at about 2.0 s;
  - Staats CSV at 51.5 s;
  - Law at 23.5 s;
  - Framer pushes into the tool at 1.0 s.
- **Tiers:** all three top-tier examples use one. None of the three low-tier videos does.

It's cheap: one ffmpeg `xfade` type.

### 6. A cursor that does the work (`cursor-live-typing`, 76)

- **Framer** types 10, then 1000, then -1000 into a focused field (19-22 s).
- **Zapier** clicks a button at 0:06.0.
- **Staats** taps a column header (6.5-7.5 s).
- **Jono** drags a widget at 00:03.1.

It shows the product is live. It's also the most expensive item on this list, because it needs a recorded shot type, not a still.

### 7. Script devices that showed up in the better reels

- **Before and after in sentence one, in "you" form (`before-after-line-one`, 70).**
  - Zapier: "I used to dread logging leads, now it's all automated."
  - Jono: "Stop manually designing...", then 10 hours to "like maybe 20 minutes".
  - Our host voice says "you", never "I used to". An AI voice can't claim the experience.
  - The "after" is a real product property, never an invented time saving.
- **Say the count, then one screen per item (`numbered-beats`, 68).**
  - Staats: "three things" at 15.4 s.
  - Zapier names a five-step chain.
  - Jono: steps 1-3.
  - Law: a salary, bonus and benefits triple.
  - NBC (low tier) counts down red flags too, so this one is common rather than decisive.
- **A concrete number by about 3 s (`number-in-first-3s`, 62).**
  - Askins: "how much money do you make?" at 0.0 s.
  - Zapier: "Just 5 mins?" on the cover.
  - Jono: "10 hours" at 2.6 s.
  - Staats: "a thousand transactions" at 3.6 s.
  - Mixed: Law has no numbers at all and still sits in the top tier, and Hormozi's leak video opens on a number and sits in the low tier.
  - For us the number is the viewer's input, a labelled example, or a demo figure with the chip on. It's never a result.
- **Name the viewer first (`audience-qualifier-first-words`, 55).**
  - Law's "If you're a lawyer" carries a plain talking head into the top tier.
  - It's mixed across tiers, though. Both Hormozi videos open on an identity line too.

## The formula: a 26-30 s Auctus reel

The workflow asked for 20-35 s. Lesson les-00029 [MKT] caps reels at 30 s, and it's a hard constraint, so this runs 26-30 s with 30.0 s as the ceiling.

Timings assume reel.py's real clock:
- the voice starts at 0.25 s;
- crossfades take 0.25 s;
- the end card holds 1.6 s.

At 170-190 wpm, 27 s of talk is about 75-85 words. The examples ran 168-278 wpm; the fast end may clip on the host TTS.

| Time | Beat | What's on screen | What's heard | Techniques |
|---|---|---|---|---|
| 0.0-0.5 s | **Cover** (frame 0 is cover.png) | Kicker = the trade (green caps). Headline = the number or the chore, 7 words or fewer. Chip = "Real screen · demo account" or SYNTHETIC. The window already shows the real "before" screen, never a blank. | Voice starts at 0.25 s | two-tier-cover-kicker, number-in-first-3s, pain-artifact-on-screen |
| 0.25-3.0 s | **Hook line** | Punch-in starts by 0.5 s toward the field being named; a highlight lands on it by about 2 s | One second-person sentence of 12 words or fewer: the chore plus the change. Or the money question. | before-after-line-one, audience-qualifier-first-words, punch-in-on-element |
| 2.0-2.8 s *(question variant only)* | **Pause** | The screen keeps pushing | About 0.75 s of silence | question-then-pause |
| ~3.0 s | **Hinge** | Whip (hblur, 0.2 s or less) from the "before" screen to the Auctus screen | Turn word ("Here's the same job...") | whip-into-the-after |
| 3.0-5.5 s | **Name it and count it** | The Auctus screen, the finished output first if there is one. Chip becomes "1 of 3". | What it does, in plain words. "AI" isn't the hook word. "Three things." | numbered-beats, result-first-cold-open |
| 5.5-18 s | **Three proof beats, about 4 s each** | Each spoken action gets one visual event within 0.3 s of its word: a highlight hop, a punch-in, a cursor click or typing, or a spotlight read. Nothing static for more than 2 s. The chip counts to "3 of 3". | One action per beat | highlight-hop, punch-in-on-element, cursor-live-typing, spotlight-read, evidence-cut-on-the-noun, motion-every-2s |
| 18-21.5 s | **Payoff** | The one number or property, with a pop on its word. This is the reel's longest hold, 2.5 s at most, still pushing. If trust is the point, highlight the real "Sends are simulated" or SYNTHETIC line. | The number, labelled as an example input or demo, never a result | key-word-pop, source-line-highlight |
| 21.5-24 s | **Rule and callback** | The opening screen again, now in its changed state | One sentence the owner can act on tomorrow | bookend-callback-close |
| 24-27.5 s | **CTA** | End card: "Free 20-minute call / Link in bio" | "Comment [KEYWORD] and I'll send you [the exact give]." | comment-keyword-cta |
| 27.5-29.1 s | **Tail** | End card held (reel.py's 1.6 s tail) | Bed fades out | |

**Audio:**
- the host voice, in talk style;
- pauses trimmed except the one planned pause;
- the bed at its current 0.08.

Add SFX only after an audio-keeping watch pass confirms them on the top-tier examples.

**Captions:** 2-4 words per chunk, with an accent on the number. reel.py's chunks run up to 7 words today.

**One tension to settle by test, not by taste.** The lab README says the CTA is the free 20-minute call, link in bio. Lesson les-00030 says to end on a comment keyword. The formula does both: the keyword is spoken and the call sits on the end card. If the two asks dilute each other, the first A/B is spoken-keyword against spoken-call, changing nothing else.

## The calculator reel, specifically

The Apply step is asked for a revenue-leak reel that points at the new calculator. Here's what's true on disk today.

**Status.**
- The calculator section exists in the site patch: `os/auctus/site/calculator/section.html`, part of `2026-11-13-ai-consultancy-calculator.patch`.
- I didn't check that it's live on auctussystemsops.com.
- It isn't in `assets.md`. So every calculator shot is NEEDS CAPTURE until TORQUE copies it into `screens/` and lists it there.
- reel.py can already frame a local HTML page at phone width from a text anchor, e.g. its heading, "What slow replies and busywork...". The section may need the site's CSS to render properly standalone, so check that when capturing.

**Its real fields.**

| Group | Fields |
|---|---|
| Revenue inputs | New inquiries a month (`#c-inq`) · Average value of a new client (`#c-val`) · Share that go cold before anyone answers (`#c-cold`, prefilled 25%) · Your close rate when you answer fast (`#c-close`, 20%) · Share of those you could win back with instant replies (`#c-win`, 50%) |
| Time inputs | People who do that work (`#c-ppl`) · Hours each spends on it a week (`#c-hrs`) · Cost of an hour of their time (`#c-cost`) · Share of that work AI could take (`#c-ai`, 40%) |
| Outputs | `#c-leak`, `#c-hours`, `#c-back`, `#c-total`, and the formula line `#c-math` |

**How it maps onto the formula.** Use the `money-question-cascade` pattern with the motion from `chore-then-after`:
1. Ask the inquiries question and pause.
2. Type an example value into `#c-inq` on screen.
3. Box `#c-leak` on its word.
4. Turn it monthly or annual.
5. Spotlight-read `#c-math` so it's checkable.
6. Close on "put your own numbers in", plus the keyword.

**The line not to cross.**
- The prefilled 25%, 20%, 50% and 40% are the calculator's starting assumptions. On a reel they're "example inputs", and the voice never states one as a fact about the viewer. "A quarter of your leads go cold" would be an invented stat.
- The output is never "you're losing $X". It's "on these example inputs, the formula gives $X; put yours in".
- That follows the positioning rule that every number is the visitor's own input or cited.

## What the low performers did (avoid)

- **Static holds.**
  - Staats margin parks on one table for 14.1 s and 20.4 s.
  - Hormozi's leak video runs 51.8 s and 33.5 s takes.
  - NBC holds 13.8 s.
  - With no face, a static screen dies.
- **Text too small for a phone.**
  - Staats margin's table cells.
  - Hormozi's handwriting, unreadable in every still.
  - Small captions in both Hormozi videos: about a third of frame width in `qb10PdKMizM`, 35-45% in `nm0rAOWyGtE`.
  - Nate Herk's full-window desktop body.
- **Running long.**
  - The low tier ran 144 s, 87 s and 54 s.
  - The two best screen-led reels ran 21 s and 27 s.
- **The payoff in the last 2 seconds.** Staats margin reaches "$80 2x" at 57.2 s of 59.
- **No ask, or an ask Instagram can't honour.**
  - Hormozi (both), NBC and Law have none.
  - Both Staats reels point a "FULL EPISODE" arrow at YouTube's related-video link.
- **Screens filmed instead of captured.** NBC shoots its laptop at an angle in shallow focus, and it goes soft by 3.0 s.
- **Text in the platform's UI band.** NBC's lower-third sits where Instagram's caption overlay would cover it. Keep everything above y 1,450.
- **Tutorial pacing in a reel.** Nate Herk's 18-minute body runs at 0.39 cuts per 10 s with 169 s takes, and Validation holds a recording for 52.8 s.

These are house rules, not findings, because this sample can't separate them:
- don't hook on the word "AI" (Law and NBC both do);
- no stock brains or charts;
- no first-person "I used to" from the host voice;
- no invented "after" times. Jono's "10 hours to 20 minutes" is his own hedged claim;
- no fake viewer comments as a hook. Isaac's comment cascade uses his real viewers' comments; Auctus has none to show, and can't invent them.

## What doesn't port

- **Faces and live people:**
  - Askins's guest disclosing his income;
  - Jono's wince on the hinge;
  - Hormozi's hands on his head;
  - Staats's black-and-white deadpan sip.
  - The faceless stand-in is a hard cut to one full-frame word card, or to the result field, held about 1.5 s.
- **Stock B-roll** (Law, Staats margin), **film and game clips** and **AI mascots** (Isaac), **AI-generated B-roll** (Nate Herk), and **third-party logos**. assets.md allows real Auctus product screens only.

## What reel.py can do today vs what's new

The Design step writes `renderer-v2.md`; this is the short list it starts from.

| Already built | New, cheap (S) | New, medium (M) | New, large (L) |
|---|---|---|---|
| Kicker and headline cover · disclosure chip · `at`-phrase shot timing · 0.25 s voice lead · safe-zone layout · bookend by reuse · counter via `chip` | `transition` (whip, slide, cut, flash) · caption chunks of 4 or fewer with a word accent · `pause_after` · `stamp` · key-word pop · motion-budget warning in `validate` | `zoom` from/to boxes · `box` highlight with a hard cut · `spot` spotlight read · cascade rows / count-up · montage block · split layout · SFX pass | `rec` shot: a recorded Playwright session with an injected cursor and typing |

The first three to build, by impact per hour: `transition`, then `box` with a hard cut, then `zoom`. Together they cover the top tier's main moves (whip, highlight hop, punch-in) on stills reel.py already makes.

## Still open

- **Rerun the six busy videos** when the box has more than 600 MB free. `G4i5sPJ1jDc` (Sheets canvas: inputs in, a live number out) is the closest subject match to the calculator.
- **Verify the SFX claims.** Keep the audio on one watch pass of `DwGtVdllKRo`, `rbvsItHn1YQ` and `XoafiS2iXEo`, then promote or drop `sfx-four-layer`.
- **Capture the calculator screen,** empty and filled with example inputs. TORQUE does this and lists it in `assets.md`.
- **Read the first posted batch at 72 hours.** Our own numbers (the [GT] tier) overrule everything in this file.
