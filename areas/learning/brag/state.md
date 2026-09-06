# brag learning layer — state

**Opened:** 2026-09-05
**Subject:** [`latent-spaces/brag`](https://github.com/latent-spaces/brag) — a Claude Code skill
that turns a project repo into a ~20-second shareable launch video with one command.
**Why:** it is the closest working public reference to what `jarvis-reels/` does, it is popular
(~1.1k stars, 97 forks), and it independently solved several problems the reel factory has.

---

## Verdict, up front

**Do not adopt `/brag` for Alt. Ego's launch video. Do port about four of its mechanics into
`jarvis-reels/` — one of which shipped the same day this decode landed.**

Cost is not the reason. The reason is register, and the register is load-bearing, not cosmetic.

---

## What it actually is

Not a renderer. It is a **planning-and-handoff prompt layer** whose render backend is
[HyperFrames](https://github.com/heygen-com/hyperframes) — which describes itself, verbatim, as:

> "HyperFrames is inspired by Remotion. Both tools render video with headless Chrome and FFmpeg.
> The main difference is the authoring model: Remotion's bet is React components; HyperFrames'
> bet is plain HTML."

`jarvis-reels/` already owns that half, on Remotion. Adopting `brag` would mean swapping one
headless-Chrome-plus-FFmpeg renderer for another to get the story layer above it. **The story
layer is the only thing on offer, and it is written for joke repos.**

The pipeline, four gated steps:
`9-question inspection rubric → brag-plan.md → composition-brief.md → composition/ → brag.mp4
+ brag.jpg (baked back into frame 0) + share-copy.txt`.

---

## Why not for Alt. Ego

- **The audience is stated in the repo's own `PRODUCT.md`:** "People building things with AI
  coding agents… who want a faster, more fun way to share what they made." Brand personality,
  verbatim: **"confident, playful, ridiculous."**
- **Five of its seven tones are comedy registers** (`default`/playful, `yc-parody`, `chaotic`,
  `deadpan`, `app-store`/B2B-parody). Only `polished` and `cinematic` play straight, and
  `cinematic`'s own example copy is *"For too long, fish were told to stay underwater."*
- **All five benchmark examples are jokes:** Horse Tinder, Fish Flight School, Taxi for Taxis,
  Psychologists for Chatbots, Bicycles for Snakes.
- **A creative law bakes the assumption in:** *"Funny earns its place. Humor should come from the
  project's absurdity."* Alt. Ego is not absurd. Strip the absurdity and what remains is a
  20-second corporate-upbeat cut over CC0 game-UI sound effects.

And four assumptions about the subject that do not hold here:

1. **The story is in the repo.** Its entire extraction surface is `index.html`, `styles.css`,
   `README.md`, `package.json`, route files. Alt. Ego's story is the *reveal* — the portrait, the
   line, the type — generated at runtime from user input, sitting in no component file.
2. **UI is recreated in HTML, never captured.** Its headline claim is "no live URL or screenshots
   needed." Fine for Horse Tinder. For a product whose value *is* the rendered artifact, an HTML
   re-creation is strictly worse than a real capture — and `jarvis-reels/` already supports
   per-scene video clips, so capture is the cheaper path.
3. **The "working app" is storyboardable as a static flow** (`entry → key action → result`).
   Alt. Ego's result is personal and generated. You cannot storyboard it; you have to record one.
4. **Landscape-first.** `--format` defaults to `landscape`; vertical is a flag. Alt. Ego is
   9:16-native. Not fatal — 9:16 is supported — but the tone presets and scene counts were tuned
   on landscape.

Two adoption frictions on top: Step 3 delegates to **five HyperFrames domain skills that are not
in the brag repo and not listed in its Requirements** (separate `npx skills add` install); and
brag's maintainers describe their own dependency as drifting *"near-daily"*, with **zero releases
and zero git tags** to pin against.

---

## What shipped from this decode, same day

**#1 on the port list — the cover/poster frame — is built and running.** `bin/reels/cover.py`.

Two independent sources converged on it:

- brag, on *why* frame 0: *"Slack, Twitter/X, and Discord regenerate thumbnails server-side and
  ignore embedded cover-art metadata, so the only reliable way to control the idle image
  everywhere is to make frame 0 be the poster."*
- Alt. Ego's own `ig-format-spec.md` → Grid architecture, written **2026-08-06**: *"The hook card
  doubles as each Reel's custom cover. This is the whole trick and it costs nothing."*

Alt. Ego's spec had asked for it for a month. Nothing had ever produced a cover — no `.jpg`
existed anywhere under `areas/reels/queue`. Reading a stranger's repo is what surfaced a rule the
repo's own spec already contained. See `areas/learning/brand-reels/state.md`.

---

## Port list — ranked, with status

Against `jarvis-reels/` as it stands: per-scene video clips, hard cuts, per-scene scrim opacity,
karaoke word-sweep, image backgrounds, and a brand audio bed with a transition whoosh.

| # | Mechanic | Status |
|---|---|---|
| 1 | **Poster/cover frame**, extracted settled and optionally baked as frame 0 | **SHIPPED** `bin/reels/cover.py` |
| 2 | **Reading-time floor as a hard gate**: ~0.8s settled for a 1–3 word line; ~0.3s/word with a ~1.2s minimum for a sentence; entrances stay 0.3–0.6s | **PARTLY HELD** — `readableSeconds()` does this per scene, and 2026-09-05 extended it to the outro. brag's contribution is the *entrance/settle split*, which is not modelled |
| 3 | **The sequential-text-on-a-beat anti-rule**: *"if the sequential items are text the viewer reads… and the beats are close (under ~0.6s apart at fast tempos), do not reveal a new line on every beat"* | **NOT PORTED** — bites the moment beat-sync is added |
| 4 | **Music-cue JSON schema** + its MIT `analyze_music_cues.py`: `{duration, tempo, beats[{time,intensity}], strongCues[]}`, intensity `0.45*onset + 0.25*local_contrast + 0.20*rms + 0.10*bass`, 98th-percentile normalization | **NOT PORTED** — plain JSON, no HyperFrames coupling, Remotion can consume directly |
| 5 | **Beat-lock tolerances and budget**: ±0.15s major reveals, ±0.10s small entrances, **1–3 strong-cue locks per 15–25s** | **NOT PORTED** — the budget is what stops beat-sync becoming a metronome |
| 6 | **SFX selection metadata model**: `brightness`, `highFrequencyRisk`, `brightBurden`, `envelopeShape`, `transient.sharpness` — how an agent picks a sound without ears | **NOT PORTED** |
| 7 | **Mix + track policy**: music 0.30–0.40 (0.12–0.22 restrained, never >0.5), SFX 0.55–0.85, VO ducks music to 0.12–0.15; music on a low track index, SFX ascending, never sharing an index between overlapping audio | **NOT PORTED** — `AudioBed` is a single fixed bed today |
| 8 | **SFX fires at animation START**, 0.0–0.1s before first visible frame, not at settle | **NOT PORTED** |
| 9 | **Two shot-spec fields**: `Sequential/interaction` and `Audio-coupled idea` — what turns a slideshow into a demo | **NOT PORTED** — a schema addition |
| 10 | **Tone → (scene count, transition, transition duration)** lookup table | **NOT PORTED** — deterministic, Class C, no model call |
| 11 | **`check` as a hard pre-render gate**, WCAG contrast as *errors* with a suggested compliant colour | **NOT PORTED** — and contrast is exactly what `scrim` exists to manage, with nothing asserting it |

**Do NOT port:** the HyperFrames `data-*` clip contract (Remotion's `<Sequence>` covers it); any
`npx hyperframes` command; the delegation architecture itself (it exists because brag owns no
renderer — we do); audio-reactive visuals (brag ships no code, only the taste note *"avoid
waveform displays, equalizer bars, musical notes"*); its TTS path; and its bundled music — five
corporate-upbeat tracks from one series, wrong register, and the repo itself flags a licence gap:
*"Before publishing or redistributing the skill, verify and document the exact music license terms."*

---

## The one idea worth stealing beyond the mechanics

brag's angle heuristic, question 9 of its inspection rubric, verbatim:

> *"What's the user flow worth showing? The 2–3 beats a real user goes through: entry → key action
> → result. **Not the landing page's section list — the working app.**"*

and its binding rule:

> *"Good: 'Upload screen — cursor drops a video file. Filename appears. Progress bar fills 0→100%
> in 1.2s.' Avoid: 'Three stat cards: 10x faster / 0 cuts / 3 clips' — that's the landing page's
> social-proof row, not the product."*
>
> *"Never fill scenes with abstract patterns, color washes, or generic motion graphics that could
> belong to any video."*

Measured against the Alt. Ego corpus, that last line is a direct hit: **0/41 reels contain a video
clip, and 18/41 name none of the three worlds.** The corpus is text cards over generated abstract
stills — precisely the thing brag bans. This is the same conclusion `areas/learning/video-craft/`
reached on 2026-08-25 from a completely different direction ("the next unit of work is one OBS
take, not code"). Two independent analyses, one answer: **record the product.**

---

## Verified vs unverified

**Verified** (first-party, cited in `decode.md`): the pipeline and its gates; the shot schema;
the tone table; timing rules; the music-cue JSON schema; SFX metadata; mix policy; the angle
rubric; the poster-bake ffmpeg command and its rationale; that brag's own path is **local render
with no API key** (HyperFrames is Apache-2.0, "no per-render fees"); that HyperFrames' *cloud*
API supports 9:16 and requires `x-api-key`.

**Could NOT verify — do not quote these as fact:**
- **Cost per render on HyperFrames cloud.** Third-party reviews claim ~$0.10/min at 1080p30 up to
  ~$0.30/min at 4K60 with a $5 minimum top-up. **No first-party page confirmed it** — the
  official pricing doc 404s and the HeyGen API pricing article does not mention HyperFrames.
  Irrelevant to adoption anyway, since brag never calls the cloud path.
- **Rate limits.** Not stated anywhere found.
- **Local render resolution/aspect ceiling.** The 1080p/4K and 16:9/9:16/1:1 enumeration is the
  *cloud* parameter set. Local size comes from `data-width`/`data-height`; no explicit local
  limit was found.

---

## Files

| File | What it holds |
|---|---|
| `decode.md` | The full mechanical decode: pipeline, shot schema, timing, cuts, music, SFX, angle heuristics, with source URLs |

## Open

- Items 3–11 above are unported. **4–8 only matter once an audio layer beyond the fixed bed
  exists**, which is not a scheduled piece of work.
- Item 11 (contrast as a hard pre-render gate) is the cheapest unported one and has no audio
  dependency.
- brag is **19 days stale** as of this decode (created 2026-06-16, last push 2026-08-17) against a
  dependency its maintainers say releases near-daily. If this layer is revisited, re-fetch rather
  than trusting `decode.md`.
