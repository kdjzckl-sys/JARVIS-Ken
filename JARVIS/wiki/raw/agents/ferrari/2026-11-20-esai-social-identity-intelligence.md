---
agent: ferrari
query: "ESAI (Identity Intelligence(TM) for Gen Z): what is actually on its social. Find official + founder accounts, measure last 30 posts + per-account median, and say whether any post uses 'identity intelligence' to sell a personality/identity read or only the college-application product. [maybach 2026-11-08]"
date: 2026-11-20
mode: analyze
platforms: [instagram, tiktok, youtube_shorts, x, reddit]
subject: ESAI, Inc. (esai.ai) + founder Julia Dixon
top_finding: "The 8M-viewer founder TikTok isn't on the founder's account (@juliadixon has 12.6K lifetime hearts). ESAI's own channels are small (TikTok 42.2K, IG 9.3K, YT 35 subs), and reach is vendor-reported as ~100% creator UGC. 'Identity Intelligence' shows up in one 191-view YouTube description as a category label for the college/career product. No post seen sells a personality read with it."
ingest_diagnostic:
  successful_live: [youtube_shorts]
  blocked_with_workaround: [tiktok, instagram]
  fully_blocked: [x, reddit]
  notes: "Accounts resolved from esai.ai's own link set (curl). TikTok profile counts came from the lab's tt_probe SSR, but post-level is walled because yt-dlp isn't installed and search snippets returned nothing. IG got og-meta counts only. YouTube /shorts SSR gave 15 titles + views. X has no account (404, none linked) and Reddit returned 403. The reach-model claim comes from the 8x.social case study (2026-07-24), a vendor source."
---

# ESAI: what is actually on its social

## TL;DR
ESAI's own accounts are small. TikTok `@esai_toolkit` has 42.2K followers and 2.7M lifetime hearts, IG has 9.3K, YouTube has 35 subscribers, and the founder's own TikTok has 12.6K lifetime hearts, so the "8M-viewer founder TikTok" isn't hers. A creator-agency case study says ESAI's reach runs "nearly 100%" through UGC creator accounts. "Identity Intelligence" shows up on social exactly once, as a category label in a 191-view YouTube description for the college/career product. It is not used to sell a personality or identity read in any post this run could see.

## Reference list (refreshed this run)
- **Still on:** Co-Star (11-09), Wishew (11-03), Purpose / Mark Manson (11-12). Carried forward. The full 90-day re-verification was **NOT REACHED (turn budget)**. One search for a November 2026 consumer-AI breakout found only download-chart and revenue-chart pieces (Sensor Tower Q3 2026, Appfigures), and none of them is a content breakout in Alt. Ego's lane.
- **Added:** none verified. Two **candidates** are flagged, not added, because the only source is a vendor case study (8x.social, 2026-07-24) and their accounts were not read this run. **AdmitYogi** ("658x outlier" on a brand-owned account that led with a concrete resource, an essay database) and **Kollegio** ("~79% of its reach through UGC creators"). They are adjacent (AI college counseling), not core lane.
- **Dropped:** none. **ESAI is not added.** Its own accounts aren't breaking out (YouTube median is 68 views, and the official TikTok averages about 3.6K hearts a video lifetime), and whatever breakout it has lives on creator accounts nobody has enumerated.

## Live ingest (analyze mode only)

Bounds (maybach 11-08 entry, "same bounds" as the bounded Wishew read): last 30 posts per account, counts read from profile pages / flat metadata, no bulk download, one attempt per platform. Prior read taken as given, not re-derived: `JARVIS/wiki/raw/agents/bugatti/2026-11-14-esai-identity-intelligence.md` (company-copy reach claims: 35M+ TikTok viewers, 50M+ students via social, 8M viral reach).

