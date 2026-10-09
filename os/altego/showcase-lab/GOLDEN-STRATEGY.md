# Golden strategy: the native-caption identity hook

Picked 2026-10-07 by ferrari from evidence already collected. Nothing was re-collected. Every number traces to `features.jsonl` (showcase lab, 75 product-showcase posts, 15 accounts) or `startup-reels-lab/corpus.jsonl` (222 posts, 32 accounts), and is reproduced by `python -I showcase-lab/golden_check.py` (run from `os/altego`, Class C, offline). Gated single-cell numbers are quoted from `LESSONS.md`.

## The strategy in one sentence

Open on a full-sentence, relatable identity line (7+ words, ideally 15+) set in platform-native caption style over the real product in a lit, non-dark frame, then run the product on hard cuts for about 10-20 seconds with music and no hard sell.

## The recipe, as the top accounts run it

The recipe cell is the four gated text, grade and format rules taken together. In `golden_check.py` it is: first-frame words >= 7, text_style = tiktok_native, grade != dark, format != lifestyle_broll. The table below describes the 14 posts in that cell.

| Element | What the 14 posts do | Gated backing |
|---|---|---|
| **Hook (frame 1)** | One relatable sentence that describes the viewer, a meme, POV or claim, read before anything moves. Median 13 words. 9 of 14 have 11+ words | Rule #1, 15+ words: 11.36x vs 1.84x (n=9/6, P 0.992). Identity form: reels-lab H01, 7.88x vs 2.12x (n=14/8, P 0.999) |
| **Text** | Platform caption style, small to medium, centered (9) or top (5). No designed headline | Rule #6: 3.93x vs 1.82x (n=26/10, P 0.911) |
| **Grade** | Natural or light. Median measured Y is 128.6. Only 1 of the 14 is below Y 100 | Rule #4, dark loses: 0.37x (n=12/6, P 0.038) |
| **Format** | The product in use (ugc_demo 6, skit 5), never mood b-roll | Rule #5, lifestyle b-roll loses: 0.44x (n=13/6, P 0.013) |
| **Structure** | The hook line stays up while the product appears. The product is on screen at 0s in 3 posts, at 2-5s in 8 and after 5s in 3 | Rule #3 says 2-5s loses on its own. Inside this recipe it does not, because the caption is carrying the open (see "Where this is thin") |
| **Pacing** | Median duration 10.7s. Median shot 1.57s, 4.2 cuts per 10s. 11 of 14 use hard cuts, 2 are one-takes and 1 is soft | Rule #2 favors 2.0-3.5s shots. Duration of 20s or less is a lean (<=10s 3.07x, 10-20s 3.01x) |
| **Audio** | Music or original sound in 12 of 14, voice in 2 | Audio is reach-neutral (P 0.486) |
| **CTA** | 13 of 14 have no on-screen CTA. One (Tiimo) ends on "Download Tiimo" | No data (n=2 anecdote) |
| **Human** | A face in 9, hands in 3, none in 2 | Tier 2 lean: no human scores 0.50x (P 0.116) |

## Evidence

| Cell | n / accts | Median reach (rest) | Effect | P | Within-account | Survives dropping >100x? |
|---|---|---|---|---|---|---|
| **Golden recipe** | 14 / 6 | 5.43x (1.71x) | 3.18x | 0.996 | 4.88x, k=6, 83% agree | **Yes, it gets stronger:** n=13/6, 5.32x vs 1.30x, **4.10x**, P 0.999 |
| Rule #1 alone (15+ words) | 9 / 6 | 11.36x (1.84x) | 6.17x | 0.988 | LESSONS: 16.26x, k=6 | Yes: n=7/5, 5.55x vs 1.58x, 3.51x, P 0.990 |
| Identity hook (reels lab, no product) | 14 / 8 | 7.88x (2.12x) | 3.72x | 0.996 | 2.77x, k=8, 88% agree | Yes: n=13/7, 5.99x vs 2.10x, P 0.991 |

The same mechanism shows up in two separately collected corpora: a sentence that tells viewers who they are, read on the first frame. In the showcase lab it appears as first-frame words plus native text. In the reels lab it appears as the identity hook type (Co-Star 59.9x, Opal 410.8x, Hevy 9.8x, Structured 3.9x).

## Exemplars

1. **notionhq `7592743066344197389`**, 11.36x, 7.6s. A 17-word native meme line ("Got hired at Notion and they have me coding all day instead of making anime goal trackers") over a face, then the monitors. Hard cuts, 3.4s median shot. This is the closest match to the whole recipe. https://www.tiktok.com/@notionhq/video/7592743066344197389
2. **calai.app `7482403221856587054`**, 30.0x, 10.0s. An 11-word question caption over a real plate, then the real phone in hand scanning, with each UI state held 2-4s. Natural grade (Y 125), music, no CTA. Its twin template `7481721506758659371` uses the same edit with a weaker line and scored 1.0x. The line is what moved, not the template. https://www.tiktok.com/@calai.app/video/7482403221856587054
3. **gamma.app `7624283957344947469`**, 13.15x, 10.8s. A 12-word relatable caption ("getting caught generating a presentation for a meeting that already started") in a light office skit, with the product in frame by 2s and a 2.67s median shot. https://www.tiktok.com/@gamma.app/video/7624283957344947469

