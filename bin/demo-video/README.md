# demo-video

Two films of JARVIS for LinkedIn, from one rig.

```bash
node bin/demo-video/build.mjs --usage    # screen recording of it being used  ← the deliverable
node bin/demo-video/build.mjs            # the composed 4:5 reel
node bin/demo-video/build.mjs --render   # reel, render only, reuse existing clips
```

| Output | Shape | What it is |
|---|---|---|
| `out/jarvis-usage-1920x1080.mp4` | 16:9, 25fps | One unbroken session. Real navigation, real page transitions, real scrolling. No captions, no cuts, no title cards. |
| `out/jarvis-demo-1080x1350.mp4` | 4:5, 30fps | An edited piece — title cards, counting stats, per-beat framing. |

The recording is the honest artifact and the reel is the persuasive one. The reel's
4:5 crop can only ever show ~45% of a 16:9 source, so it trades away most of the UI
for feed height; the recording keeps the whole screen and pays for it in phone-sized
text. Pick per audience, not per taste.

## The rule

**Every moving frame is real footage of the live surfaces.** Nothing is mocked,
re-created, or generated. `capture.mjs` drives a real browser against the running
`jarvis-ui` on `:3001` and films what is there.

The corollary is that a surface which isn't running doesn't appear. The loop
dashboard on `:8350` was empty on the build date ("No active loops") and was cut
rather than staged. A demo video posted under your own name is a claim about what
you built; the moment a frame is staged, the whole thing is only as credible as the
viewer's willingness to take your word for it.

## What never reaches a frame

`capture.mjs` redacts before recording and **verifies before filming**:

| Removed | Why |
|---|---|
| Chairman escalations (all but the first) | carry live prospect company names |
| Any `nnn-nnn-nnnn` string | direct-dial numbers on real prospects |
| Auctus funnel counters + open ACV | pipeline state; "open ACV" reads as revenue to a stranger |
| The embedded TV row on `/markets` | third-party broadcast video + a bystander's face |

The verification is the load-bearing part. The first version of this script logged
`redacted 0 panels` and filmed the unredacted page anyway — the redactions had failed
and nothing was checking. `assertClean()` now sweeps the rendered `innerText` for the
forbidden patterns and counts visible iframes, and **throws instead of recording**.
It runs twice: once in a throwaway context before any video file exists, and again on
the page actually being filmed.

If you add a beat, add its guard. A redaction you don't verify is a redaction that
didn't happen.

### The continuous recording redacts differently

`capture.mjs` films one static page per beat, so it can redact after load and verify
before the recorder starts. `capture-usage.mjs` can't: it records unbroken across
navigations, and every navigation rebuilds the DOM. Any frame between "page painted"
and "redaction ran" is in the file.

So its redactor is installed with `addInitScript` — it runs in every document before
the page's own scripts, and a `MutationObserver` re-applies it as content streams in.
Nothing unredacted is ever painted. `assertClean()` still runs at every stop as a
check on that, not as the mechanism.

It also hides **all** escalation cards rather than keeping the first. Which card is
"first" changes while content streams in, and a keep-one rule that races the render
is not a rule.

### Two things it deliberately does NOT hide

- **`4 AGENTS IN ERROR`** on the dashboards view. It's real, and the argument the film
  makes is that systems which confidently report success while doing nothing are the
  failure mode. A panel that loudly reports its own breakage is the thesis, not a
  blemish. Change it if you disagree — but scrub it and the video contradicts the post.
- **Spend (`$78.59`, 23 runs)** on the command bridge. It's Kenneth's own cost, not a
  client's, and it makes the thing concrete.

## Structure

| File | Role |
|---|---|
| `capture.mjs` | drives Chromium, redacts, verifies, records `raw/*.webm` |
| `prepare.mjs` | copies clips into the Remotion project, measures durations → `src/demoClips.ts` |
| `build.mjs` | the three steps end to end |
| `../../jarvis-reels/src/JarvisDemo.tsx` | the composition — scenes, framing, typography |

The composition is registered as `JarvisDemo` in the reel factory's `Root.tsx`. It is
additive: `render.mjs` (the Auctus/Alt. Ego pipeline) targets `PointsReel` by name and
is unaffected.

Recording starts at page-open, so the footage worth using is the **last** `act()`
seconds of each file; `prepare.mjs` measures the real duration and writes the offset
rather than guessing. It has to — `networkidle` took 6s on one run and 40s on another.

## Framing notes

Filling a 4:5 frame from a 16:9 source at cover scale shows only ~45% of the source
width. That is a budget, and it drives the shot design:

- One subject per beat. Where two are far apart (the fleet roster and the orb), **cut**
  rather than pan — a pan between them spends its middle seconds on empty background.
- Align crop edges to the subject's own edges. A crop that bisects a line of dashboard
  text reads as broken, not as depth.
- Don't fit-to-width instead: 13px UI text letterboxed into 1080px renders at ~4px on
  a phone. The captions carry the argument; the footage carries texture and proof.

## Numbers on screen

Re-verify before every rebuild — they are stated as fact to a public audience:

```bash
git rev-list --count HEAD          # commits
ls .claude/agents/*.md | wc -l     # agents
ls bin/loops/configs/*.loop.json | wc -l
git log --reverse --format=%ad --date=short | head -1   # day zero
```

Known discrepancy: the fleet panel renders **30** agents while `.claude/agents/` holds
**34** definitions. The film uses 34 (the files on disk) and is framed so the panel's
count is not legible beside it. Worth resolving — the panel is supposed to read the
agent files directly.

## Artifacts are gitignored

`raw/`, `chk/`, `stills/`, `out/` and `public/clips/jarvis/` are excluded. They are
~37MB, binary, and reproducible from `capture.mjs` — and the Stop hook auto-commits
and pushes this tree, so anything left tracked ships to the remote on the next turn.

## Audio

Silent by design. LinkedIn autoplays muted, and the beds in `jarvis-reels/public/audio/`
are branded for Auctus / Alt. Ego with unclear licensing provenance. Add a track in the
edit if you want one.