### Account resolution
The accounts are resolved from ESAI's own pages (curl of `esai.ai/` and `esai.ai/julia-dixon`, 2026-11-20). These are the social links the company itself publishes, not guesses:
- **Official:** TikTok `@esai_toolkit`, Instagram `@esai_toolkit`, LinkedIn `/company/esaitoolkit`, plus a Facebook group (`/groups/249120018238441`).
- **Founder (linked from her ESAI page):** TikTok `@juliadixon`, Instagram `@juliadixon`, LinkedIn `/in/juliaelizabethdixon`, Facebook `/juliadixon`.
- **No YouTube channel is linked.** The founder page embeds a single YouTube video (`watch?v=HspiUl3U8jo`).
- **No X account is linked.** The only x.com link on the homepage is a prefilled **"Ask Grok" button**: `x.com/i/grok?text=I want to know how ESAI.AI helps students … using Identity Intelligence. Summarize how Brandi helps students position their story from college to career.` The page is seeding the phrase into an LLM answer instead of into a feed (see Decoded patterns).
- **No Reddit account is linked.**

### TikTok
- **Accessed:** profile SSR through the lab's `tt_probe.py`, run as-is on 2026-11-20. **Blocked:** post-level captions and views, because yt-dlp is not installed on this box (`which yt-dlp`: not found), which is the same gap the 11-12 Purpose run hit.
- **`@esai_toolkit` (official):** nickname "ESAI — Your Story, Told Better". Bio: "📣 Position & pitch yourself for college→career / 🦈 Closed Mark Cuban in the Tank / 💜 meetbrandi.ai, your 24/7 hype girl". The bio link goes to linktr.ee/esai_toolkit, and the account is not verified. **42.2K followers, 2.7M lifetime hearts, 749 videos** (tt_probe SSR, 2026-11-20). That is about 3.6K hearts per video lifetime (arithmetic).
- **`@juliadixon` (founder, linked first-party):** bio "🖤🖤🖤", no bio link, not verified. **10.0K followers, 12.6K lifetime hearts, 151 videos** (tt_probe SSR, 2026-11-20). That is about 83 hearts per video lifetime (arithmetic).
- **The "8M-viewer founder TikTok" claim does not hold for the founder's own account.** 12.6K lifetime hearts on `@juliadixon` cannot carry 8M (ASU+GSV bio), 33M (MarketScale) or 35M (ESAI blog 2025-05-10) viewers. Whatever reach is real sits on the company account `@esai_toolkit` (2.7M hearts). The founder-led framing in ESAI's bios describes Dixon fronting the *company* account, which is consistent with "I think that's why I've done well on TikTok" (UMich LSA). Reading the founder as the face of `@esai_toolkit` is an inference until a post is seen.
- **Cadence:** 749 videos since the first tools launched in 2023 (About page) works out to about 0.7 a day lifetime (arithmetic, with the start date approximate). The last-30 cadence is not observable without post dates.

### Instagram
- **Accessed:** HTTP 200 on the base profile URL. Only the `og:description` meta came back (curl, 2026-11-20). **Blocked:** captions, post dates and engagement. The body is the login-walled shell. Attempted once, per run rules.
- **`@esai_toolkit` (official):** display name "ESAI — Your Story, Told Better". **9,251 followers, 327 following, 601 posts** (og meta, 2026-11-20).
- **`@juliadixon` (founder):** display name "Julia Dixon". **1,596 followers, 1,699 following, 234 posts** (og meta, 2026-11-20). Following more accounts than follow her points to a personal account, not a distribution channel (inference).
- **Cross-platform ratio:** the official account has 4.6x more followers on TikTok than on IG (42.2K / 9.25K, arithmetic). TikTok is ESAI's channel and IG is the mirror (inference, consistent with every reach claim naming TikTok).
- **Cadence, hooks, top posts:** not observable without clippings.

