# Video craft — findings

Measured 2026-08-25 from 209 specs and 120 rendered mp4s via
`bin/reels/motion-audit.py` + ffprobe/ffmpeg. Reproducible by re-running it.

---

## 1. Cut rate: authored 0.20/sec, detected 0.00/sec

| | Alt. Ego (41) | Auctus (168) | Short-form norm |
|---|---|---|---|
| Scenes per reel (median) | 5 | 3 | — |
| **Authored** cut rate | 0.20/sec | 0.20/sec | **0.5–1.5/sec** |
| **Detected** visual cuts | **0** | **0** | — |
| Pattern interrupts | **0** | **0** | 1 per 10–15s |

The authored rate is already 2.5× below the low end of the norm. The detected rate
is the real number, and it is zero.

Verified against threshold sensitivity so it can't be dismissed as a setting:

```
threshold 0.30 -> 0 cuts     threshold 0.08 -> 0 cuts     threshold 0.02 -> 0 cuts
threshold 0.15 -> 0 cuts     threshold 0.04 -> 0 cuts
```

**Why:** every scene boundary is an 8-frame cross-blend between two text cards
laid over the same background treatment. Frame-to-frame difference never crosses
even a 2% threshold. The reel is one continuous shot with text changing on it.

**Why it matters:** the 2026 retention model is a pattern interrupt every 10–15
seconds, worth a reported **+20–35% average watch time**; past ~12–15 seconds of an
unchanged frame a meaningful share of viewers scroll. Alt. Ego reels run
**13.1–14.3s** with nothing to reset attention. They are engineered to lose the
viewer exactly where the research says they will.

---

## 2. The pipeline cannot accept video — this is a schema fact, not a choice

`jarvis-reels/src/schema.ts`, the card object:

```ts
image:       z.string().optional()   // "Optional background still - a URL or baked-in data: URI"
imagePrompt: z.string().optional()   // "Optional text prompt for a free background still"
```

There is no `video` field. No b-roll, no screen recording, no founder clip can enter
the composition, whatever anyone authors. Every recommendation in the reels lane
about proof-of-mechanism — "screen-record the real pipeline, walk it node-by-node" —
is **currently unbuildable in the automated pipeline.** That is the single highest-value
gap in the stack.

Evidence it has already bitten: `.tmp/altego-reel/` holds **5 real LTX-generated
motion clips** from 2026-07-28 — `shot1-tunnel-mouth`, `shot2-predawn-runner`,
`shot3-tunnel-walk`, `shot4-spotlight-void`, `shot6-emerge-warm-light` — h264, 30fps,
2.97s each. They have never been used. They are **512×896**, a quarter of the 1080×1920
canvas, so even with a video field they would need regenerating.

---

## 3. 40% of Auctus body scenes have no artwork at all

| | scenes with an `imagePrompt` | on a bare gradient |
|---|---|---|
| Alt. Ego | 144 / 144 | **0%** |
| Auctus | 177 / 296 | **40%** |

119 Auctus scenes render as text on a plain dark field. Combined with §1 — no cuts —
those stretches are a static gradient with words changing on it. Alt. Ego is clean here;
this is an Auctus generator gap.

---

## 4. Audio: present, generic, unsynced

I expected silence and was wrong — worth stating plainly. `music` defaults to
`"brand"` and **209 of 209 reels carry audio**: a per-brand ambient pad at 0.3 volume
with fade in/out, plus a `whoosh` riser at every scene boundary after the first.

What is missing is not audio, it is *audio doing work*:

- One looping pad per brand. No trending or original audio — and 2026 IG explicitly
  rewards original audio and testing trending/niche/original tracks per niche.
- No beat sync. Scene lengths derive from reading time (correctly), but nothing
  aligns a cut to the bed, so the whoosh lands on an arbitrary frame.
- No voiceover anywhere in the corpus.

---

## 5. Shot grammar: one shot, repeated

