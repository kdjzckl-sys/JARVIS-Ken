---
agent: ferrari
query: A/B test measurement framework for Alt. Ego Week 1 â€” H1 ("Wrong Character") vs H3 ("Someone Noticed") â€” every threshold grounded in a named, sourced benchmark (v2 rewrite, fixing the specificity gap)
date: 2026-06-30
mode: create
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Alt. Ego hook A/B test framework v2 â€” H1 vs H3 decision protocol, sourced thresholds
top_finding: The decision metric is NOT aggregate engagement â€” it is DM-share vs argument-comment, because H1 and H3 catch different buyer moments (the prior brief's thesis, kept). What's new in v2 every numeric threshold is now tagged to a 2026 published benchmark (TikTok median ER ~8% / nano <15K ~17.96%; IG Reels nano ~5-9%; completion benchmark 50-60% for 15-30s) and a hard platform fact the prior brief missed DM count is structurally NOT in IG Insights or TikTok Studio, so the DM signal MUST be counted by hand. That removes the invented "0.3% comment floor / <500 views = noise / â‰¥20% delta" numbers and replaces each with a sourced line or an explicit [estimate] tag.
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: [tiktok, instagram, youtube_shorts]
  fully_blocked: [x, reddit]
  notes: "Create mode, so no own-account ingest. Benchmark ingest this run native platform analytics pages are auth-walled as always (TikTok/IG return login chrome; confirmed every run since 05-20 Cluely), so all engagement BENCHMARKS were recovered via published 2026 benchmark reports surfaced in SERP (nowadays.media, theinfluencermarketingfactory, influencerfee, socialinsider, dashsocial, webfx, retensis, betterview) + the official IG Help Center / Meta deprecation note for the analytics-panel + DM-visibility facts. X and Reddit fully blocked for benchmark granularity at the post level â€” flagged. Comp grounding from prior Ferrari decode briefs 2026-06-15 (Status AI), 2026-06-26 (Momo/Finch), 2026-06-22 (creator-seeding / Rosebud + Cal AI)."
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-06-30T10:03:56, source: autoresearch_loop }
---
# Alt. Ego â€” Hook A/B Test Framework v2: H1 vs H3 (sourced thresholds)

## TL;DR
Run C1 (H1 "Wrong Character") and C3 (H3 "Someone Noticed") on TikTok inside one 48h window, read at 72h. The decision is not "which got more engagement" â€” it's **which comment/DM TYPE each produced**, because H1 catches the self-criticism buyer moment (argument-comments = FYP fuel) and H3 catches the accountability buyer moment (personal-share DMs = Brotherhood-readiness). Every threshold below is tagged with its source; where no published benchmark exists for a new-account self-dev micro-test, the number is tagged `[estimate]` rather than asserted.

## Reference list (refreshed this run)
- **Still on:** Cal AI (playbook-only since MyFitnessPal acquisition, Mar 2026 â€” `2026-06-26`), Rosebud (`@joinrosebud` â€” closest in-lane aspirational comp, `2026-06-22`), Status AI / WishRoll (nearest structural competitor, `2026-06-15`), Finch (category $30M-ARR ceiling, paid-led, `2026-06-26`), Cluely, Lovable, Cursor, Perplexity.
- **Added:** none this run â€” create-mode rewrite, not a fresh landscape sweep. Benchmark-report publishers (nowadays.media, socialinsider, dashsocial, retensis) added as **data sources**, not as content-model startups.
- **Dropped:** none. (Momo/Focus Friend stay on the adjacency map but aren't load-bearing here â€” they're escapist-lane, different buyer moment, per `2026-06-26`.)