These are left out as exemplars on purpose. Structured `7649417658676333857` (337x) is a WWDC-keynote news spike. Opal `7564773002391342358` (410x) is lifestyle b-roll, which the recipe excludes.

## Runner-up I rejected: the 2.0-3.5s shot rhythm (rule #2)

It has more n and more accounts: 16 posts from 8 accounts, 3.40x, P 0.974. It also survives the outlier drop (2.49x, P 0.972). It was rejected for three reasons:
- **It is a single pacing cell, not a recipe.** Its top posts share nothing else. Tiimo uses a designed headline, Strava a visual spectacle, Strava again a stat hook, and ChatGPT has no text at all.
- **Its effect weakens when outliers are dropped** (3.40x to 2.49x). The golden recipe's effect strengthens (3.18x to 4.10x).
- **v5 already applied it** (2.8s median shot) without changing the first frame, so it has been tried as the lever.

The variant still keeps it as the pacing rule: every shot is 2.2-3.2s. Also rejected: visual_spectacle, which is FRAGILE (1.75x vs 1.71x without the >100x posts), and launch_film, whose within-account result rests on k=2.

## Where this is thin

- **Post-hoc composite.** The recipe cell was defined after looking at the gated rules, so its P is optimistic. Read it as "the gated rules co-occur in the winners", not as an independent test.
- **Concentrated.** 11 of the 14 posts come from 3 accounts (gamma 4, structured 4, calai 3). Six accounts is the floor of what counts as evidence here.
- **Reach only.** There is no watch time, no Instagram data, and nothing causal.
- **Rule #3 tension.** 8 of 14 recipe posts reveal the product at 2-5s, the window rule #3 says loses. The variant shows the product at 0s, which is neutral under rule #3 and is also done by 3 recipe posts (gamma 5.32x and 3.2x, plus Canva).
- **A human is part of the recipe.** 12 of the 14 posts have a face or hands, and Alt. Ego has none on file.

## How it maps onto Alt. Ego: `altego-launch-interactive_golden.mp4`

Built by `reels/2026-10-07-launch-interactive/build-golden.cjs` from the same `capture-retimed.mp4`, phone, logo, fonts and score generator as v4 and v5. v4 (`_1080x1920.mp4` / `_v4.mp4`) is untouched.

| Recipe element | Variant | Status |
|---|---|---|
| 15+ word identity line on frame 1, native caption | "how it feels to answer 10 minutes of questions and finally get told who you actually are, shadow included" (19 words). White Inter on a dark rounded box, centered, held 5.4s across two shots | Done. Copy uses only landing claims: 10 minutes, archetype, shadow |
| Lit grade | Warm brand-cream paper field. The phone keeps the real dark app UI | Done. Measured below |
| Product in use, not b-roll | The real recorded app at 0s, at 1.0-1.07x | Done |
| Hard cuts, 2-3.5s shots, <=20s | 6 hard cuts. Shots are 3.2 / 2.2 / 3.0 / 3.0 / 3.0 / 3.0 / 2.5s, 19.9s total | Done. **Worlds are held 3.0s, not v5's 2.6s, and their titles are static from the first frame with no fly-ins**, per Kenneth's readability call. The recipe median shot is 1.57s, so this is slower than the winners on purpose, and it stays inside the gated cell |
| No hard-sell CTA | End card kept: "LINK IN BIO", no URL, legible from 0.3s to 2.5s | Kept per Kenneth's call. It departs from the recipe (13/14 have no CTA). Reach-neutral, untested |
| Music | The same synthesized score, audible by 0.4s | Done |
| **Human (face or hands)** | None | **Not replicated. Needs Kenneth on camera.** The cheapest faithful version is his hands holding a real phone running the app, filmed in daylight, with the same caption. Second best: a 1.5s face reaction ahead of the app. No AI-generated person was used or should be |
| Real-world framing (phone in hand, laptop) | Phone mockup on a field | **Not replicated.** Needs a real device filmed by hand |

The first test once it is posted: this variant against v4 on the same audience, each scored with `/posted` and `extract.py --local`. Neither tells us anything until Alt. Ego has 5 or more of its own posts in a cell.

## Measured result (`extract.py --local`, saved as `ours/altego-launch-interactive-golden.json`)

20.0s · 6 cuts at 3.2 / 5.4 / 8.4 / 11.4 / 14.4 / 17.4s, all hard (soft_share 0.00) · median shot 3.0s · 3.0 cuts/10s · 0 cuts in the first 3s · in-shot TI 5.72 · **brightness Y 147.8** (v4 30.9, v5 40.2; the corpus recipe median is 128.6) · -13.9 LUFS, -14.8 in the first second (v4: -20.4). Frames were spot-checked either side of every cut. None is black, and the caption and world title are legible on the first frame of every shot. In-shot motion is still low next to the recipe (11.97), because a mockup only moves as much as the UI inside it. Only hand-held footage would fix that.
