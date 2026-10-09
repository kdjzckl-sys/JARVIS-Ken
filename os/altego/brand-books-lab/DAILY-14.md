# Founder lane, days 1-14: the 15-minute shoot cards

PRISM, 2026-10-09. The founder lane is now daily (decision 2026-10-08, three reels a day). **Kenneth's call on 10-09: founder reels post on his personal Instagram, not @altdotego.** D2C and meme stay on @altdotego. Plan of record: `../marketing/2026-10-09-to-15-slate.md`.

Every card below is shootable in about 15 minutes: one location, one setup, the hook in three takes, two or three beats, the CTA. The full scripts (`scripts/NN-*.md`) still hold the reasoning and grounding. Where a card cuts something from its script to fit the 15 minutes, it says so. Editing is separate from the shoot.

## Rules on every card

- **Numbers on camera are real or absent.** Each card names the command that produces its number. If the command fails or the gate isn't met, cut the line. Don't estimate and don't round up.
- **Frame 1:** your face, plus a native-text line of 15+ words (showcase rule 1, 6.17x). Never a contrarian opener (H18, 0.29x). Never UI on frame 1 (H06).
- **CTA is "link in bio"**, never "link pinned". Instagram comment links aren't clickable. Before you post, point your personal bio link (and a Story link sticker) at that card's tag: `www.alt-ego.org/?via=kenneth-ep<N>`, where N is the script number.
- **Original voice audio, natural light, no dark grade.** Jump-cut every sentence so shots land at 2-3.5s.
- **Ep. numbers in captions** count only the Building episodes (S1) actually posted, in posting order.
- **Morning-slot days** (2, 5, 8, 11, 14): film the evening before.
- **If a card's gate fails**, swap it with the card named in "If the gate fails". The tag follows the script, not the day.
- **Register after posting:** `python -I os/altego/cadence/daily.py post --lane founder --account kenneth --via kenneth-ep<N> --hook "<frame-1 text>" --duration <s>`. As of 10-09, `daily.py` defaults the founder lane to the kenneth account, so `--account kenneth` is redundant but harmless. **Always pass `--via`**: left to itself, `daily.py` numbers founder tags 1, 2, 3 in posting order, not by script number.

Founder numbers live on a different account from D2C and meme, so a founder-vs-meme gap is **an account gap as much as a format gap.** Never read it as a format test.

---

## Day 1 · Fri 10-09 · evening · `kenneth-ep11` · type D (proof) · script 11, My week in receipts

- **Frame 1:** you holding your phone with your training log open. Text: "my week in receipts, for people who keep score on themselves. including the one thing I missed" (17 words).
- **15 minutes:** pull up 4 receipts that already exist on your phone (training log, sleep, one school or work thing, one build thing) and screen-record each for 3s (5 min). Shoot the hook and the close as a selfie, three takes (4 min). Record the voice-over once (3 min).
- **The miss is mandatory.** One thing you didn't hit, said plainly.
- **Numbers:** sessions this week and a top set; average sleep. From your own logs only.
- **Cut from the script:** the fifth receipt, if it has no real number.
- **Never on screen:** anything from the internship, the fund or a client.
- **Caption:** "Receipts, week 1. Including the miss."
- **CTA:** "Post yours and tag me." Add "I'll repost the honest ones" only if you'll actually repost them.
- **If the gate fails:** n/a.

## Day 2 · Sat 10-10 · morning · `kenneth-ep1` · type A · script 01, I took my own test

- **Frame 1:** "I built a personality test and it told me my worst trait. this is the part I didn't want to hear" (21 words).
- **Night before (2 min):** screen-record your real result card on your phone, at 1x, for 3s.
- **15 minutes:** sit at the window, phone at eye level. Hook in three takes. Then three beats: what the archetype and Shadow are; "mine's [YOUR ARCHETYPE]"; your Shadow line read word for word, plus the last real time you did it. Then the CTA.
- **Gate:** your real result. Your archetype and Shadow line, verbatim from the app.
- **Cut from the script:** the end card (optional anyway).
- **Caption:** "Built it. Took it. The Shadow part stung. What did yours say?"
- **CTA:** "Take it and tell me if yours fits. Link's in my bio."

## Day 3 · Sun 10-11 · midday · `kenneth-ep2` · type C · script 02, Why I'm building this (Building Ep. 1)

- **Frame 1:** "every plan I followed was written for somebody else, so I started building the one I wanted" (16 words).
- **Before Saturday night (5 min, not part of the shoot):** write your real origin moment in 2-3 sentences: where you were, what happened, what you realized.
- **15 minutes:** walk-and-talk, arm's length, one continuous take with jump cuts. Two takes of the whole thing.
- **Cut from the script:** the b-roll.
- **CTA change:** "It's in beta with my friends right now" is out of date, because the site is open. Say: "It's free and open right now. Link's in my bio."
- **Caption:** "Ep. 1. Why I'm building Alt. Ego."
- **If the gate fails** (moment not written): shoot Day 11's card (script 20) today, and move 02 to Day 11.

