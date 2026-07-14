---
agent: ferrari
query: Status readout on content-creation build for both businesses + free-first approach to generating video that doesn't look AI-generated (Auctus cinematic + Alt. Ego UGC)
date: 2026-07-13
mode: create
platforms: [instagram, tiktok, youtube_shorts, x]
subject: Content build status (Auctus + Alt. Ego) + anti-AI-look video pipeline
top_finding: The reel factory works and ships real MP4s today, but it renders TYPOGRAPHIC motion-graphics, not footage — and the one path that makes cinematic motion (Colab-LTX) has never once been run. The fastest win is wiring LTX clips as the video layer behind the text, plus a real-footage anchor + grade/grain/sound finishing layer that is where the "human" read is actually won.
---

# Video Authenticity — Build Status + Anti-AI-Look Pipeline (Both Businesses)

## TL;DR
The Remotion reel factory is real and working — it renders on-brand 1080×1920 MP4s on-box for free, and ~15 are already queued — but it produces **typographic motion-graphics** (text over gradient/still), not video footage, so the "video-primary" directive is currently delivering text animation, not video. The cinematic-motion path (Pollinations frames → Colab-LTX animate) is **fully built but never executed** — 38 start-frames exist, zero clips were ever animated. The move that doesn't look AI-generated isn't "generate better AI video" — it's a hybrid: **real footage as the spine (screen-record for Auctus, faceless phone B-roll for Alt. Ego), AI only for short low-motion atmosphere cutaways, and a grade + grain + sound-design finishing layer that AI skips.** That finishing layer is where authenticity is won or lost.

## Reference list (refreshed this run)
- **Still on:** Cluely, Granola, Cursor, Lovable, Perplexity, Cal AI, Friend, Limitless, Raycast, Vercel, Linear.
- **Added:** **Arcads** (AI-UGC ad factory, ~100K assets/mo — the benchmark for Lane B volume economics), **Opus Clip / Submagic** (anchor-atomization standard, referenced in the playbook), **Sora-native creators** (as a *negative* reference — the pure-AI-video look the audience now pattern-matches and penalizes). These are tool/format references, not "startups shipping breakout brand content," but they set the bar for this specific question.
- **Dropped:** Notion, Arc, Tana, AirChat — none shipping breakout *short-form video* content in the last 90 days; not relevant to a video-authenticity decision. (Kept off the list, not researched this run — this was a build-status + technique brief, not a competitor ingest.)

> **No live ingest this run.** This is an internal build-status + production-technique brief; the five platforms weren't fetched. The one open external dependency (confirming the live Alt. Ego IG handle so the format audit can run) is unchanged from `ig-format-spec.md` and is flagged below.

---

## DELIVERABLE 1 — Status readout

### Auctus (cinematic lane)

**What's wired and working:**
- **Remotion reel factory (`jarvis-reels/`)** renders Auctus reels headless on-box, free, no GPU. Fraunces serif wordmark, three templates (`points` / `stat` / `quote`), ffmpeg-synthesized ambient audio bed, Pollinations stills baked behind cards with a Ken-Burns push. Verified: `out/baseline-auctus.mp4`, `out/v2-auctus-points.mp4`, `out/v2-auctus-stat.mp4` exist and rendered.
- **~7 Auctus reels queued and rendered** in `areas/reels/queue/` (e.g. "Your team loses 9 hours a…", "$4,200 a month in ops…", "You don't need another hire…") with `status: rendered`, spec + MP4 + status.json each.
- **Cockpit review pane** (`jarvis-ui .../reels`, `ReelsClient.tsx`, video route) exists for watch → approve / feedback.

**What's half-built:**
- The factory output is **typographic**, not footage. For Auctus this is *less* of a problem — the playbook's primary pillar (§4a) is **build-in-public / real screen-record**, which is real footage by definition. That footage pipeline is **specced but not built**: there's no OBS/screen-capture → cutdown workflow wired, and no Auctus reel in the queue is actual screen-record footage. Every queued Auctus reel is text-on-gradient.

**What's blocked / gap:**
- Auctus content is correctly **secondary** to outbound (north-star = qualified calls/wk; the fleet is bmw→dyno→cruise/apex). Content isn't the bottleneck for Auctus right now — the outbound pipeline is (staged sequences awaiting Kenneth's send approval, per `areas/auctus/state.md`). So Auctus video is "good enough and parked," not "broken."

