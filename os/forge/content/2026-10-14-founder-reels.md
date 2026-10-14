# Founder reels: 5 shoot-ready scripts and one batch shoot

Written 2026-10-14 for the sticky: "Do founder reels (Defense, Cybersecurity, Auctus, Alt. Ego), create a reel on what to prioritize as far as your value in the BIG 2026."

All five post on your personal Instagram, the same account that carries MUSTER and WARRANT under `decisions/2026-10-13-warrant-muster-distribution-first.md`. You film, edit and post every one. Nothing here is posted, scheduled or rendered.

## Read this first

- **Sources sit inline in [brackets].** If a bracketed file changes, re-check that line before you film it. A claim with no bracket is your own opinion, said as opinion.
- **What was reused.** Defense upgrades R4 and IG4 and answers IG4's open question with the 10-13 backtest. Cyber is F1, as re-pointed in `founder-launch/REELS.md`. Auctus turns the call tape and the A5/A7 scripts into a talking head. Alt. Ego is AE6's hook on E10's body. Only the 2026 reel is new.
- **Auctus on camera.** Memory says Auctus stays faceless "until he says otherwise". This sticky is you saying otherwise, for your personal account only. @auctussystemsandops stays faceless.
- **Age.** No age is confirmed on disk. The founder-lane rule from the saved-reels breakdown is "don't put an age on screen at all: it isn't the hook" [os/altego/content/2026-10-13-reel-templates-v2.md, change 3]. So no reel says 19. Reel 5's caption carries it, marked to confirm.
- **Bio links.** Instagram allows five profile links and you need four: "MUSTER weekly tape" and "WARRANT: get notified" [founder-launch/links.md], "Alt. Ego free read" (`?via=kenneth-epNN`), and "Auctus free call" (`post_links()` in `bin/auctus/booking.py`). With four links, "link in bio" is ambiguous, so every caption names its link.
- **Every reel.** The hook lands in 1.5s as text on frame 1 plus your first spoken words. Shoot chest-up at eye height with the phone vertical. Keep text inside y 330-1450 and x 90-990 on the 1080x1920 frame [os/altego/content/2026-10-12-4k-plan-and-gear.md]. Burn in captions and use original audio.

---

## 1. Defense (MUSTER): "Contracts don't move the stock"

**Status: not gated.** The prototype has real data: 124 API calls, 20 tickers, DoD data as of 2026-07-10 [os/forge/ventures/defense-intel/prototype/data/meta.json]. The General Dynamics re-query is from 2026-10-13 [os/forge/distribution/founder-launch/checks/recheck_gd.json]. The event study ran on 2026-10-13 [JARVIS/wiki/raw/agents/berkshire/2026-10-13-muster-demand-backtest.md, section 1c]. It is still a build-in-public reel because no product code exists until demand clears (decision 10-13).

**Source:** upgrades R4 "$8.7B or $2.8B" [founder-launch/REELS.md] and IG4's "Does it lead anything? I don't know yet" [defense-intel/content/instagram.md]. Now you know, and the answer is the hook.

**Length:** 36s, about 90 words.

**Hook, 0-1.5s**
- Spoken: "I tested whether big Pentagon contracts move defense stocks."
- Frame-1 text: BIG PENTAGON CONTRACTS DON'T MOVE THE STOCK

**Beats**
- 0-4s, to camera: "I tested whether big Pentagon contracts move defense stocks on the news. They don't."
- 4-11s: "423 awards over a hundred million dollars since 2022. The average two-day move was about zero." Text: 423 AWARDS OVER $100M / AVG 2-DAY MOVE: ABOUT ZERO. [Brief 1c table, LARGE row: n 423, CAR[0,+1] -11.0bp, t -1.06.]
- 11-16s: "Big awards are usually expected. So I'm not building a trading signal." [Brief 1c, "What it says" point 1.]
- 16-29s, cut to the GD card: "The hard part is who got paid. General Dynamics, same 90 days. $8.7 billion if you count the shipyards under it. $2.8 billion if you only count names that say General Dynamics." Text: $8.7B OR $2.8B / SAME COMPANY, SAME 90 DAYS. [recheck_gd.json: all_basis 8,662,831,793; name_basis 2,754,729,170; window 2026-04-12 to 07-10.]
- 29-36s, back to camera: "MUSTER shows both numbers and the source of every match. Weekly tape, link in bio." Text: MUSTER WEEKLY TAPE: LINK IN BIO / NOT INVESTMENT ADVICE.