## Day 4 · Mon 10-12 · evening · `kenneth-ep6` · type B · script 06, 6 of 15 quit at one question (Building Ep. 2)

- **Frame 1:** "[X] of [Y] people quit my app at the exact same question. here's the question, and what I'm changing" (19 words).
- **That morning:** `node os/altego/dashboard/snapshot.mjs`. X = birth-step abandons and Y = intake starts, last 7 days, exactly as printed. The 10-07 numbers were 6 of 15. Say whatever today's are.
- **15 minutes:** desk, one take per beat.
- **Cut from the script:** the 3s birth-step capture, if you don't already have one.
- **The fix:** say "fixed" only if the birth-optional build is live on www.alt-ego.org. Otherwise: "here's what I'm testing."
- **Caption:** "Building in public means posting the bad numbers too. Ep. 2."
- **CTA:** "Link's in my bio. Tell me where you'd quit."

## Day 5 · Tue 10-13 · morning · `kenneth-ep12` · type D · script 12, What your Shadow is

- **Frame 1:** "your best trait and your worst trait are usually the same trait. here's mine, and what it turns into" (19 words).
- **15 minutes (really about 8):** by a window, tight, still. Three beats: your archetype at its best, then its bad-week version; "that second one is what my test calls your Shadow"; "most tests only tell you the nice part."
- **Gate:** your real archetype, same as Day 2.
- **Caption:** "What's the bad-week version of you?"
- **CTA:** "Find out what yours turns into. Link's in my bio."

## Day 6 · Wed 10-14 · midday · `kenneth-ep17` · type A · script 17, How my type trains

- **Frame 1:** "I'm a [YOUR ARCHETYPE]. this is how my type trains, and the part of my shadow that shows up in the gym" (21 words).
- **15 minutes, inside a normal session:** phone on a plate stack, rear camera. Three points, 5s each, each one something you actually do. Hook and close as selfies. Record the voice-over right after.
- **Shoot off-peak.** Nobody else in frame without their yes.
- **Gate:** your real archetype, and points that are true of how you train.
- **Caption:** "Other types: comment yours." Add "and I'll guess your split" only if you'll answer.
- **CTA:** "Find your type, then tell me if it matches how you train. Link's in my bio."

## Day 7 · Thu 10-15 · evening · `kenneth-ep22` · type C · script 22, Build log (Building Ep. 3)

- **Frame 1:** "[N] people started my personality test this week. here's what I shipped and what broke" (15 words). If the snapshot fails, use: "if you're building something with no users yet, this is what week 1 looks like" (15 words).
- **That morning:** `node os/altego/dashboard/snapshot.mjs` for N (intake starts, 7 days).
- **15 minutes (about 10):** desk, one take per beat. Shipped, broke, next.
- **"Shipped" means live on the site**, not merged on a branch.
- **Caption:** "Build log, week 1. Shipped, broke, next."
- **CTA:** "Try it and tell me what breaks for you. Link's in my bio."

## Day 8 · Fri 10-16 · morning · `kenneth-ep8` · type D · script 08, One thing about Sovereigns

- **Frame 1:** "if you always end up running the group project, you're probably a Sovereign. here's the part they hate hearing" (19 words).
- **The engine's own lines, pre-filled from `ARCHETYPES.sovereign` in alt-ego-app.html.** Say them close to verbatim:
  - Best: "They build order where there was none, and people feel safer when they arrive."
  - Shadow: "Under stress a Sovereign turns into the Tyrant: dismissing input, choosing distance, treating help as weakness."
  - Then one everyday example of your own.
- **15 minutes (about 8):** campus, chest-up, walking or standing.
- **Cut from the script:** the generated b-roll.
- **Caption:** "One thing about Sovereigns. Which archetype next? Comment it."
- **CTA:** "Tag the one you thought of. Not sure what you are? Link's in my bio."
- **Same week, other account:** the meme lane posts sovereign-plan-changes on Day 5. That's fine; they're different formats on different accounts.

## Day 9 · Sat 10-17 · midday · `kenneth-ep21` · type B · script 21, Did we get you right? (Building Ep. 4)

