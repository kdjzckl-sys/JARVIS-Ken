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

**ffmpeg detects zero visual cuts in the rendered reels.**

Not "few." Zero — re-run at scene thresholds 0.30, 0.15, 0.08, 0.04 and 0.02, the
answer stays 0. A 14-second Alt. Ego reel with five authored scene boundaries
registers as **one continuous shot**, because a cross-blend between two text cards
over the same still is not visually a cut. It only looks like one in the spec.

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
Camera moves none.  Cuts within a scene: none.  Live footage: NOT SUPPORTED
```

That is a competently-made animated slide deck. It is not a video edit, and the
gap is structural rather than a matter of taste — see `findings.md` §2.

---

## Two pipelines that cannot reach each other

| | `jarvis-reels` (Remotion) | pagani's lane |
|---|---|---|
| Output | 209 reels, the entire produced corpus | 5 orphaned clips, 2026-07-28 |
| Motion | stills + slow zoom | real generated motion (LTX) |
| Runs | headless, automated, daily | **manual** — this box has no GPU |
| Resolution | 1080×1920 | **512×896** (a quarter) |
| Can consume the other's output? | **No** — `schema.ts` accepts `image` only, there is no video field | n/a |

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

- **Nothing here has been changed yet.** This pass is measurement only. The reels
  lane's fixes were code defects against written rules; these are capability gaps,
  and closing them is a build decision with real cost — `craft-spec.md` puts them
  in dependency order rather than assuming them.
- **`pagani.md` contradicts itself.** Its description says `NO HIGGSFIELD` and the
  brief template at line 161 carries a `higgsfield_jobs:` field. One of those is
  stale; Kenneth decides which.
- **No craft measurement has ever been compared against an outcome**, because
  nothing has posted. Same root blocker as the reels lane.
