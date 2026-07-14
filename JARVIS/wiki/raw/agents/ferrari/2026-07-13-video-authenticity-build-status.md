---
agent: ferrari
query: Status readout on content-creation build for both businesses + free-first approach to generating video that doesn't look AI-generated (Auctus cinematic + Alt. Ego UGC)
date: 2026-07-13
mode: create
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Content build status (Auctus + Alt. Ego) + anti-AI-look video pipeline
top_finding: The anti-AI-look playbook is now evidence-backed, not asserted — the whole market (Arcads, HeyGen, faceless self-dev, the LTX docs, the grain-tuning consensus) converges on ONE rule set: cap generated motion at ~2–3s of slow drift, never show a generated face, and win it in a 2–3% grain + diegetic-audio + broken-metronome finish. Internally, the reel factory ships typographic MP4s today (58/64 rendered) but LTX has still never been run once, so Alt. Ego owns zero seconds of real motion footage — the fastest win is wiring the 37 existing frames through LTX behind the type.
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: [instagram, tiktok, youtube_shorts, x, reddit]
  fully_blocked: []
  notes: "All 5 native surfaces walled (TikTok returned nav chrome only; Reddit hard-refused). Recovered every external claim via search snippets (Arcads IG follower count, Cluely X view count), case-study journalism (SF Standard on Cluely, Arcads/HeyGen/Synthesia review sites), and official model docs (LTX blog on clip length + warble). No follower count or caption is claimed from a native fetch — all tagged to the actual recovering source."
---

# Video Authenticity — Build Status + Anti-AI-Look Pipeline (Both Businesses)

## TL;DR
The Remotion reel factory is real and working — 58 of 64 queued reels are rendered 1080×1920 MP4s, on-box and free [internal repo state] — but it produces **typographic motion-graphics** (text over a still), not footage, so "video-primary" is currently shipping text animation. The cinematic-motion path (Pollinations frames → Colab-LTX animate) is fully built but **never executed once**: 37 start-frames on disk, zero MP4s in `areas/alt-ego/reels/` [internal repo state]. The live ingest across all 5 platforms (blocks named per-platform below) confirms the fix isn't "better AI video" — it's the exact convergent rule set the whole market runs: **cap generated motion at ~2–3s of slow drift, stay faceless, and win it in a 2–3% grain + diegetic-sound + broken-metronome finish** [desightstudio case study; LTX blog; Arcads reviews].

## Reference list (refreshed this run)
- **Still on:** Cluely (face-forward founder talking-head, ragebait; launch video 13M views on X — [SF Standard case study 2025-07]), Cal AI, Granola (founder-utility framing — [analyticsvidhya 2026]), Cursor, Perplexity, Vercel, Linear, Raycast, Lovable, Friend, Limitless.
- **Added this run:**
  - **Arcads** (`@arcads.ai`, ~2,247 IG followers — [WebSearch snippet 2026-07-14]) — the AI-UGC ad-factory benchmark; 300+ avatars, "most viewers can't distinguish from real UGC" but uncanny at extreme close-up / longer clips / fast speech — [ezugc + filmora Arcads reviews 2026].
  - **HeyGen / Synthesia** (avatar tells reference, *negative*) — lip-sync desyncs at 180+ wpm on plosives; uncanny valley "not eliminated" in emotional/dialogue scenes — [vidico + ventureharbour reviews 2026].
  - **Faceless cinematic self-dev lane** (unbranded creator cohort) — "half the breakout accounts in the last 12 months never show a face"; format = quote/story + cinematic bg + intense VO; dark imagery + eerie music + whispered narration — [flowshorts + trendinfluencer 2026]. This is Alt. Ego's exact competitive set.
- **Dropped:** Notion, Arc, Tana, AirChat — no breakout short-form *video* in 90 days; not relevant to a video-authenticity decision.

---

## Live ingest — this run

**Ground truth held:** all five native surfaces are walled. I attempted native fetches and routed every recovered claim to a nameable secondary source. No follower count or caption below is claimed from a native platform fetch.