Every scene in all 209 reels is the same frame: full-bleed background, text
left-aligned, vertically centred in the safe band, wordmark top-left, progress bar
bottom. Across the whole corpus there is:

- **no shot-size variation** — no wide/medium/close, because there is no subject
- **no camera movement variety** — one slow push-in, identical everywhere
- **no cutaway, insert, or reaction** — no second visual element exists
- **no on-screen demonstration** — 13% of Auctus prompts depict a screen at all

The 2026 retention advice is explicit that after ~12–15s of the same angle, same
distance, same background, viewers leave — and the fix is to change shot size, cut
to b-roll, switch to a screen recording, or show the result. **The pipeline can do
none of those four.**

---

## 6. Captions: full sentences, not word-synced

The renderer sets whole lines of display type, ~7–13 words per card. The 2026
short-form caption model is **1–3 words on screen at a time, word-synchronised**,
which gives the eye something to track when audio attention drifts and lifts
watch-through on every platform.

`RisingText` already animates per word and now caps the entrance at 0.4s, so the
per-word timing infrastructure exists. What is missing is the karaoke mode — reveal
and emphasise word-by-word in sync rather than settling the whole line and holding it.
This is the cheapest real motion available in the current architecture, because
nothing new has to be generated.

---

## 7. Capability map — what is present, wired, and blocked

| Capability | State | Note |
|---|---|---|
| Text/card animation | **BUILT** | Remotion, headless, daily |
| Still generation | **BUILT** | Pollinations FLUX, 1080×1920, baked at render, free |
| Ambient audio | **BUILT** | per-brand bed + whoosh |
| Motion video | **MANUAL ONLY** | LTX on Colab. No GPU on this box, no free headless video API |
| Video in the composition | **NOT SUPPORTED** | no schema field — §2 |
| Word-synced captions | **NOT BUILT** | infrastructure exists, mode doesn't — §6 |
| Beat sync | **NOT BUILT** | |
| Screen recording / demo capture | **NOT BUILT** | the format the competitor library says to own |
| Voiceover | **NOT BUILT** | |
| Higgsfield (video gen, virality predictor, video analysis) | **CONNECTED, POLICY-BLOCKED** | `pagani.md`: "VIDEO-GENERATION-PRIMARY, FREE-FIRST, **NO HIGGSFIELD**". Paid. |
| Adobe (video_render, quick_cut, enhance_speech) | **CONNECTED, UNUSED** | never referenced by any agent or loop |
| Canva | **CONNECTED, MANUAL** | pagani's finishing layer |
| fal.ai headless video | **NOT PROVISIONED** | pagani's named paid escape hatch, opt-in |

Note the shape: the two things that would close the biggest gap — real motion and
demo capture — are the two the free-first policy explicitly rules out. That is a
coherent position, not an oversight, but it means **the "proof-of-mechanism" pillar
the competitor library recommends cannot be produced by the automated stack as
currently constituted.** A screen recording, though, needs no model at all — see
`craft-spec.md` §1.

---

## 8. What this audit does not know

- **No craft metric has been tested against an outcome.** Zero reels posted, so
  cut rate, pattern-interrupt cadence and caption style are all priors from
  published platform behaviour, not from Kenneth's audience.
- **Bitrate does not measure motion** — tried and retracted, see `state.md`.
- **Scene detection measures visual discontinuity, not interest.** A reel could cut
  constantly and still be boring. Zero cuts is decisive; a good number is not.
- **The 5 orphaned LTX clips were not viewed**, only probed. Their quality is unrated.
- **Nothing here is changed yet.** Measurement only.

---

## 9. Correction — the instrument was pinned to zero (2026-08-25, second pass)

**§1's headline was an artifact.** `scene_changes()` ran ffmpeg as
`select='gt(scene,T)',showinfo` under `-v error` and counted `pts_time` in
stderr. `showinfo` logs at ffmpeg's **INFO** level, which `-v error` suppresses.
The function therefore returned **0 for every file ever passed to it**, including
files containing real hard cuts. The five-threshold sweep (0.30 / 0.15 / 0.08 /
0.04 / 0.02) that made the result look robust could never have found anything:
it varied the parameter while the reader stayed broken.