- **Frame 1:** "everyone who finishes my personality test gets asked one question after: did we get you right?" (16 words).
- **That morning:** `ALTEGO_ADMIN_TOKEN=... node os/altego/beta-launch/fitcheck-readout.mjs --days 30`. Use signed-in, primary-slot counts only: N answered, F fits, M not me.
- **Gate:** at least 10 signed-in submits. No percentages under 20.
- **Never on screen:** the readout. It contains people's own words.
- **15 minutes (about 8):** one take per beat.
- **Caption:** "[F] of [N] said it fits. Here's what I'm doing about the rest."
- **CTA:** "Take it, and if it's wrong about you, say so. Link's in my bio."
- **If the gate fails:** shoot script 20 (Day 11's card) today, and move 21 back a week.

## Day 10 · Sun 10-18 · evening · `kenneth-ep9` · type D · script 09, My Sunday night

- **Frame 1:** "if Sunday night is when you decide who you're gonna be this week, this is my whole reset" (18 words).
- **Has to be shot on a real Sunday, during your actual reset.** That's why it's pinned to Day 10.
- **15 minutes:** lamp on, readable, not dark-graded. Phone on a tripod, rear camera, three steps at 4s each. Hook and close as selfies.
- **Never on screen:** other people's names on your calendar (blur them).
- **Numbers:** how long the reset takes, and the thing that doesn't move (e.g. sleep hours). Both real.
- **Caption:** "What's yours? Steal mine if it fits."
- **CTA:** "If you want a plan built around your type instead of mine, link's in my bio."

## Day 11 · Mon 10-19 · morning · `kenneth-ep20` · type C · script 20, You took a test, then nothing (Building Ep. 5)

- **Frame 1:** "if you still remember your personality type from a test you took years ago, what did you do with it?" (20 words).
- **15 minutes (about 8):** front camera, still, eye level. Three fingers count down the three steps.
- **Cut from the script:** the optional reveal-to-plan capture.
- **Gate:** none. This is the card to swap in when Day 3 or Day 9 can't shoot.
- **Caption:** "What's your type? And did it ever change anything?"
- **CTA:** "Take it, and this time do something with it. Link's in my bio."

## Day 12 · Tue 10-20 · midday · `kenneth-ep3` · type A · script 03, The plan written for someone else

- **Frame 1:** "if you've quit 3 programs this year, this one's for you. I've quit more than that" (16 words). Use the second sentence only if it's true.
- **15 minutes, between sets:** sit on a bench, rear camera on a plate stack, waist-up. Four beats. Mute the room or shoot when it's quiet.
- **Gate:** a real program you started and dropped, and the real reason.
- **Caption:** "How many have you quit? Be honest."
- **CTA:** "I'm building something that does that for you. Link's in my bio."

## Day 13 · Wed 10-21 · evening · `kenneth-ep23` · type B · script 23, The quit question, two weeks later (Building Ep. 6)

- **Frame 1:** "two weeks ago [X] of [Y] people quit my app at the same question. here's what happened next" (18 words). X and Y are what you said on Day 4.
- **That morning:** `node os/altego/dashboard/snapshot.mjs`. This week's birth-step abandons vs starts.
- **Gate:** if starts are under 10, say "too few people this week to tell." If the fix isn't live, say so; don't say "fixed".
- **15 minutes (about 8):** same spot as Day 4.
- **Caption:** "Ep. 06 follow-up. Posting the number either way."
- **CTA:** "Go through it yourself and tell me where you'd stop. Link's in my bio."

## Day 14 · Thu 10-22 · morning · `kenneth-ep10` · type D · script 10, What I won't trade

- **Frame 1:** "for the people doing 5 things at once and still sleeping 8 hours, here are the two I don't trade" (20 words).
- **15 minutes:** a walk-in at the gym entrance, then a still selfie for the rest.
- **Name only the roles that are true this semester.** The "8 hours" and "[4-5] training days" must match your real numbers this month.
- **Cut from the script:** the sleep-tracker b-roll, unless it's already on your phone.
- **Caption:** "What are your two?"
- **CTA:** "I built Alt. Ego to make a plan around the stuff you won't trade. Link's in my bio."

---

## Rotation check

| Type | Cards |
|---|---|
| A, my own test | Days 2, 6, 12 |
| B, what N people got | Days 4, 9, 13 |
| C, build log | Days 3, 7, 11 |
| D, one thing / proof | Days 1, 5, 8, 10, 14 |

No two days in a row share a type.

**Held past day 14:**
- 07: re-timing the intake takes about 25 minutes by itself, so it doesn't fit the 15-minute shoot. Shoot it after the birth-optional deploy, once a person has timed the new flow.
- 04: needs 20+ completes.
- 05: needs a real week on the plan.
- 13, 14, 15, 18, 19: need a friend's on-camera yes.
- 16: needs a real container for the 20.

**If Day 1 slips** (the web deploy isn't live): shift every card by the same number of days. Then put 09 back on a real Sunday and 11 back on a Friday, by swapping each with the nearest type-D card.
