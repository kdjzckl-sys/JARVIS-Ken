# Video craft — what to build, in dependency order

Ordered by return per unit of cost, not by ambition. Every item states what it
costs and what it unblocks. Nothing here is built yet.

---

## 1. Screen recording — the highest-value thing, and it needs no model

The competitor library says proof-of-mechanism is the format Auctus should own.
Every decoded rival is demo-led. The pipeline can't do it — but the *reason* is
worth reading carefully: it is not that generating a demo is expensive. **A screen
recording costs nothing.** Kenneth already runs a 22-agent fleet with a cockpit, a
dashboard, a token ledger and nightly loops. The footage exists on his monitor.

The blocker is only §2 below: nothing can composite a video file.

**Cost:** zero, once §2 lands. OBS or the Windows Game Bar, one take.
**Unblocks:** the entire Auctus proof pillar, and the one thing that answers
"can this kid actually build it."
**Do not:** wait for generative video to make this possible. Generative video
cannot show your actual system running. Only a screen recording can.

---

## 2. A `video` field in the reel schema — the unlock everything else waits on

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
**Watch:** re-run `bin/reels/motion-audit.py --probe` after. Detected cuts should
stop being 0.

---

## 3. Word-synced captions — the cheapest real motion in the current architecture

`RisingText` already animates per word and caps its entrance at 0.4s. A karaoke
mode — reveal and emphasise word by word in time, 1–3 words held at a time —
turns a static held line into continuous eye-tracking movement.

**Cost:** small, and entirely inside a component that already exists.
**Unblocks:** movement on every scene with no new asset, no model, no render cost.
**Constraint:** it must not re-break the readability budget. The word budget in
`learning/reels/build-spec.md` is derived from a 250 wpm ceiling; karaoke changes
*when* words appear, never how long the scene holds. Re-run `bin/reels/audit.py`
after — "FULLY READABLE" must not move.

---

## 4. A real cut, on purpose, every 10–15 seconds

Right now scene boundaries are 8-frame cross-blends and register as zero cuts.
A hard cut — no blend, plus a background change — is what a pattern interrupt is.

**Rule:** at least one hard visual discontinuity per 12 seconds of runtime. On a
17s reel that is one; on a 26s reel, two.
**Cost:** trivial — a `blend: false` option on `SceneWrap` and a distinct
background on the scene after it.
**Measure:** detected cuts ≥ runtime/12 in `motion-audit.py`.

---

## 5. Give Auctus scenes artwork — close the 40% gap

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
2 (video field)  ->  1 (screen recording)  ->  6 (shot grammar)
3 (word-sync captions)   independent, do it any time
4 (hard cuts)            independent, do it any time
5 (Auctus artwork)       bundle with the fabricated-figures fix
7 (audio)                after 4, so there is a cut to align to
```

§3 and §4 are free, independent, and together would move the corpus from zero
detected cuts and static held type to something that reads as edited. Start there
if §2 has to wait for a build slot.
