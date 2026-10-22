# Reel diagnosis: why the current Auctus reels read too fast and look generated

aston for TORQUE, 2026-10-21. Content mode. Everything below was measured, either from the spec and the renderer's own duration code or from the rendered mp4. Nothing here comes from an impression of the reels.

## The reading floor, and where it comes from

- **BBC Subtitle Guidelines, v1.2.5 (March 2026), section 4 "Timing":** "The recommended subtitle speed is 160-180 words-per-minute (WPM) or 0.33 to 0.375 second per word." Section 4.1 adds a minimum of "around 0.3 seconds per word." I read it on bbc.co.uk/accessibility/forproducts/guides/subtitles/ on 2026-10-21.
- 180 wpm works out to **3.0 words per second**, which is the *upper* bound for text that duplicates speech the viewer is also hearing. Reel text has no speech under it, the viewer is reading it cold, and they're often doing it at 9pm with the sound off. So 3.0 w/s is the ceiling, not a target.
- **+0.5 s to find the text** after a cut. This is the brief's working figure, not a sourced number. I'm keeping it because the renderer already loses 0.67 s of every scene to its own motion (a 12-frame word rise in and an 8-frame fade out; `jarvis-reels/src/schema.ts` `DEAD_SECONDS`), and a viewer can't start reading until that motion settles.
- **Floor used below:** a scene needs at least `words / 3.0 + 0.5` seconds of hold.

**The root cause is in the renderer.** `schema.ts` sets `READ_WPM = 250`, which is 4.17 words per second. `readableSeconds()` grows a scene only until its text fits 250 wpm, and stops there. So every long card lands at exactly 4.17 w/s, which is 39% faster than the BBC's upper bound. The hook gets no growth at all: `INTRO_SECONDS = 3.0` is fixed whatever the hook's length.

## Three current reels, measured

Method: I reproduced `durationInFramesFor()` from `schema.ts` line for line (script at `<scratchpad>/scripts/measure.py`, using the same formula as `readableSeconds`) and checked the result against ffprobe. Signlog came out at 434 frames, and ffprobe also counted 434. Two-columns came out at 706 = 706. Au3a came out at 693, and the container header also says 693 (more on that file below). I count words by whitespace, so "≠" and "20-minute" are one token each. The persistent kicker isn't included in the scene counts; I list it separately.

| Reel | Runtime | Words in scenes (+ kicker on every frame) | **Average w/s over the runtime** | Peak w/s in one scene's reading window | Shortest hold | Scenes under the floor |
|---|---|---|---|---|---|---|
| **signlog**, "Your signing closed. Billing didn't." (stat template, posted 10-20) | 14.47 s | 40 (+4) | **2.76** | **4.17**, the outro: 25 words held 6.67 s, where the floor needs 8.83 s | 3.00 s (hook, 5 words, passes) | 1 of 3 |
| **au3**, "What did AI finish for you in the last 30 days?" (points) | 23.53 s | 75 (+9) | **3.19** | **4.71**, the hook: 11 words held a fixed 3.00 s, where the floor needs 4.17 s | 3.00 s (hook, 11 words, short by 1.17 s) | 5 of 6 |
| **au3a**, "Who can your closings not run without?" (points) | 23.10 s | 76 (+9) | **3.29** | **4.17**, card 2: 19 words held 5.23 s, where the floor needs 6.83 s | 2.83 s (outro, 9 words, short by 0.67 s) | 5 of 6 |

How to read it: the averages (2.76 / 3.19 / 3.29 w/s) sit at or above the 3.0 ceiling. The peaks are what Kenneth is reacting to. In every reel at least one scene asks for 4.2-4.7 w/s in the time actually left to read, and in the two points reels five of six scenes run short. Signlog's average looks fine only because its stat card is light. Its outro is a 25-word paragraph that disappears 2.2 s before anyone can finish it.

Per scene, from the measurement run:

```
signlog   hook  5w 3.00s ok        | stat 10w 4.80s ok        | outro 25w 6.67s short 2.17s
au3       hook 11w 3.00s short 1.17| c1 10w 3.50s short 0.33  | c2 18w 4.99s short 1.51
          c3   16w 4.51s short 1.33| c4  6w 3.50s ok          | outro 14w 4.03s short 1.14
au3a      hook  7w 3.00s ok        | c1 16w 4.51s short 1.33  | c2 19w 5.23s short 1.61
          c3   14w 4.03s short 1.14| c4 11w 3.50s short 0.67  | outro 9w 2.83s short 0.67
```

**Don't post au3a's render.** `os/auctus/content/reels/renders/au3a-who-cant-you-close-without/reel.mp4` has a header that claims 693 frames, but a full decode (`ffmpeg -v error -i reel.mp4 -f null -`) throws **1,383 "Invalid NAL unit size" errors**. The file is corrupt, so it needs a re-render before it goes anywhere. The 10-20 post pack log already flagged it as corrupt, and it still is. The au3 render decodes clean, with 0 errors.

