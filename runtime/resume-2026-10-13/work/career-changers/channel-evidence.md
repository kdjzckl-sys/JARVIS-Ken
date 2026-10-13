# Channel evidence: 25-40 career changers (Alt. Ego beta brief)

Raw research notes. Started 2026-10-13. Research only; nothing posted, no accounts touched.
Rule: every number has a URL + date; anything unsourced is marked UNVERIFIED.

---

## Reddit

### Routes tried (2026-10-13)
- `old.reddit.com/r/<sub>/about.json` -> 302 redirect to login (`reason=lor2`). BLOCKED.
- `www.reddit.com/r/<sub>/about.json` and `/about/rules.json` -> 403 / HTML block page. BLOCKED.
- `api.reddit.com/r/<sub>/about` -> 403. BLOCKED.
- PullPush `api.pullpush.io/reddit/search/submission/` -> `{"error":"Rate limit exceeded. This website does not provide free scraping resources for agents..."}`. BLOCKED.
- WORKED: Arctic Shift API (`arctic-shift.photon-reddit.com/api/subreddits/search?subreddit=<sub>` for subscribers, `/api/subreddits/rules?subreddits=...` for rules). Caveat: Arctic Shift subreddit metadata is a SNAPSHOT; `retrieved_on` timestamps below (subs ~2025-02-14, rules ~2025-01-20..25). Counts and rules may have changed since.
- WORKED: Reddit RSS `www.reddit.com/r/<sub>/top/.rss?t=month` -> 200, gives titles + URLs in top-of-month order (scores not exposed in RSS). Intermittently returns empty (rate limit).

### Subscriber counts (Arctic Shift snapshot)
| Sub | Subscribers | Snapshot date (retrieved_on) |
|---|---|---|
| r/careerguidance | 4,570,362 | 2025-02-15 |
| r/jobs | 1,756,357 | 2025-02-14 |
| r/findapath | 690,311 | 2025-02-14 |
| r/careeradvice | 637,275 | 2025-02-14 |
| r/careerchange | 56,265 | 2025-02-14 |
| r/Career_Advice (variant) | 48,042 | 2025-02-15 |
No separate "CareerChange"/"careerchangers" variant above ~1k found via `subreddit_prefix=career` search (top 25 by subs listed; r/Career 32,817, r/Careers 31,385).

### Rules verbatim (Arctic Shift /api/subreddits/rules; rules snapshot ~Jan 2025)
- r/careerguidance (retrieved 2025-01-23): Rule 2 "No Advertising": "No Advertising. Repeated or egregious offenders may be banned for this offence." Rule 4 "No Link Posts": "Posts that contain links are not allowed. Posts must contain content." Rule 1: "You must format your title as a specific and career related question. This includes using a "?" in the title."
- r/findapath (retrieved 2025-01-23): Rule 4 "Off Topic Post/Comment": "If you want to advertise your service, please check the Wiki and contact mods if your service fits within the guidelines." Rule 3: "All posts must include a *clear request* of the type of path the community can help you find." (Does not apply to "Positive posts of success or offering guidance posts.")
- r/careerchange (retrieved 2025-01-22): Rule 1: "No external links allowed". (Only 3 rules; nothing explicit on self-promo beyond links.)
- r/careeradvice (retrieved 2025-01-20): Rule 3 "Do not sell a product": "We do not allow advertising without speaking to the mods first." Rule 5 "No spam": "Self explanatory."
- r/jobs (retrieved 2025-01-25): Rule 1 "No Job Posts, No Self Promotion": "No Job Posts or Self Promotion of any kind. Posts and/or comments of any "job boards", "job listings", "recruiters", "services", "ads"- regardless of "free" or "paid" are not allowed. ... If you want to advertise, please [buy an ad](https://www.reddit.com/advertising/). If you want to post a survey send a mod mail to get approval first."
- Weekly self-promo thread: none found in any of the five rule sets. (Wiki not yet checked for findapath.)