- **Instagram** — native `instagram.com` walled (login gate). *Recovered via search snippet:* Arcads `@arcads.ai` ≈ **2,247 followers** [WebSearch snippet 2026-07-14] — notably tiny for a company selling AI-UGC at scale; the tell is that their own brand account isn't where the volume lives (their output ships *as clients' ads*, not on their handle). Big design signal from the IG/Reels trend decode: 2026 is a **move away from "AI-slick" toward texture, grain, and imperfection** — "handmade and human" is the winning aesthetic [dreamingfish 2026]. Captions/comments not observable without clippings.
- **TikTok** — native WebFetch on `tiktok.com/@arcads.ai` returned **navigation chrome only** ("TikTok – Make Your Day"), zero profile data. Confirmed block. *Recovered via case study:* Arcads' TikTok-style output = talking-head UGC, lip-synced from a pasted script, ~2 min to generate; "quality varies — some pass at first glance, many lean uncanny with stiff expressions and unnatural lip-sync" [filmora + pixelpanda Arcads reviews 2026]. Cadence/engagement not observable — TikTok FYP data is gated; do not trust any number I can't tag.
- **YouTube Shorts** — Cluely's channel (`@trycluely`) surfaced in search but not directly fetchable for retention data [WebSearch]. *Recovered via case study:* Cluely's short-form is **founder-on-camera talking-head**, deliberately "fratty," ragebait-led — co-founder Roy Lee: "nerdy engineers tend not to be willing to put their face behind a camera," and that's the edge [SF Standard 2025-07]. Read for Alt. Ego: the breakout AI-product accounts win on a *real face*, which we've ruled out — so our authenticity has to come from the finish and the artifact, not a founder-face hook.
- **X** — native `x.com` walled; mirrors historically 503/blocked (unchanged from prior runs). *Recovered via case study:* Cluely's blind-date launch video hit **13M+ views on X** [SF Standard case study]. Text/thread-level decode not observable without clippings.
- **Reddit** — native WebFetch on `r/aivideo` **hard-refused** ("Claude Code is unable to fetch from www.reddit.com"); `r/StableDiffusion` LTX-settings search returned no indexed thread. Confirmed block on both. *Recovered the community consensus via the technique case-studies and official model docs the threads cite:* grain at **2–3%** (above 5% reads as a deliberate retro filter — just as suspicious as none) [desightstudio + invideo case studies]; **0.3–0.8px Gaussian** blur to kill residual AI edge-crispness [vexub/therankmasters snippet]; and the LTX docs themselves on clip length + warble (below).

**Net:** 0 successful native fetches, 5/5 recovered via workaround. Every number carries its recovering source. This is the honest lineage the prior run was missing.

---

## DELIVERABLE 1 — Status readout

### Auctus (cinematic lane)

**Wired and working [internal repo state]:**
- **Remotion reel factory (`jarvis-reels/`)** renders Auctus reels headless, free, no GPU. Fraunces serif wordmark, three templates (`points` / `stat` / `quote`), ffmpeg ambient bed, Pollinations stills baked behind cards with a Ken-Burns push. Verified MP4s: `out/baseline-auctus.mp4`, `out/v2-auctus-points.mp4`, `out/v2-auctus-stat.mp4`.
- **~36 Auctus reels queued**, most `status: rendered` (of 64 total queue dirs, 58 are rendered) — spec + MP4 + status.json each.
- **Cockpit review pane** (`jarvis-ui/.../reels`, `ReelsClient.tsx`) exists for watch → approve / feedback.

**Half-built / gap:** factory output is **typographic, not footage**. For Auctus this matters less — the playbook's primary pillar is **real screen-record** (real footage by definition), but that footage pipeline is **specced, not built**: no OBS → cutdown workflow wired, and no queued Auctus reel is actual screen-record. Every queued Auctus reel is text-on-still.

**Correctly parked:** Auctus content is secondary to outbound (north-star = qualified calls/wk). The binding constraint is the outbound send-approval queue, not video. Auctus video is "good enough and parked," not "broken."

### Alt. Ego (UGC / cinematic lane)

**Wired and working [internal repo state]:**
- **Remotion factory** renders Alt. Ego reels (Space Grotesk). ~28 altego reels queued + mostly rendered (e.g. "Your identity is computed. Not guessed.", `status: rendered`, verified in `status.json`). `out/v2-altego-points.mp4`, `out/v2-altego-quote.mp4` exist.
- **Keystone cinematic batch, frames done:** `gen_frames.py` produced **37 Pollinations FLUX start-frames** (5 reels × 7–8 cards, `areas/alt-ego/reels/frames/*.jpg`, incl. the `*REVEAL` cards) — dark, faceless, premium, on disk.
- **Full VO scripts** (`vo/voscript.md`, 5 reels, cold/flat direction) + `run_piper.sh`.
- **Colab-LTX notebook + per-card animate prompts** (`colab/altego_keystone_ltx_colab.ipynb`, `ltx-prompts.md`) — gentle-motion prompts (slow push, drift, particles; no hard camera moves).
- **IG format spec locked** (`ig-format-spec.md`, 2026-07-08): instant hook (no animated-in text), caption template, save-bait CTA, hashtag rules, explicit rejects (no gaming/D&D register, no talking-head).