## The AI tells, item by item

I pulled 1-fps contact sheets from the signlog and au3 renders and read the renderer source. Each tell below names where it is set.

**Motion. Everything moves, and nothing in it was filmed.**
1. **Word-by-word rise.** Every line of text enters as words springing up 40 px, staggered 3 frames apart (`shared.tsx` `RisingText`, `translateY((1-s)*40)`). It's the default text animation of template motion-graphics tools, which is why it reads as generated.
2. **Karaoke dimming on every body card and stat label.** Every word except the "active" one sits at 42% opacity, and the active word sweeps at a fixed rate of words ÷ hold (`templates.tsx` passes `karaoke` hard-coded; `karaokeDim` defaults to 0.42). The au3 sheet shows "Draw two **columns**" with the rest greyed out, so for most of the hold most of the card is hard to read. The sweep sets the reader's pace (3.6 w/s on au3 card 2), and nobody is speaking under it.
3. **Every boundary is a fade-and-slide dip.** That's an 8-frame fade plus a 26-34 px translate (`SceneWrap`). The schema's own comment records that ffmpeg found zero visual cuts across the whole rendered corpus. Real edits cut.
4. **The background never holds still.** The radial gradient zooms 1.04 → 1.12 over the first 10 s (`Background`), and every generated still gets a Ken Burns push from 1.08 to 1.18 (`ImageLayer`).
5. **Sound.** A whoosh riser plays at every scene boundary (`TransitionSfx`, `audio/whoosh.mp3`) over an ambient pad synthesized with ffmpeg (README). Both are stock signals of a template reel.
6. **A progress bar crawls along the bottom of every frame** (`Chrome`).

**Visuals: stock-looking, and not the brand.**
7. **Generated stills.** The images are FLUX stills from prompts like "dark cinematic close-up of a notary seal stamping a closing document on a desk under a single lamp, no faces, minimal" (signlog spec). The 10-09 shortlist logged faint generated lettering on two of them: "Notary…" on #1 and gibberish on a monitor on #2. Generated text is the most recognizable AI artifact there is.
8. **One equation card, twelve industries.** All 12 shortlisted reels run the same "X ≠ Y" card ("Signed ≠ Invoiced", "Closed ≠ Released", "Surveyed ≠ Billed") on the same hook frame ("Your X closed. Billing didn't."). Twelve trades with identical shape reads as output from a generator.
9. **No logo, and the wrong colors.** The corner mark is the word "AUCTUS." typed in Inter at 28 px with a gold dot (`Chrome`, `BRANDS.auctus.wordmark`). None of the brand-system logos appear anywhere. The palette is gold `#C8A45C` on blue-black `#0A0E14`, and the brand-system README (2026-10-15) says to retire it: "Gold on near-black is Alt. Ego's territory."

**Type: too small to read on a phone.**
10. **The supporting text is phone-illegible.** Sub-lines are Inter at 40 px and the kicker is 24 px tracked capitals (`templates.tsx`, `shared.tsx`). On a phone 1080 px maps to roughly 390 pt, so that's about 14 pt and 9 pt. The au3 kicker ("START WITH CLARITY. START WITH AUCTUS SYS. & OPS.") wraps onto two lines at that size.
11. **Listicle numbering.** "01 02 03 04" sits above every points card (`PointsCard`), even when the reel isn't a list.
12. **Long outros.** Signlog's outro is a 25-word serif paragraph centered on screen. au3's kicker and outro add two more taglines to every frame.

**Copy: claims nobody can back up.**
13. **The spec captions still invent a client.** The signlog spec's caption opens "They thought they had a courier problem." The exchangegap spec says "Someone releases that fee five files running behind close." The posted captions were trimmed on 10-09/10-20, but the specs in `areas/reels/queue/` still carry the invented versions, so the next re-render or re-post from spec brings them back.
14. **The outros promise a thing that doesn't exist yet.** Each one offers "the agent that runs it," and the keyword shows on screen as "(//signlog)", which reads like code, not an invitation.
15. **The hashtags are category words** (#agenticAI, #opsautomation) in the spec metadata. Those are exactly the words a saturated buyer filters out.

## What this means for v2

Most of what makes them feel generated is motion and treatment, not copy: items 1-6, 9 and 10 are renderer defaults that no spec can switch off today (see `render-gap.md`). Reading speed can be fixed from the spec right away: hold every card at 4.8 s, cap cards at 9 words, the hook at 5 and the outro at 3. The "AI look" can't be fixed from the spec. It needs either the code changes in `render-gap.md`, or a format that isn't rendered from text at all (formats A and B in `format-v2.md`).
