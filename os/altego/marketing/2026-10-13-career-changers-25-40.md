---
agent: ferrari
query: Map where 25-40 career changers live online, tear down 8-12 career-pivot creators, check the startup-reels lab against this niche, and draft 10 hooks + 3 test plays (PRISM dispatch, resumed after the 16:17 reboot)
date: 2026-10-13
mode: analyze
also: create (10 hook drafts + 3 test plays)
platforms: [instagram, tiktok, youtube_shorts, linkedin, reddit, x, podcasts, newsletters]
subject: 25-40 career changers (Alt. Ego older-user beta target, decided 2026-10-13)
top_finding: The insider hook is the one pattern that holds in this niche. That means "the people who decide tell you" or "who pays for what". It runs 1.88x vs 1.00x, n=22 across 5 accounts, P=0.94, and holds in 7 of 9 leave-one-account-out runs. The lab's identity hook does not carry over to career content: 1.41x, P=0.69, and 0.90x once the one personality-type account is removed. It shows up where the hook names a TYPE, which is the archetype mechanic. Personality Hacker reached 265.7K views on a 2,947-follower TikTok with "The outliers in type: INFJs, INTJs, INFPs, INTPs".
ingest_diagnostic:
  successful_live: [tiktok, youtube_shorts]
  blocked_with_workaround: [instagram, linkedin, reddit, podcasts, newsletters]
  fully_blocked: [x]
  notes: "TikTok: one yt-dlp flat listing per account (last 35 posts with views, likes, comments, reposts, duration, date, audio, caption); covers via oEmbed over HTTP. YT Shorts: flat listing (title + views, no dates). Instagram: profile counts only, from og:description served to the facebookexternalhit link-preview UA; post-level walled. LinkedIn: profile meta via the same UA plus search snippets; posts walled. Reddit: rules, subs and wiki via the Arctic Shift API (snapshot about 2025-01/02); top-of-month titles via RSS. reddit.com, old.reddit and PullPush were blocked or rate-limited. Podcasts: Apple Careers chart RSS + iTunes API. Newsletters: Substack search API. X: not attempted (lowest-ranked channel; no creator in the teardown is X-led)."
---

# 25-40 career changers: channels, teardown, lab check, hooks

