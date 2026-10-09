# 2026-10-08: Alt. Ego copy goes unflinching, and Alt. Ego posts three reels a day (D2C, meme, founder-led), measured

**Decided by:** Kenneth, directly, in the JARVIS session on 2026-10-08: "for Alt. ego I want to do 1 b2c/d2c reel, 1 meme reel, 1 founder-led reel each day run statistics on this, yes switch to unflinching". He did not convene `/board`. Both calls can be reversed within a week, so this file records them.
**Supersedes:**
1. The open "copy register" thread in `areas/alt-ego/state.md`. It had been open since Ferrari's 07-28 recommendation, which Maybach endorsed.
2. The "faceless" default, **for Alt. Ego's founder-led lane only**. That covers two things: Kenneth's content defaults, and his 08-16 confirmation of faceless ("ok how do we do that", flag `20260816-183853-maybach-0`, recorded in `areas/alt-ego/state.md`). The brand look stays premium and cinematic. Meme and D2C reels may stay faceless.
3. The posting volume in `os/altego/startup-reels-lab/STRATEGY.md` v2: 4 brand memes a week plus 3 founder episodes a week on the personal account. That becomes 3 reels a day, 21 a week.

## The call

1. **The copy register is unflinching, not aspirational.**
   - The cinematic production grade stays. Only the words change.
   - Honest and high-status ("41 hours of research. 0 days started."), never soft ("it's okay if you didn't").
   - "Best version of yourself" stays retired.
2. **Three reels a day, one per lane.**
   - **D2C:** product-forward. It shows what the read or the app gives you, with a direct CTA to take the free read.
   - **Meme:** archetype or identity humour, made to be sent to someone. This is L1 in STRATEGY v2.
   - **Founder-led:** Kenneth on camera, real voice, face on the cover. This is L2 in STRATEGY v2. The no-synthetic-founder rule still holds: it is him, never a generated likeness.
3. **The posting design gives clean statistics.**
   - All three lanes post on @altdotego unless Kenneth says otherwise. One account keeps the comparison clean, because account size isn't mixed into the lane effect.
   - One reel per lane per day makes each day a block, so lanes are compared within the same day.
   - The posting slot rotates daily, so time of day isn't mixed into the lane effect either.
   - Every reel gets its own `?via=altdotego-ep<N>` tag.
   - Metrics are recorded at a fixed age: 24h, 72h and 7d. 72h is the scoring age.
   - Tool: `os/altego/cadence/daily.py`. It is Class C and makes no model call.

## Why

- **The founder lane:**
  - The reels lab killed "founder on camera lags on reach": 3.09x vs 1.02x, n=113 vs 66, 20 accounts, P=0.017 (H12).
  - It also killed "a faceless cover beats a face": 2.66x vs 1.06x (H05).
  - All of that is external data. Alt. Ego has 0 posts of its own.
- **Three a day:**
  - Volume is the fastest route to Alt. Ego's own evidence. The lab only ranks our rows above the external corpus once there are 20 scored own posts; at 3 a day that takes 7 days instead of about 4 weeks.
  - Each lane reaches n=5 within the first week.
- **Unflinching:**
  - It was the reveal-register finding (`areas/learning/altego-ui/registers.md`).
  - Most captions in the 10-08 post pack are already written this way.

## What it doesn't change

- **Kenneth posts every reel by hand.** No agent publishes, schedules or posts. `INSTAGRAM_ALLOW_POST` stays unset.
- **The posting gate stays:** reels that send people to the test wait for the web deploy (`integ/gtm-2026-10-08`), so that `?via=` counts.
- **Commercial-safe generation only.** No Higgsfield. No synthetic founder face or voice.

## Known risks, stated up front

- **Inventory.** The post pack holds about 10 memes, about 2 D2C reels (launch-interactive, receipts) and 0 founder reels. At one a day:
  - D2C runs out on day 3.
  - Memes run out around day 10.
  - Founder-led needs filming every day from day 1.
  - So production has to run at 7 a lane a week from week 2.
- **Kenneth's time.** Filming every day sits against the non-negotiables in the compass.
- **Views are not conversion.** The lab measures views. Whether a lane drives intake starts is only visible through `?via=`, which needs the deploy.

**Kill condition:** at the 14-day read, any one of these:
- (a) Fewer than 80% of planned reels were posted (fewer than 34 of 42). Then the cadence drops to the lanes that were actually kept.
- (b) A lane's 72h views trail both other lanes with P(direction) ≥ 0.90 across at least 10 paired days. Then that lane is cut or reworked.
- (c) Median 72h views across all lanes are flat or falling from week 1 to week 2, with zero `?via=` intake starts. Then the whole cadence is cut back to STRATEGY v2's 7 a week.
Each is read with `python -I os/altego/cadence/daily.py readout`.
**Kill check:** 2026-10-25
