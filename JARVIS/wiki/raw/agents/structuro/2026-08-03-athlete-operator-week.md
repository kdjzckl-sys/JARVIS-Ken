---
agent: structuro
query: Build the weekly schedule architecture around confirmed hours — morning gym, WOW field 11:00–18:00, plus Auctus, Alt. Ego, and basketball/sprint work
date: 2026-08-03
mode: build
identity: the kind of person who trains before the world opens and builds after it closes — and who protects the sleep that makes both possible
keystone_vote: Out the front door to the gym before the day gets a chance to negotiate with you
compass_link: "Body (certified multi-sport athlete) + Auctus/Alt. Ego ramp — CONFLICT FLAGGED against 'quality time for myself, friends, and family' and against 90-day check #1 'not burned out'"
---

# The Athlete-Operator Week: fit bolt's 5-day block, a 35-hour field job, and two ventures into seven days without borrowing from sleep

## Mode
build — you named the anchor decision (gym in the morning) and the fixed block (WOW 11:00–18:00). Everything else is a residual that has to be architected, not hoped for.

## Identity

You are becoming **the kind of person who trains before the world opens and builds after it closes.** Not "a founder who's trying to stay in shape," not "an intern who lifts when there's time." Someone for whom the 6am session is not a decision — it's what the morning *is* — and who treats the 8 hours of sleep as the thing that underwrites both the body and the businesses, not as the slack fund everything else raids.

The thing you have to internalize before reading the schedule: **in this configuration, sleep is not a recovery input. It is the budget constraint.** Every hour you take from it, you take from the recomp and from tomorrow's field-day output simultaneously.

---

## What's confirmed vs. what's assumed

**CONFIRMED by Kenneth, 2026-08-03 — these are facts, not assumptions, and the entire architecture is built on them:**

- **WOW Brand field/sales work runs ~11:00–18:00** — midday block, out in NYC territory, door-to-door merchant services, Manhattan-first.
- **The gym happens in the morning, before he leaves for the field.** This is the anchor decision; everything below is built around it.
- **Evening after ~18:00 is recovery + Auctus Systems & Ops + Alt. Ego build time.**

Confirmed from the repo: bolt's active block (`2026-08-02-reactive-rebuild-pf-joint-first`) — 5 gym days, 6 court touches, 2 HIGH-CNS days, 90 ground contacts/wk cap, Planet Fitness equipment, outdoor explosive work. Compass non-negotiables: 8+ hours sleep, 4+ gym days/wk, 15 min reading/day.

The three genuine unknowns — **wake/bed times, whether WOW runs Saturdays, and travel time on either end** — are flagged in the table further down and answered in the closing section.

---

## The honest conflict analysis (read this before the grid)

You asked for it straight. Four conflicts, in descending order of how much damage they do.

### Conflict 1 — The evening is not "after 18:00." It's about 75 minutes.

This is the finding that matters most, and I think it's the one you're wrong about.

Run the arithmetic with a 10:15 departure and a 19:00 return (both flagged assumptions, see below):

| Slot | Time | Duration |
|---|---|---|
| Wake | 05:15 | — |
| Out the door → train | 05:45 – 08:15 | **2h30** |
| Home, shower, real breakfast, repack | 08:15 – 10:15 | 2h00 |
| Commute to territory | 10:15 – 11:00 | 45m *(flagged)* |
| **WOW field** | **11:00 – 18:00** | **7h00 (confirmed)** |
| Commute home | 18:00 – 19:00 | 60m *(flagged)* |
| Dinner + decompress | 19:00 – 19:45 | 45m |
| **Build block (Auctus OR Alt. Ego)** | **19:45 – 21:00** | **1h15** |
| Shutdown + read | 21:00 – 21:15 | 15m |
| Asleep | 21:15 | 8h00 to 05:15 |

**Your weeknight build block is 75 minutes. Not three hours.** If you've been planning Auctus *and* Alt. Ego in the same evening, you're over-budget by roughly three hours a night, and the only account that can pay it is sleep — which is a compass non-negotiable *and* the mechanism your recomposition actually runs on.

The structural version, so it survives your real numbers changing:

> **Build block = (D + 11:00) − R − 1:00**
> where **D** = departure for territory, **R** = arrival home.

