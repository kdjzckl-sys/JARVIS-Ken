# Startup reels lab: notes (2026-10-07, ferrari)

69 rows from 12 accounts (9 TikTok, 3 YouTube Shorts). The tables below were computed at 65 rows. Adding Hevy (4 rows) moved the base breakout rate to 48%, identity hooks to n=8 / 16.5x / 75%, and product UI to n=7 / 0.36x / 29% against 2.4x without UI. The directions held. The results point in a direction but prove nothing: most cells have n < 15, and every label comes from the cover frame plus the caption, not from watching the full video. Data lineage is in `sources.md`.

> **v2 update (2026-10-07, later):** the baseline fix below is applied (analyze.py uses `account_median_views_listed`), the print crash is fixed, the corpus is 222 rows / 32 accounts, and claims now live in `hypotheses.md`. The numbers in this file are the 65-69-row v1 read; `FINDINGS.md` and `STRATEGY.md` v2 supersede them. Several v1 directions reversed (face, founder on camera, POV, 15s): see the table in STRATEGY.md.

## Read this before FINDINGS.md: the baseline in analyze.py is biased

`analyze.py` divides each video's views by the **median of that account's rows in the corpus**. Each account's rows are a stratified six-post sample: the top 3 of its last 35 posts, the median post and the bottom 2. So the in-corpus median lands between the third-best post and the median post. That deflates every ratio, and it makes the "base breakout rate" (23 to 25%) mostly a product of how the sample was drawn.