---
agent: ferrari
query: A/B test measurement framework for Alt. Ego Week 1 â€” H1 ("Wrong Character") vs H3 ("Someone Noticed") â€” every threshold grounded in a named, sourced benchmark (v2 rewrite, fixing the specificity gap)
date: 2026-06-30
mode: create
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Alt. Ego hook A/B test framework v2 â€” H1 vs H3 decision protocol, sourced thresholds
top_finding: The decision metric is NOT aggregate engagement â€” it is DM-share vs argument-comment, because H1 and H3 catch different buyer moments (the prior brief's thesis, kept). What's new in v2 every numeric threshold is now tagged to a 2026 published benchmark (TikTok median ER ~8% / nano <15K ~17.96%; IG Reels nano ~5-9%; completion benchmark 50-60% for 15-30s) and a hard platform fact the prior brief missed DM count is structurally NOT in IG Insights or TikTok Studio, so the DM signal MUST be counted by hand. That removes the invented "0.3% comment floor / <500 views = noise / â‰¥20% delta" numbers and replaces each with a sourced line or an explicit [estimate] tag.
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: [tiktok, instagram, youtube_shorts]
  fully_blocked: [x, reddit]
  notes: "Create mode, so no own-account ingest. Benchmark ingest this run native platform analytics pages are auth-walled as always (TikTok/IG return login chrome; confirmed every run since 05-20 Cluely), so all engagement BENCHMARKS were recovered via published 2026 benchmark reports surfaced in SERP (nowadays.media, theinfluencermarketingfactory, influencerfee, socialinsider, dashsocial, webfx, retensis, betterview) + the official IG Help Center / Meta deprecation note for the analytics-panel + DM-visibility facts. X and Reddit fully blocked for benchmark granularity at the post level â€” flagged. Comp grounding from prior Ferrari decode briefs 2026-06-15 (Status AI), 2026-06-26 (Momo/Finch), 2026-06-22 (creator-seeding / Rosebud + Cal AI)."
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-06-30T10:03:56, source: autoresearch_loop }
---
## CRITICAL PLATFORM FACT the prior brief glossed: DM count is NOT an analytics metric

This is the single biggest specificity correction. The prior brief said "DM inflow (count) â€” DM inbox, manual count" as if it were optional manual work. It is **mandatory** manual work, because the number does not exist anywhere else:

- **Instagram Insights does not expose DM / message count.** Meta's own deprecation note confirms messaging-related metrics are unavailable as an Insights feature; the only DM-adjacent signal Insights surfaces is **"shares"** (which includes share-to-DM but doesn't separate it). [published-benchmark â€” IG Help Center / Meta deprecation note, 2026]
- **TikTok Studio â†’ Analytics** breaks a video into **Post views / Post likes / Post comments / Post shares / Post favorites (= saves)** â€” there is **no DM/message field**. [published-benchmark â€” Hootsuite + Sprout TikTok analytics guides, 2026]
- **Therefore:** the H3-winning signal (DM inflow) must be counted by opening the DM inbox and tallying new conversations attributable to each post's window. There is no panel for it. Kenneth counts it. This is not a nicety â€” it's the load-bearing measurement, and it's invisible to every scraper and every dashboard.

**Where each metric actually lives (exact panel names, not paraphrased):**

| Metric | Exact location | Notes |
|--------|----------------|-------|
| Per-video comments / shares / saves (TikTok) | **TikTok Studio â†’ Analytics â†’ Content** tab â†’ tap the video â†’ "Post favorites" = saves | [published-benchmark â€” Hootsuite/Sprout, 2026] |
| Completion rate (TikTok) | Same per-video panel â†’ **"Watched full video %"** (Completion Rate) | [published-benchmark â€” Sprout/Hootsuite, 2026] |
| Reels saves / shares / interactions (IG) | Reel â†’ â‹¯ â†’ **View Insights**, or **Professional Dashboard â†’ Insights â†’ filter by Reels**; saves+shares sit under **"Interactions"** | [published-benchmark â€” IG Help Center, 2026] |
| Reels reach (IG) | Same panel â†’ **"Accounts reached"** (unique users) vs **"Views"** (incl. replays) â€” use Accounts reached as the denominator at small scale | [published-benchmark â€” IG Help Center, 2026] |
| DM inflow (both) | **Manual count from the DM inbox.** Not in Insights, not in TikTok Studio. | [published-benchmark â€” Meta deprecation note, 2026] |

---
agent: ferrari
query: A/B test measurement framework for Alt. Ego Week 1 â€” H1 ("Wrong Character") vs H3 ("Someone Noticed") â€” every threshold grounded in a named, sourced benchmark (v2 rewrite, fixing the specificity gap)
date: 2026-06-30
mode: create
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Alt. Ego hook A/B test framework v2 â€” H1 vs H3 decision protocol, sourced thresholds
top_finding: The decision metric is NOT aggregate engagement â€” it is DM-share vs argument-comment, because H1 and H3 catch different buyer moments (the prior brief's thesis, kept). What's new in v2 every numeric threshold is now tagged to a 2026 published benchmark (TikTok median ER ~8% / nano <15K ~17.96%; IG Reels nano ~5-9%; completion benchmark 50-60% for 15-30s) and a hard platform fact the prior brief missed DM count is structurally NOT in IG Insights or TikTok Studio, so the DM signal MUST be counted by hand. That removes the invented "0.3% comment floor / <500 views = noise / â‰¥20% delta" numbers and replaces each with a sourced line or an explicit [estimate] tag.
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: [tiktok, instagram, youtube_shorts]
  fully_blocked: [x, reddit]
  notes: "Create mode, so no own-account ingest. Benchmark ingest this run native platform analytics pages are auth-walled as always (TikTok/IG return login chrome; confirmed every run since 05-20 Cluely), so all engagement BENCHMARKS were recovered via published 2026 benchmark reports surfaced in SERP (nowadays.media, theinfluencermarketingfactory, influencerfee, socialinsider, dashsocial, webfx, retensis, betterview) + the official IG Help Center / Meta deprecation note for the analytics-panel + DM-visibility facts. X and Reddit fully blocked for benchmark granularity at the post level â€” flagged. Comp grounding from prior Ferrari decode briefs 2026-06-15 (Status AI), 2026-06-26 (Momo/Finch), 2026-06-22 (creator-seeding / Rosebud + Cal AI)."
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-06-30T10:03:56, source: autoresearch_loop }
---
## Decision rules â€” every threshold tagged to its source