**Half-built / gap [internal repo state]:**
- **The cinematic video was never made.** `find areas/alt-ego/reels -name "*.mp4"` returns **nothing**. The LTX animate step — the whole "video-primary" directive — sits at ~90% built, **0% run**. Manual Colab step nobody has pushed.
- **Two video tiers not combined.** The factory composites **static** Pollinations stills behind text (`ImageLayer` uses Remotion `<Img>`). It does NOT ingest LTX *clips*. The cinematic motion LTX would produce can't flow into the working factory — two disconnected pipelines.
- **Piper VO** scripts ready, binary install unconfirmed; Kokoro-82M (documented upgrade) not wired.

**Blocked [internal repo state]:**
- **Lane B (makeugc.ai avatar UGC) — never wired.** Needs Ultron audit + ~$1/video. No avatar content exists.
- **`reel-nightly.ps1` (`bin/agents/`) GATED OFF** pending Ultron audit; not live-tested end-to-end. Nightly loop not autonomous.
- **Live IG handle unconfirmed** (open since 2026-06-24). Kenneth rejected current formatting Jul 3 ("must change before posting"). The format audit can't run until the handle is confirmed. **This is the actual Alt. Ego bottleneck** — not generation capacity, but a confirmed account + approved format.

**Honest one-liner:** You can *make* a clean typographic reel today for both brands. Neither brand owns a single second of **cinematic AI footage** or **UGC** — the two formats that read as "real video." That's the gap Deliverable 2 closes, now backed by the ingest.

---

## DELIVERABLE 2 — Video that doesn't read as AI-generated

**The reframe (iceberg-below), now evidence-backed:** you do not beat the AI-look by generating better AI video on a free stack. The live ingest confirms every serious operator converges on the same three moves, in this priority: **(1) minimize generated motion, (2) stay faceless / anchor in real footage, (3) win it in the finishing layer** (grain, sound, cut rhythm) that AI skips. The market has literally swung *toward* "texture, grain and imperfection… handmade and human" and *away* from AI-slick [dreamingfish 2026] — which means the finish is now the aesthetic, not a hack.

### The "AI look" failure modes — each with a real observed example + source

