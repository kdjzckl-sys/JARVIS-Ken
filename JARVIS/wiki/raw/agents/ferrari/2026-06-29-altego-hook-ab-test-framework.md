---
agent: ferrari
query: A/B test measurement framework for Alt. Ego week 1 — H1 ("Wrong Character") vs H3 ("Someone Noticed"), decision rules and data collection
date: 2026-06-29
mode: create
platforms: [instagram, tiktok]
subject: Alt. Ego hook A/B test framework — H1 vs H3 decision protocol
top_finding: The metric that separates H1 from H3 is not aggregate engagement but DM inflow vs comment type. H1 generates argument-style comments (FYP distribution signal). H3 generates personal-share DMs (Brotherhood-readiness signal). These are different buyer moments — the data determines which to lead with in Week 2.
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: []
  fully_blocked: []
  notes: "Create mode. Grounded in: Ferrari Jun-29 7-concept batch (H1/H3 candidates), Ferrari Jun-20 Rosebud/Cal AI platform mechanics, Ferrari Jun-20 creator-seeding spec."
---

# Alt. Ego — Hook A/B Test Framework: H1 vs H3

## TL;DR
Run C1 (H1 "Wrong Character") and C3 (H3 "Someone Noticed") on TikTok within 48h. Read DMs vs comment type after 72h. That single signal tells you which buyer moment the audience is in — and which hook leads Week 2.

## Reference list (refreshed this run)
- **Still on:** Cal AI, Cluely, Rosebud, Momo, Finch, Cursor, Lovable, Perplexity
- **Added:** none
- **Dropped:** none (same batch as Jun-29 brief)

---

## The question this test answers

H1 and H3 are not stylistically different — they target different buyer moments:

| Hook | Buyer moment | What it catches |
|------|-------------|-----------------|
| H1: "You're not undisciplined. You're running the wrong character." | Mid-self-criticism — the person feeling stuck and blaming effort | Reframe hooks reach someone in active cognitive dissonance about their gap |
| H3: "What if someone actually noticed when you didn't show up?" | Post-gap awareness — the person who already knows the gap but hasn't made it social | Accountability hooks reach someone ready for the Brotherhood layer |

Running both back-to-back tells you where the majority of the audience is right now. That's the Week 2 headline.

---

## Test protocol

### Setup (before posting)

1. **TikTok only for the primary read.** IG is the secondary. TikTok's engagement signals are faster (FYP decision in 24–48h) and less biased by existing follower composition (account is new, so FYP reach > follower reach for both posts).
2. **Post window:** C1 on Day 2–3 of the week (after C4 baseline). C3 within 48h of C1. Same time of day (±30 min) to control for algorithm timing.
3. **No cross-posting during the test window.** Don't post C1 to IG until TikTok has 48h of data. Cross-posting muddies the TikTok signal.
4. **No story / bio-link push during the test.** Let the posts find their audience organically.

---

### Metrics to collect (TikTok, 72h post-publish)

**Primary metrics (read these first):**

| Metric | Where to find it | H1 signal | H3 signal |
|--------|-----------------|-----------|-----------|
| Comment/view ratio | TikTok creator studio → Video details | High → mechanism-reframe is landing | Low → hook is more reflective than reactive |
| DM inflow (count) | DM inbox, manual count | Low | High → Brotherhood hook is reaching people ready to act |
| Comment type | Read 10–20 comments manually | "Not undisciplined, I've been X" / "wait this is me" = reframe landed | "I need this" / "who's in your circle" / name-drops = Brotherhood landed |

**Secondary metrics (read after primary):**

| Metric | H1 signal | H3 signal |
|--------|-----------|-----------|
| Saves/view ratio | Lower (saves = archive/inspiration, not reframe) | Higher (people save to send to their circle) |
| Watch-through % | Lower if the hook doesn't retain past shot 1 | Higher if Brotherhood shot (silhouette circle) holds retention |
| Profile visits post-engagement | Similar for both | — |

---

### Decision rules (72h after C3 posts)

**H1 wins if:**
- C1 comment/view ratio > C3 comment/view ratio by ≥ 20%
- C1 comments include reframe responses ("I thought it was discipline too")
- C1 profile visits > C3 profile visits (reframe drives curiosity about the platform)

**H3 wins if:**
- C3 DM inflow > C1 DM inflow (even 2–3 DMs vs 0 is significant at this account size)
- C3 saves > C1 saves (Brotherhood/share intent)
- C3 comments include social-accountability language ("need this for my group")

**Both underperform (< 0.3% comment rate, 0 DMs, < 30% watch-through):**
- Not a hook-type failure — a production failure. Check: first-frame text resolving under 1.5s, audio audible, mobile text legible. Fix production before diagnosing the concept.
- Fallback: run C4 ("Stop Optimizing") variant with trending audio to test whether the account has audience or a production problem.

**Tie (similar metrics on both):**
- Default to H3 as the lead for Week 2. Brotherhood hooks have a longer tail (they generate DMs that convert to warm leads for the waitlist) vs reframe hooks that spike and fade. A tie means the mechanism isn't weak — the Brotherhood layer just compounds better.

---

### What to brief Midas on after the test

After reading the 72h data:

**If H1 wins:**
- Brief Midas: H1 "Wrong Character" is the leading hook. Week 2 concepts should lead with the reframe → then reveal the platform. The mechanism is the promise, the platform is the proof.
- Secondary brief: draft a C1 IG Reels version optimized for saves (longer caption, slower cuts, save-bait CTA) since IG audience likely skews mid-funnel.

**If H3 wins:**
- Brief Midas: H3 "Someone Noticed" is the leading hook. Week 2 concepts should lead with social-proof-of-self → then reveal the Brotherhood layer. The circle is the promise, the platform is the delivery mechanism.
- Secondary brief: draft a DM follow-up template for Kenneth to send to the people who DM'd from C3 (soft early-access invite, not a pitch).

**In both cases:**
- Pull the top 5 comments from each post and feed them to the Week 2 concept brief as "language the audience already uses." Their words, not ours, in the next batch of hooks.

---

## IG read (secondary, Day 5 after TikTok data is clear)

IG Reels cross-post of C1 and C3. Read:
- **Save rate** (not comment rate — IG algorithm rewards saves more than comments for mid-funnel content)
- **Caption engagement** — whether comments reference the caption language (this tells you if IG audience is reading or just scrolling)
- **Story shares** — if people share the Reel to their story, that's the highest-signal engagement IG has for "this resonated enough to stake my reputation on it"

IG is a slower signal — don't read it at 72h. Read it at Day 7 alongside the Week 1 post-mortem.

---

## Connect to Alt. Ego
- **Funnel stage served:** top (both hooks are acquisition; the test tells you which buyer moment the audience is in)
- **Loop fed:** acquisition (hook test → Week 2 hook prioritization → tighter FYP targeting)
- **Metric it should move:** comment/view ratio + DM inflow + profile visits → these feed the Week 2 content brief decision

## Where I'm uncertain
- At a new account, 72h data is noisy. If total views are < 500, the ratios are statistically meaningless. The DM signal is more reliable at small scale than percentage metrics — even 1 DM vs 0 is a directional read.
- TikTok may suppress both posts if the account has no posting history. If both land < 200 views in 24h, it's an account-warmth problem, not a hook problem. Fix: post C4 (the all-Canva "Stop Optimizing") first to warm the account before the A/B test.
- The comment-type read requires Kenneth to manually scan comments, not rely on aggregate counts. 20 comments saying "true" are less useful than 3 comments engaging with the specific mechanism. Manual is required.
