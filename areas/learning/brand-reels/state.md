# Brand-reels learning layer — state

**Opened:** 2026-09-05
**Lane:** content production — the BRAND half
**Class:** C — `bin/reels/brand-audit.py` is deterministic Python. No LLM, no keys, no network.

---

## What this layer is, and why it is the third one

Three audits now sit over the same 239 reels, and they answer three different questions:

| Layer | Tool | Question |
|---|---|---|
| `areas/learning/reels/` | `bin/reels/audit.py` | Can a viewer **read** it? |
| `areas/learning/video-craft/` | `bin/reels/motion-audit.py` | Does it **move**? |
| **`areas/learning/brand-reels/`** | **`bin/reels/brand-audit.py`** | **Does it carry the brand?** |

The third one exists because of a specific failure. `areas/learning/reels/ship-shortlist.md`
named 37 of the 41 Alt. Ego reels **"copy-ready"**, ranked them, and gave a re-render command.
That document was treated as a ship list. Measured against Alt. Ego's own published format spec
(`areas/alt-ego/ig-format-spec.md`), those same 37 reels scored:

```
PASSES EVERY BRAND RULE     0 / 37      (0%)
```

Not one. The shortlist was correct about everything it measured. It measured one dimension.

---

## The headline number

**37/37 of the reels a readability gate called "copy-ready" failed the brand spec.**

Three rules, each violated at or near 100%:

| Spec rule | Before | Cause |
|---|---|---|
| Outro must be **send-first two-verb** | **0/41** — all 41 used the save-first form the spec retains as a marked **DEAD RULE** | the spec changed 2026-08-06; the generators never did |
| **Exactly one** branded hashtag | **0/41** — every reel carried two (`#altego` + `#identityintelligence`, which the spec names as the one to drop) | ditto |
| Caption uses the multi-line template | **16/41** were a single unbroken line | ditto |

All three trace to one date. `ig-format-spec.md` was rewritten on **2026-08-06** — send-first
outro, 4-tag ladder, hook taxonomy, grid architecture — and its own changelog says the previous
staleness "is the single cause of two consecutive batch failures." The 08-06 rewrite then had
exactly the same problem in reverse: the spec moved and nothing downstream did. **A spec edit is
not a change until something asserts against it.**

---

## The defect underneath: the mandated CTA was unrenderable

The send-first outro the spec mandates is ~21 words:

> `Send this to the one you'd build with. Save it for the night you're doing it alone. Waitlist in bio.`

`jarvis-reels/src/schema.ts` gave the outro scene a **fixed `OUTRO_SECONDS = 2.4`**. At the
project's own 250 wpm ceiling, minus the entrance and exit blend, that scene carries **7 words**.
The mandated CTA demanded ~5.7s of a 2.4s scene — **about 2.6x** the time it had.

So the rule could not be satisfied by authoring. Any author who complied produced a reel that
could not display its own required text.

The 2026-08-25 readability pass had already built the fix — `readableSeconds()`, which grows a
scene to fit its text — and applied it to body cards and the stat label. It missed the outro
because `INTRO_SECONDS` / `OUTRO_SECONDS` are **constants outside the scene loop**, and the fix
was written by editing the loop. It stayed invisible because the *old* 8-word outro still
roughly fit.

**Fixed 2026-09-05** (`schema.ts` `outroSeconds()`, mirrored in `Reel.tsx` and `bin/reels/audit.py`).
Typecheck clean, non-incremental. Median Alt. Ego outro is now **6.19s**, up from a fixed 2.40.

---

## Where it stands now

| Gate | Before | After |
|---|---|---|
| send-first outro | 0/41 | **41/41** |
| names a relationship | 0/41 | **41/41** |
| exactly 4 tags | 18/41 | **41/41** |
| exactly 1 branded tag | 0/41 | **41/41** |
| above-fold within budget | 31/41 | **41/41** |
| **passes every brand rule** | **0/41** | **41/41** |

Captions were **restructured, never rewritten** — `bin/reels/caption-restructure.py` moves whole
sentences across a line break and asserts word-for-word equality before writing. Zero words changed
across 41 files.

