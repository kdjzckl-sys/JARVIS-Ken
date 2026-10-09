# Showcase playbook: editing rules for midas and pagani

Built 2026-10-07 from `cells.json`, `features.jsonl` and `lessons.json`, the outputs of this lab's analysis run (20:48). The corpus is 100 measured and labeled videos from 16 accounts. 75 of them show the product, across 15 accounts, and those 75 are the "showcase" set most rules below use.

**How to read a rule.** Reach is a post's views divided by its own account's median over 35 posts, so a 2x post doubled its account's normal. Effect is the cell's median reach divided by the median reach of every other post. P is the bootstrap P(cell median log-reach > rest), so 0.5 is a coin flip. Within-account is the same comparison made inside each account that has posts on both sides; k is the number of such accounts. **A cell with n<5 is an anecdote** and never sets a rule.

**What this data cannot tell you.** It is views only. There is no watch time, hold rate or completion, so any claim about readability or retention is untested here. Every number is borrowed from other brands' audiences, because Alt. Ego has posted 0 reels. Nothing here is causal. The design limits are in "Where the data is weak" at the bottom.

## Tier 1: rules (passed the lesson gate)

The gate: pooled P >= 0.90 or <= 0.10, n >= 5 across >= 3 accounts, and pooled and within-account agree on direction. Rules are ranked by effect size. A losing effect is ranked by its inverse, so 0.31x ranks as 3.2x.

| # | Rule | Cell | n / accts | Median reach (rest) | Effect | P(better) | Within-account |
|---|---|---|---|---|---|---|---|
| 1 | **Put 15+ words on the first frame.** One full sentence or a POV line, readable in the first second. | first_frame_words = 15+ | 9 / 6 | 11.36x (1.84x) | 6.17x | 0.992 | 16.26x, k=6, 83% agree |
| 2 | **Hold each shot 2.0-3.5s (median).** Shorter is not better: <1.0s and 1.0-2.0s both lose (see Tier 2). | median_shot_length = 2.0-3.5s | 16 / 8 | 5.81x (1.71x) | 3.40x | 0.977 | 2.3x, k=8, 75% agree |
| 3 | **Never reveal the product at 2-5s.** Show it in the first frame, or hold it past 5s behind a hook. | product_first_appears = 2-5s | 18 / 9 | 1.0x (3.2x) | 0.31x | 0.082 | 0.22x, k=9, 78% agree |
| 4 | **No dark grade.** Shoot and grade natural; dark loses. | grade = dark | 12 / 6 | 1.04x (2.82x) | 0.37x | 0.038 | 0.25x, k=6, 67% agree |
| 5 | **No lifestyle b-roll as the format.** Mood footage without the product or a person doing something loses. | format = lifestyle_broll (all posts) | 13 / 6 | 0.94x (2.12x) | 0.44x | 0.013 | 0.18x, k=6, 83% agree |
| 6 | **Use platform-native text** (the TikTok/IG caption style), not a designed headline. | text_style = tiktok_native | 26 / 10 | 3.93x (1.82x) | 2.16x | 0.911 | 1.62x, k=7, 57% agree |
| 7 | **Open on meme-format text** when the idea allows it. | hook = meme_text | 7 / 5 | 3.95x (1.93x) | 2.05x | 0.977 | 4.11x, k=5, 60% agree |
| 8 | **Prefer a plain screen demo** (the recording is the video) over a mockup animation. | format = screen_demo (all posts) | 7 / 4 | 3.77x (1.96x) | 1.92x | 0.901 | 1.17x, k=4, 75% agree |

Six of the eight rules hold their direction at P >= 0.90 or <= 0.10 after dropping posts above 100x reach, which are likely paid, boosted or event-driven. Two soften:
- **Rule #6** slips to P=0.862 without them (3.2x vs 1.58x, n=23). Treat it as a strong lean, not a law.
- **Rule #3** slips to P=0.166 (1.0x vs 1.84x, n=17), though the within-account result holds at 0.22x across 9 accounts.

**Left out on purpose:** hook = visual_spectacle (5.8x vs 1.93x, n=11/7, P=0.903) passed the gate but is marked FRAGILE. Without the >100x posts it is 1.75x vs 1.71x (P=0.527). It is a ChatGPT/Canva launch-day effect, not an editing rule.

## Tier 2: leans (big effect, did not pass the gate)

Use these to break ties. Do not cite them as findings.

