# Alt. Ego short-form strategy v2, from the startup-reels lab (2026-10-07)

Supersedes v1 (69 rows / 12 accounts). Evidence: `corpus.jsonl`, **222 posts from 32 accounts** (TikTok + YouTube Shorts, public yt-dlp metadata, cover-frame labels), scored by `analyze.py` against each account's own median over its last ~35 posts. Tables: `FINDINGS.md`. Claim-by-claim status, n and history: `hypotheses.md` (the ledger). Every number below names its FINDINGS section and n; **a cell under n=5 is marked "not evidence" and carries no weight**. Nothing here is causal.

Read this first: five limits.
1. Each account is a stratified 6-8 post sample (top 3, median, bottom 2). It shows what separates an account's best posts from its worst, not how often anything happens. Base breakout rate is 54% (>=2x own median), so only compare cells to each other.
2. 17 of the 32 accounts are `founder_creator` (128 of 222 rows). The corpus now over-represents established educators (57K to 15.5M followers). Alt. Ego starts at zero. Ratios are vs each account's own median, so size drops out, but audience-trust does not.
3. Labels come from the cover frame + caption, not a full watch. YouTube covers are 16:9 pillarboxed thumbnails, so labels there are coarser.
4. No Instagram data (login-walled, skipped). Our north star is IG reach. Everything here is a TikTok/Shorts hypothesis until our own posts say otherwise.
5. Share rate (repost_count / views) exists only for TikTok rows (95 of 222). Cells with shares are small.

## What moved vs v1 (the ledger did this, not taste)

| v1 claim | v1 evidence | v2 evidence | now |
|---|---|---|---|
| Faceless beats a face on the cover | 3.3x vs 1.0x, n=39 vs 29 | all rows: face 2.66x (n=161, 27 accts) vs no face 1.06x (n=58, 18). Split by account family below | **killed** (H05). It was an account-family confound |
| Founder on camera lags on reach | 0.73x, n=10 | on camera 3.09x (n=113, 20 accts) vs 1.02x (n=66, 20 accts) | **killed** (H12) |
| 15s or under beats longer | 4.4x, n=20 | all rows 2.70x (n=32, 14 accts) vs 2.27x: not separable. Holds **inside brand accounts only**: 3.34x (n=21, 9 accts) vs 1.0x or lower in every longer bucket | narrowed (H04b holding, H04 open) |
| POV hooks beat normal | 4.04x, n=11 | 2.77x (n=15, 8 accts), 60% breakout vs 54% | **dropped to open** (H02) |
| Identity hooks win | 16.5x, n=8 | 7.88x (n=14, 8 accts), 86% breakout vs 52% | **holding, stronger evidence** (H01) |
| No CTA on reach posts | 1.5x vs 1.05x | none 2.34x (n=169) vs any 2.19x (n=53): no difference | **unsupported** (H11 open, P=0.49). Dropped as a rule |
| Product UI lags | 0.36x, n=7 | 1.07x (n=15, 5 accts) vs 2.51x (n=201), P=0.82 | still open, leaning negative. Kept as a default, not a law (H06) |
| Contrarian hooks | n=2, not evidence | 0.29x, 31% breakout (n=13, 7 accts) | **new: holding as a laggard** (H18) |

## The one structural finding

**Person-led accounts and brand accounts play different games.** Inside person-led accounts (founder_personal + founder_creator), a face on the cover is 3.22x (n=124, 20 accts, 62% breakout) vs 1.06x without (n=22, 10 accts, 32%) (`person_face`). Inside brand accounts, face vs faceless is 1.99x (n=37, 7 accts) vs 1.39x (n=36, 8 accts), and the bootstrap cannot separate them (H05b open, P=0.44). So "faceless wins" has **no support**; "the person is the account" does.

The second half of that finding is the part that matters for founder-led marketing: founder-cameo-on-a-brand-account (`founder_led_brand`: Cluely, Clara, Umax) ran 1.20x, 39% breakout (n=18, 3 accts) while person-led `founder_creator` ran 2.64x, 59% (n=128, 17 accts) (`account_type`). Only 3 brand accounts: directional. But it points one way: **the founder should have his own account, not just appear on the brand's.**

## Lanes and mix

Two accounts, two jobs. Kenneth builds and posts every piece by hand; agents draft overlays, stills, shot lists and the weekly readout, and never appear on camera.

