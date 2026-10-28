# Cross-account patterns (competitor-reels-lab, 2026-10-28)

**Corpus.** 158 reels from 10 sources: 148 public TikTok/YouTube posts (8 accounts) plus 10 Imprint Meta ads. **134 scored** against each account's own median over its last ~35 listed posts (`analyze.py`; `archetype_yt` excluded because its "median" is 2 posts at 5 views; ads have no public views). Every reel was watched as a 15-frame contact sheet (7 frames in the first 3s) and labeled by hand (`labels/*.jsonl`). Base breakout rate (>=2x own median) is 34%.

**Gate** (same as the startup-reels lab): a cell **holds** at n>=5, >=3 accounts and bootstrap P(direction) >= 0.90 or <= 0.10. Everything else is **open**. n<5 is **not evidence**. "Without outliers" reruns the cell after dropping the 3 posts above 20x (`cells_no_outliers.json`). Nothing here is causal, and Instagram is absent except Imprint's ads.

## Ranked mechanics (by evidence, strongest first)

| # | Mechanic | Cell | n / accts | Median reach (rest) | Effect | P | Within-account | Without outliers |
|---|---|---|---|---|---|---|---|---|
| 1 | **Engineer the response.** Every winner gives the viewer a job: send it to someone, comment your type, ask for a code, rate him. Reels with no visible share/comment mechanic almost never break out | share_mechanic = none_visible | 29 / 7 | **0.34x** (1.54x) | 0.22x | 0.000 | 6 of 7 accounts agree | 0.34x, P=0.000 |
|   | ...the explicit ask (18 of 25 are engagement asks: send / comment / code / rate, median 3.4x) | caption/on-screen ask present | 25 / 5 | **2.71x** (0.97x) | 2.81x | 0.999 | 5 of 5 | 2.71x, P=0.999 |
|   | ...the send-to version | share_mechanic = tag_a_friend | 16 / 4 | **2.33x** (1.00x) | 2.33x | 0.984 | 3 of 4 | 1.61x, P=0.924 |
| 2 | **A full sentence on frame one.** 15+ words of readable text at 0s. The 8-14 word middle is the worst place to be | hook words at 0s = 15+ | 44 / 6 | **1.75x** (0.92x) | 1.90x | 0.996 | 4 of 6 | 1.69x, P=0.992 |
|   | | hook words at 0s = 8-14 | 26 / 8 | **0.76x** (1.32x) | 0.58x | 0.005 | **8 of 8** | 0.76x, P=0.009 |
|   | | on-screen text = paragraph | 40 / 5 | **2.19x** (0.81x) | 2.70x | 1.000 | 4 of 5 | 1.83x, P=0.999 |
| 3 | **Platform-native caption text**, not designed type | text_style = native | 83 / 7 | **1.32x** (0.80x) | 1.65x | 0.955 | 4 of 5 | 1.14x, P=0.924 |
| 4 | **Hold the shot.** Median shot 1-2s loses; 3.5s+ and one-take win | median shot = 1-2s | 19 / 6 | **0.69x** (1.16x) | 0.59x | 0.005 | 3 of 6 | 0.69x, P=0.004 |
|   | | median shot = 3.5-8s | 51 / 7 | 1.16x (0.93x) | 1.25x | 0.901 | 4 of 7 | open |
| 5 | **A story / maker voice opens it** ("I made a game that...", "My bro needed to glow up...") | hook_type = story | 21 / 7 | **2.58x** (1.00x) | 2.58x | 0.928 | 5 of 7 | 2.58x, P=0.938 |

**Identity hooks** ("How [TYPE]s look after...", "how it feels to...") ran **3.01x** (n=16, 62% breakout, P=0.976) but in only 2 accounts (Dimensional, Co-Star), so the cell is **open** here. It is **holding** in the startup-reels lab (H01: 7.88x, n=14, 8 accounts). Two labs, ten different accounts, same direction: treat it as the strongest hook family we have.

**Leans (big effect, failed one gate):** the reacting face that doesn't talk (speaks_to_camera = no, 1.32x, n=83/8, P=0.907, drops to 0.846 without outliers); faceless with no person at all (1.35x, n=27/4, P=0.898). They pull in opposite directions, so neither decides anything.

## What did NOT separate in this corpus