Every 15 minutes your evening commute runs long costs 15 minutes of build time, one for one. And so does every 15 minutes your departure moves *earlier* — because an earlier departure pulls the wake time earlier, which pulls bedtime earlier. **The build block is the residual of the entire system. It absorbs every shock.** That's precisely why it needs a floor, not a target (see Environment Design).

### Conflict 2 — The field day is a training variable you aren't accounting for

A morning lift before seven hours standing is a real interference problem, but not the one people usually name. This isn't classic concurrent-training interference (endurance work blunting hypertrophy signaling). Seven hours of Manhattan pavement is **low-intensity NEAT** — call it 800–1,200 kcal/day on top of your deficit (rough estimate, unmeasured, flagged).

That does one of two things, and both are bad:

- It **overshoots the cut rate.** At 170 → 160 lb, the rate that preserves lean mass is roughly 0.5–0.75 lb/week. An extra 1,000 kcal/day of unplanned NEAT makes 1.5–2 lb/week trivially easy to hit — and that's where muscle and vertical go.
- Or it **eats the recovery budget**, and the first thing that shows is bolt's Thursday fly-in times.

**The fix costs zero schedule and is the highest-leverage line in this brief: eat for the field day.** Add ~300–500 kcal on field days versus non-field days. You are not cutting on a sedentary baseline anymore. Treat WOW as a fifth cardio session and feed it.

### Conflict 3 — Monday and Thursday are two-location days that may not fit before departure

Per bolt (`2026-08-02-reactive-rebuild-pf-joint-first`), Mon and Thu run outdoor explosive work **plus** a Planet Fitness lift. Thursday is the longest session in the block: 15-min warm-up + Movement Block + ankle hops + depth jumps + bounds + **five max-velocity fly-ins with mandatory 6–8 minute full rests** + hip thrust + weighted pull-up + press. That's 2h30–3h00 across two locations before you shower.

With a 10:15 departure it fits — barely, and only if the park and the PF are close. If they aren't within ~10 minutes of each other, or if D is earlier than 10:15, **Thursday does not fit the morning.**