| Lane | Account | Job | Format spec (cell) | Share of posts |
|---|---|---|---|---|
| **L1 Archetype memes** | Alt. Ego brand | Strangers see themselves and send it | Identity-line overlay in the first frame (identity n=14, 7.88x; inside brand accounts n=8, 4 accts, 16.45x, 75% breakout; `brand_hook`). 15s or under (brand <=15s n=21, 3.34x; `brand_dur`). Text overlay on (n=183, 2.58x vs 1.07x, n=39; H10 holding, P=0.92). Own or original audio (n=121, 2.99x) over trending (n=25, 12 accts, 1.02x; H14 holding, P=0.91). Cover: face or faceless, your call, **the data does not pick** (H05b). Default faceless for the brand look, not for reach | ~55% (16 of 30) |
| **L2 Founder episodes** | Kenneth's personal account | Reach and trust from a person, not a logo | Kenneth on camera, face on the cover (person_face above). 31-60s (person <=15s n=11, 5 accts, 1.00x; 31-60s n=76, 18 accts, 3.14x; `person_dur`). Original voice. Numbered series (episodic n=8, 4 accts, 4.22x, like rate 9.0% vs 4.0%; H13 open, P=0.81: a test, not a rule) | ~40% (12 of 30) |
| **L3 Chasing Greatness** | Brand | Tone and brand film | One 12s montage per fortnight, no UI, text overlay. **No cell in the corpus supports or refutes it** (closest analog: faceless_broll n=17, 7 accts, 1.77x, 47% breakout). It stays at ~5% until it earns a place | ~5% (2 of 30) |

Why L1 still leads the brand account: identity is the only hook type holding in both families (brand n=8, P=0.97; person n=6, 4 accts, 5.22x, 100% breakout, P=0.94, medium; `brand_hook`, `person_hook`) and it does what the product does: names who you are. Closest analog stays Co-Star (v1 table: sign-specific identity memes, 17.5% like rate on its 60x post).

## Founder-led playbook (L2)

**What founder content is for, and what it is not.** v1 said founder-on-camera was a trust format and not a reach format. The data killed the second half: on camera 3.09x vs 1.02x (n=113 vs 66, 20 accts each; H12 killed). Founder posts are a reach lane **when the person is the account**. What the corpus does **not** measure is conversion (follower to intake start); treat the trust claim as unproven and measure it (see kill rule).

On a founder-personal account (Jay Hu / Stan, Zach Yadegari / Cal AI, Pieter Levels), the founder on camera ran 4.13x, 67% breakout (n=15, 3 accts) against 0.75x, 0% on the same accounts' off-camera posts (n=5, 2 accts) (`personal_on_cam`; H16 holding, P=0.96). n=5 on the weak side and 3 accounts: medium confidence at best.

**Episode format** (all hypotheses; hook-text tests need two posts each):
1. **Cover (frame 1, readable in 1s):** Kenneth's face + one overlay line that is identity or a number: "Building Alt. Ego, Ep 4: I took my own test". Identity beats question: question n=26, 12 accts, 2.07x (H03 open); contrarian n=12, 6 accts, 0.46x inside person-led accounts (`person_hook`). **Do not open with a contrarian line** ("stop being X", "never say this").
2. **0-3s:** the claim, spoken, in Kenneth's own voice and original sound.
3. **Body, 30-60s:** one thing only. Rotate four episode types: (A) "I took my own test", archetype + shadow revealed on camera; (B) "what [N] people got", the real aggregate from the dashboard; (C) build log, what broke this week; (D) one thing learned about one archetype. A UI cut of 3s or less is allowed after second 10; UI-on-cover is not (H06).
4. **Close:** one sentence. Link goes in the pinned comment. CTA on screen is neither required nor harmful (none 2.34x, n=169 vs 2.19x, n=53).
5. **Numbers on camera are real or absent.** Pull them from the dashboard the same day. No rounding up, no "thousands".

**Cadence (assumption, not a corpus finding):** 3 episodes a week. The corpus has no cadence cell (we hold 35 listed ids per account, no timestamps). 12 episodes in 4 weeks is enough to cross the n=5 floor on one cell per episode type.

**Founder + brand cross-pollination:** the brand account reposts the best episode weekly (native upload, not a link). The personal account pins the archetype meme that performed best. Each lane's metric is scored on its own account (separate medians).

## Reach vs resonance guard