### r/findapath advertising wiki (Arctic Shift `/api/subreddits/wikis`, page /r/findapath/wiki/index/advertisingpolicies, last revised 2024-08-25, retrieved 2025-01-19)
- "While direct advertising is not allowed, organic posting that results in people DM/Chatting with you is great, it is the intended way!"
- Specialist route "Who is this not for": "If you are a student at all, I'm sorry, but this truly is for people that have graduated college, who are in jobs that work in a higher level capacity." Also excluded: "a resource that is not living. This means, but is not limited to, blogs, hands-off-resources, AI generated items."
- Content reuse ban: "we ask that no stories, posts, comments, or information from this group be taken to be put on Tiktok, Facebook, Instagram or **any other platform** videos, memes, etc."
- Implication (my read): Kenneth (a student) does not qualify for the specialist/advertiser route; an AI app is the excluded "AI generated" category; and lifting r/findapath stories into reels is explicitly banned.

### Top-of-month titles (Reddit RSS `/top/.rss?t=month`, observed 2026-10-13; order = Reddit top sort, scores not exposed)
r/findapath (age mentions bolded by me):
- "I'm **28** years old, I don't do anything all day, I'm scared—please help me" (1wkwfko, 2026-09-19)
- "I'm turning **30** in a few months and just realize how I wasted my 20s not focusing on building a career." (1wns33p, 2026-09-23)
- "Starting Over at **37**" (1x2clv9, 2026-10-10)
- "**31M**, psychosis caused cognitive decline. Ex-software engineer. Need advice on what to do for a career." (1x0snhy, 2026-10-08)
- "**36 M**, still lost career-wise. Who built a successful career after 35?" (1wm4g2t, 2026-09-21)
- "Is it too late to turn life around in your **late 20s/early 30s** without a degree?" (1x4t619, 2026-10-13)
- "**29**, recently started a low-stress $55k WFH—but I'm worried I'm wasting my time" (1wns2ro, 2026-09-23)
- "**27**, living with grandparents , unemployed, and i have no idea what I'm doing with my life." (1wwp7cf, 2026-10-03)
- "I'm **25**, unemployed, unemployable, with no work experience. I have never even looked for a job" (1x2kuvy, 2026-10-10)
- "Hate my job, regret my degree, not sure what to do." (1wfqzyh, 2026-09-14)
- "I hate being a lawyer" (1whc4m7, 2026-09-15)
- "Forced to start over at **40**" (1wivt0m, 2026-09-17)
- "Just turned **27f**, completely lost, overwhelmed, and tired of retail" (1wh74v9, 2026-09-15)
- "I'm in my **mid-20s** with a decent career, but I can't stop grieving the life I could have had." (1x3wjpj, 2026-10-12)
- "At **30**, I realized I might have walked away from the right path 10 years ago. How do you deal with that?" (1wkf3ts, 2026-09-19)
- "Feel stuck and regret about past decisions. **28** years old" (1woui5u, 2026-09-24)
- "If you could start over in your **30s**, what career and city would you choose?" (1wlw9kv, 2026-09-20)
- "I feel like I'm literally an NPC in this world. Has anyone else felt like this?" (1ww3dcn, 2026-10-02)
- "I have a useless degree and I'm in a job with no growth and I don't know what to do." (1wmmqzs, 2026-09-21)
- Count (hand tally): of 50 top-month titles, 20 state the poster's age or decade; 17 of those fall in 25-40 (incl. "late 20s/early 30s", "mid-20s", "30s"); outliers 16, 20M, "late 40s". ("40 year journey" excluded as ambiguous.)
r/careerguidance top-of-month is dominated by in-job workplace/pay politics (e.g. "Is it career suicide to refuse a "promotion" that comes with four direct reports and zero pay bump?" 1wsejs6), not pivots. Pivot-language exceptions: "36M, still lost career-wise. Who built a successful career after 35?" (1wm4hgj, cross-posted), "AI does the one thing I was actually good at now and I don't know what I'm supposed to be good at instead. What am I supposed to compete on?" (1wwgsjf, 2026-10-03), "People who are happy with your career, what do you do?" (1wkk4ne). Only 1 of 50 titles states the poster's age (36M); one more names a target age ("financially stable by 25").
r/careerchange top-of-month (bonus): "39M, quit my six-figure corporate career and want to start over. What paths am I not considering?" (1wg1xub); "Is it possible to change career paths in your 30s?" (1wnl474); "I'm a 30-something social media and influencer marketing expert who is good at her job... but hates it. ... I know what I'm good at, but how do I take that and find a new career?" (1x4jyuz); "37, looking for a new career without a degree" (1x1bxbm); "37M Feeling Stuck / Seeking Advice" (1wn5sx4); "26, burned out from architecture - what career can I pivot into that actually pays?" (1wfxs94); "31 year old looking to exit the trades" (1wm8t8f); "What do you do when you only know what you don't want to do?" (1ww73ib); "Advice on careers that align with my values / goal life" (1wq2x6r).