### YouTube Shorts
- **Accessed (live):** curl SSR of `youtube.com/@esai_toolkit/shorts` on 2026-11-20. Channel "ESAI — Your Story, Told Better", **35 subscribers, 19 videos**. 15 Shorts were visible with titles and view counts, and post dates were not in the SSR.
- **View counts across the 15 Shorts:** 14,000 · 1,400 · 1,200 · 932 · 313 · 105 · 87 · 68 · 67 · 62 · 51 · 29 · 25 · 24 · 20. **Per-account median = 68 views** (arithmetic, n=15).
- **Top-signal posts, in units of the account median:**
  1. "College App Season HACK!": 14K views, **206x median**. It is the one breakout, and it sells a utility hack, not the brand.
  2. "Kage shares how ESAI helped make his college dreams a reality #collegeadmissions #ai": 1.4K, 21x. A student testimonial.
  3. "ESAI student Elle shares how our platform helped her on her journey to UMich!": 1.2K, 18x. A student testimonial.
  4. "How JJ made attending a top college a reality with ESAI": 932, 14x. A student testimonial.
  5. "Meet ESAI - As Seen on Shark Tank!": 313, 4.6x. Authority borrowing.
- **The newest career-pivot posts sit at the floor:** "How Brandi helped Ashley land a job" (62, 0.9x), "High-Paying Jobs for Recent Grads" (25, 0.4x) and "84% of Students Don't Get College Help — ESAI's Fix" (67, 1.0x). *Inference from ordering only:* the channel lists newest first, and every college post above 10x sits further down the list than the career posts.
- **The one long-form video (embedded on the founder page):** "ESAI on Shark Tank", **191 views**, description opens "Meet ESAI — the Identity Intelligence platform for Gen Z." This is the only social post this run found using the phrase (see the question section).
- `@esai` on YouTube belongs to an unrelated person ("Gabriel Sanchez"), so that handle was excluded.

### X
- `walled: x` (curl status on `x.com/esai_toolkit` → **404**). No ESAI account at that handle, and none is linked from esai.ai. The only X surface ESAI uses is the "Ask Grok" prefill button on its homepage. **No X presence found; that is the finding.**

### Reddit
- `walled: reddit` (curl status on `reddit.com/user/esai_toolkit/` and `reddit.com/search/?q=esai.ai` → **403** both). No account is linked first-party. Not observable this run.

### Link-in-bio (linktr.ee/esai_toolkit, curl, 2026-11-20)
The links in order: (0) "Meet Brandi – AI Career & College Voice Guide", (1) "ESAI: College essays, school matches, scholarships, & more. Craft your story, free!", (3) "Marketing & Product Internship | Fall 2026", (4) **CollegeAdvisor.com** "Match with a personal advisor!", (5) **Acely** "Affordable AI-powered SAT support", (6) **Prep Expert** "Human test prep support". Slots 4–6 are third-party admissions and test-prep partners. That reads as a partner/affiliate monetization layer on the bio (inference: no referral terms are visible). The bio leads with Brandi, the career product.

### Where the reach actually lives (case study, vendor source)
8x.social, "AdmitYogi's 658x Breakout — and the Creator Playbook Already Winning College Admissions" (2026-07-24), puts it verbatim: "Kollegio runs roughly 79% of its reach through UGC creators. **ESAI is even more committed — nearly 100% UGC.**" It adds that both "run these patterns with dedicated creator accounts" and "reach millions". This squares the company-copy reach claims (8M / 33M / 35M / 50M) with the small owned accounts: the reach sits on creator accounts, not on `@esai_toolkit` or `@juliadixon`. **Caveat:** 8x sells exactly this service ("dedicated, client-owned creator accounts"), so it has a reason to frame the niche as creator-won. This run found no creator handles, and no per-creator numbers are claimed.