Reach without resonance is a trap. Opal's 411x post (v1) earned a 0.2-0.6% like rate; Superpower's 559K-view ad posts here ran ~0.07% (400 likes on 559K; `account_type` brand_ugc n=8, 1 acct, like rate 0.1%, flagged paid-looking). Every post is scored on **reach ratio** (views / our own median) **and** like rate **and** share rate. Keep a hook only if all hold. Our lane-1 floor: like rate >= 2% (corpus cells run 2-6%, e.g. `cta` none 4.2%, n=169) and share rate above our own lane median once n>=5 (corpus share-rate medians are 0.1-0.4%, tiny: n=95).

## Hook bank: 20 archetype-meme overlays (L1)

All are identity or list/secret forms (the hook types with the best cells: identity n=14 7.88x; list n=11, 8 accts, 4.13x, H20 open; secret n=5, 4 accts, 8.13x, **borderline evidence**). None is tested; each is a hypothesis and **gets posted twice** with different footage or audio. Archetype names are only those in `os/altego/MEMORY.md` (Sovereign, Sage, Rebel, Explorer, Creator, Innocent, Jester); confirm the other five against the live engine before use. Overlay is the on-screen line; footage is faceless atmosphere or a list graphic Kenneth cuts.

| # | Overlay (first frame) | Form | Footage idea |
|---|---|---|---|
| 1 | how it feels to be a Sovereign when the plan changes | identity | empty boardroom, one chair |
| 2 | the Rebel's shadow at 2am | identity | neon street, rain |
| 3 | Sages don't forget. they archive. | identity | library stacks, slow push |
| 4 | you're a Creator if your camera roll is 4,000 unfinished ideas | identity | thumbnail grid scrolling |
| 5 | Innocent energy: still believes the group chat will make a plan | identity | phone glow, empty room |
| 6 | Jesters: funniest in the room, quietest in the car after | identity | night drive, dashboard |
| 7 | the Explorer says "just a quick look" and loses four hours | identity | map, drifting cursor |
| 8 | each archetype as a gym split | list | seven-card graphic |
| 9 | each archetype at 11:58pm on Sunday | list | seven-card graphic |
| 10 | what each archetype does with a text left on read | list | seven-card graphic |
| 11 | the 12 archetypes, ranked by who replies in 3 minutes | list | ranked graphic |
| 12 | you're not lazy. you're a Sage waiting for enough information | identity | slow desk shot |
| 13 | Rebels read the rules once, to know which one to break | identity | torn paper, macro |
| 14 | Creators don't have a motivation problem. they have a finishing problem | identity | unfinished sketches |
| 15 | what your archetype will never say out loud | secret | muted audio, mouth shut (stock, not a face of ours) |
| 16 | how your archetype handles money (nobody asks) | secret | coins, shallow focus |
| 17 | each archetype's Sunday-night routine | list | seven-card graphic |
| 18 | how it feels to be told what you already knew about yourself | identity | mirror, fog |
| 19 | the Sage in the gym reads the whole program before set one | identity | gym wide, chalk |
| 20 | Rebel + Sovereign in the same room | identity | two silhouettes, one doorway |

Pick the 8 to test first from the archetypes beta users actually got (dashboard, once there are completions to count). Benchmark note: Sovereign + Sage absorb 49% of synthetic results, so the common archetypes have the biggest audience and the least novelty.

## 4-week calendar (30 posts: L1 16, L2 12, L3 2)

Kenneth posts by hand; `/posted altego` right after each post; views, likes, comments, shares, saves go into the store at +72h.