**Pre-committed fallback: split Thursday.** Explosive work and fly-ins stay in the AM (they're the fresh-CNS pieces and cannot move), the PF lift goes to 19:00 that evening. That converts Thursday into a two-a-day and costs you Thursday's build block entirely — which is why Thursday's build block is already scheduled as zero below. Same fallback available for Monday.

There's a dated constraint on the outdoor half nobody's flagged: **the morning outdoor window closes as this block runs.** NYC-area sunrise moves from roughly 5:55 on Aug 3 to roughly 6:25 by Sep 6 — about a 30-minute drift. A 6:00 start is first light today and pre-dawn during the final week. Check the actual sunrise before you program a dark 20m sprint on unlit ground.

### Conflict 4 — Cut + build muscle + peak vertical + 35h/week standing sales job

These do not co-maximize, and bolt already conceded two of the three: this block **maintains** strength and explosive output while you strip fat, and does not chase a vertical PR, a squat PR, or a 20m PR. Adding a 35-hour field job doesn't change that verdict — it hardens it.

So here is the priority stack for this block, and I want it stated rather than discovered:

1. **Hold the cut rate at 0.5–0.75 lb/wk.** This is the byproduct-generator; power-to-weight is worth more to your vertical right now than anything in the gym.
2. **Hold 8+ hours of sleep.** It underwrites 1 and 3 both.
3. **Maintain strength and the 90-contact ceiling.** Five gym days.
4. **Court skill — the first thing that gets cut**, and it does get cut. See below.

**Vertical PR is not on the table while WOW is running.** Say it out loud now so it isn't a disappointment in October.

### Where bolt's program does NOT fit — stated explicitly

You asked me to flag this rather than pretend. bolt's tally is 5 gym days + 6 court touches + 4 "real skill days."

- **5 gym days survive.** All five fit the morning window.
- **6 court touches survive — but in degraded form.** The 10-minute weak-hand 2-ball series (bolt's never-cut item) gets stacked onto the end of every PF session, so the touch count holds.
- **4 real skill days do NOT survive.** bolt's Tue (35 min), Wed (40 min), and Fri (40 min) tactical/arsenal blocks come *after* the lift. Adding 35–40 minutes to a morning that already ends at 08:15 pushes departure past 10:15. They don't fit the morning, and in the evening they'd consume the entire 75-minute build block.
  **Verdict: you get 1 full skill day (Saturday) plus whatever evening court you can actually reach on Tue/Fri. Assume 1–2, not 4.** The arsenal work — snatch-back, two-foot rise, floater at three distances — will develop roughly a third as fast as bolt programmed it. That's the price of the field job. It's the right thing to pay, because #1–#3 above matter more this block.
- **The contact cap is already at ceiling (90/90).** Do not add anything explosive to solve a scheduling problem. If something explosive has to move, the Saturday skater bounds come out first, per bolt.

---

## FLAGGED ASSUMPTIONS — I did not invent these, and the grid below is movable

*(WOW's 11:00–18:00 field hours and the morning-gym anchor are **confirmed** and are deliberately absent from this table. The three rows that could actually change the grid are #1–#3.)*

| # | Unknown | What I assumed | Why it matters |
|---|---|---|---|
| 1 | **Wake / bed times** | 05:15 / 21:15 | **Compass does NOT say 5am/10pm.** I checked. `compass.md` under "What I refuse to trade" says only **"8+ hours of sleep"** — no clock times anywhere in the file. The prior structuro brief (2026-05-29) flagged your wake time as unconfirmed too, and it still is. My 05:15/21:15 is *derived* from a 05:45 gym start + your 8-hour floor, not reported by you. |
| 2 | **Does WOW run Saturdays?** | Built both versions below | Determines whether Saturday is your live-5v5 + long-build day or a sixth field day. If it's a sixth field day, **Sunday has to absorb everything** and the architecture gets materially tighter. |
| 3 | **Travel time, both ends** | 45 min out, 60 min back | This is the single most load-bearing unknown. At 60 min each way the day runs 10:00–19:00 and the build block drops to ~60 min. At 75+ min each way it drops under 45 min and **the correct answer is to stop trying to build on weeknights at all** and move everything to Sunday. |
| 4 | **PF hours + location proximity to the outdoor site** | 24h, close | Gates the Mon/Thu split fallback. |
| 5 | **Morning court/track access** | Outdoor court reachable | Gates whether the weak-hand stack works pre-08:15. |
| 6 | **Fasted vs fed morning training** | Not assumed | Affects the 05:15–05:45 slot. Your call. |

**The movable-block version.** Don't read the clock times as gospel — read the offsets:

- Wake = **D − 5:00**
- Out the door = **D − 4:30**
- Train = **D − 4:30 → D − 2:00**
- Home / shower / eat / repack = **D − 2:00 → D**
- Field = **fixed 11:00–18:00 (confirmed)**
- Dinner = **R → R + 0:45**
- Build block = **R + 0:45 → (D + 11:00) − 0:15**
- Asleep = **D + 11:00**

Change D or R and the whole grid re-derives. Nothing below is hardcoded.

---

## 1. Identity + daily votes

**The future you:** He's awake before the city he sells to. He doesn't decide whether to train — the bag is already at the door and the session is already written on it, so the only thing left is walking. He trains hard for two and a half hours, eats a real breakfast, and is on the train by ten with the day's doors already picked. He works seven hours on his feet and doesn't come home hollow, because he ate for the day instead of white-knuckling a deficit through it. He gets home, eats, and gives one venture — **one**, not two — seventy-five honest minutes. Then he closes the laptop while he still wants to keep going, reads a page, and is asleep by nine-fifteen. He does that four times, protects Thursday, and then spends Sunday — a full, uninterrupted, no-field-job Sunday — actually building the thing that matters most. He isn't grinding. He's compounding, and he knows the difference because he sleeps eight hours a night while doing it.

**Daily votes** (each one ballot for that person):

- **Out the door before you've had a thought about it** — the single vote that decides whether the whole architecture runs. If this fires, everything downstream is possible.
- **The Movement Block, in full, every training day** — bolt's rule, and the one thing that never gets cut. On a bad day, *it is the session*. This is the vote for the 40-year-old body, not the August one.
- **Eat for the field day** — the vote that says you're an athlete with a job, not a dieter who happens to walk a lot.
- **One venture for 75 minutes, then stop** — the vote for a finisher instead of a starter. Stopping on time is the habit, not working late.
- **Fifty weak-hand dribbles before you leave the gym floor** — the compass "athlete" vote that costs 2 minutes and survives any schedule.
- **Phone on the charger at 21:00** — the vote that protects tomorrow's session, today's recomp, and the compass non-negotiable in one motion.
- **One page before sleep** — the vote for "deeply educated in philosophy, psychology, finance."

---

## 2. Habit stacks (anchored to routines you already run)

Every anchor below is a routine you genuinely have — confirmed from `compass.md`, `memory.md`, bolt's active block, or the hours you gave me today. Nothing invented.

| # | Anchor (current habit) | New habit | Stack |
|---|---|---|---|
| 1 | Your alarm goes off | Feet on the floor, shoes on — they're already beside the bed | **After my alarm goes off, I will put my feet on the floor and put on the shoes that are already next to the bed.** |
| 2 | Finishing the general warm-up (bolt's step 1, every training day) | The Movement Block, before anything heavy | **After I finish the general warm-up, I will start the Movement Block before I touch a weight.** |
| 3 | Racking the last set at Planet Fitness | 50 weak-hand dribbles / 10-min 2-ball series | **After I rack the last set at PF, I will do the weak-hand 2-ball series before I leave the gym floor.** |
| 4 | Sitting down on the train home from territory | Eat the second protein item in the bag | **After I sit down on the train home, I will eat the second protein item in my bag.** |
| 5 | Walking in the door from territory | Drop tomorrow's packed gym bag at the front door before sitting down | **After I walk in the door from territory, I will set the packed gym bag at the front door before I sit down.** |
| 6 | Closing the laptop at the end of the build block | Write tomorrow's single next action in the task tool | **After I close the laptop at the end of the build block, I will write tomorrow's one next action in my task tool.** |

Stack 5 is the load-bearing one. It puts the morning's decision at the end of the previous day, when you have the energy to make it — and it makes the bag a physical object you have to step around, not a plan you have to remember.

Stack 6 is the handoff. **I design; your task tool runs the day.** I'm not tracking any of this and I'm not going to.

---

## 3. Two-minute versions (for the days the field runs long)

| Habit | Full version | 2-minute version (cannot be failed) |
|---|---|---|
| Morning gym | bolt's programmed session, 2h00–2h30 | **Shoes on, out the front door.** That's the whole rep. (Next floor down, if you're at the gym and wrecked: the Movement Block only, 10 min — bolt already sanctions it as the entire session on a Low readiness day.) |
| Build block | 75 min on one venture | **Open the file and write one line.** Then name tomorrow's next action and close it. |
| Court | 10-min weak-hand 2-ball + arsenal work | **50 weak-hand dribbles.** Living room, hallway, gym floor, anywhere. |
| Reading (compass non-negotiable) | 15 min | **One page.** In bed, phone already across the room. |
| Field-day fueling | Planned food, +300–500 kcal | **Two protein items into the bag** while you pack it the night before. Same bag, same pocket. |
| Sleep protection | 8h, wind-down, shutdown ritual | **Phone on the charger at 21:00.** Nothing else required. |

The point of every row: **master showing up before you optimize anything.** A 10-minute Movement Block on a wrecked Thursday is a vote for the athlete. A skipped session is a vote for the guy who trains when convenient.

---

## 4. Compound math — staying flat vs shifting 1%

Clear's headline: 1% better every day compounds to **1.01³⁶⁵ ≈ 37.8×** over a year; 1% worse decays to **0.99³⁶⁵ ≈ 0.03**. Same starting point, ~1,000× apart in twelve months.

**Flag it properly: that number is illustrative, not literal.** Nothing about your body, your book of business, or your handle compounds multiplicatively every 24 hours. Adaptation is non-linear, plateaus are real, and in a caloric deficit "holding across four weeks is a win, not a stall" (bolt). The transferable claim is narrower and still true: **direction and accumulation dominate intensity.** Almost nothing you do tomorrow morning matters. The aggregate of 230 mornings decides the year.

**In your real units:**

| Habit | Daily / weekly | 1 year | 5 years | Assumptions |
|---|---|---|---|---|
| Gym sessions | 5/wk | **230 sessions** | 1,150 | 46 training weeks/yr (deloads, travel, illness) |
| Movement Block (joints) | 6/wk × ~10 min | **~46 hours** | 230 h | bolt's never-cut rule holds |
| Weak-hand touches | ~500/session × 5 | **~115,000 reps** | 575,000 | ~500 quality touches per 10-min 2-ball series; estimate, unmeasured |
| High-intensity ground contacts | 90/wk (at bolt's cap) | **~4,140** | 20,700 | Cap is a ceiling, not a target — do not beat it |
| Build block (weeknights) | 75 min × 4 nights (Thu protected) | **230 h nominal / ~185 h effective** | ~925 h effective | ~80% effective after context-switch tax on short blocks |
| **Build block (Sundays)** | **4 h × 46** | **184 h** | **920 h** | Assumes WOW is Mon–Fri (flagged) and Sunday stays protected |
| **Total venture build** | 9 h/wk | **~370 effective hours** | **~1,850 h** | Sum of the two rows above |
| Reading | 15 min/day | **~3,200 pages ≈ 13 books** | ~65 books | 8–10 pages per 15 min, nonfiction, conservative |
| Bodyweight | −0.5 to −0.75 lb/wk | 170 → 160 by **~mid-to-late November** | — | 10 lb ÷ 0.625 lb/wk ≈ 16 weeks from Aug 3. Faster is not better — faster costs muscle and vertical |

Two things to actually look at in that table.

**One: ~370 effective hours a year of venture building is about nine and a half full-time work weeks.** That's what two ventures share while you hold a 35-hour field job. It's not nothing — five years of it is ~1,850 hours, comfortably inside the band where a serious product gets built. But it will not build two things at once. Which brings me to:

**Two: half your annual build capacity is Sunday.** 184 of ~370 hours. Sunday isn't a nice-to-have block, it's fifty percent of the engine. Protect it like a training session or accept that the weeknight slivers alone won't ship the Alt. Ego beta.

---

## 5. Environment design — the two failure points

### Failure point A — out the door at 5-something AM

The 05:15 wake is not a discipline problem. It's a **decision-density** problem: at 05:15 you cannot afford a single choice. Every one of them gets moved to 21:00 the night before, when you have the capacity to make it.

- **The bag is the fulcrum.** Packed the night before (stack #5), placed physically **between the bed and the bathroom door** — in the walking path, not beside it. You should have to step around it to fail.
- **Tomorrow's session is written on an index card on top of the bag.** Which bolt variant, which readiness tier, which location. Zero decisions at 05:15. You are executing a card, not planning a workout.
- **Clothes on top of the card.** The next thing you touch after your feet hit the floor.
- **Shoes beside the bed** — that's stack #1's target, and it's the two-minute version too.
- **Phone charges across the room, on top of the gym bag.** This is the best single piece of design in the brief: the alarm forces you to stand up and walk, and where you land is *standing at the bag with the card on it*. Cue and response occupy the same square foot. It also kills the in-bed scroll on both ends of the night.
- **Water bottle filled, in the fridge door, night before.**
- **Make it attractive (temptation bundling):** the markets podcast (`podcast-brief.md`, generated 18:15) is **gym-commute audio only.** You don't get it at your desk, you don't get it on the couch. The only way to hear the day's tape is to be walking to the gym. Clear's rule — make the craving exclusive to the behavior. You already have the artifact; bundle it.
- **Make the wrong thing hard:** the "which session should I do" question is banned at 05:15 by construction (the card). The snooze is banned by geography (phone across the room). Both were decisions you already made at 21:00.

### Failure point B — the post-18:00 build block eating sleep

This is the one that will actually break, because it breaks *pleasantly*. You'll be mid-flow in Claude Code at 21:00 and the cost won't show up until Thursday's fly-in times drop and you can't figure out why.

- **The block ends on a timer, not a feeling.** 75 minutes, set when you sit down. Discipline is the fallback here, not the plan.
- **Define "done" before you start.** Written in the task tool that morning: *done = X shipped, or 75 minutes, whichever comes first.* An open-ended build block has no natural terminator and will expand to fill your sleep.
- **One venture per night. Never both.** Monday Auctus, Tuesday Alt. Ego, Wednesday Alt. Ego, Friday Auctus. Two ventures in a 75-minute block is one venture getting 30 minutes of context-loading and nothing else.
- **The laptop goes in the bag by the door at 21:00** — same square foot as the phone and the gym bag. One object, one location, closes the evening and opens the morning. If it's in the bag by the door, reopening it is friction; if it's on your chest in bed, closing it is willpower.
- **Hard floor, pre-committed:** if the formula `(D + 11:00) − R − 1:00` yields **under 45 minutes** on a given night — long commute, late door, a booked meeting — **that night is a 2-minute-version night. One line, name tomorrow's action, close it.** You do not extend the evening to recover the time. The build block absorbs the shock; sleep does not.
- **Make it satisfying:** Sunday is the reward, and it's real. A protected 4-hour Sunday block only exists if the weeknights didn't burn the sleep that makes Sunday productive. The immediate reinforcement is closing the laptop at 21:00 knowing Sunday is intact.
- **Make the wrong thing hard:** phone on the charger at 21:00 (same rule as failure point A — one action defends both ends). Whatever actually eats your hour — Claude Code rabbit holes, IG, a Slack — it either doesn't survive the 21:00 charger rule or it needs a written stop-criterion.

---

## The weekly grid

**Version 1 — WOW runs Mon–Fri (assumed)**

| Day | 05:45–08:15 (AM) | 11:00–18:00 | Evening (~19:45–21:00) |
|---|---|---|---|
| **Mon** | bolt HIGH — outdoor (pogos, box/broad/approach jumps, 8×20m accel) → PF (Smith squat, RDL, Nordic) → weak-hand 2-ball. **Two locations.** | WOW field | **Auctus** 75 min |
| **Tue** | bolt LOW — Movement Block (spine/shoulder) → upper hypertrophy → weak-hand 2-ball | WOW field | **Alt. Ego** 75 min *(or evening court if a court is reachable — pick one, not both)* |
| **Wed** | bolt LOW (the valve) — extended Movement Block, tempo 6×100m, extensive lower @ RPE 6, core → weak-hand 2-ball | WOW field | **Alt. Ego** 75 min |
| **Thu** | bolt HIGH — the longest session in the block. Outdoor (ankle hops, depth jumps, bounds, 5 fly-ins @ 6–8 min full rest) → PF (hip thrust, weighted pull-up, press). **Two locations, 2h30–3h00.** | WOW field | **PROTECTED — no build block.** Eat, mobility, sleep. This is the day the recomp gets paid for. |
| **Fri** | bolt LOW — Movement Block (hip/adductor) → V-taper hypertrophy → weak-hand 2-ball | WOW field | **Auctus** 75 min *(or court, or people — see the compass flag)* |
| **Sat** | bolt LOW — athletic-movement thread (skater bounds, landing sticks, cut mechanics) → **live 5v5, the One-Move Rule** → 15 min film | — | Open — people, family, or overflow build |
| **Sun** | **OFF from training.** Mobility 20 min (hips, ankles, T-spine) | — | **THE BUILD DAY — 4h+ on Alt. Ego.** Half your annual build capacity lives here. |

**Version 2 — WOW also runs Saturday**

Same Mon–Fri. Then:

- **Sat:** morning gym slot becomes bolt's Sat athletic-movement thread compressed to ~30 min (skater bounds + landing sticks + cut mechanics). **Live 5v5 is dead** — it doesn't survive a sixth field day. Evening: 75 min, one venture.
- **Sun:** OFF + mobility, and Sunday now carries **6 hours** of build instead of 4, because it's the only unbroken block left in the week.
- **The honest cost of version 2:** you lose live 5v5 entirely, which means the arsenal never gets game-tested and the One-Move Rule has nowhere to run. Basketball becomes maintenance, not development, until WOW ends. If Saturdays are optional at WOW, **that is the highest-value trade available to you** — one Saturday buys back your entire basketball development track plus two hours of build capacity.

---

## Where this could break

**Most likely failure, ranked:**

1. **The build block quietly extends past 21:00** and starts taking 30–60 min/night from sleep. It won't feel like a problem for about ten days. Then bolt's Thursday fly-in drop-off cutoff starts triggering, the top-set RPE climbs a point at the same load, and you'll blame the program. *Pre-committed fix:* the 21:00 charger rule and the laptop-in-the-bag rule. **Never miss twice — one late night is an accident; two consecutive late nights means the next evening is a mandatory 2-minute-version night, no negotiation.**
2. **Thursday doesn't fit the morning.** Highest-risk single session in the week. *Pre-committed fix:* split it — outdoor explosive + fly-ins in the AM, PF lift at 19:00. Thursday's build block was already zeroed, so the cost is absorbed by design.
3. **The cut overshoots** because the field-day NEAT was never fed. *Detection:* weigh weekly, same conditions. If the trailing-3-week average is dropping faster than 0.75 lb/wk, **add food, don't add training.** bolt's early-deload triggers apply: two of {RPE climbing at fixed load, jump/sprint times dropping, sleep/appetite/mood tanking, a joint talking} = pull the deload forward.
4. **You try to run both ventures every night.** Symptom: nothing ships from either. *Fix:* one venture per night, assigned in advance, on the grid.
5. **The whole architecture expires when the semester starts** (late Aug / early Sep — the date isn't in the repo). This grid has **no coursework slot at all**, and the compass is holding a 4.0 for three semesters. Flagging it now so it isn't a September surprise: **this needs a full rebuild before classes begin**, and the natural moment is when WOW ends.

**The never-miss-twice rule, stated once:** missing one morning session is an accident. Missing two consecutive is the start of a different identity. If you miss a morning, the *same day* gets the 2-minute version — shoes on, out the door, Movement Block only. It doesn't need to be a good session. It needs to be a vote.

---

## How this serves the compass

**Directly served:**
- **Body** — 5 gym days clears the "at least 4 days/week in the gym" non-negotiable with one to spare. 8+ hours sleep is architected in as the binding constraint, not an aspiration. 170 → 160 by ~mid-to-late November at a rate that preserves lean mass.
- **Auctus + Alt. Ego** — ~370 effective build hours/year, weighted to Sunday, with a hard one-venture-per-night rule so both actually accumulate instead of thrashing.
- **Reading 15 min/day** — anchored to getting into bed, with a one-page floor. ~13 books/year against "deeply educated in philosophy, psychology, finance."

**Conflicts, flagged rather than buried:**

1. **"Quality time for myself, friends, and family" is a stated non-negotiable, and this architecture leaves it roughly zero weekday slack.** Monday through Friday is train → sell → 75 min → sleep. The only real inventory is Saturday afternoon and Sunday evening — and Sunday is already spoken for by the build block. **You cannot have all of it. Pick which Saturday belongs to people and defend it, or accept that this non-negotiable is being violated and say so out loud.** Don't let it erode silently; that's exactly the drift-watch signal.
2. **90-day check #1 — "Not burned out — feeling energetic every single day" — is the check this architecture most threatens.** Five training days + 35 hours on your feet + a caloric deficit + four build nights is a real load. The 8-hour sleep floor and the protected Thursday are the two things standing between this working and you being fried by October — which is, verbatim, the man the compass says you're walking away from.
3. **School.** No slot exists. Expires at semester start.

---

## Open questions for Kenneth

Three unknowns. Each one moves the grid, and each is answerable in one line.

1. **What time do you actually wake up and go to sleep right now?**
   *Why it matters:* `compass.md` says only "8+ hours of sleep" — it contains no clock times, so my 05:15 / 21:15 is derived from a 05:45 gym start, not from you. If your real wake is 06:00, the morning window loses 45 minutes and **Thursday stops fitting** — it splits into a two-a-day. If your real bedtime is 22:30, you're either under 8 hours or the whole grid shifts an hour later.

2. **Does WOW run Saturdays — and is it mandatory?**
   *Why it matters:* it's the difference between Version 1 and Version 2 above. A free Saturday buys back your entire basketball development track (live 5v5, the One-Move Rule, the arsenal getting game-tested) plus ~2 hours of build capacity. A sixth field day kills live 5v5 outright and forces Sunday up to 6 hours of build. **If Saturday is optional, this is the single highest-value trade on the table.**

3. **Door-to-territory travel time — how long each way, and does it differ morning vs evening?**
   *Why it matters:* the most load-bearing number in the brief. Build block = `(D + 11:00) − R − 1:00`. At 45/60 min you get 75 minutes a night. At 60/60 you get ~60. At 75+ each way you drop under 45 minutes, and the correct call is to **stop building on weeknights entirely** and consolidate everything onto Sunday. I'd rather architect that deliberately than watch you discover it in three weeks.

*(Secondary, answer if convenient: is your Planet Fitness 24h and how far is it from the park/track you'll use for jumps and sprints? That gates the Mon/Thu split fallback.)*