## The question: does any post sell an identity read with "identity intelligence"?
**No post this run could see does. Where the phrase appears, it labels the college-to-career product.**
- **One hit on social:** the long-form YouTube video "ESAI on Shark Tank" (191 views), whose description opens "Meet ESAI — the Identity Intelligence platform for Gen Z." It is a category label on a Shark Tank recap. The video doesn't present a personality or identity read as the product.
- **Zero hits in 15/15 visible YouTube Shorts titles.** The titles sell essays, scholarships, college outcomes, a job outcome ("How Brandi helped Ashley land a job") and an application hack.
- **Zero hits in bios.** The TikTok bio is "Position & pitch yourself for college→career". The display name on all three official accounts is "ESAI — Your Story, Told Better". Linktree is "Craft your story, free!" and Brandi is "AI Career & College Voice Guide". The owned-social register is **story and pitch, not identity**.
- **Where the phrase *does* run:** esai.ai (7 uses on 8 pages, bugatti 11-14), the press release, the founder's title, and a homepage **"Ask Grok" button** that prefills Grok with "…using Identity Intelligence…". In other words, ESAI pushes the phrase through web copy, press and LLM answers, not through feeds (inference from where it was and wasn't found).
- **Not ruled out:** TikTok and IG *captions* and on-screen text were walled. A caption using the phrase would not show in this read. Clip 3–5 recent `@esai_toolkit` TikToks to close it.
- **For PRISM's phrase call (inference):** ESAI isn't contesting "identity intelligence" in the feed, which is where Alt. Ego's reels live. The contest sits on web search, LLM answers, press and the trademark record (bugatti 11-14 P1: Scott David registered Class 41, Verato two pending Class 42 filings, ESAI common-law ™).

## Decoded patterns (analyze mode)
- **Hook:** the one owned breakout is a **utility hack** ("College App Season HACK!", 14K, 206x median). Next come **named-student outcome testimonials** (Kage 21x, Elle → UMich 18x, JJ 14x), then **authority borrowing** (Shark Tank, 4.6x). Category and brand language never leads a visible title. The 8x case study's read on the niche matches: the breakout came from "leading with a concrete resource … rather than a feature pitch."
- **Loop:** (inference, assembled from the parts) creator UGC (reported) → free tier ("Craft your story, free!") → a **$19 weekly deadline sprint** (bugatti 11-14 P4) → a student outcome → a testimonial Short. The bio's third-party partner links (CollegeAdvisor, Acely, Prep Expert) monetize traffic that never converts. It is a seasonal acquisition loop with a deadline-driven monetization step, not a daily-use engagement loop.
- **Buyer:** high-school juniors and seniors in application season, and their parents. The newest posts and the bio push a second buyer, the recent grad hunting a job (Brandi), and those posts sit at the view floor (0.4–1.0x median).
- **Cadence read:** lifetime totals are TikTok 749 videos (about 0.7 a day since 2023, approximate start), IG 601 posts, YouTube 19. Recent cadence and seasonality were not measurable, because post dates were walled on TikTok and IG and absent from the YouTube SSR.
- **Metric being optimized:** free sign-ups in application season, with reach farmed out to creators. The owned accounts act as proof and mirror surfaces (testimonials, Shark Tank), not as the reach engine.
- **Spec map** (the spec file was not re-read this run because of the turn budget; mapped against prior ferrari/bugatti briefs):
  - *In spec but not built:* **the named-user outcome testimonial**. It is ESAI's most reliable owned format (14–21x), and Alt. Ego can't run it until beta users have outcomes. *Inferred* from the 10-05 friends-beta brief; whether it is actually in spec is unverified.
  - *In spec but not built:* **the reveal-as-proof format.** Bugatti 11-14 P2 flagged ESAI's "Story Mirroring" (raw quote → named trait) as a ready way to show Astra's reveal. ESAI does **not** use it on social, so the format is unclaimed in the feed.
  - *New:* **LLM-answer seeding.** A homepage button prefills Grok with the brand's category phrase. No Alt. Ego equivalent was found.
  - *New (already decoded elsewhere):* **the creator-account farm.** It matches the earlier Focustown and PicPet creator-farm decodes (09-29, 10-15), and this run adds no new mechanism.