| Week | L1 brand memes (4/wk) | L2 founder episodes, personal acct (3/wk) | L3 |
|---|---|---|---|
| **1** | Hooks 1, 2, 8, 12 (first pass of 4 hooks) | Ep1 type A (take my own test), Ep2 type C (what broke), Ep3 type D | Chasing Greatness v7 (HD) or v6; register with `/posted`; cross-post to the LinkedIn page |
| **2** | Hooks 1, 2, 8, 12 **again** (second pass, new footage/audio) | Ep4 A (a friend's archetype, with consent), Ep5 B (real aggregate, if >=20 completions), Ep6 C | none |
| **3** | Hooks 3, 9, 13, 15 (first pass of 4 new) | Ep7-9: the type that did best in weeks 1-2 twice + one new | Second Chasing Greatness cut only if wk-1 clears 1.0x |
| **4** | Hooks 3, 9, 13, 15 again | Ep10-12: same rule | none |
| **Readout (end of wk 4)** | Rerun `analyze.py`. 30 own posts is past the n=20 line, so `altego` starts to outrank the external corpus for any cell with n>=5 of ours | | |

Dependency carried from v1: the dashboard showed 14 started the intake in 7 days and 6 quit at the birth-chart step. Reels will send cold traffic into that step. Make time of birth optional before L1 scales; it is an app change and a separate job.

## Kill rule per lane

Scored on **reach ratio** (views / that account's own median of our posts) via the `altego` slot in `analyze.py`. All thresholds are decisions, not corpus findings. Our medians do not exist until 3 posts per account have views.

| Lane | Check at | Kill / cut if | Else |
|---|---|---|---|
| **L1 memes** | 16 posts (8 hooks x 2) | Lane median ratio < 1.0x **and** fewer than 25% of posts reach 2x **or** median like rate < 2% (reach without resonance). Also kill any **single hook** whose both posts are < 0.7x | Keep the hooks that cleared 2x on both posts; make 4 more variants of the same overlay form |
| **L2 founder** | 8 episodes | Lane median ratio < 1.0x **and** no episode >= 2x -> cut to 1 a week and stop numbering. If ratio is fine but intake starts per 1,000 views is 0 across 8 episodes -> it is a reach lane, not a trust lane, so re-label it | Double the best episode type. Needs a tracked link (UTM) on the pinned comment so conversion is measurable; **not verified that one exists** |
| **L3 Chasing Greatness** | 2 posts | Both < 1.0x -> fold the visual style into L1 and stop making standalone brand films | Keep at one a fortnight |
| **Whole plan** | 20 own scored posts | Any claim where our own cell (n>=5) points the opposite way to the external ledger: **our data wins**, the plan is rewritten that week | Ledger rerun: `python -I analyze.py` |

## The learning layer (how this stays honest)

- `analyze.py` is deterministic, offline, idempotent. It writes `FINDINGS.md`, `hypotheses.json`, `hypotheses.md`.
- Ledger rule: **holding** = n>=5, >=3 accounts, bootstrap P(direction) >= 0.90. **killed** = same, P <= 0.10. Otherwise **open**. Status is computed, never hand-set. Each claim keeps its history.
- `altego` slot: reads `areas/content/altego/performance.jsonl` (the `/posted` store; empty today) plus `altego-labels.json` (our hand labels by post id). At >= 20 scored own posts, any claim with n>=5 of ours is judged on our rows and the external result is kept as `prior`.
- To grow the corpus: `python -I collect.py tiktok <handle>`, `python sheets.py tiktok_<handle>`, label via `mklabel.py`, `python build_corpus.py corpus.jsonl`, `python -I analyze.py`.

## Where I'm uncertain

- Whether a cold, zero-follower founder account behaves like an established creator's account. The founder cells are mostly 57K-15M-follower accounts. The first 8 episodes are the test.
- Founder accounts that failed or were excluded (see `sources.md`) mean the `founder_personal` cell is only 3 accounts (n=20).
- Instagram. Every number here is TikTok / YouTube Shorts.
- The ledger's "holding" labels at n=5-8 (street interview, secret) rest on 3-4 accounts. Treat as leads.

## Addendum 2026-10-09: the three-lane cadence (PRISM)

Decision 2026-10-08 (kill check 2026-10-25) replaced the 4-week calendar above with 3 reels a day. Kenneth's call on 10-09: founder reels go on his personal account, and D2C and meme go on @altdotego. The plan of record is `os/altego/marketing/2026-10-09-to-15-slate.md`. The lanes table gains a fourth row:

| Lane | Account | Job | Format spec (cell) | Share of posts |
|---|---|---|---|---|
| **D2C** | Alt. Ego brand | Show what the free read and the app actually give you, and ask for the read | Real screens at about 1x (showcase rule 8, screen demo 1.92x), and every claim checkable in the live app. Frame 1 is a 15+ word native-text identity line, never UI: H06 (product UI lags, 1.07x vs 2.51x, n=15/5 accts, P=0.82) is **open but leaning negative**, and it rules out UI on the cover. The product enters at 0.5-2s or after 5s, never 2-5s (showcase rule 3, 0.31x). <=15s (H04b, 3.34x), with the pinned 39.6s launch film as the one exception. Natural grade on product cuts (showcase rule 4, dark 0.37x). CTA "take the free read. link in bio." with its own `?via=` tag | 1/3 (7 a week) |

- **D2C is the lane the external data trusts least,** which is why it's measured on our own posts instead of skipped. Its own metric is `?via=` intake starts per 1,000 views at 7d, with views second.
- **L1 memes and L2 founder episodes** keep their specs above, at 7 a week each.
- **Comparisons:** founder vs the other two lanes is now also an account comparison. Only D2C vs meme is a clean same-account lane comparison.