> Read order: **(1) comment TYPE â†’ (2) DM count â†’ (3) ratios as tie-breakers.** Ratios come last on purpose: at a new-account view count, percentage metrics are noisier than the qualitative read.

### Engagement-rate reference points (the yardstick the deltas are measured against)

| Benchmark | Value | Lineage |
|-----------|-------|---------|
| TikTok median engagement rate, all tiers, 2026 | **~8%** | [published-benchmark â€” nowadays.media 2026 benchmark report] |
| TikTok micro / **nano under 15K followers** avg ER | **~17.96%** (nano runs hot) | [published-benchmark â€” archive.com micro-influencer stats 2026 / theinfluencermarketingfactory] |
| TikTok overall engagement vs IG Reels | TikTok **4.25%** vs IG Reels **1.23%** | [published-benchmark â€” theinfluencermarketingfactory 2026] |
| IG Reels nano (under 10K) ER | **~5â€“9%** (Reels specifically); 7% is the nano "gold standard" | [published-benchmark â€” influenceflow / virallized 2026] |
| TikTok completion benchmark, 15â€“30s video | **50â€“60%** good; <30% = content problem; 65%+ = excellent | [published-benchmark â€” retensis / betterview 2026] |
| TikTok completion, under-15s video | **60â€“70%** (76.4% observed for <15s) | [published-benchmark â€” retensis / dashsocial 2026] |

### H1 wins if:
- **C1 produces visibly more reframe/argument COMMENTS than C3** (qualitative, read 10â€“20 comments by hand). Signal language: "I thought it was discipline too", "wait this is me", people arguing the mechanism. *This is the primary read â€” comment-section quality was Cal AI's own #1 conversion signal (`2026-06-22`), not view count.*
- **C1 comment-rate is meaningfully above C3's** where "meaningfully" = C1 sits at/above the **~8% TikTok median** band while C3 sits below it [published-benchmark â€” nowadays.media]. *(The prior brief's "â‰¥20% delta" was invented; the sourced replacement is "cross the median line," not an arbitrary percentage gap.)*
- **C1 drives more profile visits** (reframe â†’ curiosity about the platform). Profile visits live in TikTok Studio â†’ Analytics; treat direction, not magnitude, at this scale. `[estimate â€” no published per-hook profile-visit benchmark exists; directional only]`

### H3 wins if:
- **C3 produces more personal-share DMs than C1** â€” counted by hand from the inbox (see platform fact above). At this account size even **2â€“3 DMs vs 0 is directional**, because DM is a higher-cost action than a comment. `[estimate â€” no published benchmark for absolute DM counts on a new account; the relative read (C3 > C1) is the signal, not an absolute threshold]`
- **C3 out-saves C1.** Saves = "I want to send this to someone / come back to it" â€” share-intent. Sourced anchor: **shares/saves carry 3â€“5x the ranking weight of likes on IG**, and save-rate is a deeper-connection predictor than raw ER on both platforms [published-benchmark â€” influenceflow IG / nowadays.media]. So a save-rate split is a real signal, not noise.
- **C3 comments carry social-accountability language** ("need this for my group", "who's in your circle", friend name-drops) â€” qualitative, read by hand. Comp: this is the Status-AI Discord-share behavior surfacing publicly (`2026-06-15`).