| Lean | Cell | n / accts | Median reach (rest) | Effect | P | Within-account | Why it is only a lean |
|---|---|---|---|---|---|---|---|
| Put a human on screen (face or hands) | human = none | 20 / 9 | 1.67x (3.36x) | 0.50x | 0.116 | 0.2x, k=7 | P just misses 0.10. Face is 3.36x (n=45/12, P 0.804), hands 3.94x (n=10/4) |
| Avoid median shots of 3.5-6s | median_shot_length = 3.5-6s | 7 / 4 | 0.55x (2.08x) | 0.26x | 0.334 | 0.39x, k=4 | n=7. The pooled P is weak but the median gap is the largest of any shot cell |
| Product at 0.5-2s (a beat of hook, then product) | product_first_appears = 0.5-2s | 5 / 4 | 13.15x (2.02x) | 6.51x | 0.684 | 3.02x, k=4 | n=5, wide spread |
| Product after 5s (hook carries the open) | product_first_appears = >5s | 27 / 12 | 3.6x (2.0x) | 1.8x | 0.814 | 2.8x, k=10 | Pooled P under 0.9 |
| Small text, centered | text_size = small / text_place = center | 36/15 · 34/13 | 3.4x (1.5x) · 3.4x (2.02x) | 2.27x · 1.68x | 0.831 · 0.785 | 1.72x k=9 · 3.58x k=10 | Under 0.9. Top-placed text: 2.02x vs 3.4x (P 0.241) |
| Skip mockup-motion formats | format = mockup_motion | 6 / 4 | 0.8x (2.02x) | 0.40x | 0.159 | 0.28x, k=4 | n=6 |
| Don't cold-open on the product UI | hook = product_cold_open | 13 / 7 | 1.64x (2.47x) | 0.66x | 0.143 | 0.32x, k=6 | P 0.143 |
| A 1-6 word first frame underperforms | first_frame_words = 1-6 | 23 / 10 | 1.86x (3.01x) | 0.62x | 0.216 | 0.7x, k=9 | The flip side of rule #1 |

## The nine levers Kenneth asked about

**1. Shot length.** This is rule #2: target a 2.0-3.5s median shot. Measured pacing by reach tercile backs it: top-tercile posts have a median shot of 1.83s and 4.0 cuts per 10s, bottom-tercile 1.58s and 5.25. The other cells all trail the rest: 1.0-2.0s is 0.84x (n=32/13), <1.0s 0.71x (n=12/7), >=6s one-take 0.82x (n=8/4) and 3.5-6s 0.26x (n=7/4). The best posts are neither frantic nor slow.

**2. Cuts in the first 3s.** **No rule.** 0 cuts is 3.09x vs 2.0x (n=30/14, P 0.75), but within-account it is 0.91x across k=13 with only 31% agreeing. Pooled and within-account point opposite ways, which means account mix is driving it. 3+ cuts is 1.53x vs 2.05x (n=12/8, P 0.283). Don't spend effort on this lever.

**3. When the product first appears.** This is rule #3: never at 2-5s. The first frame is neutral (0s: 2.12x vs 2.02x, n=25/11, P 0.522, within 0.96x k=10). The Tier 2 leans favour after 5s, behind a hook, or 0.5-2s.

**4. Framing.** **No rule; every cell is confounded.**

| Framing | n / accts | Median reach (rest) | P | Within-account | Note |
|---|---|---|---|---|---|
| laptop | 13 / 6 | 3.91x (2.0x) | 0.788 | 0.62x, k=5 | Flips sign within-account |
| floating_ui | 19 / 6 | 2.24x (1.93x) | 0.649 | 0.18x, k=4 | Flips sign within-account |
| screen_full | 16 / 9 | 1.76x | 0.215 | 0.38x | |
| phone_in_hand | 15 / 7 | 1.64x | 0.283 | 1.74x | |
| zoom_crop | 8 / 4 | 1.75x | 0.339 | 5.23x | |
| phone_mockup | 4 / 3 | 170.18x | n/a | n/a | **Anecdote** (n=4). Driven by >100x posts, ignore |

Framing is the first A/B to run on our own posts (LESSONS.md).

**5. Text style.** Rules #1 and #6: 15+ words, platform-native, small and centered. The alternatives all trail: designed_headline 2.0x vs 2.43x (n=17/8, P 0.319), kinetic_captions 1.37x vs 2.18x (n=11/6, P 0.195), large text 1.0x vs 2.24x (n=5/3). Font: platform_sans 3.2x (n=37/12, P 0.767); serif is n=1 (anecdote), handwritten n=2 (anecdote).