### Alt. Ego (UGC / avatar + cinematic lane)

**What's wired and working:**
- **Remotion factory** renders Alt. Ego reels too (Space Grotesk). ~8 altego reels queued + rendered (e.g. "You don't know yourself. Your calendar does.", "Your identity is computed, not guessed", "Most self-help is horizontal growth"). `out/v2-altego-points.mp4`, `out/v2-altego-quote.mp4` exist.
- **Keystone cinematic batch, start-frames done:** `gen_frames.py` ran and produced **38 Pollinations FLUX start-frames** (5 reels × 7–8 cards, `areas/alt-ego/reels/frames/*.jpg`) — dark, faceless, premium, on-brand. Real files on disk.
- **Full VO scripts written** (`vo/voscript.md`, 5 reels, cold/flat delivery direction) + `run_piper.sh`.
- **Colab-LTX notebook built + per-card animate prompts written** (`colab/altego_keystone_ltx_colab.ipynb`, `ltx-prompts.md`) — gentle-motion prompts tuned for T4 (slow push, drift, particles; no hard camera moves).
- **IG format spec locked** (`ig-format-spec.md`, Ferrari, 2026-07-08): instant hook (no animated-in text), caption template, save-bait CTA, hashtag rules, explicit rejects (no gaming/D&D register, no talking-head).

**What's half-built:**
- **The cinematic video was never actually made.** Start-frames exist; the LTX animate step — the thing that turns them into moving footage — has **never been run once.** Zero MP4s in `areas/alt-ego/reels/`. This is the core "video-primary" directive sitting at 90% built and 0% executed. It's a manual Colab step nobody has pushed the button on.
- **Piper VO** — scripts ready, but Piper binary is a one-time Kenneth install that isn't confirmed done. Kokoro-82M (the documented upgrade) not wired.
- **The two video tiers aren't combined.** The Remotion factory composites **static Pollinations stills** behind text (`ImageLayer` uses Remotion `<Img>`). It does NOT composite the LTX *clips*. So the cinematic motion the LTX batch would produce can't currently flow into the working reel factory — they're two disconnected pipelines.

**What's blocked:**
- **Lane B (makeugc.ai avatar UGC) — never wired, never run.** Documented in the playbook, needs an Ultron audit + ~$1/video payment. No avatar content exists.
- **`reel-nightly.ps1` (autonomous overnight drafting) is GATED OFF** pending an Ultron audit of the render surface, and is "NOT live-tested end-to-end yet" (its own header). The nightly loop is not autonomous yet.
- **Live IG handle unconfirmed** (open since 2026-06-24). The whole distribution side is blocked on this — and Kenneth rejected the current reel formatting on Jul 3 ("must change before posting; adjust to the IG account"). The format audit can't run until the handle is confirmed. **This is the actual bottleneck for Alt. Ego** — not generation capacity, but a confirmed account + an approved format.

**Honest one-liner:** For both brands you can *make* a clean typographic reel today. Neither brand has yet produced a single piece of **cinematic AI-video footage** or **UGC** — the two formats that would read as "real video." That's the gap Deliverable 2 addresses.

---

## DELIVERABLE 2 — The core problem: video that doesn't read as AI-generated

**The reframe (iceberg-below):** You do not beat the AI-look by generating better AI video on a free stack — the free models (LTX/Wan) will always have tells at sustained motion. You beat it three ways, in this priority: **(1) minimize generated motion, (2) anchor in real footage, (3) win it in the finishing layer** (grade, grain, sound, cut rhythm) that AI never does. The "human" read comes from finishing and real-footage mixing, not the generator. Recommendations below, not a survey.

### The "AI look" failure modes and how each is defeated