---

## Pew Research Center: platform use by age (US adults)
Source A: Pew "Social Media Fact Sheet", https://www.pewresearch.org/internet/fact-sheet/social-media/ , published 2025-11-20, NPORS survey Feb 5 - Jun 18 2025, n=5,022. Companion report https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/ (2025-11-20).
% who ever use, by age (2025):
| Platform | 18-29 | 30-49 | 50-64 | 65+ | Total (trend chart 2025 row) |
|---|---|---|---|---|---|
| YouTube | 95 | 92 | 85 | 64 | 84 |
| Facebook | 68 | 80 | 74 | 57 | 71 |
| Instagram | 80 | 62 | 40 | 19 | 50 |
| TikTok | 63 | 44 | 30 | 12 | 37 |
| Reddit | 48 | 35 | 16 | 6 | 26 |
| X | 33 | 25 | 16 | 10 | 21 |
| Snapchat | 58 | 31 | 13 | 4 | 25 |
| WhatsApp | 37 | 40 | 30 | 20 | 32 |
| Threads | 15 | 10 | 6 | 3 | 8 |
- LinkedIn and Pinterest: NOT measured in the 2025 wave (cells blank in Pew's trend-chart data on the fact sheet, checked 2026-10-13).
Source B (LinkedIn, latest Pew age split): "Americans' Social Media Use", https://www.pewresearch.org/internet/2024/01/31/americans-social-media-use/ , published 2024-01-31, survey May 19 - Sep 5 2023. "40% of this age group [30-49] uses LinkedIn, higher than the roughly three-in-ten among those ages 18 to 29 and 50 to 64. And just 12% of those 65 and older say the same." Education: "53% of Americans with at least a bachelor's degree report using the platform" vs 28% some college, 10% HS or less.
LinkedIn total trend (fact sheet chart data): 30% (2023 wave), 32% (2024 wave, 6/10/2024), no 2025 value.
Caveat: Pew bands are 18-29 and 30-49; neither maps cleanly to 25-40. No Pew cut by job-seeker / career-changer status found.

## Ad-audience age splits (DataReportal/Kepios and NapoleonCat)
Caveat for all: these are platform ADVERTISING audiences (registered/addressable), not survey-measured active users. NapoleonCat's US LinkedIn figure equals 82.5% of US population, which shows how inflated "registered" counts are. Use for age SHAPE only.
- LinkedIn, global ad audience, Jan 2025 (DataReportal https://datareportal.com/essential-linkedin-stats , page updated 2025-03-12): 25-34 = 20.5% female + 26.8% male (sum 47.3%, my arithmetic); 35-54 = 9.0% F + 11.7% M (sum 20.7%); 18-24 = 28.7% (sum). Global ad reach "1.20 billion members"; US "250 million registered LinkedIn members".
- LinkedIn, US, Sept 2026 (NapoleonCat https://napoleoncat.com/stats/linkedin-users-in-united-states-of-america/ , observed 2026-10-13): 287,000,000 "users"; 25-34 = 41.8% (120,000,000); 35-54 = 32.1%; 18-24 = 20.2%; 55+ = 5.9%. Caveat on page: "All values are estimates and relate to addressable audience only".
- Instagram, US, Sept 2026 (NapoleonCat https://napoleoncat.com/stats/instagram-users-in-united-states-of-america/ , observed 2026-10-13): 184,003,100 users headline (page also shows 197,300,000 for same month: internal inconsistency); 25-34 = 29.7% (54,700,000 stated); 35-44 = 20.1%; 18-24 = 18.9%. Values matched to labels by the fetch tool (page layout scrambled), so treat as approximate.
- TikTok, global ad audience, Jan 2025 (DataReportal https://datareportal.com/essential-tiktok-stats , updated 2025-03-12): 25-34 = 14.6% F + 20.7% M (sum 35.3%); 35-44 = 7.2% F + 9.2% M (sum 16.4%). Ad reach "1.59 billion users"; US "136 million active TikTok users".
- YouTube, global ad audience, Jan 2025 (DataReportal https://datareportal.com/essential-youtube-stats , updated 2025-03-12): 25-34 = 9.7% F + 12.0% M (sum 21.7%); 35-44 = 8.4% F + 10.1% M (sum 18.5%). Ad reach "2.53 billion users"; US "253 million active YouTube users".

## LinkedIn: career-change / job-seeker behavior (LinkedIn's own)
- LinkedIn Pressroom, "LinkedIn Research: Nearly 80% of people feel unprepared to find a job in 2026...", https://news.linkedin.com/2026/LinkedIn-Research-Talent-2026 , published 2026-01-07. "More than half (52%) of people globally are looking for a new role in 2026". "Nearly two-thirds (65%) of people say finding a job has become more challenging". "81% of people have or say they plan to use AI in their job search". "LinkedIn data shows US applicants per open role have doubled since the spring of 2022." Methodology: Censuswide, 19,113 consumer respondents, Nov 13-28 2025, 13+ markets incl. US. No age-band numbers on the page; it says "All generations, from Boomers to Gen Z, share the same struggle".
- LinkedIn Economic Graph "Work Change Report", https://economicgraph.linkedin.com/research/work-change-report , Jan 2025: professionals entering the workforce today are "on pace to hold twice as many jobs over their careers" vs 15 years ago; "70% of the skills used in most jobs will change" by 2030.
- NOT FOUND: a LinkedIn-published % of members who are "career changers" (switching occupation/industry), or any LinkedIn career-change stat cut to 25-40. UNVERIFIED.

## Podcasts: audience (Pew)
- Pew "Podcasts and News Fact Sheet", https://www.pewresearch.org/journalism/fact-sheet/podcasts-and-news-fact-sheet/ , published 2025-09-25, survey Aug 18-24 2025. % who listened to a podcast in past 12 months, 2025 (2022): all adults 54% (49%); 18-29 67% (67%); 30-49 62% (58%); 50-64 50% (42%); 65+ 33% (28%). No topic-by-age data for career/self-improvement.

## Podcasts: shows (verification sources)
Apple Podcasts US "Top Podcasts in Careers" chart (genre 1410), via public RSS `https://itunes.apple.com/us/rss/toppodcasts/limit=200/genre=1410/json`, feed updated 2026-10-13T14:37 PT. Rank = Apple's chart algorithm (recent follows/listening velocity), NOT audience size. Episode counts / latest-episode dates from iTunes Search API (`itunes.apple.com/search?entity=podcast`), observed 2026-10-13.
| Show | Host | Guests? | Apple Careers rank 2026-10-13 | Latest ep (iTunes) | Audience claim (source) | Pitch route |
|---|---|---|---|---|---|---|
| Happen To Your Career | Scott Anthony Barlow | Yes, career-changer stories + experts (happentoyourcareer.com/podcast) | #53 | 2026-10-09 (734 eps) | "has been listened to over 3 million times across 159 countries" (self-reported bio, coachingforleaders.com/podcast/discover-meaningful-work-scott-anothony-barlow/ , undated, (c)2026) | No guest form found; general contact happentoyourcareer.com/contact/ |
| The Messy Parts | Maryam Banikarim | Yes | #34 | 2026-10-05 (68 eps) | Site claims "170K+ Active Listeners", "Ranked #4 in Apple Careers Podcasts", audience "64.8% women and 88.7% under 44" (themessypartspodcast.com, observed 2026-10-13; self-reported) | Site contact form ("Have a message for us or a guest") |
| Second Life | Hillary Kerr (Who What Wear co-founder) | Yes, successful women who changed careers (celebrity-heavy) | #12 | 2026-10-07 (732 eps) | None found | UNVERIFIED |
| Find Your Dream Job | Mac Prichard (Mac's List) | Yes, weekly expert guests | #80 | 2026-10-07 (699 eps) | None found | No formal form found; macslist.org contact. UNVERIFIED |
| Career Relaunch | Joseph Liu | Yes, career-change stories | not in top 200 | 2026-05-28 (110 eps) | None found | No guest form found. UNVERIFIED |
| The Teacher Career Coach Podcast | Now hosted by Elizabeth Suto (iTunes artist still "Daphne Gomez") | Yes, former teachers | not in Careers top 200 (filed Self-Improvement) | 2026-02-05 (206 eps): ~8 months without a new episode in the feed | None (community "over 100,000 current and former educators", teachercareercoach.com/podcast) | Public Typeform "Apply Here" on teachercareercoach.com/podcast (guests = former teachers, burnout specialists) |
| Pivot with Jenny Blake | Jenny Blake | Yes historically | not in top 200 | 2024-02-24 (379 eps): DORMANT | None | n/a |
| The Ken Coleman Show / Front Row Seat | Ken Coleman (Ramsey) | Front Row Seat = interviews | Front Row Seat #39 | Front Row Seat 2026-06-02; "The Ken Coleman Show" not returned by iTunes search | n/a | Coleman left Ramsey Solutions; Inside Radio 2026-04-27: he accepted "a Senior Vice President of Marketing role 'with a large firm.'" (insideradio.com/free/ken-coleman-exits-the-ramsey-show-for-senior-vp-marketing-role/...). Ken Coleman Show status UNVERIFIED, likely not a live target. |
Also on the 2026-10-13 Careers chart and on-theme: "How Much Can I Make? Real Jobs. Real Stories." #1; "Interesting Jobs the Podcast" #10; "What It's Like To Be... with Dan Heath" #11; "Hello Monday with Jessi Hempel" (LinkedIn) #31; "Career Contessa" #43; "Degree Free" #57; "Squiggly Careers" #140; "The Midlife Reinvention" #147. Guest policies for these not checked. UNVERIFIED.

## Newsletters (Substack's own bucketed counts)
Route: Substack public search API `https://substack.com/api/v1/publication/search?query=<q>` field `rankingDetailFreeSubscriberCount` (Substack rounds DOWN to a bucket: "Over N subscribers"; includes free subs). Observed 2026-10-13. Sponsorship / guest-post policies NOT checked: UNVERIFIED.
| Newsletter | Substack subdomain | Count (Substack) | Positioning (its own hero text) |
|---|---|---|---|
| Nonlinear News | nonlineartechies (nonlinearnews.com) | Over 30,000 | "For highly ambitious people building unconventional careers, brands, and businesses" |
| The Art of Finding Work | artoffindingwork | Over 22,000 | "Job search advice that is pragmatic and unsweetened." |
| Good Job! | hannagetshired | Over 20,000 | "Actionable advice to build a happier and more fulfilling career" |
| Still Wandering | thestillwandering | Over 18,000 | "For people who still don't know what they want to be when they grow up." |
| Career Pivot | mypivot | Over 11,000 | "A Community of Action Providing Holistic Support During Chaotic Career Transitions" |
| Career Strategies (Byron Veasey) | careerstrategies (careerstrategies.jobs) | Over 8,000 | "your guide to navigating today's job market" |
| Another Way (Selina Barker, UK) | anotherwaywithselinabarker | Over 4,000 | career-change coach; free 5-part career change video series |
| Learn Grow Monetize | learngrowmonetize | Over 4,000 | "Behind-the-curtain insights into real career pivots" |
Context: Lenny's Newsletter "Over 1,200,000 subscribers" (lennysnewsletter.com/about) runs a career section but is a product/growth newsletter, not career-change. Off-target big counts: Career Brew "Over 353,000" (recruitment/education, likely India-skewed, UNVERIFIED audience), Remote Jobs and You "Over 111,000".
Non-Substack: Cultivated Culture (Austin Belcak) homepage "Used by 400,000+ job seekers" (product-usage claim, not newsletter subs; cultivatedculture.com observed 2026-10-13). Careershifters and Escape the City homepages: no subscriber number found.

## Cross-platform: where ~32-year-old professionals go for career advice
- Youngstown State University (online.ysu.edu/degrees/education/msed/social-media-job-search-tips/ , published 2025-09-18): "A questionnaire of 1,000 young professionals was conducted on behalf of YSU"; "The average age of respondents was 32"; 70% millennials / 30% Gen Z; country not stated; self-described "non-scientific, exploratory questionnaire". "Two-thirds of Gen Z young professionals (66%) said they've used TikTok for career or job search advice, compared to fewer than half of millennials (43%)." Trust in sources (all respondents): LinkedIn 48%, job boards 44%, Reddit 37%, friends/peers 36%, career coaches 20%, AI tools 18%, TikTok 16%.
- Zety Gen Z report (zety.com/blog/genz-career-trends-report): 896 US Gen Z, Jan 2025, "46%" got a job/internship through TikTok. Vendor survey, Gen Z skews under 25: low relevance for 25-40. "#CareerTok 2 billion views" appears only on unsourced blogs: UNVERIFIED.
- LinkedIn video "36% YoY watch time" figure: secondary (TechRadar/Optimixed), primary LinkedIn source not found: UNVERIFIED.

## Platform self-promotion rules (founder posting about own app)
- LinkedIn Professional Community Policies (linkedin.com/legal/professional-community-policies , observed 2026-10-13): "We don't allow untargeted, irrelevant, obviously unwanted, unauthorized, inappropriate commercial or promotional, or gratuitously repetitive messages or similar content. Do not use our invitation feature to send promotional messages to people you don't know". Also: "don't agree with others ahead of time to like or re-share each other's content" (engagement pods banned). No ban on posting about your own company.
- TikTok Branded Content Policy (tiktok.com/legal/page/global/bc-policy/en , published 2026-08-04, effective 2026-08-31): Branded Content "is content that promotes or reviews a third-party brand"; "When posting Branded Content, you must enable the commercial content disclosure toggle." Own-business promotion: third-party guides say pick "Your brand" in the disclosure toggle, which shows a "Promotional content" label (bazaarvoice.com, darkroomagency.com); TikTok's own help page for that toggle did not render via curl: UNVERIFIED from primary.
- YouTube: paid-promotion checkbox covers paid product placements/endorsements/sponsorships from a third party (support.google.com/youtube/answer/10588440). Whether a founder promoting his own app must tick it: not stated by YouTube in what I could fetch; my read is no, but FTC material-connection norms still apply. UNVERIFIED.
- Instagram: Meta branded-content tools target third-party paid partnerships; own-brand posting is not branded content (my read; Meta policy page not fetched). UNVERIFIED.
- Reddit sitewide (redditinc.com/policies/reddit-rules , observed 2026-10-13), Rule 2: "Abide by community rules. Participate authentically in communities where you have a personal interest, and do not spam or engage in disruptive behaviors (including content manipulation)". Rule 5: "Be authentic. You don't have to use your real name, but do not intentionally mislead others or impersonate an individual or entity in a deceptive manner." Reddit help-center spam article returned 403.
- X: rules page not fetched. UNVERIFIED.

## Organic cost (my read, not sourced)
All channels $0 cash organic. Founder-time estimates per week (my read): LinkedIn 3-4 h (3 posts + 20-30 min/day commenting); IG Reels 4-6 h (3-5 reels, most of it editing); TikTok 3-5 h (reuse IG cuts, but needs native hook/caption work); YouTube long-form 6-10 h per video, Shorts ~1 h each if repurposed; Reddit 2-3 h (comment-first; posts can't link or sell in these subs); X 2-3 h; podcast guesting 2-4 h/week pitching + ~2 h per recorded episode; newsletter sponsorships cost cash (rates UNVERIFIED), swaps/guest posts are time only.

(Pew 2025 age table re-verified from raw fact-sheet HTML table, 2026-10-13.)

## Could not verify
- Any Pew/LinkedIn number cut exactly to 25-40, or by career-changer / job-seeker status.
- LinkedIn usage by age in 2025 (Pew dropped LinkedIn from the 2025 wave); LinkedIn-published % of members changing careers.
- Current (2026) Reddit subscriber counts (Arctic Shift snapshot is Feb 2025; reddit.com about.json blocked); whether rules changed since Jan 2025; any weekly self-promo threads (none in rule text).
- Post SCORES for the Reddit titles (RSS gives top-sort order only; PullPush rate-limited).
- #CareerTok view counts; TikTok own-help text for the "Your brand" toggle; YouTube's stance on self-promotion checkbox; Meta/X rule text.
- Download numbers for any podcast except self-reported claims (HTYC "over 3 million" listens; Messy Parts "170K+ Active Listeners"). Guest-pitch routes for Second Life, Find Your Dream Job, Career Relaunch. Status of The Ken Coleman Show after Coleman's April 2026 exit.
- Newsletter sponsorship rates / guest-post policies.
- Organic time costs (all my estimates).