Every row now carries `account_median_views_listed`, the median of the account's last 35 posts, which is the real baseline. With that as the denominator, the base breakout rate (at least 2x the account's normal) is **46%**, which is what a sample built around top-3 contrasts should produce. **Proposed fix (not applied, the file is PRISM's):** in `analyze.py`, set `med = rs[0]["account_median_views_listed"]` when it's present, and keep the in-corpus median as the fallback.

A second bug: the `print(txt)` at the end of `analyze.py` crashes on Windows (cp1252 console, emoji in hook text). `FINDINGS.md` is written before the print, so the output survives. A one-line fix is `sys.stdout.reconfigure(encoding="utf-8")`. Under `python -I`, the `PYTHONIOENCODING` variable is ignored, so setting it won't help.

The design itself is a strength. Comparing the top 3 against the bottom 2 *inside the same account* is a clean contrast, because follower count, niche and posting period are held constant.

## What separated breakouts from duds (true baseline, n = 65 before Hevy)

| signal | stronger | weaker |
|---|---|---|
| Hook type | **identity** (n=7, median 23x, 71% break out); **POV** (n=10, 4.3x, 70%); secret, n=2 | question (n=12, 1.0x); contrarian, n=2 (0.25x); comment-reply, n=2 (0% break out) |
| Format | faceless B-roll (n=13, 5.6x); skit (n=7, 4.0x); meme (n=5, 4.0x); motion graphic, n=4 (12.6x) | street interview (n=7, 1.0x, the lowest-performing format with real n); talking head (n=12, 1.2x); podcast clip, n=1 (0.38x) |
| Length | **15s or under: 4.4x (n=18)** | 16 to 30s 1.0x · 31 to 60s 0.72x · over 60s 1.0x |
| Text overlay on the cover | yes: 2.0x (n=53) | no: 1.0x (n=12) |
| Face on the cover | none: 3.3x (n=35) | face: 1.0x (n=29) |
| Founder on camera | — | true: 0.73x (n=10). Small n, and confounded by Riley and Greg's long Shorts |
| Product UI visible | — | true: 0.32x (n=4, 0 breakouts) |
| CTA in caption or cover | none: 1.5x | any: 1.05x |
| Borrowed or trending audio | own or original sound: 1.7x | trending: 1.0x (n=15). This runs against TikTok folk wisdom. Treat it as noise until n grows |

What the winners look like: a **text overlay that names who the viewer is, or a POV, laid over atmosphere footage, 15 seconds or less, with no product UI and no CTA.**

## Reach and resonance are different outcomes

The top three ratios belong to Opal: 411x, 191x and 54x its 2.3K median, which works out to 954K views on a 10.9K-follower account. But its like rate is **0.2 to 0.6%**, and the 444K-view post drew 5 comments. That is pure FYP distribution with nobody stopping. Co-Star's identity meme at 60x has a **17.5% like rate**, about 30 to 80 times as much resonance per view. Gizmo's "memorise SO fast it feels illegal" sits at 5.8% and Greg's at 4.1 to 4.7%. **Score likes per view next to the reach ratio.** Otherwise the lab will learn to make Opal-style posts that reach people and leave them unmoved.

## Account-level reads (descriptive, not from the model)

- **Co-Star, the closest analog to Astra.** Every breakout is a *sign-specific identity meme*: "leo venuses rise" at 1.6M, "Aries as perfume notes" at 618K with 974 comments from people tagging their sign, and a #womeninmalefields trend-jack at 876K. Its 2025 street-interview series sits at 2K to 27K. Identity first-person or "you are X" overlays win. Asking strangers questions does not.
- **Cluely.** An episodic office-skit series ("Ep 9", "Ep 23") with "POV: your startup…" covers, at a 247K median and peaks of 4.3M. This is the founder-led-brand format that still works. Episode numbering is a retention mechanism.
- **Gizmo.** Faceless study-desk B-roll, slowed audio, 7 to 12s, mystery hooks ("SO fast it feels wrong"). The same hook text posted twice two days apart got 170.8K and 1.95K. **Audio and timing variance is huge, and one post per test proves nothing.**
- **Greg Isenberg.** His 2026 Claude/Obsidian explainer Shorts reached 460K to 830K, while his 2025 podcast clips sat at 7K to 20K on the same channel. Native explainers beat repurposed long-form clips by 40 to 100x.
- **Structured.** Its best post is earned media turned into a POV ("our app enters the Apple WWDC26 presentation"). Pop-culture identity ("A digital planner I think she would use", over Elle Woods) is second.
- **Umax.** Dormant since March 2024, so it comes off the rolling list. Historically it ran comment-reply and glow-up before/after posts to 0.2 to 1.2M views with about 1K comments each.
- **Clara.** Street interviews, 0.3K to 1.7K views. The weakest format in the corpus.

## Implications for Alt. Ego (for PRISM / ferrari concepts)

1. **Lead with identity hooks, not questions.** An overlay like "POV: you're a [type] and…" or "how it feels to be [X]" does the work Alt. Ego's own product does: it tells the viewer who they are. This is Co-Star's playbook, and it is native to Astra.
2. **Default to 15 seconds or under, faceless atmosphere with a text overlay.** That fits the free stack (FLUX start frames plus LTX animation) and the standing "premium, cinematic, dark, faceless" default. Founder-on-camera clips are not a reach format in this data. Keep them for trust and for the episodic series, not for cold reach.
3. **Keep product UI and CTAs off the reach posts.** Both lagged here (n is small).
4. **Run any episodic founder format the way Cluely does:** numbered episodes with a "POV: your startup…" cover.
5. **Test each hook at least twice.** Gizmo's 87x spread on identical hook text shows one post per variant can't be read.

## Open gaps

- **Accounts that returned NO LIST:** jayhoovy, isobellorna_, thedankoe, sabrina_ramonov, rizz.app, replika, calai, superpower. All eight failed within seconds of each other, right after a successful Hevy pull. That pattern points to a TikTok rate limit or soft block on the listing call, not to empty accounts. Some handles may also be wrong (Cal AI's official TikTok may not be `calai`). Retry after a cooldown, one handle at a time, and check each handle in a browser first. The real Stoic handle is also still unknown. Adding them roughly doubles n.
- Labels come from the cover frame only. Hook text spoken in the first second, cut rhythm and on-screen beats are unlabeled. A watch pass (or Kenneth clipping) would add `face_in_first_second` from the actual first frame.
- Instagram is not covered: view counts are login-walled.
- No "saves" or "shares" data. TikTok's metadata carries `repost_count`, but the corpus doesn't keep it. Worth adding to `build_corpus.py`.
