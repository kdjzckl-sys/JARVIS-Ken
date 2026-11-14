# Watch: "Opus 5.5 Just Changed Video Editing Forever (free skills)"

- **URL:** https://www.youtube.com/watch?v=7jHXoPGnA4c
- **Creator:** Nate Herk | AI Automation (@nateherk)
- **Lane / kind:** consultancy / tutorial
- **Numbers:** 321,180 views · 5,087 likes · 239 comments · posted 2026-09-25. These come from the run brief's logged-out read on 2026-11-13; this pass's own metadata read was lost in the crash below. The length, 1,162.25 s (19:22), was confirmed by ffprobe on the downloaded file.
- **Watch status: ok, partial.**
  - The first try at 22:08 hit the RAM guard (exit 4).
  - The retry got the lock and wrote `hook.png`, `shots.png` and `transcript.txt` at 22:13, then exited 1. The final loudness pass (ffmpeg ebur128) timed out after 900 s under memory pressure, so `watch.json` was never finalized and still reads "busy".
  - The figures below were rebuilt from the leftover 360p file under watch.py's own lock, with the same ffmpeg scene>0.27 command: pacing, plus 20 single frames between 3.5 s and 17:42. The leftover source was then deleted, as watch.py would have done.
  - There is no LUFS reading.
  - The transcript comes from YouTube's own captions (`en-orig`), so names are sometimes garbled ("GBD6 Astra" in the captions reads "GPT-6" on screen).
- **Pacing (rebuilt):**

| Section | Cut rate |
|---|---|
| Whole video (59 shots) | 0.50 cuts per 10 s · median shot 3.77 s · longest 169.4 s · 0 cuts in the first 3 s |
| AI-made intro (0 to 43.8 s) | **3.2 per 10 s** |
| 15 s YouTube showreel inside it (12.2 to 27.2 s) | 12 cuts in 15 s |
| Screen-recorded body (43.8 s to 19:01) | **0.39 per 10 s** |
| AIS Live sizzle (9:12 to 9:42) | **5.42 per 10 s** |

  Speech runs at about 240 wpm (about 4,600 caption words over about 19 minutes; approximate).

## What the viewer sees and hears

**First frame (0.0 s).** A straight-on medium close-up in a bright, soft-lit room with a grey wall. Nate wears a black "AIS" tee, and a Shure podcast mic on a boom arm enters from frame right. A white neon "AIS" sign hangs on the wall to the right. On the left are floating shelves with books, a skull sculpture and YouTube play-button plaques, a plant at top left and trophies at lower left. **No text on screen from 0 to 3.5 s.**

**First words (0.0 s).** "So, I've been experimenting with AI models editing videos for me for a long time." He is speaking on frame one.

**First 1.5 s.** A static talking head: no cut, no text. The hook strip shows near-identical framing from 0 to 3 s. He later says the AI edit added "this very subtle zoom in effect" at the start (03:40); it's too slow to see in a 3 s strip. For long-form YouTube the thumbnail does the stopping, and the first 3 s don't try to.