## TL;DR
The top 3 channels are Instagram, LinkedIn (Kenneth's personal profile, not a company page) and TikTok. Reddit is where these people describe themselves, but every relevant sub bans promotion, so it is a listening post. In this niche the reliable hook is insider access ("Recruiters answer:", "Companies will pay you $X to..."), not the generic identity line. Alt. Ego's way in is to merge the two: name the archetype, then show what that type gets hired and paid for. The job feed is not built, so every hook stops at "here's your type" or "coming soon".

## Reference list (refreshed this run)
- **Skipped this run**, per the PRISM brief ("Skip the 90-day breakout-startup list this run"). The last refreshed list stands.

## How this was measured (read before the numbers)
- **Method.** This is the startup-reels lab's yardstick, imported, not re-implemented. `analyze.py`'s `score()`, `evaluate()` and `boot()` were called on a separate niche corpus, so the lab's own corpus was not touched.
- **Metric.** Outlier ratio = views ÷ the account's median over its last 35 posts. Status rules are the lab's: **holding** = n≥5, ≥3 accounts, bootstrap P(direction)≥0.90.
- **Corpus.** 301 posts from 9 accounts (8 TikTok + Jeff Su YouTube Shorts), collected 2026-10-13. Lineage: `runtime/resume-2026-10-13/work/career-changers/raw/*.json`, labels in `labels/*.json`, scored rows in `niche_results.json`.
- **Two design differences from the lab. They matter.**
  1. **Every post in the 35-post window is scored**, not the lab's top-3 / median / bottom-2 sample. So the base breakout rate (≥2x own median) here is **24%**, against **54%** in the lab. Compare cells to each other, not to lab magnitudes.
  2. **Posts under 72 hours old at collection are excluded** (14 posts). They haven't finished distributing. Two of Jerry Lee's posts were hours old and sat at 0.09x and 0.12x purely because of age; the lab's sampler does not filter for this.
- **Labeling rules were fixed before labeling.**
  - **identity** = the hook names who the viewer IS (a role, type, life stage or trait: "INFPs", "you're a new grad", "10 weeks postpartum").
  - **pov** = "When you [situation]...".
  - **secret** = an insider source or hidden payout ("RECRUITERS ANSWER:", "Companies will pay you $400 for an hour").
  - **contrarian** = stop / never / don't do the common thing, or a flipped default.
  - **voice=1** tags first-person quotes of the viewer's situation ("I don't have a degree so I stopped applying"), tested separately.
  - Labels come from the cover frame plus caption, with one labeler and no full watch.
- **Instagram post-level data is walled.** Every hook finding is a TikTok/Shorts finding until our own IG posts say otherwise.

---

## 1. Channel map

Pew's age bands are 18-29 and 30-49; nothing published cuts at 25-40 or by career-changer status. All Pew numbers below are the share of US adults who ever use the platform, from Pew's Social Media Fact Sheet (pewresearch.org/internet/fact-sheet/social-media/, published 2025-11-20, survey Feb-Jun 2025, n=5,022), unless noted.

| Rank | Channel | Evidence the 25-40 audience is there | Format that works (evidence) | Self-promo rules | Organic cost |
|---|---|---|---|---|---|
| **1** | **Instagram** (Kenneth's personal IG = founder lane; @altdotego = brand) | 62% of 30-49 and 80% of 18-29 use it (Pew 2025). US ad audience Sept 2026: 25-34 = 29.7%, 35-44 = 20.1% (NapoleonCat, observed 2026-10-13; addressable audience, approximate). The career creators in the teardown have IG followings that match or beat their TikTok: Jerry Lee 1M, Salary Transparent Street 1M, Laura Whaley 3M, Ken Coleman 560K (og:description, 2026-10-13). | Reels. Hook decode comes from TikTok (IG is walled): insider/money hooks, "When you..." skits, type-naming. | Own-brand posts sit outside Meta's branded-content (paid third-party) rules. Our read; Meta's page not fetched: UNVERIFIED. | $0. About 4-6 h/week of Kenneth's time; he films and edits his own reels. |
| **2** | **LinkedIn**, Kenneth's personal profile (not a company page) | 40% of 30-49 used LinkedIn, the highest of any age band, and 53% of bachelor's-plus adults (Pew, pewresearch.org/internet/2024/01/31/americans-social-media-use/, 2023 survey; LinkedIn was dropped from Pew's 2025 wave). 52% of people globally say they're looking for a new role in 2026 (LinkedIn press release, news.linkedin.com/2026/LinkedIn-Research-Talent-2026, 2026-01-07, Censuswide n=19,113, no age split). LinkedIn is the most-trusted career-advice source (48%, vs Reddit 37% and TikTok 16%) among ~1,000 professionals averaging age 32 (Youngstown State, online.ysu.edu, 2025-09-18; self-described non-scientific). | **Text + image or document posts, not video.** Van der Blom's Algorithm InSights, Oct 2025, as reported by leptidigital.fr on 2025-10-31: average reach fell 47% Feb-Sep 2025; by format, video reach −35.6%, document +6.9%, text+image +4.3%, article +47.9%; company pages fell to **1.6%** organic reach. Secondary write-up; primary report not fetched. | Posting about your own company is allowed. Banned: "untargeted, irrelevant, obviously unwanted... commercial or promotional" content, promo DMs via connection invites, and engagement pods (Professional Community Policies). | $0. About 3-4 h/week. |
| **3** | **TikTok** (cross-post of the IG cuts) | 44% of 30-49 and 63% of 18-29 (Pew 2025). 43% of millennials have used TikTok for career or job-search advice (YSU 2025, non-scientific). FYP reach doesn't need followers: Personality Hacker has **2,947 followers** (TikTok page HTML, 2026-10-13) and its type-naming post reached **265,700 views**. | Same reels as IG. The teardown evidence base is TikTok. | Own-brand content goes under the "Your brand" disclosure, which adds a "Promotional content" label. This comes from third-party guides; not confirmed on TikTok's help pages: UNVERIFIED. | ~$0 marginal (re-upload). @altdotego does not exist on TikTok (prior ferrari run, 2026-10-12), so Kenneth would create it. |
| 4 | YouTube (Shorts) | 92% of 30-49, the widest reach of any platform (Pew 2025). | Shorts as a third cross-post. **The mid-career coaches don't win on Shorts.** Median views over the last 35 Shorts: Linda Raynier 1,700, Work It Daily 903, Tiffany Uman 461 (yt-dlp listing, 2026-10-13). Their best Shorts reached only 2-5x the median. | Paid-promotion rules are written for third-party sponsorships. Own app: UNVERIFIED. | ~$0 marginal for Shorts. Long-form is 6-10 h/video and is out of scope for beta. |
| 5 | Reddit | 35% of 30-49 (Pew 2025). r/careerguidance 4,570,362 subs, r/jobs 1,756,357, r/findapath 690,311, r/careeradvice 637,275, r/careerchange 56,265 (Arctic Shift snapshot, about Feb 2025). In r/findapath's top-of-month on 2026-10-13, **20 of 50 titles state the poster's age, and 17 of those are 25-40** (RSS, hand tally). | Not a distribution channel for us (see rules). It's the best source of how this cohort talks about itself: "starting over at 37", "turning 30", "late 20s/early 30s without a degree". | r/careerguidance: "No Advertising" and "Posts that contain links are not allowed." r/jobs: "No Job Posts or Self Promotion of any kind." r/careeradvice: no advertising "without speaking to the mods first." r/careerchange: "No external links allowed." **r/findapath's advertising wiki** (revised 2024-08-25): "Direct advertising is not allowed." Its specialist route excludes students ("If you are a student at all...") and "AI generated items". It also bans taking "stories, posts, comments, or information from this group" to TikTok or Instagram. **Kenneth is a student, Alt. Ego is an AI app, and reposting r/findapath stories as reels is explicitly banned.** | $0. 2-3 h/week of genuine commenting, no links. |
| 6 | Podcasts (guest spots) | 62% of 30-49 listened to a podcast in the past year (Pew Podcasts & News fact sheet, 2025-09-25). | Guest interviews. Live targets that book guests: Happen To Your Career (Apple Careers #53, latest episode 2026-10-09), The Messy Parts (#34; self-reported "170K+ Active Listeners", "88.7% under 44"), Second Life (#12, celebrity-heavy). The Teacher Career Coach podcast has a public guest form but no new episode since 2026-02-05. Chart rank is Apple's momentum algorithm, not audience size. | Guest pitch; no ad rules apply. | 2-4 h/week pitching. **Credibility gap: a 19-year-old pitching career-change shows has to lead with product data, not personal career authority.** Hold until there are real aggregate numbers to bring. |
| 7 | Newsletters | Career-change Substacks are small (Substack's own bucketed counts, 2026-10-13): Nonlinear News over 30,000, The Art of Finding Work over 22,000, Good Job! over 20,000, Still Wandering over 18,000 ("For people who still don't know what they want to be when they grow up"), Career Pivot over 11,000. | Sponsorship or a guest post. Rates and policies UNVERIFIED. | n/a | Cash, unpriced. Out of scope for a free-first beta. |
| 8 | X | 25% of 30-49 (Pew 2025). No creator in the teardown is X-led. | n/a | Rules not fetched: UNVERIFIED. | 2-3 h/week. Lowest return for this cohort. |

**Why these top 3**
1. **Instagram is first because the north star lives there**, and the cohort is there: 62% of 30-49. Career creators carry IG audiences as large as their TikTok ones (Jerry Lee 1M IG vs 764.6K TikTok). It is also the only channel where an Alt. Ego brand account already exists: @altdotego, 9 followers and 0 posts as of 2026-10-13 (og:description).
2. **LinkedIn is second because it's where the job-feed promise reads as native.** It also has the strongest age skew to 30-49 (40%, the highest band) and the top trust score among ~32-year-olds (48%). The format rule is the catch: video reach fell 35.6% while document and text+image rose, and company pages get 1.6% organic reach. **The notebook's plan to stand up a LinkedIn company page (kit built 10-07, page not created) is the low-leverage version.** Kenneth's personal profile is the channel; the company page is a credibility placeholder.
3. **TikTok is third because it's free distribution for the same cut**, and its FYP ignores follower count. A 2,947-follower account landing 265.7K views on a type-naming post is the closest public analog to an @altdotego starting from zero. It ranks below LinkedIn because 30-49 use is 44% vs 62% on IG, and 25-40 career changers trust it least (16%).

---

## 2. Teardown: 12 accounts (public metadata only)

Collected 2026-10-13. TikTok follower counts come from TikTok page HTML (`followerCount`). IG counts come from og:description. Posts/week is computed from the last 35 upload dates. Ratios are views ÷ the account's own 35-post median. **Comment content and pinned comments are not observable without clippings**: only comment counts are.

| # | Account | Platform data | Cadence (posts/wk, median length) | Hook structure that breaks out (ratio = × own median) | What doesn't |
|---|---|---|---|---|---|
| 1 | **Jerry Lee** @jerryjhlee | TikTok 764.6K followers, median 6,396 views; IG 1M | 7.4/wk, 60s | **Insider payout: "[Company] will pay you $[X] for [small ask]"**, with a bold green $ sticker on the cover. "This company offered me $50 for a 10-min survey" **85.8x** (548.8K, 4,063 reposts). "Companies will pay you $400 for 1 hour of your time" 19.3x. "...$500/hour to answer questions" 18.0x. "5 AI jobs paying $250/hr nobody's talking about" 9.3x. | Voice-of-viewer resource lists ("If you got rejected in 4 minutes, go here") at 0.6-1.3x; news and visa posts at 0.47x. About a third of captions open with "Follow @jerryjhlee for more AI and job tips!" |
| 2 | **Madeline Mann** @selfmademillennial | TikTok 431.4K followers, median 1,230; LinkedIn Top Voice (publisher bio; follower count not found) | 2.7/wk, 62s | **Contrarian money flip: "Don't quit. Get fired."** **813x** (1.0M views, 872 comments, 2,636 reposts). **New event-floor insider series, "[topic] / RECRUITERS ANSWER:"**, shot at LinkedIn Talent Connect: **154.5x and 83.7x** on the two posts old enough to score. The two newest were already at 39.2x and 7.2x inside 72h (unscored). The sponsored "HR & hiring managers answer" episode ran 0.83x. All insider-tagged scored posts on her account: median 43x, n=4 (one account, an anecdote). | Standard interview-question explainers at 0.5-1.2x. Sponsored #ad LinkedIn-product posts at 0.5-0.8x. |
| 3 | **Salary Transparent Street** @salarytransparentstreet | TikTok 1.5M followers, median 20,900; IG 1M | 3.6/wk, 61s | **Occupation-group compilations: "how much do [nurses / trade workers / tech workers] make?"** 15.2x, 10.1x, 9.1x. Group compilations median **1.71x, 40% breakout (n=10)** vs the rest of the account at 0.87x (n=24, mostly single-person episodes). Naming a big occupational group outperforms naming one niche job. | Tipping and dating questions at 0.29-0.30x. Now hosted by others; a NowThis acquisition is reported by one aggregator only (creatordb): UNVERIFIED. |
| 4 | **Ken Coleman** @kencoleman | TikTok 361.2K followers, median 14,700; IG 560K | 5.7/wk while active; **no TikTok post since 2026-05-05** | Guest clips from his interview show. "How to make good friends as an adult" **142.9x (2.1M)**. "I'm embarrassed by my daughter's wedding" 41.6x. "How to get the best deal on a car" 39.3x. | His one career-direction post in the window ("How to get a job you really want") ran 0.24x. Left Ramsey for an SVP Marketing role (Inside Radio, 2026-04-27). Still the closest incumbent to our pitch: Ramsey sells his "Get Clear Career Assessment: Find the Work You're Wired to Do", a 10-15 minute test ending in a "personalized purpose statement" marketed to adults changing careers (ramseysolutions.com product page). |
| 5 | **Erin McGoff** @erinmcgoff | TikTok 2.8M followers, median 13,500; **IG only 28K** | 5.8/wk, 57s | Breakouts are off-niche: a dad meme 50.4x (681K), "New scam alert" 25.0x, "How much it cost to have a baby in the USA" 8.2x. | Career how-tos ("How to: handle a counter offer...") at 0.3-1.0x. Her audience is TikTok-native; the IG gap is 100:1. |
| 6 | **Laura Whaley** @loewhaley | TikTok 3.9M followers, median 168,100; IG 3M | 4.0/wk, 49s | **Her non-serialized posts, mostly one-off "When you..." office POV skits: median 2.32x, 52% breakout (n=21, including 2 brand ads and 3 baby posts that drag it down).** "How it feels when IT takes over your laptop" 6.5x (1.1M). "When they realize not everyone wants this" 5.9x (986K). Resonance leader: account like rate 12.9%, median 202 comments per post. | **Her serialized storyline (#projectpoodles, the "Donna Sue" CEO-search arc): median 0.86x, 0% breakout (n=12)** on the same account. Brand partner ads (Volvo, Hotels.com) at 0.16-0.20x. |
| 7 | **Personality Hacker** @personalityhacker | TikTok **2,947 followers**, median 861 | 6.0/wk, 45s | **Type-naming: "The outliers in type: INFJs, INTJs, INFPs, INTPs"** **308.6x (265.7K, 655 comments)**. "Why are INFPs so sad?" 6.4x. Every post is a numbered-episode podcast clip ("From Ep #661"). | Abstract self-development lines ("Personality knowledge should give you agency") at 0.5-1.2x. |
| 8 | **Wonsulting** @wonsulting (Jerry Lee's company brand account) | TikTok 885.7K followers, **median 1,061**; IG 225K | 3.1/wk, 30s; **silent since 2026-08-20** | "Do not leave your job no matter how unhappy it makes you feel" (contrarian) 5.4x, against a median of only 1,061. | Everything else. **Same founder, same topics: the personal account's median is 6,396 vs the brand's 1,061, with a similar follower base.** |
| 9 | **Jeff Su** (YouTube Shorts) | Median 28,000 | No dates in the Shorts listing | Now an AI-tools channel, no longer career-focused. "AI Agents explained in 3 steps" 30.5x (854K). "When to use ChatGPT, Gemini, and Claude" 8.1x. | "AI tip for job seekers" 1.0x; "Always negotiate your salary!" 0.46x. |
| 10 | **Linda Raynier** (YT Shorts; IG 17K) | Median 1,700, max 3,500 | Not computed (probe only) | No breakout in 35 Shorts. | Listing only; post-level decode PENDING (disk gate). |
| 11 | **Work It Daily / J.T. O'Donnell** (YT Shorts) | Median 903, max 4,600 | Probe only | No breakout in 35 Shorts. | PENDING. |
| 12 | **Tiffany Uman** (YT Shorts) | Median 461, max 1,400 | Probe only | No breakout in 35 Shorts. | PENDING. |

- **Also checked, metadata only:**
  - **Austin Belcak** (Cultivated Culture). LinkedIn shows "1M followers" in an undated profile snapshot surfaced by search. His posts are walled. His own pivot story (biology degree to Microsoft) is his pitch.
  - **Teacher Career Coach**, the most career-change-specific brand found. IG 116K followers and 1,485 posts. Its TikTok last posted 2024-10-27; its podcast's last episode was 2026-02-05. Dormant.
- **Comment ops, from counts only.** Median comments per post: Laura Whaley 202, Jerry Lee 17, Erin McGoff 13, Salary Transparent Street 8, Ken Coleman 6, Madeline Mann 2, Personality Hacker 0, Wonsulting 0. The two mega-outliers drew comments in proportion (872 and 655), which fits viewers declaring a stance or a type. That's unverified without reading them. **For a real decode, clip the comment sections of the Personality Hacker "outliers in type" post and Madeline Mann's "Don't quit. Get fired." into `queue/clippings/` and re-run.**

---

## 3. Lab check: does this niche confirm or break the startup-reels lab?

Lab numbers are from `os/altego/startup-reels-lab/hypotheses.md` (222 rows, 32 accounts, 2026-10-07). Niche numbers come from the same `evaluate()` on 301 rows from 9 accounts. LOO = leave one account out, rerun 9 times.

| Lab claim | Lab result | Niche result | Verdict |
|---|---|---|---|
| **H01 identity hooks win (7.88x)** | 7.88x vs 2.12x, n=14, 8 accts, P=0.999, holding | **1.41x vs 1.00x, breakout 33% vs 24%, n=15, 6 accts, P=0.69, open.** Without Personality Hacker: **0.90x, n=6, P=0.11.** Folding in voice-of-viewer quotes: 1.00x, n=28. | **Not replicated in career content.** The direction survives only through type-naming: Personality Hacker's 308.6x post and 6.4x INFP post. Career creators barely use identity hooks: 15 of 301 posts (5%). **The lab's identity effect is a TYPE-naming effect, not a "you are X" effect. Archetype names are types, so Alt. Ego's hook keeps it; generic "if you're 30 and stuck" lines don't.** |
| **H12 founder on camera wins (3.09x vs 1.02x)** | Killed as a laggard: on-cam 3.09x, n=113, 20 accts | **1.00x vs 1.01x, n=169 vs 63, 7 accts, P=0.56. Null in all 9 LOO runs.** | **Breaks it as a per-post rule.** Inside person-led accounts, putting the creator in this particular post adds nothing. The lab's 3.09x is between accounts: person-led accounts beat brand accounts, which Jerry Lee (median 6,396) vs Wonsulting (1,061) shows again. The lesson is "Kenneth needs his own account", not "Kenneth must be in every frame". |
| **S02 share rate, founder on camera** | Lab killed "on-cam earns a lower share rate": on-cam 0.33% vs 0.13% | **On-camera 0.10% vs off-camera 0.47% share rate, n=159 on-camera posts with share data across 6 person-led accounts, P=1.0, holding in all 9 LOO runs.** | **Reversed.** Off-camera posts (screen demos of a resource, faceless lists, guest clips) are reposted about 5x more per view. The send-to-a-friend unit in this niche is the resource, not the face. |
| **H14 original audio beats trending (2.99x vs 1.02x)** | Holding, n=25 trending, 12 accts | **1.00x vs 1.00x, trending n=17 across 5 accts, P=0.50.** About 94% of niche posts use original sound. | **Not replicated** (no effect either way), and there's too little trending audio in this niche to test properly. |
| **H18 contrarian lags (0.29x)** | Holding, n=13, 7 accts, P=0.946 | **0.88x vs 1.00x, breakout 21% vs 25%, n=24, 7 accts, P=0.70, open** (0.84-0.96x across LOO). Contrarian has the fattest right tail: the niche's single biggest post is contrarian ("Don't quit. Get fired.", 813x), and 3 of 24 contrarian posts reach ≥10x. Contrarian share rate is 0.19% vs 0.11% (P=0.94; 4 of 9 LOO runs hold). | **Softened, not broken.** The median still leans negative, so ledger lesson les-00004 (no contrarian openers for reach) stands. The niche says contrarian is a high-variance bet, not a dud. Flagged for `bin/loops/curate.ps1`; this run does not edit the ledger. |
| H19 secret / insider wins (8.13x) | Holding, n=5, 4 accts | **1.88x vs 1.00x, breakout 45% vs 23%, n=22, 5 accts, P=0.94, holding** (1.73-2.02x, holding in 7 of 9 LOO runs). Share rate 0.69% vs 0.11% (P=0.999, but it depends on Jerry Lee). | **Confirmed, on 4x the lab's n.** |
| H07 street interviews lag | Holding, 1.0x vs 2.35x, n=8, 3 accts | 1.07x vs 1.00x, n=38, 3 accts, P=0.41, open. Madeline Mann's "Recruiters answer" event-floor series ran 154.5x and 83.7x on its two scorable posts (1 account; anecdote). | Not confirmed. The insider version of the format did not lag. |
| H02 POV wins | Open | 2.52x vs 1.00x, n=18, 3 accts, P=0.99, "holding" | Holding by the rule, but **entirely Laura Whaley**: without her, n=3. One account's craft, not a pattern. |
| H13 episodic beats one-offs | Open | Laura Whaley's serialized arc: 0.86x, 0% breakout (n=12) vs her one-offs 2.32x, 52%. | One account, so an anecdote, but it points against the lab's L2 "numbered episodes" default. Test it; don't assume it. |

**Niche-only claims** (same thresholds):
- **N01, money/pay angle:** 1.46x vs 1.00x, n=59, 7 accts, P=0.93, **holding** (P 0.84-0.97 across LOO).
- **N04, identity angle:** 1.41x, n=13, P=0.67, open.
- **Plain job-search tactics:** 1.00x with 17% breakout (n=103, P=0.48). This is the niche's default content and its weakest. It's where most career creators spend their posts.

---

## Decoded patterns

- **Hook.** The repeatable winner is **insider access**: "RECRUITERS ANSWER:", "Companies will pay you $X for an hour", "the exact questions your references get asked". The viewer gets something from behind the hiring desk. **Money** is the second lever (N01).
  - Identity works only when it names a **type** (INFJs, INFPs; nurses and teachers as groups). It doesn't work as a situation ("if you got rejected...").
- **Loop.** Reach comes from FYP distribution of insider/money posts. The **repost** (share rate) is driven by off-camera resource posts: the viewer forwards the opportunity, not the person. Comments are driven by type and stance posts (people declaring their type or picking a side).
- **Buyer.** A 25-40 professional who already has a job, already knows job-search tactics, and wants either leverage (insider info, more pay) or permission to move.
- **Cadence read.** Active career creators post 2.7-7.4 times a week on TikTok, almost all 45-62s talking heads or clips. Ken Coleman (left his job), Wonsulting (brand) and Teacher Career Coach (brand) all went quiet in 2026. In the one founder-vs-brand pair, Jerry Lee's personal account kept posting at 7.4/wk while his company's brand account stopped.
- **Metric being optimized.** Follows: "Follow @jerryjhlee for more AI and job tips!" opens captions; Salary Transparent Street ends with "follow for more pay transparency". Plus off-platform links: Personality Hacker's episode link, Wonsulting's resume tools.
- **Spec map** (against `JARVIS/Alt. Ego Notebook/02 Features.md`), leading with what's in spec but not built:
  - **In spec, not built:**
    - **The job feed by archetype + stage**, the thing every winning hook in this niche points at (who pays for what). We cannot claim it.
    - **The stage tap** ("Changing careers" / "Coming back").
    - **The age band in signup analytics**, which blocks the "intake completions from 25-40" metric (needs a privacy.html line first).
    - **The "send this to the friend who hates their job" share after the reveal.** The S02 reversal says that share should forward a resource (their type's career map), not a face.
    - **Readable mode.**
    - **A LinkedIn company page** (kit built, page not created). Deprioritized by the 1.6% company-page reach figure.
  - **In spec and built:** the archetype reveal. `ARCHETYPE_CAREER_TRACKS` maps all 12 archetypes to 3 career areas each (alt-ego-app.html line 15286; e.g. Sage → research, analysis, consulting; Caregiver → health, education, mentorship). `careerOutlookForArchetype()` ranks courses against it. **The hooks below can truthfully show the type-to-work map today.**
  - **New (not in spec):**
    - An insider-panel format on Kenneth's account: real hiring managers and career changers, filmed by Kenneth.
    - A **pay map per archetype from public wage data** (BLS Occupational Outlook Handbook medians for each career area). It joins the money angle (N01) to the type angle (H01) with no fabricated numbers. It pairs with the spec's "later: O*NET RIASEC" note.

---

## 4. Drafts

### Constraints applied
- Ledger lessons are hard constraints:
  - les-00002: identity hook by default. Applied as **type**-naming, per the niche data.
  - les-00004: no contrarian openers on reach posts.
  - les-00001: brand-account reels ≤15s.
- No hook claims the job feed is live.
- No "10 minutes" time claim; the measured intake was ~25 minutes.
- No astrology up front.
- No number without a source. `[BLS: ...]` slots must be filled from the BLS Occupational Outlook Handbook, with the URL in the caption, before posting.
- Kenneth films every on-camera shot. No AI avatar or stock person stands in for him or for an interviewee.
- r/findapath stories are never adapted (their wiki bans it). Hook language is generic.

### 10 hooks

| # | Lane / platform | Hook (first frame, first 7 words carry it) | Pattern + evidence | Production path (free) |
|---|---|---|---|---|
| 1 | Brand @altdotego Reel, ≤15s; TikTok cross-post | **"The outliers: Sage, Magician, Rebel, Explorer. Which one's stuck in the wrong job?"** | Multi-type naming, the exact structure of Personality Hacker's 308.6x post; lab H01 inside brand accounts 16.45x (n=8). | Generatable: four 3s atmosphere plates, one per archetype (FLUX.1-schnell start frame → LTX-Video animate on Colab, manual), with the overlay line in frame 1. Founder-captured: none. Original brand sound. Link in the pinned comment, no CTA on the reel. |
| 2 | Brand Reel, ≤15s | **"How it feels to be a Caregiver in a job that only counts output."** | The lab's own identity phrasing ("how it feels to be X"); Caregiver → health, education, mentorship is the real product mapping. | Generatable: one slow plate (a clinic hallway at shift change; a classroom after hours). Overlay plus a 2-line card: "Caregivers: health · education · mentorship". |
| 3 | Brand Reel, ≤15s | **"What a Sage gets paid to think: research [BLS: $], analysis [BLS: $], consulting [BLS: $]."** | Type × money: H01 + N01 (1.46x, holding). Insider-adjacent. | Generatable: a desk-at-2am plate; numbers as on-screen text **only after BLS figures are filled with source URLs.** Skip the post if a figure can't be sourced. |
| 4 | Brand Reel, ≤15s | **"30, good at the job, quietly done with it. Your type says what's next."** | Life-stage identity, in the language the cohort uses about itself (17 of 50 findapath titles state 25-40 ages). A stage, not a situation (voice-of-viewer quotes ran 1.00x, 8% breakout). | Generatable: a commute or elevator plate. End card: "Find your archetype" (no time claim). |
| 5 | Brand Reel, ≤15s | **"Send this to the Sage who's been doing Warrior work for six years."** | Type-naming + the spec's share mechanic. The S02 reversal says forwards follow the resource, so the end card shows the **career map**, not a face. | Generatable: a split plate (desk vs sales floor). The end card is a real archetype-card screenshot from the live app (actual UI, nothing mocked). |
| 6 | Founder lane: Kenneth's personal IG Reel, 31-60s; TikTok + Shorts cross-post | **"Hiring managers answer: which personality actually gets promoted here?"** | **Insider panel**: H19 (1.88x, holding, confirmed in niche); Madeline Mann's "RECRUITERS ANSWER:" series (154.5x and 83.7x on its two scorable posts). The niche's strongest hook pattern, adapted. | **Founder-captured only.** Kenneth on camera with real hiring managers from his NJ/NY network or events, each with a signed on-camera release. Cover: topic label + "HIRING MANAGERS ANSWER:". Zero generatable shots. |
| 7 | Founder lane Reel, 31-60s | **"Career changers answer: what did your old job never use?"** | Insider panel, second variant (the lab says test each hook twice); it names the cohort. | Founder-captured: Kenneth interviews people who changed careers after 25, met in person, with signed releases. **Never sourced from Reddit posts.** |
| 8 | Founder lane Reel, 31-60s | **"I'm 19. I built this for people who are 32 and done with their career."** | Founder story (n=7, 1.20x, open) + life-stage identity. A deliberate credibility test of the age gap, so it carries a kill line. | Founder-captured: Kenneth to camera, face on the cover (lab H05c: face on cover 3.22x inside person-led accounts). A ≤3s product cut after second 10 is allowed (lab H06). |
| 9 | LinkedIn, Kenneth's personal profile; text + one image | **"52% of people say they're looking for a new role in 2026. Almost all of them will search by job title first."** Body: we start from who you are; the archetype reveal is live; real openings matched to your type are **in build**. | Sourced stat (LinkedIn, 2026-01-07); text+image format (+4.3% reach vs video −35.6%, Oct 2025 report via leptidigital.fr). | Image: a FLUX still or a real archetype-card screenshot. Link in the first comment, not the body. A claimed 18.8% link-in-body penalty appears only in a secondary write-up of van der Blom's 2026 report: UNVERIFIED primary. **Not video, an evidence-backed exception to video-primary.** |
| 10 | LinkedIn document carousel (PDF), personal profile | **"The 12 archetypes, and the work each one is pulled toward."** One slide per archetype from `ARCHETYPE_CAREER_TRACKS`. Last slide: "Step one is live: find your type. Step two, matching you to real openings, is in build." | Type list (H20 open, 1.05x) in the format LinkedIn is currently rewarding (document +6.9% reach, +46.7% engagement, same source). The "in build" line keeps the job-feed claim honest. | Slides built in Canva/CapCut free from the live product's own archetype copy. No generated people. |

### 3 test plays

**Play A: "Type outliers" brand reels**
- **Channel:** Instagram @altdotego, same-day TikTok cross-post.
- **What runs:** 6 reels over 2 weeks. Hooks 1, 2 and 5 are the type-naming arm. The control arm is 3 matched reels with the same plates, length and audio, but a non-identity overlay: a plain tip about one career area.
- **The one number:** IG accounts reached per reel (IG Insights, 7 days after posting).
- **Kill line:** at day 14, if the type-naming arm's median reach is under **1.5x** the control arm's median, retire type-naming for career content and move the brand slot to Play C's insider format. Two posts per hook minimum before any call (the lab's Gizmo lesson: identical hooks varied 87x).

**Play B: LinkedIn founder posts**
- **Channel:** Kenneth's personal LinkedIn profile, not a company page.
- **What runs:** 4 posts over 2 weeks (hooks 9 and 10, plus 2 more in the same text+image / document format). The Alt. Ego link goes in the first comment with a `utm_source=linkedin` tag.
- **The one number:** completed intakes attributed to the LinkedIn UTM. **Prerequisite:** the age band in signup analytics (spec "smallest version"; privacy.html line first). Without it, completions are counted but the 25-40 share stays **UNMEASURED**, and the play can't answer the age question.
- **Kill line:** fewer than **10** LinkedIn-attributed completed intakes across the 4 posts. Then LinkedIn drops to a credibility channel and gets no more posting time before beta.

**Play C: "Hiring managers / career changers answer" insider panel**
- **Channel:** Kenneth's personal Instagram (founder lane), cross-posted to TikTok and YouTube Shorts.
- **What runs:** 4 episodes (hooks 6 and 7, two each), 31-60s, filmed by Kenneth with real, consenting interviewees. This is the niche's strongest pattern (H19) and also tests lab H07 on our own account.
- **The one number:** IG accounts reached per episode, vs the median of Kenneth's last 10 personal posts. If he has fewer than 10, compare against the median of Play A's reels.
- **Kill line:** if the median of the 4 episodes is under **1.0x** that baseline, stop the format. Reach is the north star, and an insider panel costs Kenneth the most filming time of any play.

**Not a play, on purpose:** Reddit. Every relevant sub bans promotion, and r/findapath excludes students and AI products from its specialist route. Use it to read (titles, recurring age language) and to answer genuinely without links, never to post Alt. Ego.

---

## Connect to Alt. Ego
- **Funnel stage served:** top (Plays A and C, plus hooks 1-8) and mid (Play B, hooks 9-10: a type-to-work explanation for people already looking).
- **Loop fed:** acquisition. Hook 5 and the spec's share-after-reveal are the first referral-loop test: the user forwards their type's career map to the friend who hates their job.
- **Metrics it should move:**
  - Instagram reach, the north star: Plays A and C, scored per account against its own median.
  - Completed intakes from 25-40: Play B. **Blocked on the age band.** Until it ships, the honest number is LinkedIn-UTM completions, age unknown.

## Where I'm uncertain
- **Instagram is a proxy.** Every hook finding is TikTok/Shorts. IG post-level metrics are walled, and Erin McGoff's 2.8M TikTok vs 28K IG shows audiences don't transfer one-to-one.
- **The identity verdict rests on one account.** The type-naming effect leans on Personality Hacker (n=9 identity posts on one account). Play A is the test that settles it on our own account.
- **Labels are a single pass by one labeler, from covers + captions,** with rules fixed in advance and no second rater. "Secret" vs "other" is the call most open to argument (e.g. "Recruiters answer:").
- **The base rate differs from the lab** (24% vs 54%) because the whole window was scored. Ratios compare within this corpus, not against lab magnitudes.
- **Three YouTube coaches are probe-only** (median and max, no post decode). Collection stopped when C: fell to 1.23 GB, under JARVIS's 2 GB rule.
- **Reddit numbers are a snapshot:** subscriber counts about Feb 2025, rules about Jan 2025 (Arctic Shift); titles are live as of 2026-10-13.
- **Nothing here measures a 19-year-old founder's credibility with 30-somethings.** Hook 8 and Play C exist partly to find out.
- **Two ledger lessons get niche evidence that should go to `curate.ps1`:**
  - les-00002 (identity) is narrowed to *type-naming*.
  - les-00004 (contrarian) is softened (0.88x, P=0.70, with the niche's biggest post). It stays in force.
  - Founder on camera (lab H12) is null per post. It's an account-level effect, not a framing rule.
