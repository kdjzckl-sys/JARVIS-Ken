# Video craft — what to build, in dependency order

Ordered by return per unit of cost, not by ambition. Every item states what it
costs and what it unblocks.

**Status as of 2026-08-25, second pass: §§2, 3, 4 and 5 are BUILT and verified on
rendered files. §1 is unblocked and unshot.** Each is marked below. The one thing
that changed the plan: §4 alone does not produce a pattern interrupt — it needs
the scrim out of the way, and the scrim turned out to be the real ceiling on the
whole lane. See `findings.md` §10.

---

## 1. Screen recording — the highest-value thing, and it needs no model  · **UNBLOCKED, NOT SHOT**

The competitor library says proof-of-mechanism is the format Auctus should own.
Every decoded rival is demo-led. The pipeline could not do it, and the *reason*
is worth reading carefully: it was never that generating a demo is expensive.
**A screen recording costs nothing.** Kenneth already runs a 22-agent fleet with a cockpit, a
dashboard, a token ledger and nightly loops. The footage exists on his monitor.

The blocker was §2 below — nothing could composite a video file. That is fixed.
Nothing is in the way now except sitting down and hitting record.

**Cost:** zero. §2 has landed. OBS or the Windows Game Bar, one take.
**Author it as:** `{ "video": "clips/<name>.mp4", "scrim": 0.3, "hardCut": true }`.
The `scrim` is not optional decoration — at the default the demo is not dimmed,
it is **erased**, and a screen recording is the one clip type whose content is
the entire point. That was a second blocker, hidden behind the first one.
**Unblocks:** the entire Auctus proof pillar, and the one thing that answers
"can this kid actually build it."
**Do not:** wait for generative video to make this possible. Generative video
cannot show your actual system running. Only a screen recording can.

---

## 2. A `video` field in the reel schema — the unlock everything else waits on  · **BUILT**

```ts
// jarvis-reels/src/schema.ts, on the card object
video: z.string().optional()
  .describe("Optional background clip — path or data URI. Takes precedence over `image`.")
```

Then a `VideoLayer` beside `ImageLayer` in `shared.tsx` using Remotion's `<OffthreadVideo>`,
with the same scrim treatment so type stays legible over motion.

**Cost:** small — one schema field, one component, one branch in the templates.
**Unblocks:** screen recordings (§1), the 5 orphaned LTX clips, founder b-roll,
any future generated motion. Until this exists, every motion recommendation in
this lane and the reels lane is unbuildable.
**Built:** `video` + `videoStartFrom` on every scene; `VideoLayer` uses
`OffthreadVideo`, deliberately un-Ken-Burnsed (the clip is the motion), behind the
same scrim as the still layer. `SceneBackground` picks clip over still.
**Verified:** a proof reel composites a clip and renders clean; `--file` on the
motion audit reports the cuts. Note `--probe` only walks the queue — use
`python bin/reels/motion-audit.py --file <path>` for a render that is not in it.

---

## 3. Word-synced captions — the cheapest real motion in the current architecture  · **BUILT**

`RisingText` already animates per word and caps its entrance at 0.4s. A karaoke
mode — reveal and emphasise word by word in time, 1–3 words held at a time —
turns a static held line into continuous eye-tracking movement.

**Cost:** small, and entirely inside a component that already exists.
**Unblocks:** movement on every scene with no new asset, no model, no render cost.
**Constraint:** it must not re-break the readability budget. The word budget in
`learning/reels/build-spec.md` is derived from a 250 wpm ceiling; karaoke changes
*when* words appear, never how long the scene holds.
**Verified:** `bin/reels/audit.py` after the change — ALTEGO 40/41 (97.6%),
AUCTUS 11/168 (6.5%). Unmoved; the 157 Auctus failures are hook length, a copy
problem in the corpus, not a renderer one.
**Learned the hard way:** karaoke's 42% dim over a *light* scrim is unreadable.
The dim floor now rises as the scrim falls. Any future emphasis effect has to be
re-checked against a light scrim — these two controls interact and neither
default anticipates the other.

---

## 4. A real cut, on purpose, every 10–15 seconds  · **BUILT — but not sufficient alone**