**Beats**
| t | Picture | Audio / job |
|---|---|---|
| 00:00 | Talking head, clean | The claim: AI models have been editing his videos |
| ~00:05.0 | He points up-left with his index finger. A frosted "liquid glass" card slides in where he points, with an Anthropic starburst and the name being revealed | "models like Fable 5.1..." |
| ~00:06.5 | A "Fable 5.1 / Anthropic" card sits upper-left. As he points right with his other hand, a "GPT-6" card with the OpenAI mark lands upper-right | "...and GPT-6 Astra" |
| ~00:08.0 | Lower third, left: "✱ Opus 5.5", white with the logo | Names the hero |
| ~00:09.0 | Lower centre: "Best outputs ever" over a dark gradient scrim, with the words lighting up as he says them | The claim, as a word-timed caption |
| 00:10.2 | Face | "Take a look at this example, which was just one prompt." |
| 00:12.2 to 00:27.2 | **A 15 s "YouTube motion reel"** in an HUD frame: corner brackets plus mono labels "YOUTUBE / MOTION REEL", "1080P60", "129 BPM", a "0:00 / 0:15" timecode and chapter tags such as "01 · PLAYHEAD" and "04 · ENGAGEMENT". In order: a red playhead dot and progress bar; "BROADCAST" in heavy black type inside a design-tool selection box with a W/H/SX readout; "YOURSELF" over tilted rows of repeating "BROADCAST YOURSELF" type; a YouTube search page; "500+" built from red particles over "HOURS OF VIDEO UPLOADED EVERY MINUTE", with particle settings in the corner; a "1.2M" like pill in a red particle field; a 3D silver play button (an AI image turned into video); a Shorts phone; a selfie with an ad "Skip" button; the "YouTube" wordmark with a typewriter "BROADCAST YOUR█" | The captions show no speech here, so the reel plays on music and SFX alone. The cut gaps shrink 1.8 → 2.8 → 2.8 → 1.9 → 0.9 → 0.9 → 0.5 → 0.5 → 0.2 → 0.2 → 0.2 s, then hold 2.2 s on the wordmark |
| 00:27.2 | Face. Glass pills appear left and right, "Motion design" with a curve icon and "Sound design" with a waveform icon, as he says the words (00:28.6) | It finds B-roll, screenshots and generated media |
| 00:43.9 | **The reveal.** A cut to the screen recording | "that entire intro that you just watched was edited with Opus 5.5" |
| 01:05 to 04:24 | Screen: the Claude desktop app with his prompt (takes of 100 s and 120 s) | He reads his prompt line by line and points out what the model added unasked |
| 04:24 to 06:58 | Screen | The showreel recipe: a reference video, then "figure out why this is so good", then "turn that into a skill", then the skill run on his own brand |
| 06:58 to 08:15 | A one-prompt AIS showreel (a 3D chrome "AIS" render), then screen | "Make a dynamic 15-second motion graphics video..." |
| 08:15 to 08:41 | His community site | A plug for a free website-design skill |
| 08:42 to 10:40 | An AIS Live sizzle cut from a 105 GB event folder in three prompts: a Zoom-grid wall, "AIS LIVE" titles, testimonial clips, and a tunnel of screens with "30+ SESSIONS" | A plug for the next event, October 17-18 |
| 10:40 to 14:50 | Three AI edits of one avocado-toast clip: hand-drawn whiteboard; course style (a rounded face crop with big bullets); a fast short-form cut | One input, three styles |
| 14:53 to 15:30 | A product reel for a clothing brand (logo on white, a model in a product card) | Mostly generated footage built from real catalog images |
| 16:10 to 19:00 | Screen. At about 17:42 he types a numbered list into a notes app in large type: "1. Transcribe 2. Cut 3. Plan the beats 4. Use skills/hyper 5." | The five rules |
| 19:01 | Face | Outro and a request to like the video |

**Text on screen.**
- **The intro AI edit is key-phrase graphics, not full captions:**
  - frosted cards with a logo and a name, placed where his hand points;
  - a white lower third with a soft dark scrim;
  - a word-by-word highlight on the claim line.
- **The sizzle (09:19 to 09:23):** two-line italic white caps at lower left, with the word being spoken underlined ("NEVER EVEN OPENED VS CODE. SIGNED THE"), and a small mono label at top left ("DAY 1 / ANATOMY OF THREE REAL DEALS").
- **Big numerals over moving texture:** "20+" speakers, "30+ SESSIONS".
- **The body has no captions.**

**Motion moves.**
- In the AI-made sections: slide and fade of the glass cards, a slow push-in at the start, scale and zoom inside the reels (he notes "zooming in on different screens" and a closing zoom into a red dot), a typewriter cursor, particle assembly, scrolling tilted type, and a 3D screen tunnel.
- In the body: none to speak of. The frames at 1:02, 4:05 and 6:08 have the same full-window framing.