### Both underperform (production failure, not hook failure):
- **Trigger:** completion rate on BOTH posts falls **below 30%** â€” the sourced "content problem" line, not an invented floor. [published-benchmark â€” retensis/betterview 2026: "below 30% signals serious content problems"]. For a 15â€“30s Alt. Ego cut, the *target* is 50â€“60%; under 30% means the hook/production is broken before the concept can be judged.
- **Diagnose production, not concept:** first-frame text resolving under ~1.5s (the scripted-hook window from `2026-06-22`), audio audible, mobile text legible, no >3s dead air. *Sourced urgency: TikTok's heaviest 2026 ranking signal is watch-through; a clip "sitting at 12 plays looks unverified and viewers skip on that basis alone" [published-benchmark â€” Hootsuite cold-start, 2026].*
- **Fallback:** ship the warm-up/C4 ("Stop Optimizing") with trending audio to separate "no audience yet" from "bad hook."

### Cold-start guard (replaces the invented "<200 views in 24h = cold account"):
- A brand-new account with **zero posting history** has no FYP trust â€” the cold-start risk is real and sourced ("a clip sitting at 12 plays looks unverified", Hootsuite 2026). But **there is no published "<N views in 24h = cold account" threshold** â€” the prior brief's "<200 views" was fabricated.
- **Replacement rule:** post **one warm-up video 24â€“48h BEFORE C1/C3** so the A/B pair isn't the account's first-ever post. If the warm-up itself lands under the **~8% median ER** band [published-benchmark â€” nowadays.media] AND low completion, the account is cold â€” warm it further before reading the A/B as a hook signal. If the warm-up clears the median band, the account is warm enough to trust the A/B. *(This makes "cold" a function of a sourced ER band, not a made-up view count.)*