**B-roll you can shoot on a phone**
- A screen recording of `os/forge/ventures/defense-intel/prototype/tape.html`, opened locally and scrolled slowly at 1x for 4s.
- `founder-launch/assets/out/muster-d01-gd.png` shown full screen for 3s (it's already rendered).
- The phone pointed at the laptop while you type "Electric Boat" into usaspending.gov search, 3s.
- Hands on the keyboard and a notebook with "423" circled, 2s.

**Caption (Instagram)**
```text
I tested whether big Pentagon contracts move defense stocks on the news. 423 awards over $100M since 2022: the average two-day move was about zero. Big awards are mostly expected.

What's hard is who got paid. General Dynamics, same 90 days: $8.7B counting the shipyards under it, $2.8B counting only names that say General Dynamics.

The public data runs about 90 days late. MUSTER shows both numbers and the source of every match. Weekly tape: "MUSTER weekly tape" link in bio.

Source: usaspending.gov, 12 Apr to 10 Jul 2026; event study on 2022-2026 award data. Not investment advice.

#defense #data #buildinpublic
```

**CTA:** the weekly-tape Tally link (`src=ig&p=bio`).

**Don't say:** "every dollar". The prototype resolves only 42% of 90-day DoD obligations to the 20 names [brief 1d]. Don't say "alpha" either. The brief also has one fragile small-cap result (+311bp, days 63-83) that fails a multiple-testing check [brief 1c, point 3]. Keep it out.

---

## 2. Cybersecurity (WARRANT): "The clock started 11 September"

**Source:** F1 as re-pointed in `founder-launch/REELS.md`. The old "most software makers don't know it" line is gone, because no maker conversations back it. The upgrade moves the hook into the viewer's world and adds the demand-test line from B1's caption.

**Length:** 36s, about 95 words.

**Hook, 0-1.5s**
- Spoken: "If you sell software into the EU, a 24-hour clock started on September 11th."
- Frame-1 text: SINCE 11 SEPT 2026: A 24-HOUR CLOCK

**Beats**
- 0-4s, to camera: the hook line.
- 4-13s: "If someone's exploiting a bug in your product, you owe an early warning in 24 hours, a notification in 72, and a final report 14 days after a fix exists." Text builds in three stops: 24H WARN / 72H NOTIFY / FINAL REPORT 14 DAYS AFTER THE FIX. [EU Cyber Resilience Act, Art. 14; source table in os/forge/distribution/2026-10-13/reels/PLAN.md.]
- 13-21s, a 2s cut to the Article 14 text at "line by line": "I'm a math finance sophomore, and I've read Article 14 line by line. Tools track that clock. Someone still has to beat it."
- 21-31s, to camera: "That's WARRANT. It's a concept. No customers, no product code. If the right people sign up, I build it. If they don't, I kill it and tell you here." Text: WARRANT: CONCEPT STAGE. [decisions/2026-10-13-warrant-muster-distribution-first.md; B1 caption in REELS.md.]
- 31-36s: "Get notified. Link in bio." Text: NOT LEGAL ADVICE.

**B-roll you can shoot on a phone**
- A screen recording of Article 14 on EUR-Lex: scroll slowly, then hold on the 24-hour line.
- `founder-launch/assets/out/warrant-A-clock-1.png` to `-3.png` as three 1s inserts under the 4-13s beat.
- A wall clock or the phone's stopwatch running, 2s.
- Do **not** record WARRANT site v4. Its button says "Request a readiness review", which the decision bans [REELS.md, B1].

**Caption (Instagram)**
```text
If you sell software into the EU, a 24-hour clock started on 11 September 2026.

Actively exploited bug in your product? Early warning in 24 hours, notification in 72, final report 14 days after a fix exists. That's Article 14 of the Cyber Resilience Act.

Tools track that clock. I'm building WARRANT to beat it. Concept stage, no customers, no product code. If the right people sign up, I build it. Get notified: "WARRANT: get notified" link in bio.

Source: EU Cyber Resilience Act, Art. 14. Not legal advice.

#cybersecurity #founder #buildinpublic
```

**CTA:** the WARRANT Tally link (`src=ig&p=bio`).

**Banned in WARRANT copy, checked here:** fines, "we file for you", "certified" or "compliant", competitor names, any traction [decision 10-13, "hard stops"]. None appear.

---

## 3. Auctus: "99 calls, 0 meetings"

**Source:** the call tape [areas/sales-trainer/state.md: 99 recovered call outcomes; 0 meetings from the calls that reached a human; most-heard objection "send me an email", accepted every recorded time]. The two-slot close is from A7 and the honest-fit promise is from A5 [os/auctus/content/2026-10-12-marketing-scripts.md]. That file wrote Auctus as voiceover only. This is the first on-camera cut.

**Length:** 38s, about 100 words.

**Hook, 0-1.5s**
- Spoken: "I went back through 99 of my cold calls."
- Frame-1 text: 99 COLD CALLS. 0 MEETINGS.

**Beats**
- 0-4s, to camera: "I went back through 99 of my cold calls. They booked zero meetings."
- 4-11s: "The answer I heard most was 'send me an email.' I said 'sure' every single time." Text: MOST HEARD: "SEND ME AN EMAIL." / MY ANSWER: "SURE." EVERY TIME.
- 11-16s: "That's not interest. It's a polite way off the phone, and I held the door."
- 16-23s, a notepad insert: "So now every call ends on two real times. Saturday at ten or Friday at two. Which works?" Text: NOW: TWO REAL TIMES, EVERY CALL. [A7, "The rule from the tape".]
- 23-32s, to camera: "Here's what that call is. You walk me through one workflow your team does by hand. I tell you if it's worth fixing. If it isn't, I say so." [A5; os/auctus/inbound/market/free-call-script.md.]
- 32-38s: "Free, twenty minutes, Fridays and Saturdays. Link in bio." Text: FREE 20-MIN CALL. FRI OR SAT. / Start with clarity. Start with Auctus Sys. & Ops.

**B-roll you can shoot on a phone**
- Your hand writing "SAT 10 / FRI 2" on a legal pad, shot from overhead, 2s.
- The printed A7 opener on the desk beside a face-down phone, 2s.
- The phone ringing on the desk with the screen out of frame, 2s.
- No call logs, names or phone numbers on screen. Do **not** record the live Auctus homepage. It implies clients that don't exist [os/auctus/MEMORY.md, 2026-10-12].

**Caption (Instagram)**
```text
I went back through 99 of my cold calls for Auctus. Zero meetings.

The answer I heard most was "send me an email," and I said sure every time. Now every call ends on two real times. Too early to say if that fixes it. I'll post the number.

If one workflow in your office still runs by hand, I do free 20-minute calls on whether it's worth fixing. If it isn't, I say so. Fridays and Saturdays: "Auctus free call" link in bio.

#founder #sales #buildinpublic
```

**CTA:** the booking link from `bin/auctus/booking.py`, with its own asset id. Register it with `python os/auctus/inbound/inbound.py asset ...` right after you post.

**Don't say:** "I made 99 calls". The log has 1,198 rows and 244 contacted leads, so 99 is the set you have outcomes for, not your total. Don't claim the two-slot close works yet, and don't name or imply any client.

---

## 4. Alt. Ego: "You're not behind"

**Source:** AE6's amended hook [os/altego/content/2026-10-13-reel-templates-v2.md] on E10's body [os/altego/content/2026-10-12-reel-scripts.md]. Per E10's own check, the line "it gets checked" is cut, because verification isn't confirmed in the beta. The two-names line is E3's, and E3 says it matches the live reveal flow. The Warrior shadow wording is verbatim from the app's `ARCHETYPES` table (E1).

**Length:** 30s, about 80 words. The 15s cut is the default per AE6, and the 30s version is the A/B.

**Hook, 0-1.5s**
- Spoken: "You're not behind."
- Frame-1 text: YOU'RE NOT BEHIND. YOU'RE A WARRIOR RUNNING SOMEONE ELSE'S PLAN.

**Beats**
- 0-4s, to camera with no product on screen: "You're not behind. You're a Warrior running someone else's plan."
- 4-10s: "Every personality test stops at the result. You get a name, you screenshot it, and nothing changes."
- 10-17s, a 1x screen capture of the reveal at 10s or later (never before 5s): "So I built the other half. The free read gives you two names: you at your best, and the one you'd rather nobody met." Text: WARRIOR / SHADOW: THE DESTROYER, "MISTAKING GRINDING FOR GROWTH."
- 17-25s, to camera: "Then it builds a plan around your type. Then Brotherhood, where you put it in front of other people."
- 25-30s: "Know it. Build it. Prove it. Take the free read, link in bio."

**15s cut:** 0-4s, then 10-17s, then 25-30s.

**B-roll you can shoot on a phone**
- A 1x screen recording, one take, of the reveal on the live build, for a Warrior result [E3: real speed, app chrome left in].
- Gym footage on your next training day: chalk, a loaded bar, a slow push [E1 shot list].
- A hand crossing out a printed generic "30-day plan" on a desk [E6 cover].

**Caption (Instagram)**
```text
every test stops at the result. I built the part after it.

the free read gives you two names. one is you at your best. the other is the one you'd rather nobody met. then a plan built around your type, and a place to put it in front of people.

know it. build it. prove it. take the free read: "Alt. Ego free read" link in bio.
```

**CTA:** the free read, tagged `?via=kenneth-epNN` (the next number in the founder series).

**Check before filming:** the `?via=` capture was still not on www.alt-ego.org on 10-09, and the deploy push was denied again on 10-13 [os/altego/MEMORY.md]. Until you push beta/friends and run the Render Manual Deploy, this reel counts zero starts. Confirm the plan screen exists for a Warrior result before you say "builds a plan around your type" (the same check as E6). Don't state member counts.

---

## 5. New: "What to prioritize in 2026"

**Angle:** founder POV, said flat, with each priority backed by something on disk. The contrarian claim is that learning AI is the cheap part. That's your opinion, and it fits what you sell: the tool is already in the building and the work still runs the old way [A6; os/auctus/MEMORY.md, 2026-10-03, n=4].

**Length:** 40s, about 105 words.

**Hook, 0-1.5s**
- Spoken: "Everyone says learn AI this year."
- Frame-1 text: LEARNING AI IS THE CHEAP PART.

**Beats**
- 0-4s, walking toward camera outdoors: "Everyone says learn AI this year. That's the cheap part."
- 4-9s, stop and face the lens: "Here's what I'm prioritizing in 2026 instead, running two companies as a sophomore." Text: 3 PRIORITIES. 3 RECEIPTS.
- 9-17s: "One: ask for the date. I went back through 99 of my cold calls. Zero meetings, because every 'send me an email' ended the call." Text: 1 / ASK FOR THE DATE. [areas/sales-trainer/state.md; A7 tape rule.]
- 17-25s: "Two: demand before code. I put two ideas in public with no product built. If the right people don't sign up in two weeks, they die." Text: 2 / DEMAND BEFORE CODE. [decisions/2026-10-13-warrant-muster-distribution-first.md; kill check 2026-10-28.]
- 25-33s: "Three: be checkable. I tested whether Pentagon contracts move defense stocks. On the news, they don't, and I posted it." Text: 3 / BE CHECKABLE. [berkshire brief 1c.]
- 33-40s, close on camera: "Anyone can claim AI skills. A record is hard to fake. What are you killing this year?" Text: WHAT ARE YOU KILLING IN 2026?

**B-roll you can shoot on a phone**
- A walking shot on campus or a street at golden hour, with the phone on a tripod or handed to a friend.
- 1s inserts, one per priority: the "SAT 10 / FRI 2" legal pad (from reel 3), the laptop showing your posted day-01 MUSTER post, and the GD card (from reel 1). Reuse the reel 1 and reel 3 inserts, so there's nothing new to film.

**Caption (Instagram)**
```text
Learning AI is the cheap part. Three things I'm prioritizing in 2026 instead, at 19, running two companies:

1. Ask for the date. 99 of my cold calls, zero meetings, because I let "send me an email" end every one.
2. Demand before code. Two ideas public, no product built. No real signups in two weeks, they die.
3. Be checkable. I tested whether Pentagon contracts move defense stocks. On the news, they don't. Posted anyway.

A record is hard to fake. What are you killing this year?

#founder #college #buildinpublic
```

**CTA:** a question to the viewer, no link. This reel introduces the other four, so it doesn't push any one of them.

**Check before posting:** confirm "19" before you leave it in the caption, or cut "at 19,". Priority two is only true once day-01 MUSTER and day-02 WARRANT are actually posted.

---

## 6. Shoot plan: all five in one session

**When:** one block of about 3 hours on a non-call day, since Auctus calls run Friday and Saturday [memory: feedback_auctus_call_days_fri_sat]. Sunday 10-18, starting around 2:30pm, puts the indoor work in daylight and reel 5 in golden hour (NJ sunset is around 6:10pm in mid-October).

**Order (grouped by setup, hardest script first)**
1. 2:30. Setup: desk against a plain wall, window light from the side, lens at eye height. Run a 10s test take and play it back with the sound on.
2. 2:45. **Reel 2, WARRANT** (outfit A). It has the densest facts, so shoot it while you're fresh.
3. 3:10. **Reel 1, MUSTER** (outfit A). Same set, with the camera moved about 15 degrees so the two series don't look like one take.
4. 3:30. Screen recordings for reels 1 and 2 (tape.html, EUR-Lex, usaspending.gov). Same laptop, no outfit change.
5. 3:50. **Reel 3, Auctus** (outfit B). Use a different wall or add the legal pad. Shoot the notepad and phone inserts right after.
6. 4:25. **Reel 4, Alt. Ego** (outfit C). Record the reveal at 1x on the live build at the same desk.
7. 5:15. **Reel 5, outdoors** (outfit D). Walk-in take first, then two static takes of the close.
8. Gym B-roll for reel 4 on your next training day, not today.

**Outfits**
- A, plain dark crewneck: MUSTER and WARRANT. One research-desk look ties the alternating-day series together.
- B, quarter-zip or collared shirt: Auctus. The audience is title, mortgage and brokerage owners.
- C, training top: Alt. Ego. E10 allows training clothes in frame, with no logos.
- D, a jacket over A: reel 5.

**Per reel:** do five takes of the hook alone (the best one wins), then three full takes. Look into the lens, not at the screen. Put the script in large type on the laptop just behind the phone, and speak it beat by beat.

**Gear you have:** the phone (camera), the laptop (prompter and screen recordings), window light.

**Gear you still need:** a mic and a tripod. Pick and price them from `os/altego/content/2026-10-12-4k-plan-and-gear.md` section 3, which covers the Hollyland Lark M2 combo and the UBeesize 67-inch with remote. Its prices are not live, so check the retailer before you buy.

**If they haven't arrived by the shoot**
- Prop the phone on books at eye height. Reel 5's walking shot needs a second person holding the phone.
- Record audio on a second phone's voice memo in your shirt pocket, and clap once at the start of each take to sync.
- Shoot in the smallest soft room you have, windows closed.

**Settings:** lock exposure and focus, shoot 4K at 30fps, turn on Do Not Disturb, and wipe the lens. Edit in CapCut on the phone and export 1080x1920. C: has about 3 GB free, so keep the raw footage off the laptop. For the export settings, see section 2 of the gear file.

---

## 7. Posting slots (one founder reel a day)

- **Mon 10-19, reel 5.** It's the umbrella, so it goes first.
- **Tue 10-20, reel 1** (MUSTER day 7). Move day 7's card to Stories.
- **Wed 10-21, reel 4** (Alt. Ego founder lane). It shares the day with WARRANT's faceless R3.
- **Thu 10-22, reel 3** (Auctus). Monday to Thursday is the Auctus marketing window.
- **Fri 10-23, reel 2** (WARRANT day 10). Move day 10's card to Stories.

**Logging**
- Reels 1 and 2: `founder-launch/log/posts.csv`.
- Reel 3: `inbound.py asset`, then `/posted auctus`.
- Reel 4: `daily.py post` for the `?via=` tag.
- Every reel: `/posted`.

## 8. Before-you-post checks (yes or no)

- **Reel 1:** do you hold General Dynamics or any ticker on screen? If yes, disclose it (decision 10-13). "Not investment advice" must be on screen and in the caption.
- **Reel 2:** is "I've read Article 14 line by line" true as said? REELS.md asks you to confirm it.
- **Reel 3:** is the free-call Calendly event live, and does the bio link come from `booking.py`? Is the screen free of names and numbers?
- **Reel 4:** is `?via=` on the live site? Does the plan screen match the line?
- **Reel 5:** are day-01 and day-02 posted? Is "19" confirmed?

## 9. Gate

`bin/slop/score.py --max 45`, run 2026-10-14:

- **Whole file:** 40.8 [watch], exit 0, no named tells. The only structural hit is the hashtag rate: 15 hashtags, 3 per caption.
- **Spoken lines and captions only** (extracted, 893 words): no named tells. The score is 64.9, and all of it comes from the same hashtag rate on the shorter text. With the hashtag lines removed, the score is **0.0 [clean]**.
- **Wordiness, reported but not scored:** "signal", in "trading signal". It stays, because it's the literal term.
- If you want the spoken text to clear the founder-launch gate (0.0 on every piece), drop the hashtag line or keep it to one tag.