**Screen-recording treatment.**
- The app window floats in the centre on the Windows 11 blue-bloom wallpaper; the desktop is not cropped away.
- His webcam sits in a tall rounded rectangle docked on the left edge, overlapping the window.
- The cursor carries a **yellow highlight dot**.
- UI text is small: fine on a 1080p monitor, unreadable on a phone.
- Takes run 100 to 169 s with no punch-ins.

**Audio.** I didn't hear the audio directly (the loudness pass crashed and only captions survive), so this section relies on the transcript and his narration. He talks fast, at about 240 wpm, and upbeat. The AI-made reels carry music and SFX: he points out the drop and sound effects at 07:49, and the agent's log on screen at 06:08 picks a "Song A (129 BPM)" to match the reference's tempo. Caption gaps (00:11.2 to 00:27.1, 07:32 to 07:48, 15:02 to 15:30) mark stretches where the demo reels play with no voice.

**CTA.** Several:
- the free Hyperframes Student Kit in his free School community (01:40 and 06:24);
- a free website-design skill (08:15);
- the AIS Live event, October 17-18 (09:53);
- "please give it a like" (19:15).

## Eye-popping techniques (seen or heard)

1. **Glass cards anchored to his gestures [00:05.0 to 00:06.5].** Each model-name card lands exactly where his finger points, so the graphic reads as part of the speech rather than pasted on.
   *Replicable: partly.* There's no hand in a faceless reel. Anchor to the cursor instead: Playwright moves the cursor to a real field, and a frosted card slides in beside it. Build the card in HTML, screenshot it with alpha, and lay it over with ffmpeg using a slide expression.
2. **Word-timed claim line with a scrim [00:08.0 to 00:10].** "Best outputs ever" lights up word by word over a dark gradient.
   *Replicable: yes.* watch.py/asr.py already produce whisper word timings, which drive ASS karaoke tags or per-word overlays; the scrim is a gradient PNG. **Use ASS (libass) or HTML, not drawtext.** drawtext crashed on this box (fontconfig error, segfault) while making this breakdown.
3. **An accelerating cut ladder into a hold [00:12.2 to 00:27.2].** Shot gaps fall from 2.8 s to 0.2 s, then the wordmark holds for 2.2 s, with music at 129 BPM.
   *Replicable: yes.* Concatenate real Auctus screen crops with ffmpeg on a beat grid that shrinks (4, 4, 2, 2, 1, 1, ½, ½, ¼, ¼, ¼ beats, then hold). It needs a licensed or house track with a known BPM.
4. **Editor and HUD chrome [00:12.2 to 00:27.2].** Corner brackets, mono metadata (resolution, BPM, timecode, chapter numbers), and a design-tool selection box with a size readout around a word. It makes the graphics look engineered.
   *Replicable: yes.* Use an HTML HUD overlay rendered with Playwright. For Auctus, every value in the HUD must be real (true timecode, the actual field names). No decorative made-up numbers.
5. **Numbers built from particles [00:21.0].** A big figure forms out of particles, with simulation settings in the corner.
   *Replicable: partly.* It needs a canvas animation captured frame by frame through Playwright, then encoded with ffmpeg; that's heavier. Any number shown must be the viewer's own input or cited.
6. **Kinetic background type [00:17.0].** Tilted, repeating rows of the tagline scroll behind one big word.
   *Replicable: yes.* Use CSS animation captured through Playwright.
7. **Typewriter with a block cursor [00:26.0].**
   *Replicable: yes.* Playwright types into a styled page, or an ASS per-character reveal.
8. **The output first, then the reveal [00:43.9].** The hook is the proof: you watched the result, and only then learn a model made it, followed by a cut to the real tool.
   *Replicable: yes.* Open on a finished Auctus output (a Keel draft, a diagnostic report section), then cut to the real screen that made it. The assets.md rules still hold: keep the SYNTHETIC banner and "Sends are simulated" in frame.
9. **Fast sizzle with word-underline captions [09:12 to 09:42, 5.42 cuts per 10 s].**
   *Replicable: partly.* The caption style ports to ASS. A tunnel of screens is doable with CSS 3D through Playwright, using only real Auctus screens. Event footage: no, because Auctus has no event or testimonial footage.