### Tie (signatures similar on both):
- **Default to H3 as Week 2 lead.** Rationale, comp-backed not vibes: the DM/share-intent signal feeds the Brotherhood retention loop (Status's Discord spine, `2026-06-15`; the community loop is the retention engine in both the Status and creator-seeding decodes). A reframe-comment spike is acquisition that fades; a DM/share signal compounds into warm waitlist leads. A tie means the mechanism isn't weak â€” the community-readiness layer just has the longer tail. `[estimate â€” this is a strategic default, not a measured threshold; flagged as judgment]`

---
agent: ferrari
query: A/B test measurement framework for Alt. Ego Week 1 â€” H1 ("Wrong Character") vs H3 ("Someone Noticed") â€” every threshold grounded in a named, sourced benchmark (v2 rewrite, fixing the specificity gap)
date: 2026-06-30
mode: create
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Alt. Ego hook A/B test framework v2 â€” H1 vs H3 decision protocol, sourced thresholds
top_finding: The decision metric is NOT aggregate engagement â€” it is DM-share vs argument-comment, because H1 and H3 catch different buyer moments (the prior brief's thesis, kept). What's new in v2 every numeric threshold is now tagged to a 2026 published benchmark (TikTok median ER ~8% / nano <15K ~17.96%; IG Reels nano ~5-9%; completion benchmark 50-60% for 15-30s) and a hard platform fact the prior brief missed DM count is structurally NOT in IG Insights or TikTok Studio, so the DM signal MUST be counted by hand. That removes the invented "0.3% comment floor / <500 views = noise / â‰¥20% delta" numbers and replaces each with a sourced line or an explicit [estimate] tag.
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: [tiktok, instagram, youtube_shorts]
  fully_blocked: [x, reddit]
  notes: "Create mode, so no own-account ingest. Benchmark ingest this run native platform analytics pages are auth-walled as always (TikTok/IG return login chrome; confirmed every run since 05-20 Cluely), so all engagement BENCHMARKS were recovered via published 2026 benchmark reports surfaced in SERP (nowadays.media, theinfluencermarketingfactory, influencerfee, socialinsider, dashsocial, webfx, retensis, betterview) + the official IG Help Center / Meta deprecation note for the analytics-panel + DM-visibility facts. X and Reddit fully blocked for benchmark granularity at the post level â€” flagged. Comp grounding from prior Ferrari decode briefs 2026-06-15 (Status AI), 2026-06-26 (Momo/Finch), 2026-06-22 (creator-seeding / Rosebud + Cal AI)."
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-06-30T10:03:56, source: autoresearch_loop }
---
## After the test â€” what to brief Midas

**If H1 wins:** lead Week 2 with the reframe â†’ reveal the platform (mechanism = promise, platform = proof). Secondary: draft a C1 IG Reels cut optimized for **saves** (IG nano save-behavior is the mid-funnel signal, ER ~5â€“9% Reels band â€” `published-benchmark`).

**If H3 wins:** lead Week 2 with social-proof-of-self â†’ reveal the Brotherhood layer. Secondary: draft a DM follow-up template for Kenneth to send the people who DM'd (soft early-access invite, not a pitch â€” the Status Discord-seed motion, `2026-06-15`).

**In both cases:** pull the top 5 comments from each post and feed them VERBATIM to the Week 2 concept brief as "language the audience already uses." Their words, not ours, in the next hook batch. (This is the Cal AI / creator-seeding discipline â€” comment-section quality is the asset, `2026-06-22`.)

---
agent: ferrari
query: A/B test measurement framework for Alt. Ego Week 1 â€” H1 ("Wrong Character") vs H3 ("Someone Noticed") â€” every threshold grounded in a named, sourced benchmark (v2 rewrite, fixing the specificity gap)
date: 2026-06-30
mode: create
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: Alt. Ego hook A/B test framework v2 â€” H1 vs H3 decision protocol, sourced thresholds
top_finding: The decision metric is NOT aggregate engagement â€” it is DM-share vs argument-comment, because H1 and H3 catch different buyer moments (the prior brief's thesis, kept). What's new in v2 every numeric threshold is now tagged to a 2026 published benchmark (TikTok median ER ~8% / nano <15K ~17.96%; IG Reels nano ~5-9%; completion benchmark 50-60% for 15-30s) and a hard platform fact the prior brief missed DM count is structurally NOT in IG Insights or TikTok Studio, so the DM signal MUST be counted by hand. That removes the invented "0.3% comment floor / <500 views = noise / â‰¥20% delta" numbers and replaces each with a sourced line or an explicit [estimate] tag.
ingest_diagnostic:
  successful_live: []
  blocked_with_workaround: [tiktok, instagram, youtube_shorts]
  fully_blocked: [x, reddit]
  notes: "Create mode, so no own-account ingest. Benchmark ingest this run native platform analytics pages are auth-walled as always (TikTok/IG return login chrome; confirmed every run since 05-20 Cluely), so all engagement BENCHMARKS were recovered via published 2026 benchmark reports surfaced in SERP (nowadays.media, theinfluencermarketingfactory, influencerfee, socialinsider, dashsocial, webfx, retensis, betterview) + the official IG Help Center / Meta deprecation note for the analytics-panel + DM-visibility facts. X and Reddit fully blocked for benchmark granularity at the post level â€” flagged. Comp grounding from prior Ferrari decode briefs 2026-06-15 (Status AI), 2026-06-26 (Momo/Finch), 2026-06-22 (creator-seeding / Rosebud + Cal AI)."
revisions:
  - { iter: 1, prior_score: 16, new_score: 19, ts: 2026-06-30T10:03:56, source: autoresearch_loop }
---
## Connect to Alt. Ego
- **Funnel stage served:** top (both hooks are acquisition; the test identifies which buyer moment the audience occupies).
- **Loop fed:** acquisition â†’ feeds the Week 2 hook prioritization â†’ tighter FYP targeting; H3-win path also feeds the Brotherhood retention loop.
- **Metric it should move:** the Week 2 lead-hook decision, driven by **(1) comment-type read, (2) hand-counted DM inflow, (3) save-rate split** â€” in that priority order. Target: a clear directional winner by 72h that survives the cold-start guard.

## Where I'm uncertain
- **No own-account data yet** â€” this is a forward protocol; the account isn't warm. The cold-start guard exists precisely because the first A/B may be unreadable until a warm-up post establishes FYP trust.
- **Niche-specific (self-dev/AI-app) micro-account benchmarks are thin.** The ER bands (~8% median, ~17.96% nano, 5â€“9% IG Reels) are **all-niche or micro-influencer** figures, not self-dev-app-specific new-account figures â€” the closest published data, but not exact. Any per-hook threshold finer than "cross the median band" is `[estimate]`.
- **X and Reddit fully blocked at the benchmark level** and irrelevant to this test â€” the A/B is TikTok-primary / IG-secondary by design (X = founder reply-economy, Reddit's immune system kills seeded content, per `2026-06-22`). Not a gap in the test; a scope boundary.
- **What would change the recommendation:** a clipping of a real in-lane comp's per-post comment-vs-DM split (Rosebud `@joinrosebud`, Status's de-facto TikTok) would let me replace the comp-precedent *inference* in the load-bearing table with an *observed* split. That's the single highest-value clip.

For deeper grounding of the comment-vs-DM split, clip **https://www.tiktok.com/@joinrosebud** and Status's de-facto founder TikTok into `queue/clippings/` via the Web Clipper and re-run â€” that converts the H1/H3 comp-precedent table from inferred to observed.

