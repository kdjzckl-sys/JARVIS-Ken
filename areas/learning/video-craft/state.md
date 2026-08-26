# Video craft learning layer — state

**Opened:** 2026-08-25
**Lane:** video editing + content production (Auctus + Alt. Ego)
**Class:** C — deterministic. `bin/reels/motion-audit.py`, plus ffmpeg/ffprobe on the
rendered files. No LLM, no keys, no network.

---

## What this layer is, and how it differs from `areas/learning/reels/`

| Lane | Question it answers |
|---|---|
| `learning/reels/` | Is the **copy** right? Hook, archetype, CTA, tags, readability. |
| `learning/video-craft/` (this) | Is it **video**? Motion, cuts, shot variety, audio, and what the production stack can and cannot physically do. |

The reels lane found the copy was fixable. This lane found something more
structural: **the thing the copy sits inside is not edited video.**

---

## The headline

**No boundary in the corpus is strong enough to be perceived as an interrupt.**

The first pass said "ffmpeg detects ZERO cuts," which was too strong and was
partly an instrument bug — `-v error` suppressed the very output being counted,
so the reader returned 0 for every file including ones with real cuts (findings
§9). Re-measured properly: blend boundaries score **0.02–0.08**, against **0.15**
for the weakest thing a viewer registers and **0.4+** for a real footage cut. A
14-second Alt. Ego reel with five authored boundaries still reads as **one
continuous shot** — the conclusion held, the number was wrong.

**Then the second pass found the real ceiling, and it was not the missing video
field.** It is the scrim: at 80–95% brand background through the middle band,
85–95% of every frame is the same colour, so even a total background swap can
only move the remainder. Same reel, same cut, scrim as the only variable:
**peak 0.148 → 0.918.**

Against the 2026 short-form benchmark — **one pattern interrupt every 10–15
seconds**, and viewers beginning to scroll after ~12–15s of an unchanged frame —
the Alt. Ego reels sit at 13.1–14.3s of visually continuous frame. They land on
the drop-off threshold with nothing in them to reset it.

The entire motion vocabulary of the pipeline, read from `src/shared.tsx`:

```
ImageLayer   scale 1.08 -> 1.18 across a scene    a 9% slow zoom
Background   scale 1.04 -> 1.12 over 300 frames   an 8% drift
Text         per-word rise + fade, capped 0.40s
Scene edges  8-frame cross-blend
Camera moves none.  Cuts within a scene: none.
Live footage SUPPORTED since 08-25 (`video` + VideoLayer)
Scrim        per-scene 0-1, default 1 — the ceiling on cut strength
```

That was a competently-made animated slide deck. The vocabulary to be an edit
now exists — a clip, a real cut, a scrim that can get out of the way — and the
remaining gap is authorship, not capability: **no shipped reel uses any of it
yet.** See `findings.md` §§9–11.

---

## Two pipelines that cannot reach each other

| | `jarvis-reels` (Remotion) | pagani's lane |
|---|---|---|
| Output | 209 reels, the entire produced corpus | 5 orphaned clips, 2026-07-28 |
| Motion | stills + slow zoom | real generated motion (LTX) |
| Runs | headless, automated, daily | **manual** — this box has no GPU |
| Resolution | 1080×1920 | **512×896** (a quarter) |
| Can consume the other's output? | **Yes, since 2026-08-25** — `schema.ts` scenes take `video` | n/a |

The automated pipeline produces slideshows. The manual pipeline produced real
motion once, at the wrong resolution, and it has sat in `.tmp/altego-reel/` ever
since because nothing downstream can composite it.

---

## Files

| File | Holds |
|---|---|
| `findings.md` | The measurements, the capability map, and one metric that failed |
| `craft-spec.md` | What to build toward, in dependency order, with the cheapest wins first |

Producing code: `bin/reels/motion-audit.py`.

---

## A metric that did not work — recorded so nobody re-derives it

The first proxy tried for "is there real motion here" was bits-per-pixel-per-second,
on the theory that a slideshow compresses far below real footage. **It does not
discriminate.** Measured: a rendered reel is **0.894 bpps**, while real generated
LTX motion is **0.671** and **1.393** — the slideshow sits *between* two real-motion
clips. h264 spends bits on fine detail, and a 1080p photographic still under crisp
display type is extremely detailed whether or not anything moves.

Scene-change detection works. Bitrate measures detail, not motion. The tool still
prints bpps, labelled as not a motion signal, so the dead end stays visible.

---

## Open

- **Built and measured since the first pass:** `video` + `VideoLayer` (§2),
  karaoke captions (§3), hard cuts (§4), a per-scene `scrim` (0–1, default 1 so
  the 209-reel corpus is untouched), and the generator constraints (§5, written
  into `goals/auctus-content.md`). Every one verified on a rendered file, not
  asserted. See findings §§9–11.
- **§1 is the only thing left, and it costs one OBS take.** Nothing blocks a
  screen recording now. It is the highest-value item in the lane, it needs no
  model, and it is the only format that answers "can this kid actually build it."
  Author it at `scrim: 0.3` with `hardCut: true` — at the default scrim the demo
  is erased, which was the second blocker nobody had found.
- **Still nothing has been posted**, so no craft measurement has met an outcome.
  Same root blocker as the reels lane, and it is Kenneth's call, not code.
- **`pagani.md` contradicts itself.** Its description says `NO HIGGSFIELD` and the
  brief template at line 161 carries a `higgsfield_jobs:` field. One of those is
  stale; Kenneth decides which.