| Tell | Why it screams AI | Free defeat |
|---|---|---|
| **Warping / morphing** (melting edges, drifting objects) | Free img2vid loses coherence past ~3s and on any fast motion | **Cap clips at 2–3s; only slow push / drift / particle motion.** LTX prompts already do this — hold the line. |
| **Uncanny faces & hands** (the #1 tell) | Models can't sustain human anatomy | **Stay faceless** — already the brand rule; it's a structural advantage, not a limitation. Never show a generated human face in close-up, ever. |
| **The uniform "hero push"** (every clip a slow centered zoom) | Real cameras don't move identically every shot | Vary it: some drift, some rack-focus, some near-still holds; **add subtle handheld shake** to static clips in CapCut/Resolve. |
| **Plastic / too-clean image** | No sensor noise, no lens character | **35mm grain overlay + subtle halation/bloom + slight chromatic aberration** in the grade. Single biggest authenticity lever. |
| **Flat, evenly-lit frames** | No real light physics | Prompt for a **single practical source + falloff** (already in the frames: "single hard spotlight," "shaft of cold light"). Grade to deepen shadows, don't lift them. |
| **Silence / generic loop audio** | Real video has diegetic sound + room tone | **Sound design:** room tone bed + one or two diegetic hits (a phone buzz, a barbell clink) + real music. Silence is an AI tell. |
| **Metronome pacing** (uniform 2.6s/card) | Human editors vary cut length + use J-cuts | **Break the Remotion metronome** — vary card durations, cut on the audio beat, let audio lead the cut (J-cut). |

### Lane A — Auctus cinematic (recommend: sidestep AI video entirely)

**Recommendation: do NOT fight the AI-video battle on Auctus. Lead with real footage; the content IS the proof.**

For a skeptical broker-owner, real screen-record of a working agent pipeline is both more authentic AND more persuasive than any cinematic render. This is already the playbook's §4a primary pillar — I'm giving it the production spine:

1. **Spine = real screen-record.** OBS Studio (free) or Windows Game Bar → capture the actual intake→triage→follow-up→report automation running, node by node. This is real footage. Zero AI-video tells because there's no AI video.
2. **B-roll = real phone footage.** Kenneth's actual desk, monitors, hands on keyboard, coffee, morning light — shot vertical on a phone. Free, real, human. (Faceless-compatible: hands/screen/environment, no selfie needed.)
3. **AI only for texture cutaways** — a 2s abstract dark-data-flow or light-through-blinds shot between real segments, where there's no reference object to warp. Pollinations still → Colab-LTX slow push.
4. **Finishing (where it's won):** DaVinci Resolve (free) — film LUT grade + 35mm grain + halation; or CapCut (free) for speed + karaoke captions. Real music bed + diegetic UI sounds. **Flash the real ROI number** on screen (21× speed-to-lead, "26% of transaction time is admin," $55/slow-lead).

**Tools, free-first:** OBS + phone camera (capture) → Pollinations/Cloudflare (texture start-frames) → Colab-LTX (short atmosphere animate, optional) → **DaVinci Resolve free** (grade/grain/finish) or CapCut (fast). No paid tool required.

### Lane B — Alt. Ego UGC (recommend: faceless real-hands UGC, skip the avatar)

**The risk with makeugc.ai avatars:** the Alt. Ego ICP is self-dev-native and "allergic to cringe/guru energy" (per the profile). A stock AI talking-head — dead eyes, lip-sync micro-desync, too-smooth skin, static framing — reads as low-trust to exactly this audience and can nick the premium positioning. The playbook already warns "test avatar *against* cinematic; a cheesy avatar can nick premium."

**Recommendation: for Alt. Ego, replace the AI avatar with faceless real-hands UGC + real voiceover. It's more authentic, it fits the faceless brand rule, and it's nearly free.**

The most human-passing video is a real human — but you don't need a face. The **faceless-UGC format** (huge on TikTok) is a phone filming **hands + POV + the app screen**, over a real voiceover:
1. **Real phone footage:** hands holding a phone using the Alt. Ego web app, the screen, a dark desk, real light. Shot on any phone. No face → no uncanny valley → passes as real because it *is* real.
2. **Real screen-record** of the actual product (the reveal, the archetype, the Brotherhood feed/score) — the demo IS the proof.
3. **Real voiceover:** Kenneth or a friend reading the `voscript.md` lines (cold/flat), or Kokoro-82M / ElevenLabs free tier if you want it faceless-and-voiceless-of-Kenneth. Emotion delivery from a human read beats any avatar.
4. **Cut fast, grade + grain** in CapCut. No AI face on screen at any point.

**If you still want the AI avatar** (only for cheap paid-ad hook-testing, never organic): makeugc.ai Nova with the emotion-bracket hack, kept to <15s, **intercut away from the face** to screen-record during the VO so the avatar is never on screen long enough to fall into the valley — and A/B it against the faceless-real version. But my recommend is to skip it: the faceless-real path is nearly as cheap and doesn't gamble the brand.

**The cinematic organic feed (top-of-funnel):** keep the Remotion typographic reels — clean motion-graphics don't read as "AI video" at all, they read as *designed*, which is a strength. **The single highest-leverage build:** wire the LTX clips as the video layer behind the text. Right now `ImageLayer` (`shared.tsx`) uses Remotion `<Img>` on a static still with Ken Burns. Swap it to `<OffthreadVideo>` fed the LTX-animated MP4, and the working factory instantly produces **cinematic motion behind the type** instead of a static push — that's the difference between "text on a photo" and "produced video," from an asset batch that already exists.

### How to market each business with this

- **Auctus:** the real screen-record IS the marketing — proof-of-capability beats polish for a high-consideration B2B buyer. Post from **Kenneth's personal LinkedIn** (out-reaches a company page 5–10×), Problem→Solution→Result carousels + real-machine video cutdowns, links in first comment. The authentic-footage technique reinforces the sale: real footage = real capability. Metric: **scoped audits booked.**
- **Alt. Ego:** cinematic organic feed (Remotion type + LTX motion behind it, graded) for top-of-funnel identity reach; faceless real-hands UGC for paid hook-testing. The growth loop that actually compounds is the **one-prompt self-transformation artifact** (Stage 0, §1a) — the shareable "meet your higher-self archetype" output people post *of themselves* recruits the next user and the waitlist. **The artifact is the ad.** The graded/grained cinematic look is the premium signal that separates Alt. Ego from cheesy self-help. Metric: **reach/wk + waitlist joins.**

### The concrete free stack (recommend)

| Step | Auctus | Alt. Ego | Tool (free) |
|---|---|---|---|
| Capture (spine) | Screen-record real agent runs | Phone: hands + app screen-record | OBS / Game Bar / phone |
| Start frames | texture cutaways | keystone frames (done) | Pollinations / Cloudflare FLUX-schnell |
| Animate | short atmosphere only | LTX on the 38 existing frames (**run it**) | Colab-LTX (manual) |
| Compose | type + real footage | Remotion + LTX-as-video-layer (**build the swap**) | jarvis-reels |
| VO | — | Kenneth/friend or Kokoro-82M | Kokoro / ElevenLabs free |
| **Finish (wins it)** | grade + grain + sound | grade + grain + sound | **DaVinci Resolve free** (grade) + CapCut (captions/beat) |

---

## Connect to Alt. Ego
- **Funnel stage served:** top (cinematic reach) + the Stage-0 growth-loop artifact (acquisition).
- **Loop fed:** acquisition (content reach → waitlist). Auctus side feeds a separate SLG loop (content → personal-profile trust → audit booked).
- **Metric it should move:** Alt. Ego content reach/wk (ramp target ~1k/wk by mid-July, ~10k by end-Aug per `state.md`) and waitlist joins. The binding constraint on that metric right now is **not** generation capacity — it's the unconfirmed IG handle + unapproved format. Fix those two and the pipeline that exists can feed the number.

## Where I'm uncertain
- **IG handle + approved format** are the real blockers, not tooling. Everything below the waterline is built; the account and Kenneth's format sign-off gate all of it. Confirm the handle and the `ig-format-spec.md` standards graduate from "competitor-decode estimate" to "audited."
- **Whether the Colab-LTX output quality actually clears the bar** — it's never been run, so the "does LTX-on-a-T4 look cinematic enough" question is untested. First real test: animate the 5 existing keystone frames, grade them, and judge. If LTX smears even on gentle motion, the fallback is Remotion-type + real phone B-roll only (still ships, still free).
- **Lane B avatar vs faceless-real** — I recommend faceless-real, but the only way to settle it is the A/B the playbook already prescribes. My confidence is high that a cheesy avatar hurts Alt. Ego's premium positioning; it's lower on whether faceless-real UGC hits the *volume* the avatar path offers for hook-testing.
- **Piper/Kokoro install state** unconfirmed — VO scripts are ready but the voice engine may not be installed on-box.

Brief landed at JARVIS/wiki/raw/agents/ferrari/2026-07-13-video-authenticity-build-status.md — ready to /ingest when you want it processed.