## Connect to Alt. Ego
- **Funnel stage served:** top (acquisition). ESAI's owned social is almost entirely top and proof content.
- **Loop fed:** acquisition. ESAI shows that a Gen Z identity-adjacent product with national TV still gets its reach from creators and utility hooks, not from category language.
- **Metric it should move:** the per-account-median multiple on `@altdotego`. Test one **utility/resource-led** reel against the identity-hook default (les-00002) and score both in units of the account's own median, as the 10-28 lab does. There is no target yet, because ESAI's 206x is n=1 on a 68-view base and doesn't transfer as a number.

## Where I'm uncertain
- **TikTok post level is unread.** Without yt-dlp, the last-30 window, per-account median and captions on the account that matters most (`@esai_toolkit`, 749 videos) were not measured. The maybach ask "last 30 posts, per-account median" is **met only on YouTube** (n=15).
- **Creator accounts are not enumerated.** The "nearly 100% UGC" figure comes from one vendor source with a sales motive. If the creator accounts carry "identity intelligence" in captions, the answer to the question changes.
- **The YouTube ordering read** (career posts newest, at the floor) assumes the SSR lists newest first. Dates weren't present.
- **The founder `@juliadixon` accounts** are linked from ESAI's own founder page, so the link is first-party. A bio of "🖤🖤🖤" and a following count above her follower count both read as a personal account. Whether she fronts `@esai_toolkit` videos is not observed.
- **Company-copy reach figures** (8M / 33M / 35M / 50M) are still unsourced. Nothing in this read traces one to a specific video.
- **For deeper decode:** clip `https://www.tiktok.com/@esai_toolkit` (the top 5 by views plus the 5 most recent) into `queue/clippings/` via the Web Clipper, or install yt-dlp for the pinned flat-playlist read, and re-run.

## Sources
Accessed 2026-11-20.
1. **esai.ai homepage** (curl): social link set, plus the "Ask Grok" prefill. Tier: primary.
2. **esai.ai/julia-dixon** (curl): founder social links, plus the embedded YouTube video. Tier: primary.
3. **TikTok `@esai_toolkit` and `@juliadixon`**: profile SSR via `os/altego/competitor-reels-lab/tools/tt_probe.py`. Tier: native (profile JSON).
4. **Instagram `@esai_toolkit` and `@juliadixon`**: `og:description` meta via curl. Tier: native (meta only).
5. **YouTube `@esai_toolkit/shorts`**: curl SSR, 15 Short titles and view counts, 35 subscribers and 19 videos. Tier: native (live).
6. **YouTube `watch?v=HspiUl3U8jo`** "ESAI on Shark Tank": meta description, 191 views. Tier: native.
7. **linktr.ee/esai_toolkit** (curl): the link order. Tier: primary.
8. **8x.social, "AdmitYogi's 658x Breakout…" (2026-07-24)**: https://www.8x.social/en/blog/ai-college-counseling-ugc-case-study, the ESAI ~100% UGC and Kollegio ~79% figures. Tier: trade (vendor, self-interested).
9. **ASU+GSV speaker bio** (search snippet): https://www.asugsvsummit.com/speakers/julia-dixon, "over 8 million student viewers on TikTok". Tier: company copy, syndicated.
10. **MarketScale profile** (search snippet): https://marketscale.com/industries/education-technology/getting-elite-level-support-for-college-admissions-with-esai-founder-julia-dixon/, "33M+ views on TikTok". Tier: company copy, syndicated.
11. **UMich LSA alumni piece** (search snippet): https://prod.lsa.umich.edu/lsa/news-events/all-news/search-news/lsa-alumna-secures-big-deal-on--shark-tank-.html, "I think that's why I've done well on TikTok". Tier: trade.
12. **Status checks** (curl): `x.com/esai_toolkit` 404; `reddit.com/user/esai_toolkit/` and `/search/?q=esai.ai` 403; `youtube.com/@esai` = unrelated channel.
13. **Internal:** `JARVIS/wiki/raw/agents/bugatti/2026-11-14-esai-identity-intelligence.md` (phrase claimants, pricing, Story Mirroring, reach claims), taken as given.
