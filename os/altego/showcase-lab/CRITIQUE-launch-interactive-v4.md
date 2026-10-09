# Critique: interactive launch film v4, checked against the showcase lab

Date: 2026-10-07.

**What was measured.** The file is `os/altego/reels/2026-10-07-launch-interactive/altego-launch-interactive_1080x1920.mp4`, rendered 18:26 at 39.6s. Its SCENES table in `build.cjs` adds up to 39.5s, which makes it v4. It was measured with this lab's own `extract.py --local` (same ffprobe, pixel-diff cut detector, siti, signalstats and ebur128 pass as the corpus). The measurement is in `ours/altego-launch-interactive-v4.json` and the contact sheet in `keyframes/altego-launch-interactive-v4.jpg`.

**The video was not re-edited.** Rule numbers (#1-#8) refer to `PLAYBOOK.md`.

**The "v3" file is mislabeled.** `ours/altego-launch-interactive-v3.json` has the same numbers as v4: 39.6s, the same 8 cut times, Y 30.86, -13.9 LUFS. `_v3.mp4` is 35.6s long, so that "v3" measurement was taken on the current render, not on v3. No real v3 measurement exists.

## Measured facts (v4)

| Field | v4 | Corpus reference |
|---|---|---|
| Duration | 39.6s | Top reach tercile median 22.56s |
| Shot changes | 8, all soft (soft_share 1.00, 0 hard cuts, 0 dips to black) | Hard cuts in 64 of 75 showcase posts. Only 2 of 72 measured showcase posts are majority-soft |
| Median shot | 4.47s (mean 4.40, max 5.83) | Top tercile 1.83s. Winning cell is 2.0-3.5s |
| Cuts per 10s | 2.02 | Top tercile 4.0 |
| Cuts in first 3s | 1 (at 2.4s, the hook dissolving into "Answer the questions") | Neutral, see PLAYBOOK lever 2 |
| Motion (TI): mean / in-shot / first 3s | 2.65 / 2.64 / 0.99 | Top tercile 11.51. Corpus "calm" cut-off is TI<8 |
| Brightness Y | 30.86 | Darkest corpus showcase posts are 26, 26, 28, 31, 34, so v4 would rank about 4th darkest of 76 |
| Loudness | -13.9 LUFS integrated, -20.4 in the first second, LRA 0.7 | Corpus median -18.0. Top tercile -16.4 |

**Computed from `build.cjs`, not measured.** Scene alpha ramps are 0.5s in / 0.35s out for scenes 1-3, 0.7s in / 0.6s out for scenes 4-6, and 0.7s in / 1.0s out for Brotherhood. That puts about **8.5s of the 34.0s of footage in a fade ramp**. The contact sheet shows it: frames 0.2s after the cuts at 7.4, 16.9, 20.4, 24.9, 29.4 and 33.8s are near-black.

**Hand-labeled by this run** (same scheme as `labels.json`; a judgment call, not a measurement):
- **Format:** a launch_film / mockup_motion hybrid.
- **Framing:** phone_mockup, a floating phone with the real recording inside it.
- **Product first appears:** 0s.
- **Text:** designed_headline, serif (Fraunces), medium-to-large, placed at the top.
- **First-frame words:** 4 ("ALT. EGO / Know yourself.").
- **Grade:** dark.
- **Hook:** product_cold_open.
- **Human:** none.
- **Audio:** music only (synthesized score, no voice).
- **UI pace:** readable, about 1.0-1.17x.
- **CTA:** link_in_bio, on the end card.

## Kenneth's calls against the data

**1. Slower app footage (each scene at about 1.0-1.15x person speed).** *Not contradicted, but it was never the lever.* UI playback speed is a dead heat: readable 2.05x vs fast 2.06x (n=51 vs 24, P 0.50). The problem is that slowing the footage also lengthened the shots. A median shot of 4.47s lands v4 in the 3.5-6s cell: 0.55x vs 2.08x (n=7/4, P 0.334, within-account 0.39x k=4), the worst shot-length cell. The winning cell is 2.0-3.5s (rule #2): 5.81x vs 1.71x, n=16/8, P 0.977. The data supports both at once: keep the app at 1x and cut each window to 2-3.5s.

**2. Slower fades and transitions (0.5-0.7s dips, 4.5s per world).** *Contradicted, weakly on the fades and clearly on the 4.5s holds.*
- **The holds.** Three worlds at 4.5s each sit squarely in the losing 3.5-6s shot cell.
- **The fades.** Every transition in v4 is soft. The labeled soft cell is an anecdote (n=4, 1.93x). Measured posts with >=30% soft transitions are n=4 from 2 accounts, at 1.18x vs 2.12x. That is too thin to call a rule. Even so, 100%-soft editing sits outside what the 15 working accounts do, and hard cuts (64/75) cost nothing (2.06x vs 2.05x).
- **The low motion.** In-shot TI of 2.64 is consistent with the fades eating motion. Showcase posts with in-shot TI<4 run 1.64x vs 2.18x (n=13/8, computed from `features.jsonl`; not a gated cell).

**3. The 5.5s slow-build end card.** *No data either way.* The corpus measures no end-card length and no retention. What the build does mechanically (not from the data): "LINK IN BIO" starts rising at 36.5s and is fully opaque only from 37.6s. The card then fades out from about 38.9s. **The CTA is fully legible for about 1.3s, and only to someone who watched 37.6 of 39.5 seconds.** If the card stays, the risk is that the CTA arrives last, not that the card is slow.

**4. "LINK IN BIO" instead of a URL.** *Untested.* On-screen link_in_bio is n=2 (anecdote): the midpoint of a 71.7x Tiimo post and a 0.59x Browser Company post. No sampled post showed a URL on screen. IG captions don't hyperlink, so this is a product call, not a data call.

**5. 39.5s against the duration cells.** *Contradicted, and trimming to 30s doesn't fix it.* v4 sits in 35-60s: 1.67x vs 2.82x (n=18/8, P 0.117, within 0.7x k=8). The 36-45s sub-range alone is 1.00x vs 2.12x (n=6/4, computed from `features.jsonl`). 20-35s is no better at 1.32x vs 2.12x (n=18/12, P 0.294). Only 20s and under leans positive: <=10s 3.07x (n=12/7, P 0.809), 10-20s 3.01x (n=22/11, P 0.677, but within-account 0.56x). The >60s cell (30.12x) is ChatGPT launch-day posts and is not a target.

## What the data backs in v4

- **The product is on screen from frame 0.** That avoids the 2-5s reveal, which loses (rule #3: 1.0x vs 3.2x, n=18/9). The first-frame cell itself is neutral (2.12x vs 2.02x, P 0.522).
- **App footage near 1x is reach-neutral** (see call 1).
- **Music without voice is reach-neutral** (2.14x vs 2.0x, P 0.486), though voice leans positive within-account (3.1x, k=10).
- **It is 9:16,** the format of 64 of the 75 showcase posts.

## What the data flags that nobody asked about

These are bigger than any of the five calls above.

- **The first frame has 4 words.** Rule #1, the largest effect in the lab: 15+ words is 11.36x vs 1.84x (n=9/6, P 0.992, within 16.26x k=6). The 1-6 word cell is 1.86x vs 3.01x.
- **It is dark.** Rule #4: grade = dark is 1.04x vs 2.82x (n=12/6, P 0.038, within 0.25x k=6), and it survives dropping the >100x posts (P 0.082). v4 is about the 4th darkest video in the corpus. Caveat: the *measured* Y<85 cell is muddled (1.64x vs 2.08x pooled, P 0.406, but 13.15x within-account across k=5). The gated lesson is the labeled grade.
- **The text is a designed serif headline at the top.** Rule #6 favours platform-native text (3.93x vs 1.82x, n=26/10, P 0.911). designed_headline is 2.0x vs 2.43x and top placement is 2.02x vs 3.4x.
- **No human on screen.** That is 1.67x vs 3.36x (n=20/9, P 0.116, within 0.2x k=7): a Tier 2 lean that just misses the gate.
- **It opens cold on the product with a wordmark.** product_cold_open is 1.64x vs 2.47x (n=13/7, P 0.143).

## Verdict

v4 is a well-made brand film, and as a reach play it sits in losing or neutral cells on nearly every measured axis:
- shot length (4.47s, the worst cell)
- transitions (100% soft)
- duration (39.6s, losing bucket)
- grade (Y 30.9, a gated loser)
- first-frame words (4, against the strongest rule in the lab)
- text style (designed serif)
- faceless

The one data-backed choice that matters is showing the product at 0s. Kenneth's slower-*playback* call is not the problem. His slower-*holds* and slower-*fades* calls are, because they turned readable footage into 4.5s shots.

If a cut is ever made for reach rather than for the brand, the data points to a sub-20s version: 2-3.5s shots, hard cuts, a 15+ word native-text first frame, natural or brighter grade, and the app still at 1x. The 39.5s film can stay as the pinned or "about" piece. It should be tested, not assumed. Reach here is borrowed from 16 established accounts, there is no retention data, and Alt. Ego's first own posts (n>=5, via `/posted` + `extract.py --local`) are what should overrule all of this.