Scene boundaries were 8-frame cross-blends that score 0.02–0.08 — a delta, not
an interrupt. A hard cut — no blend, plus a background change the viewer can
actually see — is what a pattern interrupt is.

**Rule:** at least one hard visual discontinuity per 12 seconds of runtime. On a
17s reel that is one; on a 26s reel, two.
**Cost:** trivial — a `blend: false` option on `SceneWrap` and a distinct
background on the scene after it.
**Built:** `hardCut` on every scene. A cut needs BOTH sides, so the outgoing
scene drops its fade whenever the next one hard-enters — including **hook → first
card**, the most valuable cut in the reel and the one the first pass missed.
**Measure:** interrupts ≥ runtime/12 in `motion-audit.py`. Two thresholds now,
because they mean different things: `CUT_DELTA` 0.04 (anything changed) and
`CUT_INTERRUPT` 0.15 (changed enough to reset attention).
**The catch, measured:** `hardCut` at the default scrim peaks at **0.148** — a
delta, not an interrupt. Same cut at `scrim: 0.3` peaks at **0.918**. A hard cut
between two scenes that are 85–95% the same dark gradient is arithmetically not a
cut. **Author hard cuts and a light scrim together or don't bother.**

---

## 5. Give Auctus scenes artwork — close the 40% gap  · **WRITTEN INTO THE GENERATOR**

119 of 296 Auctus body scenes have no `imagePrompt` and render as text on a bare
gradient. Combined with zero cuts, those runs are a static field with words on it.

**Cost:** a generator prompt change. Stills are already free and already baked at
render time.
**Note:** this is a change to `goals/auctus-content.md`, the same file that
produces the fabricated figures (`learning/reels/findings.md` §6b). **Fix both in
the same edit** — do not open that file twice.

---

## 6. Shot grammar — after §2, not before

Once video composites, the flat one-shot grammar can vary: a wide establishing
frame, a close insert on the number, a screen-recording cutaway, back to type.
No amount of authoring reaches this before §2.

**Do not** buy generative video to solve this. §1 and §5 give shot variety from
free assets. Generative motion is for atmosphere Alt. Ego may want, not for the
Auctus proof pillar.

---

## 7. Audio that does work

Present but generic (`findings.md` §4). In order:

1. **Align the whoosh to the cut** — currently lands on an arbitrary frame.
2. **Original audio per reel**, not one looping brand pad. 2026 IG rewards
   original audio, and testing trending/niche/original per niche is explicit
   advice for non-music verticals.
3. **Voiceover** — only for the Auctus demo pillar, where narration over a screen
   recording is the format. Alt. Ego stays faceless and wordless.

---

## What NOT to do

**Do not buy Higgsfield or fal.ai to fix this.** The measured gaps are: no cuts,
no video field, no captions-in-motion, no artwork on 40% of scenes, and no screen
recording. **Generative video fixes none of them.** §§1–5 are all free and all
larger. The free-first policy in `pagani.md` is correct and this audit agrees
with it — revisit only if Alt. Ego specifically needs cinematic atmosphere the
free stack can't reach, and after §2 exists to consume it.

**Do not regenerate the 5 orphaned LTX clips yet.** They are 512×896 against a
1080×1920 canvas and would need redoing. They are also Alt. Ego atmosphere, not
Auctus proof. They wait for §2, then get re-judged on whether they're wanted at all.

**Do not treat cut count as a quality score.** Zero cuts is decisive evidence of a
slideshow. A high count is not evidence of a good edit — it is only the floor.

---

## Order of operations

```
2 (video field)        BUILT
3 (word-sync captions) BUILT
4 (hard cuts)          BUILT  — pair with a light scrim or it is not a cut
5 (Auctus artwork)     WRITTEN into goals/auctus-content.md
--------------------------------------------------------------------
1 (screen recording)   NEXT — one OBS take, no model, no cost
6 (shot grammar)       after 1, once there is real footage to cut between
7 (audio)              after 1; align the whoosh to the hard cut, not to blends
```

**The renderer is no longer the constraint. Authorship is.** Every capability
this lane asked for exists and is verified, and **not one shipped reel uses any of
it** — the 209-reel corpus has zero clips, zero hard cuts, and zero scrim
overrides. The next unit of work is not code.