**6. Transitions.** **Hard cuts are the default, and nothing beats them.** Hard cut is 64 of 75 showcase posts at 2.06x vs 2.05x (P 0.515), which is no effect either way. The labeled soft cell is n=4 (anecdote, 1.93x). From the measured detector, only 4 of 72 measured showcase posts (2 accounts) have >=30% soft transitions, at 1.18x vs 2.12x. That is also too thin to rule on, but it means a fade-everything edit sits outside what working accounts post. one_take is 2.82x (n=7/5, P 0.593), a weak lean.

**7. Duration.**

| Duration | n / accts | Median reach (rest) | P | Within-account | Note |
|---|---|---|---|---|---|
| <=10s | 12 / 7 | 3.07x (1.86x) | 0.809 | 1.42x, k=6 | Best lean |
| 10-20s | 22 / 11 | 3.01x (2.0x) | 0.677 | 0.56x, k=11 | Disagrees within-account |
| 20-35s | 18 / 12 | 1.32x (2.12x) | 0.294 | 0.79x | |
| 35-60s | 18 / 8 | 1.67x (2.82x) | 0.117 | 0.7x, k=8 | |
| >60s | 5 / 3 | 30.12x | 0.748 | | **Confounded**: 2 of the 5 are ChatGPT launch films at 375x and 256x (event-driven) |

**Rule of thumb, not a gated rule:** cut showcase posts to 20s or less. 20-35s and 35-60s both trail the rest, so trimming a 40s cut to 30s does not reach a winning bucket.

**8. CTA and "link in bio".** **No data.**
- On-screen link_in_bio CTA is n=2 (anecdote, median 36.15x). It is the midpoint of one 71.7x Tiimo post and one 0.59x Browser Company post, so it means nothing.
- "Link in bio" in the caption is n=1 (a 589.9x Canva post, anecdote).
- A share prompt in the caption is n=3 from 1 account (anecdote).
- No sampled post put a URL on screen, so URL vs "link in bio" is untested.

Choose on product grounds (IG captions don't hyperlink) and test on our own posts.

**9. Audio.** **No rule.** Music or unknown audio is 2.14x vs 2.0x (n=46/14, P 0.486) and voice is the mirror image. Within-account, voice is 3.1x (k=10, 60% agree), a lean toward a voice track. The speech-rate cells are n=5-6 from 1-3 accounts (anecdotes). Loudness by tercile is descriptive only: top -16.4 LUFS, bottom -17.9, corpus median -18.0.

## Where the data is weak or confounded

- **launch_film.** It is 1.73x vs 2.02x pooled (n=10/3, P 0.395) but 14.57x within-account. That within number rests on **k=2** accounts. The format's posts are ChatGPT (375x, 256x, 1.37x), Notion (5.8x) and six Linear YouTube films (0.55-4.36x). It is a brand-event effect, so do not read it as a format rule. The launch_film cohort (n=6, 1 account) is 1.58x.
- **Account mix.** Three framing cells and the cuts-in-first-3s cell flip sign within-account. Big brands (ChatGPT, Canva, Strava, Notion) dominate the >100x tail.
- **No retention data.** Reach is views. Readability, hold rate and completion are untested. LESSONS.md lists the first own-account tests: framing, product timing and UI playback speed.
- **Labels are one annotator's read** of contact sheets. Text_size, grade, hook and format are judgment calls; measured fields (shot length, cuts, TI, Y, LUFS) are not.
- **UI playback speed is a dead heat.** readable 2.05x vs fast 2.06x (n=51 vs 24, P 0.50), with fast at 2.07x and readable at 0.48x within-account (k=11). Keeping footage near 1x speed is not contradicted by reach. It is just not the lever; shot length is.
- **Borrowed audience.** 16 established accounts, 0 Alt. Ego posts. Once `/posted` + `python extract.py --local` give an `altego` cell with n>=5, it overrides the external one.

Rerun: `python os/altego/showcase-lab/run.py` (all), `--no-collect`, or `--analyze` (Class C, no network). This file is hand-written from the run outputs. Regenerate it when LESSONS.md changes.

## Proposed wiring (needs Kenneth's approval)

One line to add to `.claude/agents/ferrari.md`, as the last bullet under `## Rules`. **Not applied.**

```
- **Showcase playbook is the edit spec.** Before writing any product-showcase shot list, read `os/altego/showcase-lab/PLAYBOOK.md` and `LESSONS.md`; cite the rule (n, accounts, effect, P) behind each pacing, text, framing and duration call, and flag any departure from a Tier 1 rule as a deliberate test.
```
