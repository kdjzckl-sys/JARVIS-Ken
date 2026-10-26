# New reels on free plans: Runway (brand) + the Loom format (founder) · 2026-10-26

Kenneth asked for new reels built with the Loom and Runway free plans. PRISM drafted this pack. Kenneth records, generates, judges and posts every piece. Nothing here auto-posts.

## Read first: what the free plans actually allow (checked 10-26)

| Tool | Free plan, as checked | What it means for reels |
|---|---|---|
| **Loom Starter** | 25 videos, 5-min recordings. **"Users on the Starter Free plan can't download videos"** (Atlassian support, official). | **A free Loom can't become a reel.** Instagram needs an MP4 file, and Starter won't export one. Use Loom only where a *link* is the deliverable: the 16VC form (Q19 asks for a 60s Loom) and warm DMs. For reels, record the same "screen + face" format in **Clipchamp**, which is already on this box (free: screen + camera recording, 1080p export with no watermark per Microsoft/press; check the export screen once). Don't pull MP4s off Loom with third-party downloaders. |
| **Runway Free** | **125 credits, one time, never refills, and can't be topped up** (official help center). Gen-4.5 = 12 credits/s (official). Gen-4 Turbo is about 5 credits/s (implied by the pricing page, not stated). The Standard plan lists "No watermarks", so **expect a watermark on free output** (third-party sources agree; Runway's own Free page 403'd). | About **25 seconds of Gen-4 Turbo total**, i.e. five 5-second shots, with no retries. One Runway shot per reel; everything else is on-box text cards (the pipeline the 17 finished reels used). **Don't crop or cover the watermark** (that's removing it). Either post with it, or pay Standard for one month ($15, 625 credits, no watermark): your call. Check Runway's terms on commercial use before boosting anything as an ad. |

**UPDATE 10-26 (tested live on Kenneth's account): Runway Free generates NO video.** The account shows 500 credits, not 125. But all 49 video models in Tool mode (Gen-4 Turbo, Gen-4, Gen-4.5, Kling, Veo, Wan, LTX, Seedance...) carry an Upgrade badge, and clicking Generate on Gen-4 Turbo opened the "Upgrade to Pro" wall ($35/mo, or $28/mo billed yearly). No credits were spent. The plan below only works on a paid plan. Otherwise the clips come from the free LTX-Video path (marketing-stack.md Tier 0: HF Space or Colab, no watermark, safe for commercial use), with the same start frames and motion prompts.

**REJECTED by Kenneth 10-26 ("they look horrible"). Generated 10-26 on free Colab (LTX-Video, T4, fp16, 448x768, 73 frames @24fps = 3.0s, 30 steps, ~1 min per clip):** `clips/r4-two-doors.mp4`, `clips/r1-hero-track.mp4`, `clips/r1-hero-track-trim.mp4` (frames 0-56, 2.4s), `clips/preview-r4-r1-side-by-side.mp4`. Notebook: `ltx_colab_r4_r1_v2.ipynb` (Kenneth's Drive copy: colab.research.google.com/drive/1T8RCXB_yTyS22mIbkPTc7XlMCHhvxOCP). Quality, checked frame by frame:
- **R1 Hero:** the runner holds for ~1.7s, then breaks toward the camera. From frame ~60 he runs into the lens and the frame smears, so use the trim. Good enough as the 2s hook background.
- **R4 Two doors:** close to a still: the light shimmers, but there's no real dolly. It works as a calm background under the question card, not as "the door opens".
- To retry with more motion: simpler prompts that name one camera move ("slow push-in"), 97 frames, or the newer LTX 0.9.x distilled checkpoints.

Two notebook traps (both fixed in v2 plus the inline cell): (1) the free tier's 12.7 GB of RAM can't hold the pipeline, because the T5 text encoder alone is 19 GB fp32. Load T5 alone with `device_map='cuda'`, encode the prompts, delete it, then load the transformer and VAE. (2) bf16 on a T4 falls back to math attention (tried to allocate 8 GB): switch the pipe to fp16 and pass `prompt_embeds.half()`.

Credit order (check the cost Runway shows before each Generate):
1. **R4 Two doors** (it shows the real product mechanic), 2. **R1 Hero**, 3. **R2 Warrior**: about 75 credits. Judge these three first.
4. Spend the last ~50 on **R3 Lover** + **R5 Mirror**, or on retries of 1-3. Once it's spent, it's spent.

Runway settings for every shot: **Image to Video**, model **Gen-4 Turbo** (or the cheapest video model the free plan lists), **5 seconds**, aspect **9:16 (720x1280)**, start frame from `frames/`. Gen-4 prompts describe **motion only**, because the image already sets the look. Download the MP4 and drop it in `clips/` as `r1.mp4` ... `r5.mp4`.

Start frames (free, FLUX.1-schnell via jarvis-reels/still-cli.mjs, Apache-2.0, no logos or real people): `frames/r1-hero-track.jpg`, `r2-warrior-bar.jpg`, `r3-lover-window.jpg`, `r4-two-doors.jpg`, `r5-mirror.jpg`; all five in `contact-frames.jpg`. They're 1024 square, so Runway will crop to 9:16: the subjects are centred for that. r2 came out darker than the lab's light-grade rule (dark pulled 0.37x), so lift it in the edit or regenerate it.

---

## Brand lane: @altdotego, faceless, 15s each (R1-R5)

These follow the lab rules every finished reel used: an identity hook of 15+ words on frame 1, light grade, original synthesized audio (no trending track), no contrarian hook, IG safe area y 330-1450. The Runway shot runs under the hook (5s slowed to ~7s; AI motion holds up slowed), then two light text cards, then the end card. **All archetype copy is verbatim from `ARCHETYPES` in the live app** (altego-wt/funnel/alt-ego-app.html). Warrior, Lover and Hero have **never had a reel**, which is why they're here.

Each reel's bio link is `https://www.alt-ego.org/?via=altdotego-epN`. ep1-ep10 belong to the 10-day test, so these start at ep11. They post **after** the 10-day test, not inside it, so they don't confound it.

### R1 · Hero · altdotego-ep11
- **Runway motion:** `The sprinter drives forward out of the blocks toward the camera, arms pumping hard, camera tracks backward low to the ground at the same speed, warm golden light, continuous real-time motion, no cuts.`
- **Frame 1 (0-7s, over the clip):** you're a Hero if you finally hit the goal, felt nothing, and picked a bigger one before you got home.
- **Card 2:** You rise when you are called.
- **Card 3 (shadow):** the Hero's shadow is the Striver: mistaking the next milestone for arrival.
- **End:** House of the Rising Sun · Rise. Again. Now. · 12 types. which one are you? link in bio.
- **Why:** this is original athlete footage for the brand. It replaces Chasing Greatness v5, which is held because of broadcast-footage rights.

### R2 · Warrior · altdotego-ep12
- **Runway motion:** `The athlete reaches down, grips the barbell, braces and stands up into a deadlift lockout, chalk dust lifting in the light, static camera with a slow push-in.`
- **Frame 1:** you're a Warrior if a rest day makes you feel guilty, so you trained through the thing you swore you'd rest.
- **Card 2:** You move forward when others freeze.
- **Card 3 (shadow):** the Warrior's shadow is the Destroyer: punishing yourself in the name of discipline, mistaking grinding for growth.
- **End:** House of the Standing Spear · Carry the weight. · which one are you? link in bio.

### R3 · Lover · altdotego-ep13
- **Runway motion:** `She slowly lowers the phone and looks out the window, sheer curtains drift in a light breeze, slow push-in, soft warm daylight.`
- **Frame 1:** you're a Lover if you've reread one text eleven times trying to work out what the period at the end meant.
- **Card 2:** You feel the world in high resolution.
- **Card 3 (shadow):** the Lover's shadow is the Addict: chasing the feeling instead of the relationship.
- **End:** House of the Open Heart · Devote without dissolving. · tag the one who does this.

### R4 · Two doors: a real question from the test · altdotego-ep14 (generate FIRST)
- **Runway motion:** `The camera dollies slowly and smoothly forward down the hallway toward the open door, warm daylight growing brighter as it approaches.`
- **Frame 1:** this is one of the quick picks in my test. there's no right answer. pick yours before the door opens.
- **Card 2 (verbatim, item ph16):** You finally reach a goal you chased for years. What do you feel first?
  A · Quiet. Curious what's next, but in no rush.
  B · Grateful to everyone who carried me here.
  C · Already looking at the next mountain.
  D · Uneasy. Was it the right mountain?
- **End:** comment your letter. then take the whole thing. link in bio.
- **Truth rules:** these options feed the "philosophy of greatness" scores, **not** an archetype one-to-one. Never write "C means you're a Hero". Don't say "20 questions" either: early stop ends the quick picks sooner for most people.

### R5 · Mirror (alter ego) · altdotego-ep15 (reserve)
- **Runway motion:** `The man stays completely still while his reflection in the mirror slowly turns its head toward the camera, static camera, soft daylight, subtle and quiet.`
- **Frame 1:** everyone has a version of themselves that already made the call they keep putting off. that's your alter ego.
- **Card 2:** 12 types. every one has a shadow.
- **End:** find yours. link in bio.
- **Risk:** AI models often fail at "the reflection moves on its own". If the first take misses, drop the reel; don't spend a retry on it.

**Assembly (after the clips exist):** PRISM can composite the Runway clip + cards + synth audio on-box with the existing render pipeline (Playwright PNG -> ffmpeg, -14 LUFS), the same build as the 17 finished reels, then verify 1080x1920, loudness and safe area. Or Kenneth builds it in CapCut/Clipchamp from the copy above. Either way Kenneth judges the cut and posts it. Every one of these is DRAFT until he passes it.

---

## Founder lane: personal account, "Loom format" (screen + face), Kenneth on camera

The format is your real screen with your face in the corner, talking over it. Founder on camera pulled **3.09x**, and original voice **2.99x** vs trending audio. Record in **Clipchamp -> Record -> Screen and camera**, set the project to **9:16**, screen on top and face below (or face in a corner circle), burned-in captions, export 1080p. Shrink the browser to phone shape first (Chrome DevTools -> device toolbar -> iPhone) so the screen half isn't tiny.

### F1 · "I took my own test, on camera" · kenneth-ep43
- **Screen:** an incognito window on `https://www.alt-ego.org/?via=test-ep43rec`. The `test-` tag keeps your recording out of the real funnel numbers.
- **Hook (to camera, 0-3s):** "I built a test that tells you who you are. I've never shown anyone my own result."
- **Body (~30s, cut hard):** answer the first prompt out loud, then do two quick picks and say *why* you chose them. Then the reveal: read your reveal line out loud and say honestly whether it's right. If part of it is wrong, say which part. That's the strongest beat.
- **Close:** "Take it. Tell me if yours is wrong. Link in bio." Bio: `?via=kenneth-ep43`.
- **Rule:** use your real result. No re-rolls to land a cooler type.

### F2 · "Every number my startup has" · kenneth-ep44 (weekly series)
- **Screen:** the terminal running `node os/altego/csuite/scoreboard.mjs`, zoomed, cropped to the TRAFFIC + CHANNELS + REACH blocks. Keep the RAM/disk line and the base line out of frame.
- **Hook:** "This is every number my startup has. All of them."
- **Body:** landings, starts, finishers, reels posted. Then one thing that changed and one thing you're changing this week.
- **Truth rule:** subtract PRISM's three 10-22 test browsers until the scoreboard excludes them. Say the date window out loud ("the last seven days").

### F3 · "One market move, on my screen" · kenneth-ep45 (weekly, the Markets pillar)
- **Screen:** one chart (FRED or TradingView free), one move.
- **Hook:** "[The move] happened this week. Here's what it actually means for you, in 30 seconds."
- **Source:** pick the topic from Kenny's `commentary.md` that morning, then **verify every number on the primary source** (the Fed, BLS, the exchange) before you film. If it's not verified, cut the line.

### Where Loom free *does* earn its place (a link, not a file)
- **16VC Open Pitch, Q19 (the form closes Oct 31): a 60-second Loom.** The script in `vc-playbook/16VC-OPEN-PITCH-DRAFT.md` is stale ("I'm fixing that this week"). Updated script, screen + face, about 60s:
  > I'm Kenneth, a math finance freshman at Seton Hall. I built Alt. Ego: a test that shows you who you are, then builds your plan around it. *(screen: alt-ego.org, Start free, the first question)* It's live. My first numbers showed people dropping before question one, because of a sign-in wall in front of it. I found that in my own data, took the wall out and put the easiest question first, the same week. Now I'm testing founder reels against direct sends to see which one gets people to finish. *(FILL: what you're asking 16VC for, one sentence.)*
- **Warm DMs (SEND-KIT arms A/B):** a 40-second Loom of you starting the test, as a link in the DM. That's 2 of your 25 free Looms.

## Verified vs not
- Verified 10-26: Loom Starter can't download (official page). Runway Free = 125 one-time credits, no top-up (official). Gen-4.5 = 12 credits/s (official). All archetype, shadow, House and dilemma copy (live app source, altego-wt/funnel = the served code).
- Not verified: the Runway Free watermark and which models Free gets (third-party only; the official page 403'd). The Gen-4 Turbo rate (implied). Clipchamp free 1080p with no watermark (Microsoft/press, not the plan page). Runway terms on commercial use.