| Question | Result | Read |
|---|---|---|
| Light vs dark grade | dark_moody 1.51x (n=18/3, P=0.755), light_natural 0.94x (n=80/8, P=0.474) | **Open.** The dark cells are The Pattern's space reels, whose reach moved 5x with the same grade (TEARDOWN-thepattern). This corpus gives **no reach argument for dark or for light**. The case against dark rests on the showcase lab (dark 0.37x, n=12/6, holding) and on Kenneth's own taste |
| Face on frame one | 1.07x (n=83/6, P=0.618) | Open. Same as the startup-reels lab inside brand accounts (H05b) |
| Product shown | never 1.10x vs 0-0.5s 0.62x (n=15/3, P=0.29) | Open, leaning the same way as startup-reels H06 |
| Recurring series | in series 1.04x vs not 1.16x | Open. Series are a production system, not a reach lever by themselves |
| Duration | <=15s 1.12x, 15-30s 1.35x, 30-60s 0.86x | Open. Startup-reels H04b (brand accounts <=15s 3.34x) still stands |

## Where this corpus disagrees with our earlier labs

| Claim | Earlier lab | This lab | Status |
|---|---|---|---|
| Original audio | startup-reels H14: original 2.99x (n=121) vs trending 1.02x (n=25), holding | original 0.69x (n=28/7, P=0.065); named tracks and reused sounds about 1.1x | **Conflict.** Here "original" is mostly long founder talk (Dimensional CEO, Status replies). Hold H14 as the rule for founder voice; for the brand meme lane, a reused sound is allowed. Our own posts decide |
| CTA | startup-reels H11: none 2.34x vs any 2.19x, no difference | any explicit ask 2.71x vs none 0.97x (P=0.999); the 18 engagement asks (comment / send / code / rate) median 3.4x across 4 accounts; the 7 install asks ("download", "learn more", "check in on the app") median 2.2x, carried by Imprint's 175-view YouTube | **Mostly not a conflict.** H11 counted any CTA, mostly "link in bio". The ask that wins here is the engagement ask; install asks are too few and too small-account to read |
| Cut rhythm | showcase rule 2: median shot 2.0-3.5s best for product showcases | 1-2s loses (0.59x); 3.5s+ and one-take best | **Different genre.** Product showcases want 2-3.5s; identity and confession reels want one take |

## Cross-account system read

1. **Most of the organic field is dormant.** Status's accounts stopped July 2025, Co-Star's August 2025, Umax's March 2024, Imprint's YouTube July 2024, Dimensional has 3 posts since August 2025. The Pattern and Finch are active and both are at 0.04-0.4x of their own medians this autumn. Imprint is the one competitor spending now, and it is spending on **paid** (Meta). The identity-app reel slot on TikTok/Reels is less contested today than it was a year ago.
2. **Nobody shows the product to win, unless the product is the content.** Of the 21 reels at 4x or better, the app appears in 6, all from Imprint's YouTube, where the "reel" is a lesson card cut from the app (and the account's median is 175 views). In the other 15 winners, across 6 accounts, the app never appears on screen. Umax's score card, the one strong product reveal outside Imprint, came as the payoff of a friend story (2.57x).
3. **The winners are cheap.** Dimensional's best series is one creator, one sound, 8.7 seconds. Status's best posts are a face and a paragraph. Co-Star's 59.9x post is stock-style horse footage and one line. Production value did not buy reach anywhere in this corpus; the costliest formats (Co-Star interviews, Finch event trailers, Dimensional's CEO series, Imprint's 127s animation) are among the weakest.
4. **Noise is huge at small numbers.** Imprint posted the **identical** "How to use contrasting" short twice, three weeks apart: 2,759 views (15.8x) and 73 views (0.42x). One post is never a verdict. Every hook gets posted twice before it is judged (startup-reels rule, now with a 38x demonstration).

## Lineage

`corpus.jsonl` (one row per reel, metadata + labels), `cells.json`, `cells_no_outliers.json`, `analyze_out.txt`. Rebuild: `python -I build_corpus.py <scratch>` then `python -I analyze.py` and `python -I analyze.py --no-outliers`. Media was downloaded at <=720p into the session scratchpad, read only by ffmpeg, and deleted after the contact sheets were made.