Re-measured with `metadata=print:file=-`, which writes to stdout and is
independent of log level:

| file | deltas >0.04 | interrupts >0.15 | peak |
|---|---|---|---|
| corpus reel (blends only) | 0–3 | **0** | 0.021–0.083 |
| proof reel, `hardCut`, full scrim | 2 | **0** | 0.148 |
| proof reel, `hardCut` + `scrim: 0.3` | 2 | **2** | **0.918** |

**The conclusion in §1 survives — but it survived by luck, not by measurement.**
Blend boundaries do register a faint delta (the still underneath genuinely
changes) at roughly a tenth the score of a real cut. "Zero cuts" was too strong;
"no boundary strong enough to be perceived as an interrupt" is the true claim,
and it is the one the tool now reports. The threshold constants are named and
justified in the tool: `CUT_DELTA` 0.04 (anything changed), `CUT_INTERRUPT` 0.15
(changed enough to reset attention).

**Principle: before believing a zero, vary the instrument, not just its
parameter.** A threshold sweep reads like strong evidence and proves nothing
when the reader cannot return anything else.

---

## 10. The scrim, not the missing video field, was the ceiling on cut strength

`video` and `hardCut` both work — measured, not asserted. But **a hard cut at
the default scrim is still not an interrupt**: it peaks at 0.148, against 0.15
for the weakest thing a viewer registers and 0.4+ for a real footage cut.

The reason is arithmetic. The scrim ramps 80% → 95% brand background through the
middle band. At that strength, 85–95% of every frame is the same colour no matter
what is behind it, so a *total* background swap can only move the remaining
fraction. **The composition was built to look uniform, and uniform is the
opposite of a pattern interrupt.**

Same reel, same cut, scrim as the only variable: **0.148 → 0.918.** A 6× change
in edit strength from one number.

This also settles §1 (screen recording), which was assumed to be blocked only on
the schema. It was blocked twice: at the full scrim a demo is not merely dimmed,
it is *erased* — and a screen recording is the one clip type whose content is
the entire point. `scrim` is now a per-scene field (0–1, default 1, so nothing in
the 209-reel corpus changes).

**Two things that do not compose, measured:** karaoke dim (inactive words at 42%)
over a light scrim is unreadable — the lit words were fine, the dimmed ones were
not. `PointsCard` now raises the dim floor as the scrim comes down
(`0.42 + (1 - scrim) * 0.42`), so the movement survives and so does the contrast.
Any new emphasis effect has to be re-checked against a light scrim; the two
controls interact and neither one's default anticipates the other.

---

## 11. What is now built, and what it cost

| craft-spec item | status | evidence |
|---|---|---|
| §2 `video` field + `VideoLayer` | **built** | proof reel composites a clip; `OffthreadVideo`, no Ken-Burns |
| §3 word-synced captions (karaoke) | **built** | visible sweep; `audit.py` FULLY READABLE unchanged |
| §4 hard cuts | **built, insufficient alone** | needs a light scrim to clear 0.15 — see §10 |
| §5 Auctus artwork + fabricated figures | **written into the generator** | `goals/auctus-content.md` hard constraints |
| §1 screen recording | **unblocked, not shot** | the only remaining cost is one OBS take |

A hard cut needs BOTH sides: the outgoing scene must leave without a fade or the
boundary is still a dip through the background. The first pass wired that for
card→card but not for **hook→first card** — the most valuable cut in the reel,
the first interrupt after the scroll-stopper. Fixed; `Intro` now takes `hardOut`.

Readability did not regress: **ALTEGO 40/41 (97.6%), AUCTUS 11/168 (6.5%)** —
the 11 are the rebuilt reels, and the other 157 still fail on hook length, which
is a copy problem in the corpus and not a renderer problem.