| Tell | Why it screams AI | Real example (tagged) | Free defeat |
|---|---|---|---|
| **Warping / morphing** | Free img2vid loses coherence past short durations; warble comes from missing temporal constraints, worse on longer clips + fast motion + poor first-frame alignment | LTX's own docs: warble/AI-pattern artifacts "appear more frequently in longer clips, complex motion, and image-to-video with poor first-frame alignment" [LTX blog]. Arcads sidesteps by keeping UGC clips short and static [Arcads reviews]. | **Cap clips at 2–3s; slow push / drift / particles only.** LTX prompts already do this — hold the line. Use LTX **Distilled for iteration, Dev for final** render (multi-stage sampling = better temporal coherence) [LTX blog]. |
| **Uncanny faces & hands** (#1 tell) | Models can't sustain human anatomy or emotional micro-expression | HeyGen/Synthesia (the *best* paid avatars) still "trigger artificiality detection… especially in dialogue-heavy or emotionally driven scenes"; desync at 180+ wpm on plosives [vidico + ventureharbour 2026]. Arcads: "robotic micro-expressions, flat emotional delivery," uncanny at extreme close-up [ezugc + filmora]. | **Stay faceless — never show a generated face in close-up, ever.** This is already the brand rule; the ingest proves it's a structural moat, not a limitation. |
| **The uniform "hero push"** | Real cameras don't move identically every shot; diffusion *defaults* to slow smooth motion because it's easier to keep coherent | "Diffusion models favor slow, smooth motion… faster motion means more pixel change per frame → more artifacts, so the model defaults to slow" [LTX blog] — i.e. every free clip drifts the same way unless you break it. | Vary it: some drift, some near-still holds, some rack-focus; **add subtle handheld shake** to static clips in CapCut/Resolve. |
| **Plastic / too-clean image** | No sensor noise, no lens character | The single most-cited fix across every technique source: **2–3% grain**; above 5% "looks like a deliberately applied retro filter — just as suspicious as no grain" [desightstudio + invideo case studies]. Plus **0.3–0.8px Gaussian blur** to knock down AI edge-crispness on hair/edges [vexub/therankmasters snippet]. | **35mm grain at 2–3% + 0.3–0.8px softening + subtle halation.** Single biggest authenticity lever. Free in DaVinci Resolve or CapCut. |
| **Flat, evenly-lit frames** | No real light physics | The keystone frames already prompt "single hard spotlight / shaft of cold light" [internal repo state] — correct instinct. | Grade to **deepen** shadows, don't lift them; keep the single-source falloff. |
| **Silence / generic loop audio** | Real video has diegetic sound + room tone | Technique consensus: layer a voiceover at **−12 dB** over ambient at **−24 dB** (a 12 dB gap); silence is itself an AI tell [desightstudio]. | **Room-tone bed + 1–2 diegetic hits** (phone buzz, barbell clink) + real music. Mix to the −12/−24 gap. |
| **Metronome pacing** (uniform ~2.6s/card) | Human editors vary cut length + use J-cuts; edit rhythm should match voice pacing | Technique sources: "align visual duration to voice pacing," rhythm-matched editing over fixed cuts [vexub]. | **Break the Remotion metronome** — vary card durations, cut on the audio beat, let audio lead (J-cut). |
| **Too-crisp digital cleanliness** | Platform-native video is compressed; pristine 4K reads as rendered | The "Telegram trick": export 1080p/30fps H.264 **medium** bitrate, run it through a compression pass so it looks platform-native [desightstudio]. | Export 1080p/30fps medium bitrate; don't over-master. |

### Lane A — Auctus cinematic (recommend: sidestep AI video entirely)

**Do NOT fight the AI-video battle on Auctus. Lead with real footage; the content IS the proof.** The ingest reinforces this — even the best paid avatars tell in "emotionally driven scenes" [vidico], and a skeptical broker-owner is exactly the viewer who pattern-matches AI-slop. Real screen-record of a working agent pipeline is both more authentic AND more persuasive.

1. **Spine = real screen-record.** OBS Studio (free) → capture the actual intake→triage→follow-up→report automation running. Real footage, zero AI-video tells.
2. **B-roll = real phone footage.** Desk, monitors, hands on keyboard, morning light — vertical phone. Faceless-compatible.
3. **AI only for texture cutaways** — a 2s abstract dark-data-flow between real segments, where there's no reference object to warp (the exact case LTX handles cleanly per the docs [LTX blog]). Pollinations still → Colab-LTX slow push, capped ~2–3s.
4. **Finish (where it's won):** DaVinci Resolve free — film-LUT grade + 2–3% grain + halation + 0.5px softening; or CapCut for speed + karaoke captions. Real music + diegetic UI sounds, mixed −12/−24. Flash the real ROI number (21× speed-to-lead, "$55/slow-lead").

**Free stack:** OBS + phone (capture) → Pollinations/Cloudflare (texture frames) → Colab-LTX (short atmosphere, optional) → DaVinci Resolve free (grade/grain) or CapCut (fast). No paid tool.

### Lane B — Alt. Ego UGC (recommend: faceless real-hands UGC, skip the avatar)

**The avatar risk is now confirmed by evidence, not vibes.** The Alt. Ego ICP is self-dev-native and allergic to guru-cringe. The ingest shows even top-tier avatars (HeyGen/Synthesia) "still trigger artificiality detection in dialogue-heavy or emotionally driven scenes" [vidico + ventureharbour 2026] — and identity/higher-self content is *nothing but* emotionally driven scenes. A makeugc.ai avatar reading a transformation script is walking straight into the one failure mode the whole market can't fix. It will nick the premium positioning.

**Recommend: replace the AI avatar with faceless real-hands UGC + real voiceover.** More authentic, fits the faceless rule, nearly free — and it's the exact format the breakout faceless-self-dev cohort runs ("quote/story + cinematic bg + intense VO; dark imagery + whispered narration" [flowshorts + trendinfluencer 2026]).
1. **Real phone footage:** hands using the Alt. Ego web app, the screen, a dark desk, real light. No face → no uncanny valley → passes because it *is* real.
2. **Real screen-record** of the product (the reveal, the archetype, the Brotherhood feed/score) — the demo IS the proof.
3. **Real voiceover:** Kenneth/friend reading `voscript.md` (cold/flat), or Kokoro-82M free. Human emotional delivery beats any avatar — the exact axis avatars fail on.
4. **Cut fast, grade + 2–3% grain** in CapCut. No AI face on screen at any point.

**If you still want the avatar** (only for cheap paid-ad hook-testing, never organic): keep it <15s, **intercut away from the face** to screen-record during the VO so it's never on screen long enough to fall into the valley [mirrors the Arcads "short + cut away" tell-avoidance], and A/B against faceless-real. My recommend is still skip it.

**The cinematic organic feed (top-of-funnel):** keep the Remotion typographic reels — clean motion-graphics read as *designed*, not "AI video," which is a strength. **The single highest-leverage build:** wire the LTX clips as the video layer behind the text. `ImageLayer` (`shared.tsx`) currently uses Remotion `<Img>` on a static still. Swap to `<OffthreadVideo>` fed the LTX MP4, and the working factory instantly produces **cinematic motion behind the type** — the difference between "text on a photo" and "produced video," from the 37-frame batch that already exists on disk [internal repo state].

### The concrete free stack (recommend)

| Step | Auctus | Alt. Ego | Tool (free) |
|---|---|---|---|
| Capture (spine) | Screen-record real agent runs | Phone: hands + app screen-record | OBS / Game Bar / phone |
| Start frames | texture cutaways | keystone frames (37 done) | Pollinations / Cloudflare FLUX-schnell |
| Animate | short atmosphere only, ≤2–3s | LTX on the 37 frames (**run it — Distilled to test, Dev for final**) | Colab-LTX (manual) |
| Compose | type + real footage | Remotion + LTX-as-video-layer (**build the `<OffthreadVideo>` swap**) | jarvis-reels |
| VO | — | Kenneth/friend or Kokoro-82M, mixed −12 dB | Kokoro / ElevenLabs free |
| **Finish (wins it)** | 2–3% grain + 0.5px soften + −12/−24 sound | same | **DaVinci Resolve free** + CapCut |

---

## Connect to Alt. Ego
- **Funnel stage served:** top (cinematic reach) + the Stage-0 growth-loop artifact (acquisition).
- **Loop fed:** acquisition (content reach → waitlist). Auctus side feeds a separate SLG loop (content → personal-profile trust → audit booked).
- **Metric it should move:** Alt. Ego content reach/wk (ramp ~1k/wk by mid-July, ~10k by end-Aug per `state.md`) + waitlist joins. Binding constraint is **not** generation capacity — it's the unconfirmed IG handle + unapproved format. Fix those two and the existing pipeline feeds the number.

## Where I'm uncertain
- **IG handle + approved format** are the real blockers, not tooling — everything below the waterline is built; the account + Kenneth's sign-off gate all of it. The `ig-format-spec.md` standards are still competitor-decode estimates until the live account audit runs (still blocked on the handle).
- **Whether Colab-LTX output actually clears the bar** — never run, so untested. The ingest de-risks it (the 2–3s slow-drift constraint is exactly what LTX handles cleanly per its own docs [LTX blog]), but the first real test is animating the 5 keystone frames, grading them, and judging. If it smears even on gentle motion, fallback is Remotion-type + real phone B-roll (still ships, still free).
- **Avatar vs faceless-real** — recommend faceless-real; confidence is now *high* it beats the avatar on this ICP given the confirmed "emotional-scene" avatar failure [vidico], lower on whether faceless-real hits the *volume* the avatar offers for paid hook-testing. Settle with the A/B the playbook prescribes.
- **Piper/Kokoro install state** unconfirmed on-box.
- **Platform-level engagement decode** (cadence, save/share ratios, comment ops) is unobservable without clippings — all five native surfaces are walled. For deeper decode of Arcads' actual TikTok output or Cluely's Shorts retention, clip the profile pages into `queue/clippings/` via the Web Clipper and re-run.

Brief landed at JARVIS/wiki/raw/agents/ferrari/2026-07-13-video-authenticity-build-status.md — ready to /ingest when you want it processed.