**Every mp4 predating 2026-09-05 is stale.** The outro is burned into the video, so all 41 need a
re-render before any can post. Batch: `runtime/reels-rerender/rerender-altego.sh` (resumable,
ledger at `runtime/reels-rerender/ledger.tsv`). Backups of every spec at `*.pre-sendfirst`.

---

## What the brand audit found that nothing else was looking at

**44% of Alt. Ego reels (18/41) name none of the three worlds.** No Astra, no Higher-Self, no
Brotherhood. They are competent vertical-vs-horizontal-development copy that Rosebud, Momo or
Habitica could post verbatim. Coverage: Astra 21/41, Higher-Self 14/41, **Brotherhood 9/41**.

Brotherhood being last is the expensive part. The positioning work
(`ferrari/2026-07-28`, `bugatti/2026-07-28`) concluded that AI verification is commoditized, that
the solo know-yourself axis is owned by a funded competitor, and that **Brotherhood is the
load-bearing differentiator**. The content corpus weights it at 22% — the differentiator is the
least-covered world.

**Craft adoption is still zero.** 0/41 use a video clip, a hard cut, or a scrim override — all
three shipped in the renderer on 2026-08-25. `persistent kicker` is set on 2/41. This reproduces
the video-craft layer's finding a week later: **the renderer is not the constraint, authorship is.**

**Faceless compliance is total — 0 real violations.** Recorded because a naive `/face/` regex
reports 14 violations, and all 14 are prompts that say `faceless` or `no faces visible` — i.e.
the ones *complying*. The false positive was hit and corrected the same day. Do not re-derive it.

**Hook archetype mix passes all three batch rules**, which is worth saying because it is the one
part of the spec the generators got right: send-native A-family 28/41 (68%), enemy-naming E 4/41
(10%, ceiling is 40%), 6 distinct archetypes (floor is 3).

---

## The grid cover — a rule written for a month and never built

`ig-format-spec.md` → "Grid architecture" (2026-08-06):

> "The hook card doubles as each Reel's custom cover. **This is the whole trick and it costs
> nothing** — the hook card is already produced as frame 0 of every reel."

Measured 2026-09-05: **no cover of any kind had ever been produced.** No `.jpg` existed anywhere
under `areas/reels/queue`; neither `render.mjs` nor `stills.mjs` mentions one.

Independently, the `brag` decode (`areas/learning/brag/`) ranks the same mechanic **#1** of eleven
portable ideas, for a different reason: platforms that re-derive thumbnails server-side ignore
cover metadata, so the only reliable control is the first frame itself.

Built 2026-09-05 as `bin/reels/cover.py`. Not literally frame 0 — the hook's entrance is capped at
12 frames and the scene's exit blends, so it samples **1.40s**: settled, opaque, inside the 3.0s
intro. `--bake` additionally overlays the cover as frame 0 of the mp4.

---

## Files

| File | What it holds |
|---|---|
| `corpus.jsonl` | One row per reel: brand-rule verdicts, world coverage, craft adoption, shipping surface |
| `findings.md` | The measured audit with the numbers |

Producing code: `bin/reels/brand-audit.py` (measurement), `bin/reels/cover.py` (grid covers),
`bin/reels/caption-restructure.py` (the zero-words-changed caption pass).

Regenerate: `python bin/reels/brand-audit.py --json areas/learning/brand-reels/corpus.jsonl`

---

## Open

- **Still 0 posted.** Every number in this layer is conformance to a written spec, not evidence
  from an audience. The spec's own rules — send-first beats save-first, the tiny-tag pool is
  winnable at 0 followers — are reasoned from published platform behaviour and remain **untested
  belief** until the first ten reels post. This layer measures whether the factory obeys its own
  rules. It cannot yet tell you whether the rules are right.
- **World coverage is a queue decision, not a code fix.** Raising Brotherhood from 22% needs the
  content generators re-pointed, which is an agent prompt change.
- **Craft adoption needs one screen recording**, not more code. Same conclusion the video-craft
  layer reached on 2026-08-25, still unactioned.
- **Alt. Ego has no per-reel attribution.** `cta_keyword` is empty on all 41. Auctus coins a
  `//keyword` in the outro; a consumer brand outro has no natural slot for one, and a single
  bio link cannot carry per-reel UTM. Batch-level attribution may simply be the honest ceiling
  here — but it should be a decision, not an omission.
