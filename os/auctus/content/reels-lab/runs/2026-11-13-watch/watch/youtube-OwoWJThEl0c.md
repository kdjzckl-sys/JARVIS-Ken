# Watch: "The $100/Hour Rule Every Insurance Agency Owner Needs"

- **URL:** https://www.youtube.com/shorts/OwoWJThEl0c
- **Creator:** Cody Askins (@CodyAskins)
- **Lane / kind:** buyer / example (an owner's hourly value, worked out live on stage)
- **Numbers (yt-dlp, logged out):** 32,449 views · 438 likes · 16 comments · channel 159,000 subscribers · 32 s · 1080x1920 · uploaded 2026-11-10 (3 days before this check)
- **Derived from the displayed numbers:** likes/views 1.35% · comments/views 0.05% · views/subscribers 0.20x. The workflow brief says this is the channel's most-viewed Short, with the next at about 13K. That ranking was not re-checked here.
- **Watch status:** ok. Files from an earlier watch were reused: `os/auctus/content/reels-lab/watch/youtube-OwoWJThEl0c/`
- **Pacing (watch.json):** 3 shots · 0.62 cuts per 10 s · median shot 5.57 s · longest 21.46 s · 0 cuts in the first 3 s · first word at 0.0 s · 168 wpm · -25.8 LUFS (quiet for a Short)

## What the viewer sees and hears

**First frame (0.0 s).** A wide stage shot in a dark venue with navy-blue diagonal light beams. Askins, in a grey-blue suit and light jeans, sits on a stool with one foot on the rung and a handheld mic in his right hand. He points his left index finger out at the crowd, camera-right. A stage light and a monitor wedge sit at the bottom of the frame. The frame looks like a vertical crop of a wider stage camera, a little soft. One caption sits at knee height, about 60% of the way down: "**KP,** HOW MUCH". It is a bold, condensed, all-caps sans-serif, white with "KP," in yellow. The top of the frame is still empty.

**First words (0.0 s).** "KP, how much money do you make?" He asks a named person in the room for his income, with no preamble. The viewer answers the question for themselves before KP does.

**First 1.5 s.** By 0.5 s a two-line kicker has appeared at the top, centered, about 12 to 16% down: "AGENCY OWNERS:" in small white caps over "STOP DOING EVERYTHING." in larger yellow caps, about two-thirds of the frame wide. The caption under it highlights one word at a time: "MUCH" turns yellow at 0.5 s, the chunk changes to "MONEY DO **YOU** MAKE?" at 1.0 s, and "**MAKE?**" is yellow at 1.5 s. His pointing hand drops to his knee by 1.0 s. The camera doesn't move: framing is identical from 0.0 to 3.0 s.

**Beats**
| t | Picture | Audio |
|---|---|---|
| 00:00.0 | Shot 1: wide stage, Askins pointing into the crowd | "KP, how much money do you make?" |
| 00:00.5 | Kicker pops in at the top ("AGENCY OWNERS: / STOP DOING EVERYTHING.") | — |
| 00:01.25 | Same shot | About 0.75 s of near-silence after the question (-64 to -78 dBFS) |
| 00:01.9 | Same shot | He sharpens it to this year's income |
| 00:04.97 | **Shot 2:** an audience member at a stand mic, glasses and a tan blazer, phone in hand. Caption "THIS **YEAR?**" with the key word in light blue, not yellow. No kicker visible in this still. | KP: "a little less than 200" |
| 00:10.0 | — | "Okay." The next transcribed line after KP's answer starts here |
| 00:10.54 | **Shot 3:** a different, tighter camera. Askins in side profile against a saturated blue panel, mic up. Caption "OKAY, SO IF **WE** TAKE". Held for 21.5 s to the end | "200 K divided by 50 weeks" |
| 00:15.1 | Same | "four grand a week, five days or 800 bucks a day" |
| 00:20.0 | Same | "eight hours, you make a hundred bucks an hour." |
| 00:23.25 | Same | About 0.75 s of near-silence before the rule (-72 to -81 dBFS) |
| 00:24.0 | Same | The rule: anything that doesn't make you $100 in that hour... |
| 00:27.8 | Same | "...you should delegate and get rid of." |
| 00:32.0 | End | No spoken CTA |

**Text on screen.** Two layers. (1) The kicker: a fixed two-line headline at the top, audience first ("AGENCY OWNERS:"), command second ("STOP DOING EVERYTHING."), in the same condensed bold caps as the captions, with the command in yellow. In the stills it appears only on shot 1. (2) Karaoke captions: two to four words per chunk at about 60 to 67% of frame height, white with a thin dark shadow, and the word being spoken turns yellow. In the single still of shot 2 the highlight is light blue, which may be a colour for the second speaker. One still can't confirm that. The captions take up about 40% of the frame width, small next to the kicker.

**Motion moves.** No zoom, pan or whip in the hook frames. The only change in scale is the cut at 10.54 s to a closer camera angle, which lands on "Okay, so if we take", right as the maths starts. Shots 2 and 3 have one still each, so a slow push-in inside them can't be ruled out. There is no screen recording, cursor, mask or highlight box.

**Audio.** Two voices: Askins on a handheld mic and KP on a stand mic. The pace is 168 wpm and the master is quiet at -25.8 LUFS. Levels were measured on a separate audio-only fetch on 2026-11-14 (0.25 s RMS windows, file deleted after). Between phrases the level drops to about -64 to -82 dBFS, for example at 1.25-2.0 s, 8.0-8.5 s and 23.25-24.0 s. So there's no music bed and no crowd noise under the gaps: the dialogue was gated or cut clean, even though it's a live room. Levels alone can't rule out an SFX inside the speech.

**CTA.** None on screen or spoken. The video ends on the rule. The description carries five promo links (his streaming platform, a lead vendor, coaching, live events, merch).

## Eye-popping techniques (seen or heard)

1. **A money question as the first word [00:00.0].** "How much money do you make?", asked of a named person. The viewer does the arithmetic on their own income before the guest answers.
   *Replicable: yes.* The host voice asks it at 0.0 s while the calculator's income field sits empty with a blinking cursor.
2. **A two-tier kicker on by 0.5 s [00:00.5].** Small white callout ("AGENCY OWNERS:") over a large yellow command ("STOP DOING EVERYTHING."). It qualifies the viewer and frames the video as avoidance (do less) before any number lands.
   *Replicable: yes.* A top-anchored ASS style or ffmpeg drawtext, or an HTML overlay captured by Playwright. It also satisfies les-00027 (text on the cover). For Auctus the callout names the trade ("GC OWNERS:", "BROKERS:").
3. **Karaoke word highlight [00:00.0 onward].** Two to four word chunks, and the spoken word turns yellow (light blue once, in shot 2). The eye follows the voice, so a viewer with the sound off still gets the numbers.
   *Replicable: yes.* Whisper word timings into ASS `\k` karaoke tags or one event per word, burned in with the ffmpeg `subtitles` filter.
4. **A cut to the person disclosing his income [00:04.97].** A real owner says his number out loud in a room. That's the stake.
   *Replicable: no.* Auctus reels are faceless and show no real people. The nearest equivalent (partly) is a hard cut to the income field as an example figure types in, labelled as an example.
5. **A division cascade in one held take [00:10.4 to 00:22].** 200K, then 4K a week, then 800 a day, then 100 an hour, each figure spoken as it is computed. Nothing on screen competes with the maths for 21.5 s. The number shrinks from abstract to something an owner can price a task against.
   *Replicable: yes. This is the reel.* Playwright records the calculator's cascade rows revealing one at a time on the host voice's beat, with each number counting up. A static 21 s hold won't survive faceless (no face to carry it), so each row needs its own motion.
6. **The cut tightens on the maths [00:10.54].** The camera change lands on "Okay, so if we take", so the framing gets closer exactly when the payoff starts.
   *Replicable: yes.* A crop or zoompan (or a Playwright CSS scale) onto the cascade panel at the first "divided by".
7. **The rule as the close [00:24.0 to 00:30].** The number becomes a filter: anything under your hourly gets delegated. The viewer leaves with a test to run on tomorrow's to-do list, and it pays off the kicker.
   *Replicable: yes.* An end card with the viewer's own threshold ("Under $X/hr → hand it off") feeds the time-savings half of the calculator.
8. **Two measured silences [00:01.25 to 00:02.0] and [00:23.25 to 00:24.0].** About 0.75 s of near-silence comes after the money question, which leaves the viewer room to answer it in their head. Another 0.75 s comes right before the rule, so the rule lands as its own beat. This is the same pause rule the Validation tutorial teaches at 02:08.
   *Replicable: yes.* Insert `anullsrc` gaps (or `adelay`) into the host TTS track at those two points while the cursor blinks in the empty income field, then again before the end card.

## Rules taught (stated by the creator, not verified)

- **[00:10.4]** Divide your annual income by 50 working weeks.
- **[00:15.1]** Divide the weekly figure by five business days.
- **[00:20.0]** Divide the daily figure by eight hours. That's your hourly value ($200K → $100/hr).
- **[00:24.0 to 00:27.8]** Any task that doesn't produce your hourly value in that hour gets delegated.
- Those defaults (50 weeks, 5 days, 8 hours, so 2,000 hours a year) are his assumptions, not a cited standard.

## What it hands the revenue-leak & time-savings calculator

- **The time-value maths:** hourly value = annual income ÷ (weeks × days per week × hours per day). Show it as the same cascade (year, week, day, hour) so an owner can check every step in their head, the way the room did.
- **Make his defaults editable inputs, prefilled with 50 / 5 / 8 and labelled as defaults.** An owner who really works longer days enters that, and his hourly value drops. The calculator shouldn't hard-code 2,000 hours.
- **The delegation test becomes the time-savings input:** "hours a week you spend on tasks worth less than $[hourly]". The output is that time valued at their own rate, per week and per year. Label it as owner-time value, not cash saved: it is an opportunity cost.
- Every number is the visitor's own input (positioning rule, `os/auctus/positioning/2026-11-13-ai-consultancy.md`). The $200K and $100/hr here are Askins's example, never an Auctus claim.

## Score

**Eye-pop: 3 / 5.** Frame 0 hits: a money question as the first word, a yellow kicker by 0.5 s and karaoke captions. After that it's static stage footage: 3 shots, a 21.5 s held take, no motion moves and quiet room audio. What keeps people watching is the arithmetic plus a live owner's real number, not the edit. **Take** the structure (money question, cascade, rule) and the two text layers. **Leave** the stage footage.

**Replicable in a faceless Auctus reel (ffmpeg + Playwright): partly.** The kicker, karaoke captions, cascade and rule close all transfer directly onto the calculator screen. The face, the live guest and the long hold don't. Each cascade row needs its own reveal or count-up to replace the speaker. It's already 32 s, so a version cut to 16 to 30 s (les-00029) is a matter of dropping the 5 s guest exchange.