10. **A live-typed list as the visual [~17:42].** He types the five rules in large type while saying them, so the typing is the caption.
    *Replicable: yes.* Playwright types into a large-font page on the host voice's word timings.
11. **The screen-recording body [00:43.8 to 19:01].** A floating window, a webcam panel, a yellow cursor halo, takes up to 169 s.
    *Replicable: partly.* The cursor halo is a CSS dot injected by Playwright. Webcam: no (faceless). The long static takes are what not to do in a 16 to 30 s reel.

## Rules taught (with timestamps)

- **[01:05 to 01:31]** Hyperframes is a free tool: Claude Code writes HTML and animates it. Setup: hand Claude Code the GitHub repo link and ask it to set the tool up.
- **[01:51 to 02:14]** Transcribe first, so animations land on the exact word. ElevenLabs is paid and faster; Whisper is free, runs locally and is slower.
- **[02:16 to 02:41]** Direct by speech and gesture: when I say X, bring the graphic in where I'm pointing.
- **[02:38]** "Make sure there's some sort of liquid glass card behind the element". Every text or logo needs a scrim or card so it stays readable.
- **[03:07 to 03:31]** Make the edit prove the claim: have it fetch real screen recordings, screenshots and B-roll.
- **[05:01 to 05:14]** Be clear on what you want. If you aren't, describe the emotion the video should leave.
- **[05:14 to 06:04]** Reference to analysis to skill: download a video you like, have the model explain "why this is so good", turn that into a skill, then run it on your own brand so its look is "unmistakable".
- **[13:59]** The examples ran at effort "high".
- **[16:09]** Sync the music to the beats, and add sound effects.
- **[16:24 to 18:58]** The five-step pipeline:
  1. Transcribe.
  2. Cut mistakes and dead space.
  3. Plan the beats: say exactly when each element comes in.
  4. Use skills, and update the skill after every run with what you liked and didn't. "If you ever find yourself repeating something, just throw it in the skill." [18:14]
  5. **The verification loop,** "probably the most important one" [18:17]: the agent screenshots its own render, critiques it and iterates before handing it over.

## For the Auctus pipeline

- **His motion layer is HTML animated and recorded to video.** That is the same stack Auctus already has: Playwright captures HTML animation and ffmpeg composites it over real screen captures. So the techniques transfer without a new tool.
- **Hyperframes itself is unvetted here.** Per CLAUDE.md §6, ultron reviews it before TORQUE installs it. The run brief says the video's description links the repo; this pass didn't see the description, so no URL is listed.
- **What doesn't transfer:** AI-generated B-roll (Kling, image generators), the webcam, and event footage. Auctus reels use only the real product screens in `assets.md`.
- **What transfers directly:**
  - word-timed key-phrase graphics with scrims;
  - cards anchored to the cursor;
  - the accelerating cut ladder on a BPM grid;
  - an HUD with real values;
  - the output-first reveal;
  - live-typed lists;
  - the verification loop (render, screenshot, critique, re-render). The reel pipeline should run that loop on every render.

## Score

**Eye-pop: 3 / 5.**
- The first 43 s and the demo reels score 4 to 5: 3.2 cuts per 10 s, cards anchored to his gestures, word-timed lines with scrims, the accelerating cut ladder, particle numerals, HUD chrome, and the sizzle at 5.4 cuts per 10 s.
- The 0 to 3.5 s open has no text or motion.
- The 18-minute body is 0.39 cuts per 10 s of static desktop recordings with phone-illegible text and takes up to 169 s.
- **Study the intro and the embedded reels, not the frame around them.**

**Replicable in a faceless Auctus reel (ffmpeg + Playwright): partly, and mostly yes for the motion layer.** Seven of the eleven techniques port directly with HTML, Playwright and ffmpeg. Gesture anchoring becomes cursor anchoring. Generated B-roll, the webcam and the event footage don't port under the real-screens-only rule.
