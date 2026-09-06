# brag — mechanical decode

**Decoded:** 2026-09-05 against `latent-spaces/brag` @ main (created 2026-06-16, last push
2026-08-17, v0.2.2 in `.claude-plugin/plugin.json`, zero releases and zero git tags).

Verdict and port list: `state.md`. This file is the mechanism, with sources.

> **Staleness warning.** brag's maintainers, in their own commit message
> *"Generalize hyperframes references for forward-compatibility"*: **"HyperFrames releases
> near-daily and its internals drift (file moves, renames, mechanic changes)."** Re-fetch before
> relying on any specific path below.

---

## 1. The pipeline

Four gated steps. Source: [`skills/brag/SKILL.md`](https://github.com/latent-spaces/brag/blob/main/skills/brag/SKILL.md).

**Step 0 — invocation dispatch.** Flags parsed *before* reading anything: `--tone`, `--format`
(`landscape` | `vertical` | `square`, default landscape), `--duration`, `--no-music`, `--no-sfx`,
`--title`, `--voice`. Output to `brag-output/`, or `brag-output-YYYY-MM-DD-HHmmss/` if taken.

**Step 1 — inspect.** Reads in priority order: `index.html` → `styles.css` → `README.md` →
`package.json` → route/component files → `public/`/`assets/`. Extracts **exact** colour values
from `:root` custom properties, and font families. Gate: *"You can answer all 9 questions in the
brag planning rubric."* ([step-1-inspect.md](https://github.com/latent-spaces/brag/blob/main/skills/brag/references/step-1-inspect.md))

**Step 2 — `brag-plan.md`.** The storyboard and creative contract. Gate: *"scene durations sum to
15–25 seconds. Count them."*

**Step 3 — `composition-brief.md` → `composition/`.** Delegates implementation to five separately
installed HyperFrames domain skills. Ownership split, verbatim:

> *"`/brag` owns the product angle, source material, storyboard, tone, format, audio selection,
> music cue guidance, and delivery expectations. Hyperframes owns the concrete composition
> structure, exact animation timing, animation mechanics, runtime choices, linting rules, and
> render workflow."*

Gate: `npx hyperframes check` passes with zero errors.

**Step 4 — deliver.** `check` → optional `snapshot` → `preview` (user approval) →
`render --quality high` → ffmpeg-extract the best *settled* frame to `brag.jpg` → **overlay that
jpg as frame 0 of the mp4** → write `share-copy.txt`.
([step-4-deliver.md](https://github.com/latent-spaces/brag/blob/main/skills/brag/references/step-4-deliver.md))

---

## 2. The shot schema — verbatim

From [step-2-plan.md](https://github.com/latent-spaces/brag/blob/main/skills/brag/references/step-2-plan.md):

```markdown
### Scene 1 — [name] — [duration]s
[What's on screen. What text appears. What product material must be referenced.]
Sequential/interaction: [yes — describe what appears one by one or what interaction is
  simulated, e.g. "3 stat cards arrive one by one" or "cursor clicks the match button"; or none]
Audio intent: [what the sound should do emotionally]
Audio-coupled idea: [typed text, beat-aligned reveal, counter ticks, card-by-card sequence,
  simulated tap/swipe/type — or none]
Music: [mood, or "none" only if disabled / missing / intentionally silent]
Transition mood: [clean / hard / dramatic / soft / chaotic] → Scene 2
```

Seven fields. **No camera, no easing, no motion curve, no per-shot colour grade** — motion is
deliberately excluded (*"Avoid: 'Use a GSAP timeline with this selector and this easing.'"*).

Grade is set **once for the whole video** and lifted from the source project, never invented:

```markdown
## Visual identity (from the project)
- Background: [exact color value]
- Accent: [exact color value]
- Text: [exact color value]
- Display font: [name]
- Body font: [name]
- Strongest visual element: [what from the site to reference]
```

---

## 3. Timing

**Total:** *"Scene durations must sum to 15-25 seconds. Count them."*

| Tone | Scenes | Pacing |
|---|---|---|
| `default` | 4–5 | Comfortable. Room for each moment to breathe. |
| `polished` | 3–4 | Fewer scenes, longer holds. |
| `yc-parody` | 4–5 | Structured. |
| `chaotic` | 6–8 | Rapid. Some scenes under 2 seconds. |
| `deadpan` | 3–4 | Long holds. Big empty space. One word at a time. |
| `cinematic` | 4–5 | Wide shots. Big type. Dramatic reveals. |
| `app-store` | 4–6 | Feature cards. Clean reveals. |

**The reading-time floor — the best single mechanic in the repo**, verbatim:

> *"High pace comes from fast motion, fast transitions, and tight cuts — NOT from pulling text off
> screen before it can be read. Every text element a viewer must read needs enough fully-visible,
> settled time (entered, not yet exiting) to actually read it:*
> - *Short label or 1-3 word line: about 0.8s settled.*
> - *Headline or full sentence: about 0.3s per word, minimum ~1.2s. The hook line gets the most.*
>
> *Plan that floor, then keep everything else fast: entrances and transitions stay snappy
> (0.3-0.6s)… A line can SLAM in fast and then HOLD — fast-in plus an adequate hold reads as
> punchy AND legible."*

The **settled/entrance split** is what `jarvis-reels/` does not model. `readableSeconds()` floors
the whole scene; brag floors the *settled* portion and budgets the entrance separately.

Two named failure modes: *"Too much text for the scene length. A 4s scene lands maybe 2-3 short
reads at the floor, not 6"*, and *"Sequential text snapped onto a fast beat… Beat-grid reveals can
land ~0.5s apart at 110+ BPM."*

---

## 4. Cuts

A tone-indexed vocabulary, not a per-shot parameter.

| Tone | Transitions | Duration ([tones.md](https://github.com/latent-spaces/brag/blob/main/skills/brag/references/tones.md)) |
|---|---|---|
| `default` | Crossfade, clean wipe | — |
| `polished` | Soft crossfade, slide | 0.6–0.8s |
| `yc-parody` | Hard cut, minimal | 0.2s |
| `chaotic` | Hard cut, flash, zoom | flash cut / zoom cut (scale 1.2→1.0) |
| `deadpan` | Slow crossfade, long hold | 0.8–1.0s |
| `cinematic` | Dramatic wipe, crossfade | — |
| `app-store` | Slide, smooth wipe | 0.35–0.45s |

---

## 5. Music — the cue JSON schema

Presets generated by an MIT-licensed, librosa-based `analyze_music_cues.py`. Schema head, verbatim
from a [bundled cue file](https://github.com/latent-spaces/brag/blob/main/skills/brag/assets/music/cues/happy-beats-business-moves-vol-10-by-ende-dot-app.music-cues.json):

```json
{
  "schemaVersion": 1,
  "source": { "filename": "...", "trackStem": "..." },
  "duration": 60.0,
  "tempo": 109.96,
  "analysis": { "sampleRate": 44100, "hopLength": 512, "windowStart": 0.0, "windowDuration": 25.0 },
  "scoring": {
    "intensityFormula": "0.45*onset_strength + 0.25*local_onset_contrast + 0.20*rms + 0.10*bass_energy",
    "features": ["onset_strength","local_onset_contrast","rms","bass_energy"],
    "normalization": "Per-track robust normalization to 0-1 using the 98th percentile, then clamped.",
    "strongCueMinimumIntensity": 0.45,
    "strongCueMaxCount": 64
  },
  "beats": [ { "time": 0.267, "intensity": 0.9011,
               "features": {"onsetStrength":1.0,"localOnsetContrast":1.0,"rms":0.6977,"bassEnergy":0.616} } ],
  "strongCues": [ ]
}
```

`strongCues` entries carry `time`, `intensity`, `kind` (`"strong_beat"` | `"onset_peak"`).

Beat-sync tolerances, verbatim ([audio.md](https://github.com/latent-spaces/brag/blob/main/skills/brag/references/audio.md)):

> - *"Use cue metadata to bias timing, not control it.*
> - *Major reveals may move toward strong cues within about `±0.15s`.*
> - *Smaller entrances may align to nearby beat points within about `±0.10s`.*
> - *Use 1-3 strong cue locks per 15-25s video.*
> - *Ignore cues when they harm copy readability, scene pacing, or the product story."*

Compositions annotate with `// beat-locked: 5.80s` and
`// beat-grid: stat 1 at 12.65s, stat 2 at 13.17s, stat 3 at 13.70s`.

---

## 6. Sound effects

[`sfx-analysis.md`](https://github.com/latent-spaces/brag/blob/main/skills/brag/assets/sfx/sfx-analysis.md)
scores every CC0 Kenney file on `brightness` (warm/balanced/bright), `highFrequencyRisk`,
`brightBurden`, `highActiveDuration`, `envelopeShape` (transient/textured/continuous),
`transient.sharpness`, `duration` — then emits picks by use case. Timing, verbatim:

> - *"Align SFX to the **start** of the animation, not the end*
> - *Entry pop: 0.0–0.1s before the element's first visible frame*
> - *Transition: at the transition start time*
> - *Success ding: at the moment the metric/stat is fully visible*
> - *For staggered elements: usually accent the first, final, or strongest beat"*

**Mix policy** (brag-owned, explicitly not delegated): *"Volume: 0.3-0.4 for normal music beds.
Use 0.12-0.22 for deadpan or very restrained parody. Never above 0.5. SFX at 0.55-0.85."*
Track allocation: *"Put the music bed on a low track and give each overlapping SFX its own
ascending track-index (e.g. music at 10, SFX from 11 up). Never share a track-index between
overlapping audio."* Voiceover ducks music to 0.12–0.15.

---

## 7. Colour and contrast

No per-shot grade model — the palette is extracted once in Step 1 and carried. The only
enforcement is at the `check` gate: **WCAG contrast failures "gate as errors, not warnings"**,
each returning a compliant `suggestedColor`, with no per-element escape hatch
(`check --no-contrast` is all-or-nothing).

---

## 8. How it picks the angle

**The 9-question rubric**, load-bearing entries verbatim:

> *2. What is the funniest or most impressive claim? The one line from the site that earns a reaction.*
> *3. What is the visual hook? The strongest CSS visual: a color palette moment, a UI element, a diagram, a card.*
> *5. What is the shortest satisfying video? Would 15 seconds work? 20?*
> *9. What's the user flow worth showing? The 2–3 beats a real user goes through: entry → key action → result. **Not the landing page's section list — the working app.***

Q9 is the actual heuristic, and Step 2 makes it binding:

> *"If Step 1 question 9 identified a real user flow, the **centerpiece scenes must show that flow**
> — not just landing-page recreations."*
>
> *Good: "Upload screen — cursor drops a video file. Filename appears. Progress bar fills 0→100% in 1.2s."*
> *Avoid: "Three stat cards: 10x faster / 0 cuts / 3 clips" — that's the landing page's social-proof row, not the product.*
>
> *"Stat cards, headline blocks, and the landing-page hero still have a place — but at most one of
> them, used as a frame around the flow, not as a substitute."*

**The preference ladder** for what goes on screen, in order:

> *1. **Recreate a working-app moment**… The product doing its thing beats the product describing its thing.*
> *2. **Recreate a UI element in HTML** — a hero card, swipe UI, progress meter, stat block.*
> *3. **Animate the core concept** — if the product is "taxis for taxis", animate two taxis where one is in the other.*
> *4. **Text-forward sequence** — if the product is copy-driven… let the copy be the visual.*
>
> *"Never fill scenes with abstract patterns, color washes, or generic motion graphics that could
> belong to any video."*

**Creative laws** (SKILL.md): Short (15–25s) · Readable · Specific · Show the thing (*"At least one
scene must display actual UI, copy, or a key visual"*) · *"No generic SaaS language. 'Streamline
your workflow' is banned"* · *"The hook is everything. The first 2 seconds determine whether
someone keeps watching. Plan the hook before anything else."*

Structure: `Hook (2-3s) → Reveal (2-4s) → 2-3 sharp highlights (5-12s) → Punchline/outro (2-4s)`.

---

## 9. The poster bake — ported

Rationale, verbatim: *"Slack, Twitter/X, and Discord regenerate thumbnails server-side and ignore
embedded cover-art metadata, so the only reliable way to control the idle image everywhere is to
make frame 0 be the poster."*

```bash
ffmpeg -y -i brag.mp4 -i brag.jpg \
  -filter_complex "[0:v][1:v]overlay=0:0:enable='eq(n,0)'[v]" \
  -map "[v]" -map 0:a? -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p \
  -c:a copy -movflags +faststart brag.poster.mp4 && mv brag.poster.mp4 brag.mp4
```

Ported as `bin/reels/cover.py --bake`. Pure ffmpeg, nothing HyperFrames-specific.

---

## 10. The render dependency

brag invokes only the **local** path — `npx hyperframes check | snapshot | preview | render`. It
never calls `cloud render`.

| Item | Verified |
|---|---|
| brag requirements | Node 22+, FFmpeg on PATH, `npx hyperframes` (`npx hyperframes doctor`), an Agent-Skills-capable agent |
| Key required for brag's path | **No.** HyperFrames: *"Open source: Apache 2.0 license, with no per-render fees or commercial-use thresholds"*; *"No API key or HeyGen account is required."* |
| Licences | HyperFrames Apache-2.0; brag MIT |
| Cloud render (opt-in, unused by brag) | needs `x-api-key`; 1080p default / 4K; fps 1–240; **16:9, 9:16, 1:1** |
| brag's own format flag | `--format landscape\|vertical\|square`, default landscape |

**Undocumented prerequisite — the real adoption cost.** Step 3 reads five HyperFrames domain
skills (`hyperframes-core`, `-animation`, `-creative`, `-keyframes`, `-cli`) that are **not in the
brag repo and not in its Requirements section**. They install separately
(`npx skills add heygen-com/hyperframes`, "Core Skills"). Without them Step 3 has nothing to
delegate to. brag also ships no audio-extraction helper: *"`/brag` does not ship an extraction
script and must not hardcode a path to one."*

**Unverified — see `state.md` for the full list.** Cost per cloud render (third-party figures
only; first-party pricing page 404s), rate limits, and any local resolution/aspect ceiling.
