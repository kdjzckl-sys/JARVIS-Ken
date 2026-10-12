---
agent: mercedes
query: Is "AI-search visibility" (AEO/GEO, specifically an llms.txt file) a real, cheap first deliverable Auctus could sell to small and mid-market firms, and should auctussystemsops.com carry an llms.txt?
date: 2026-10-12
industry: AI-search visibility (AEO/GEO) as a service to local/regional SMBs
sub_segment: NJ/NY title & settlement agencies, small mortgage brokers, residential RE brokerages (Auctus's live pipeline); roofers/home services as the consumer-shopped contrast case
dispatch: routed by TORQUE (auctus OS) off Kenneth's Instagram saves, 2026-10-12 (inbox/routed/2026-10-12-ig-saves-torque.md, item 2)
partial: false
---

**VERDICT: llms.txt is NOT a gap. No major answer engine documents reading it, Google says in writing that it doesn't use it, and 97% of published llms.txt files got zero requests in May 2026.**
**"AI-search visibility" more broadly is a PARTIAL gap, and not a first deliverable for Auctus.** Consumers do use AI answers for local search. But the work that moves it is listings, indexing, reviews and real content, i.e. local SEO. That category is already sold self-serve at $0-99/mo, and it barely touches demand for referral-led buyers (title, RE brokerage).
**Use it two ways only: a ~45-minute "AI Answer Check" exhibit inside the $2,500 Diagnostic, and possibly a bounded opener test aimed at mortgage brokers. The Auctus site should NOT add an llms.txt now. Brave Search returns zero pages for the domain, and the fix is getting indexed and building an entity footprint, not adding a file.**

VERIFY: (1) Microsoft's 2026-06-02 statement that the Web IQ grounding infrastructure powers ChatGPT. That is the only primary link between the Bing/Microsoft index and ChatGPT search, and OpenAI's own help page names no provider. (2) auctussystemsops.com has zero pages in Brave Search's index. That rests on one scripted check on 2026-10-12, against a control domain that did return results; confirm by hand. (3) That ChatGPT shows Yelp reviews in local answers. Yelp's 8-K confirms an OpenAI *agreement*, but the consumer-facing detail comes from Axios press reporting, not from OpenAI or Yelp. The single largest open execution item is whether a "what ChatGPT says about you" snapshot opens any meetings with a mortgage-broker principal. There is zero evidence either way, so it is a test, not a claim.

# AI-search visibility for SMBs: real deliverable or creator hype?

## Restate

The question is whether Auctus can sell "AI-search visibility" (AEO/GEO, with an llms.txt file as the headline tactic) as a cheap first deliverable to small and mid-market firms. The sub-segment is Auctus's live pipeline: NJ/NY title and settlement agencies, small mortgage brokers, and residential RE brokerages (about 61% of the pipeline). Roofers and home services are kept as the contrast case where consumers shop cold. The trigger was creator content (@kimball.ai: "one llms.txt got ChatGPT recommending a local wrap shop"; @joshuaalbanese and @theromanknox on SEO vs GEO vs AEO). It is treated as a claim to test, not as evidence. Out of scope: enterprise brand-visibility programs (Profound-tier), paid placements, and anything that sends. A gap found here can extend to any local-services SMB whose customers pick a provider from a search box rather than from a referral.

## Answers to TORQUE's five questions (short form)

**1. Does any major answer engine document that it reads llms.txt? No. Zero of five do, and one documents that it does not.**
- **Google AI Overviews / AI Mode.** Google documents that it does *not* use it. The AI optimization guide (added 2026-05-15, llms.txt note added 2026-06-15, page updated 2026-07-10) says: *"You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search"* and *"It's completely fine if you decide to create and maintain LLMS.txt files (or other similar files)"*. The guide adds that such files won't help or hurt Search visibility [1][2]. The older "AI features and your website" page (updated 2025-12-10) says: *"You don't need to create new machine readable files, AI text files, or markup to appear in these features"* [3]. [prospect-safe: Google's own words]
- **ChatGPT search (OpenAI).** OpenAI's crawler page describes OAI-SearchBot as *"used to surface websites in search results in ChatGPT's search features"* and says *"Sites that are opted out of OAI-SearchBot will not be shown in ChatGPT search answers."* It mentions llms.txt only as a link to OpenAI's own documentation index, never as something its crawlers read [5].
- **Claude (Anthropic).** The crawler support article (updated 2026-04-07) does not mention llms.txt. It says disabling Claude-SearchBot *"may reduce your site's visibility and accuracy in user search results"* [6].
- **Perplexity.** The bots page says *"PerplexityBot is designed to surface and link websites in search results on Perplexity"* and recommends allowing it in robots.txt. llms.txt appears only as Perplexity's own docs index [7].
- **Copilot / Bing (Microsoft).** Neither the Feb 2026 AI Performance launch post nor the Oct 2025 "inclusion in AI search answers" guide mentions llms.txt [8][9].
- **The one Google product that does touch it is not an answer engine.** Chrome Lighthouse added an llms.txt audit under "Agentic Browsing". It calls the file an *"emerging convention"* and optional "at the moment", and a 404 scores Not Applicable, so having no file costs nothing [4][16].
- **What actually fetches llms.txt.** The spec's author states it was built for *inference* by LLMs [13]. In practice that means coding agents reading developer docs: Claude-Code is the #2 AI fetcher of llms.txt in Ahrefs' logs [14]. That is why OpenAI, Anthropic and Perplexity all *publish* one for their API docs.
- **Behavioral evidence (vendor, triangulated).** Ahrefs (2026-06-15) looked at 137,210 domains, about 28% of which publish llms.txt. 97% of those files got zero requests in May 2026. The three AI retrieval bots (OAI-SearchBot, PerplexityBot, Claude's search crawler) made 233 fetches in total across thousands of sites. 77% of the bots that fetch llms.txt are not AI tools [14]. SE Ranking (2025-11-07) tested about 300k domains (10.13% adoption) and found no correlation. Removing llms.txt from their XGBoost model *improved* accuracy: *"LLMs.txt might currently introduce more noise than value"* [15]. Search Atlas (13,911 domains) and Trakkr (37,894 domains, p=0.81) report the same result, per secondary coverage I did not open [16][33].
- **The @kimball.ai anecdote.** It is n=1 with no control, and the proposed mechanism is contradicted by the fetch data. I can't refute the anecdote itself without watching the video. (inference) The likelier cause is a simultaneous change in listings, index or reviews. ChatGPT's local answers draw on Yelp, TripAdvisor and Google Maps data [11][17], and those answers vary by query wording and location.

**2. What drives a local SMB being named or cited? Indexing, crawler access, business profiles (Google, Bing, Yelp), and real content and reviews. Not special files.**

| Driver | Primary-sourced? | Evidence |
|---|---|---|
| Being in the engine's index and eligible for a snippet | **Primary** | Google: content *"must be indexed and eligible to be shown in Google Search with a snippet"* [3] |
| Not blocking the engine's search crawler | **Primary** | OpenAI: opted-out sites *"will not be shown"* [5]. Anthropic and Perplexity say the same for their search bots [6][7] |
| Bing / Microsoft index presence (feeds Copilot **and** ChatGPT) | **Primary (Microsoft), not confirmed by OpenAI** | Microsoft Distinguished Engineer, 2026-06-02: *"The same infrastructure powering Copilot, ChatGPT, enterprise systems from Nasdaq, and others"* [10]. OpenAI's help page only says "third-party search providers" (not fetched, 403; per search summary). Peec (vendor, Sept 2026) says ChatGPT also uses its own index plus Google results via scrapers [17] |
| Google Business Profile / Merchant Center | **Primary** | Google: they *"can help your products and services to be visible in both AI responses"*. Heading: *"Optimize your local business and ecommerce details"* [1] |
| Bing Places for Business | **Primary** | Bing Webmaster blog (2026-02-10) recommends registering to keep address, hours and contact current. It also recommends IndexNow for freshness [8] |
| Yelp reviews and listings (ChatGPT) | **Primary for the deal, trade for the surface** | Yelp Q4-25 letter (8-K, 2026-02-12): *"we recently signed an agreement with OpenAI"*; *"recently signed agreements with major AI search providers"* [11]. Axios (2026-07-23) reports ChatGPT will surface Yelp reviews, ratings and photos (secondary; 403 on fetch) [12] |
| Non-commodity content, first-hand reviews, what's said about you across the web | **Primary** | Google: *"Create valuable, non-commodity content"*; AI features *"can show what's being said about products and services across the web"*; *"seeking inauthentic 'mentions' across the web isn't as helpful as it might seem"* [1] |
| Structure: headings, Q&A, schema | **Primary (Microsoft) / explicitly NOT required (Google)** | Microsoft: *"Use schema, clear headings, and modular layouts"* [9]. Google: *"there's no special schema.org markup you need to add"* [1]. The two platforms disagree. Schema is a Bing-side nicety, not a requirement |
| Source mix for local ChatGPT answers: 58% business websites / 27% mentions / 15% directories | **Vendor, stale** | BrightLocal, 800 searches, Nov 2024 data [18]. It predates the Yelp deal and Web IQ, and its "mostly Bing" claim is now incomplete [10][17] |
| AI recommends few locations: ChatGPT 1.2%, Gemini 11%, Perplexity 7.4% vs 35.9% in Google's local 3-pack. Recommended locations average 4.3 stars. ChatGPT/Perplexity profile accuracy about 68% | **Vendor, secondary, multi-location brands not SMBs** | SOCi 2026 Local Visibility Index, via Search Engine Land and SOCi summaries. I did not read the PDF [20]. [internal-only] |
| Consumers using AI for local recommendations | **Vendor survey, sources disagree** | BrightLocal tool page: 58% have used AI to find a local business (n=1,164); 18% contact the AI-recommended business directly; 75% of those then verify on Google (n=673) [19]. BrightLocal's stats page summary: 45% use ChatGPT or other gen-AI tools for local recommendations [18]. Two figures from one vendor, probably different questions. Do not average. [internal-only] |
| AI share of website traffic: 0.32% in 2026 | **Vendor, single source** | SE Ranking traffic study [32]. It undercounts influence because AI answers often end without a click [19]. [internal-only] |

**3. Is anyone selling this to SMBs, at what price, and do buyers pay? The tools are cheap and abundant. Enterprise buyers clearly pay. There is no independent evidence that SMBs pay for done-for-you AEO services.**
- **Self-serve tools (prices read on vendor pages 2026-10-12):**
  - BrightLocal's Local AI Visibility Tracker (Google AI Overviews, AI Mode, ChatGPT; 20 prompts per location) is included in the Track plan: **$41/mo monthly or $31/mo annual, 1 location** [19].
  - HubSpot AEO is **$50/mo** with no HubSpot subscription needed, plus a **free** one-time AI Search Grader covering ChatGPT, Perplexity and Gemini [21].
  - Semrush AI Visibility Toolkit is **$99/mo per domain** (Semrush KB via search; probably the annual-billing rate) [23].
  - Wix ships a native AI Visibility Overview (launched 2025-07-16) [26].
  - Yoast generates llms.txt **free** in its free plugin tier [27].
  - **llms.txt itself is a $0 checkbox for any WordPress site.**
- **Evidence buyers pay (enterprise and agency, not SMB services):**
  - Semrush Q3-25 release (primary): *"AI portfolio ARR more than doubles from second quarter 2025"*, with total ARR at $455.4M [22]. On the earnings call, management guided AI products to "approach $30 million in ARR" exiting 2025 (transcript, trade).
  - Profound raised $96M at a $1B valuation (Lightspeed, Fortune 2026-02-24) with 700+ *enterprise* customers [24], then a reported $180M Series D at $1.8B on 2026-09-15 with 1,000+ brands (CMSWire via search; unread) [25].
  - Yelp is paid by AI search providers to license data. The SMB pays nothing to that channel [11].
- **Done-for-you SMB services: UNSOURCED as market data.**
  - Agency blogs quote $750-1,200/mo "foundational" local packages (one Nashville agency), $1,000-2,500/mo entry retainers, and $1,500-7,500 one-time audits [37]. Every one is a seller quoting its own category.
  - The only "budget survey" is from a GEO-tool vendor: 412 marketers *already spending*, $4,200/mo average across all sizes, SMBs putting 3.2% of their marketing budget into GEO [38].
  - No Fiverr llms.txt gig surfaced in search.
  - No independent survey of SMB GEO spend was found. eMarketer's May 2026 SMB chart is paywalled.
  - **No primary evidence that a title agency, mortgage broker or RE brokerage has paid for AEO as a standalone service.**

**4. Fit with Auctus (answer first): (c) as a product it distracts. (b) It fits inside the Diagnostic as one exhibit. (a) Its value as an opener is untested. Mortgage brokers are the only segment where testing it makes sense.**
- **Pricing pressure.** A buyer can run BrightLocal's AI tracker for **60 months for $2,460**, which is less than one $2,500 Diagnostic [19]. Any standalone AI-visibility offer is priced against $0-99/mo tools and against agencies that already sell it. That is the opposite of Auctus's ops positioning ("buy the part that can't be generated", per the @austriangaul save).
- **Demand that AI visibility actually touches is a minority for Auctus's segments:**
  - **RE brokerage:** 43% of buyers used a referred agent and 18% an agent they'd used before, so at least 61% chose through a relationship. 66% of sellers chose a referred or prior agent (NAR 2025 Profile via Virginia REALTORS) [29].
  - **Title:** referral-led. The CFPB's own 2017 Meridian release says consumers are *"normally able to select the title insurance provider"* [31]. But the "they rely on RE/mortgage professionals" language comes from secondary coverage of the consent order that I could not locate in the primary text (unverified). It is consistent with Auctus's 2026-09-12 finding that title should be a referral-only wave.
  - **Mortgage brokers:** *"Close to half of consumers did not shop before taking out a mortgage"* and only 16.0% considered 3 or more lenders (CFPB NSMO working paper 2017, via secondary) [30]. The half who do shop are the only consumer-search surface in Auctus's pipeline.
- **The binding constraint is conversations, not leads.** TORQUE's routed brief puts contact-to-meeting below 1%. A personalized "here is who ChatGPT/AI Mode names when a buyer in your county asks for a mortgage broker" snapshot is a plausible hook. (inference) It costs about 15 minutes per prospect (estimated), and there is **zero evidence** it converts. That justifies a bounded test, not a pivot. For title principals the hook is weak (inference), because their customers come from agents and attorneys, not from search boxes.
- **Inside the Diagnostic,** an "AI Answer Check" takes about 45 minutes (estimated): crawler and index check, GBP/Bing Places/Yelp claim status, and 10 prompts across ChatGPT, AI Mode and Perplexity. It produces one exhibit page and costs almost nothing. It is not a Build. Every fix it surfaces is either a 10-minute setting or ongoing local-SEO work that the client's web vendor or a $41/mo tool already covers.

**5. Should auctussystemsops.com carry an llms.txt? No, not now. Fix discoverability first.** (PROPOSE ONLY. The site repo is outside JARVIS.)
- **State observed 2026-10-12:**
  - robots.txt is `User-agent: * / Allow: /` with a sitemap (200). llms.txt returns 404. sitemap.xml returns 200 with home, insights and newsletter pages.
  - The homepage carries JSON-LD (ProfessionalService + Person + WebSite, the $2,500 Diagnostic Offer, areaServed NJ/NY) but **no `sameAs`**.
  - Vercel serves it with no X-Robots-Tag.
- **Measured problem:**
  - **Brave Search returns no results for `site:auctussystemsops.com`** ("Not many great matches came back for your search"). A control domain on the same scripted query returned its pages [34]. Per Anthropic's subprocessor list (secondary reports), Brave is the web-search vendor behind Claude [36].
  - This agent's own web-search tool returned **zero relevant hits** for the exact name "Auctus Systems & Ops" and for the domain. Instead it surfaced at least 5 other "Auctus" entities: Auctus Surgical, Auctus Capital Partners, Auctus Systems (Owler), Auctus NZ, Aucctus.
  - Bing could not be checked: it serves scrambled results to scripted queries, so this is unverified.
  - The domain was registered 2026-08-23, so it is about 7 weeks old. Some indexing lag is plausible (inference).
- **Five things that matter more than llms.txt, in order:**
  1. Verify the site in **Google Search Console** and **Bing Webmaster Tools**, submit the sitemap, and turn on **IndexNow**. Bing WMT's free AI Performance report then shows Copilot and partner citations directly [8].
  2. Add **`sameAs`** to the existing JSON-LD (LinkedIn company page, Kenneth's LinkedIn, and a GBP/Bing Places listing if eligible). This disambiguates the brand from the other Auctuses. It is about one line.
  3. Claim **Google Business Profile** and **Bing Places**, as a service-area business if the street address shouldn't be public [1][8].
  4. Earn **third-party mentions**: association member pages, podcast or event listings, guest posts. Google's guide explicitly discounts manufactured mentions [1].
  5. Only after that, add an llms.txt if Kenneth wants it. It's harmless and costs 1 file, but its expected effect on citation is about zero [1][14][15]. Lighthouse scores a missing file Not Applicable, so having none costs nothing [16].

## Top gaps (ranked, all buckets)

| # | Gap (workflow -> buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **AI-answer presence for consumer-shopped local services (mortgage broker > RE brokerage > title)**. The owner or office manager keeps Google Business Profile current at best. Bing Places and Yelp are often unclaimed, and nobody has checked whether the site is in Bing's index (which feeds Copilot and, per Microsoft, ChatGPT) or what ChatGPT/AI Mode answers for "[service] in [county]". Platform docs make index + profiles the documented inputs [1][3][5][8][10][11]. AI referral traffic is ~0.32% of web visits [32] (vendor), and ~half of mortgage borrowers don't shop [30], so the buyer doesn't feel this yet | Make-more | 2 |
| 2 | **Regulated-fact accuracy in AI answers (NMLS ID, license status, fees, hours, service area)**. A compliance-minded principal at a mortgage broker or title agency has no idea what AI engines state about the firm. Listing tools sync name, address and phone but don't check what the AI answer says about licensed facts (inference). ChatGPT/Perplexity profile accuracy is reported at ~68% [20] (vendor, secondary, multi-location brands, unverified for SMBs) | Tooling BROKEN | 2 |
| 3 | **Entity footprint for firms with generic or colliding names**. The founder of a small firm with no PR has a site AI engines can't place. Brave returns zero pages for auctussystemsops.com, and a web search for the exact brand returns 5+ other "Auctus" entities [34]. Mentions are 27% of ChatGPT local sources [18] (vendor, 2024). Google says inauthentic mentions don't help [1], so only real content and real listings move it | Make-more | 1 |

### Killed (tested, not gaps)
- **llms.txt install as a deliverable.** No answer engine documents reading it [1][3][5][6][7][8][9]. 97% of files get zero requests [14], and there is no citation correlation across ~300k domains [15]. Yoast generates one free [27]. **Dead.**
- **AI-visibility monitoring as a "Tooling MISSING" gap.** It exists at $0 (HubSpot grader), $31-41/mo (BrightLocal), $50/mo (HubSpot AEO) and $99/mo (Semrush), plus Wix native [19][21][23][26]. Not missing, not broken.
- **"Your CDN is hiding you from ChatGPT" as a broad pitch.** Cloudflare's own docs say its AI-blocking setting targets *Training* bots. Under the 2026-09-15 defaults for new domains, Training and Agent are blocked on pages with ads while *"Search will remain allowed"* [28]. Real misconfigurations exist case by case (check robots.txt), but it is not a market-wide hole. (Incidence is unmeasured.)

### Bucket counts
- **Make-more:** 2 (gaps #1, #3)
- **Save-time:** 0
- **Tooling MISSING:** 0 (monitoring killed: commoditized)
- **Tooling BROKEN:** 1 (gap #2)

## Why these (evidence)
- Google added an AI optimization guide on 2026-05-15 and an llms.txt clarification on 2026-06-15. The guide says no special files, Markdown, chunking or schema are needed, and that GBP and Merchant Center help visibility in AI responses [1][2]. [prospect-safe]
- OpenAI, Anthropic and Perplexity each document that blocking their *search* crawler removes or reduces visibility. None mentions llms.txt as an input [5][6][7]. [prospect-safe]
- Microsoft says its grounding infrastructure powers both Copilot and ChatGPT, and Bing recommends Bing Places plus IndexNow [8][10]. [prospect-safe, with VERIFY flag 1]
- Yelp disclosed an OpenAI agreement in an SEC filing and plans more licensing with "leading AI search providers" in 2026 [11]. A firm's Yelp listing is now an AI input (surface details per Axios, secondary [12]).
- Ahrefs (137,210 domains): 97% of llms.txt files got zero requests in May 2026, and retrieval bots made 233 fetches in total [14]. SE Ranking (~300k domains): no correlation [15]. [internal-only: vendor studies, but the strongest behavioral data available]
- BrightLocal sells AI-visibility tracking inside a $41/mo plan [19]. That sets the market price of the "measurement" half of AEO for an SMB. [internal-only]

## Product hypotheses
- **Gap 1: "AI Answer Check" (Diagnostic exhibit, not a product).** In about 45 minutes (estimated), check crawler access, Google/Bing index presence, GBP/Bing Places/Yelp claim status, and 10 buyer-style prompts across ChatGPT, AI Mode and Perplexity, ending in one page that lists who gets named instead and why. Pitch to the owner of a mortgage brokerage or RE brokerage. It replaces nothing, because today nobody checks. ACV: **$0 standalone**, included in the $2,500 Diagnostic. If someone insists on a standalone price, the market anchor is $31-99/mo self-serve [19][21][23]. Why now: Google's May 2026 guide, the Yelp-OpenAI deal and Bing's Feb 2026 AI Performance report made the inputs documentable for the first time [1][8][11].
- **Gap 2: "Licensed-Fact Watch."** A monthly check that compares what AI answers say about NMLS ID, license and fees against the firm's source of truth, and flags drift with a correction path (fix GBP, Bing Places or Yelp, then re-check). Pitch to the compliance owner at a mortgage broker. It replaces the current state, where nobody looks. ACV: $50-150/mo (estimated). Why now: SOCi's ~68% accuracy figure (unverified, vendor) [20]. Hold until a 20-prompt sample shows a real wrong licensed fact for an actual NJ/NY broker. If AI answers are accurate for that segment, the gap dies.
- **Gap 3: no hypothesis.** This is PR and content work. Auctus should not build it. The only Auctus action is on its own site (Q5).

## Where I'm uncertain
- **ChatGPT's provider mix is not documented by OpenAI.** The Microsoft statement [10] and the Peec event mapping [17] (vendor) are the evidence. OpenAI's help article returned 403 and I worked from the search summary.
- **Whether AI answers name competitors or aggregators for NJ/NY mortgage and title queries.** For YMYL financial queries, (inference) answers may cite NerdWallet, Bankrate or Zillow rather than any local firm, which would make Gap 1 even thinner. Not sampled. This is the #1 next-pass item.
- **SOCi and BrightLocal stats cover multi-location brands and general consumers,** not NJ/NY title or mortgage. The two BrightLocal consumer figures (58% vs 45%) disagree.
- **Bing index status of auctussystemsops.com is unverified** (scripted Bing queries return scrambled results). Brave is a single scripted check.
- **SMB willingness to pay for done-for-you AEO:** zero independent evidence found. Every price quoted is a seller's own number.
- **The title "relies on professionals" quote** could not be found in the primary CFPB text. The Meridian press release itself says consumers *can* select the provider [31].

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**
- Gap 1 (AI Answer Check), **only as a Diagnostic line item.** It takes hours, needs no client AI team, and adds one concrete exhibit to the $2,500 Diagnostic. As a standalone SKU it fails, because it is priced against $41/mo tools.
- Gap 2 (Licensed-Fact Watch) is technically in-envelope, but hold it until a sample proves wrong licensed facts exist for the segment.

**Out of envelope today but worth tracking:**
- A **standalone GEO/AEO retainer** would need content and PR capacity, competes with agencies at $750-2,500/mo (vendor claims) and with $0-99/mo tools, and pulls Auctus's positioning from ops toward marketing. Revisit only if (a) OpenAI or Google start documenting a paid or structured local-data input that a firm can't self-serve, or (b) the opener test below shows the snapshot books meetings.
- **Agent-readiness for transactions** (Lighthouse "Agentic Browsing", Yelp's planned Request-a-Quote inside ChatGPT [12]). If AI agents start booking quotes or consults directly, structured intake becomes ops work, which is Auctus's lane. Watch; not today.

**Recommended wedge:** do **not** lead with AI visibility. Keep the ops wedge from the 2026-10-07 brief (M1 conditions-to-close chase for brokers, T1 stalled-file and payoff chase for title). Add the AI Answer Check as one exhibit page in every Diagnostic. If TORQUE wants to test the hook, run it **on mortgage brokers only**: 15-20 prospects, opener = "here's who ChatGPT names when a buyer in your county asks for a mortgage broker", **kill condition: 0 meetings from 20**. Nothing sends from this brief; it goes through the existing gates. If the hook converts, use it to open, and then sell the chase build.

## Next pass
- **Run a 30-prompt panel** ("best title company in [county] NJ", "mortgage broker near [town]", "[county] real estate brokerage") across ChatGPT, Google AI Mode, Perplexity and Copilot from a clean profile. Record whether local firms or aggregators get named and whether licensed facts are right. That one run confirms or kills Gaps 1 and 2 for Auctus's actual segments.
- **Confirm Auctus's own index status** in Google Search Console and Bing Webmaster Tools (owner access needed). Then re-run the Brave `site:` check after `sameAs` and the listings ship.

## Sources

Accessed 2026-10-12. Tiers: **primary** (gov, association survey, SEC filing, platform's own documentation), **trade** (industry press), **vendor** (vendor blog/study; use with caution).

1. **Google Search Central: optimizing for generative AI features (AI optimization guide).** https://developers.google.com/search/docs/fundamentals/ai-optimization-guide. llms.txt not needed and neither helps nor hurts; GBP/Merchant Center help; no special schema; updated 2026-07-10. Tier: primary.
2. **Google Search Central: documentation updates changelog.** https://developers.google.com/search/updates. 2026-05-15 "Adding a new guide on optimizing for generative AI features"; 2026-06-15 "Clarifying guidance on llms.txt files". Tier: primary.
3. **Google Search Central: AI features and your website.** https://developers.google.com/search/docs/appearance/ai-features. "no additional requirements"; must be indexed and snippet-eligible; updated 2025-12-10. Tier: primary.
4. **Chrome for Developers: Lighthouse llms.txt audit.** https://developer.chrome.com/docs/lighthouse/agentic-browsing/llms-txt. "Emerging convention", optional; agent-readiness, not search; updated 2026-05-05. Tier: primary.
5. **OpenAI: overview of OpenAI crawlers.** https://developers.openai.com/api/docs/bots. OAI-SearchBot / ChatGPT-User / GPTBot; opted-out sites not shown in ChatGPT search. Tier: primary.
6. **Anthropic: does Anthropic crawl data from the web.** https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler. ClaudeBot / Claude-User / Claude-SearchBot; no llms.txt mention; updated 2026-04-07. Tier: primary.
7. **Perplexity: crawlers.** https://docs.perplexity.ai/guides/bots. PerplexityBot surfaces sites in search; allow in robots.txt. Tier: primary.
8. **Bing Webmaster Blog: Introducing AI Performance in Bing Webmaster Tools (public preview), 2026-02-10.** https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview. Copilot/Bing AI citations report; Bing Places; IndexNow; no llms.txt. Tier: primary.
9. **Microsoft Advertising: optimizing your content for inclusion in AI search answers, 2025-10-08.** https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers. Schema, headings, snippable answers; no llms.txt. Tier: primary.
10. **Microsoft (Knut Risvik): grounding system for the agentic web, 2026-06-02.** https://commandline.microsoft.com/grounding-system-agentic-web-engineering-retrieval/. "The same infrastructure powering Copilot, ChatGPT, enterprise systems from Nasdaq". Tier: primary.
11. **Yelp Q4 2025 letter to shareholders, SEC 8-K Ex. 99.2, 2026-02-12.** https://www.sec.gov/Archives/edgar/data/1345016/000134501626000011/yelpq42025ex992lettertos.htm. OpenAI agreement; licensing to "major AI search providers". Tier: primary.
12. **Axios: Yelp partners with ChatGPT to surface reviews, 2026-07-23.** https://www.axios.com/2026/07/23/yelp-reviews-chatgpt-geo-partnership. Consumer-surface detail and planned Request-a-Quote; 403 on fetch, read via search summary. Tier: trade.
13. **llmstxt.org (Jeremy Howard, proposed 2024-09-03, v2 modified 2026-08-10).** https://llmstxt.org/. Purpose: LLM-friendly content at inference; no engine-adoption claim. Tier: primary (spec).
14. **Ahrefs: "We analyzed 137K sites: 97% of llms.txt files never get read", 2026-06-15.** https://ahrefs.com/blog/llmstxt-study/. Server-log fetch data by bot. Tier: vendor.
15. **SE Ranking: does LLMs.txt impact AI visibility and citations?, 2025-11-07.** https://seranking.com/blog/llms-txt/. ~300k domains, 10.13% adoption, "more noise than value". Tier: vendor.
16. **Search Engine Journal: Google's llms.txt guidance depends on which product you ask; and SE Ranking 300k-domain coverage.** https://www.searchenginejournal.com/googles-llms-txt-guidance-depends-on-which-product-you-ask/575431/ ; https://www.searchenginejournal.com/llms-txt-shows-no-clear-effect-on-ai-citations-based-on-300k-domains/561542/. Lighthouse 404 = Not Applicable. Tier: trade.
17. **Peec AI: ChatGPT search result providers, Sept 2026.** https://docs.peec.ai/research/chatgpt-search-result-providers. Own index + Web IQ + Google via scrapers + Yelp/TripAdvisor (event mapping). Tier: vendor.
18. **BrightLocal: uncovering ChatGPT search sources, 2024-12-12, and local SEO statistics page.** https://www.brightlocal.com/research/uncovering-chatgpt-search-sources/ ; https://brightlocal.com/reports/local-seo-statistics/. 800 local searches; 58/27/15 source split; 45% consumer figure. Tier: vendor.
19. **BrightLocal: Local AI Visibility tool page and pricing page.** https://www.brightlocal.com/local-seo-tools/local-ai-visibility ; https://www.brightlocal.com/pricing/. Tracker included in Track $41/mo monthly ($31 annual); 58% / 18% / 75% consumer stats. Tier: vendor (primary for price).
20. **SOCi: 2026 Local Visibility Index (via Search Engine Land coverage).** https://searchengineland.com/ai-local-visibility-report-2026-468085 ; https://golocal.soci.ai/rs/355-TUF-572/images/The_2026_Local_Visibility_Index_SOCi100.pdf. 1.2% / 11% / 7.4% vs 35.9%; ~68% accuracy; PDF not read. Tier: vendor.
21. **HubSpot: AEO Grader / AI Search Grader.** https://www.hubspot.com/aeo-grader. Free grader; HubSpot AEO $50/mo. Tier: vendor (primary for price).
22. **Semrush: Q3 2025 earnings release, 2025-11-05.** https://s27.q4cdn.com/202248034/files/doc_financials/2025/q3/SEMR-Q3-2025-Earnings-Release.pdf. "AI portfolio ARR more than doubles from second quarter 2025"; ARR $455.4M. Tier: primary.
23. **Semrush KB: AI Toolkit.** https://www.semrush.com/kb/1493. $99/mo per domain (read via search summary; billing basis per trade review). Tier: vendor.
24. **Fortune: Profound raises $96M, 2026-02-24.** https://fortune.com/2026/02/24/exclusive-as-ai-threatens-search-profound-raises-96-million-to-help-brands-stay-visible. $1B valuation, Lightspeed, 700+ enterprise customers. Tier: trade.
25. **CMSWire: Profound nabs $180M, 2026-09-15.** https://www.cmswire.com/digital-experience/profound-nabs-180m-to-scale-ai-marketing-platform/. $1.8B, 1,000+ brands (via search summary). Tier: trade.
26. **Wix press release: AI Visibility Overview, 2025-07-16.** https://www.wix.com/press-room/home/post/wix-launches-ai-visibility-overview-with-full-generative-engine-optimization-support-for-ai-powered. Native CMS AI-visibility tracking. Tier: vendor.
27. **Yoast: how to enable llms.txt.** https://yoast.com/help/enable-llmstxt/. Free-tier llms.txt generation. Tier: vendor.
28. **Cloudflare docs: Block AI bots (updated 2026-07-01) and bots changelog.** https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/ ; https://developers.cloudflare.com/bots/changelog/. Training/Agent blocked on ad pages for new domains from 2026-09-15; "Search will remain allowed". Tier: primary.
29. **Virginia REALTORS: key takeaways from NAR's 2025 Profile of Home Buyers and Sellers, 2025-12-08.** https://virginiarealtors.org/2025/12/08/key-takeaways-from-nars-2025-profile-of-home-buyers-and-sellers. 43% referral / 18% prior agent (buyers); 66% sellers. Tier: trade (association summary of NAR primary).
30. **CFPB Office of Research working paper on mortgage shopping (NSMO), 2017, via HousingWire / Public Citizen.** https://www.housingwire.com/articles/cfpb-borrowers-dont-shop-for-mortgages/ ; https://clpblog.citizen.org/cfpb-report-nearly-half-of-borrowers-do-not-shop-for-a-mortgage/. "Close to half ... did not shop"; 16.0% considered 3+ lenders. Tier: trade (primary PDF not opened; next-pass verify).
31. **CFPB: action against Meridian Title (affiliated-business steering), 2017-09-27.** https://www.consumerfinance.gov/about-us/newsroom/cfpb-takes-action-against-real-estate-settlement-services-provider-steering-consumers-affiliated-business/. "Consumers are normally able to select the title insurance provider". Tier: primary.
32. **SE Ranking: AI traffic research study, 2026.** https://seranking.com/blog/ai-traffic-research-study/. AI platforms = 0.32% of website traffic; ChatGPT 74.78% of AI referrals (via search summary). Tier: vendor.
33. **Search Atlas and Trakkr llms.txt studies (secondary mentions).** https://searchatlas.com/blog/limits-of-llms-txt-for-ai-search-citation-study/ ; https://topify.ai/blog/llms-txt-correlate-ai-citations. 13,911 domains / 37,894 domains, no effect; not opened. Tier: vendor.
34. **Direct observation: Brave Search `site:auctussystemsops.com` vs control domain, scripted fetch 2026-10-12.** https://search.brave.com/search?q=site%3Aauctussystemsops.com. Zero result links plus "Not many great matches"; the control returned pages. Tier: primary (own measurement, single check).
35. **Direct observation: auctussystemsops.com robots.txt / llms.txt / sitemap.xml / homepage JSON-LD, 2026-10-12.** https://auctussystemsops.com/robots.txt. 200 / 404 / 200; JSON-LD has no sameAs. Tier: primary (own measurement).
36. **TechCrunch and Simon Willison: Claude web search uses Brave, 2025-03-21.** https://techcrunch.com/2025/03/21/anthropic-appears-to-be-using-brave-to-power-web-searches-for-its-claude-chatbot/ ; https://simonwillison.net/2025/Mar/21/anthropic-use-brave/. Subprocessor-list evidence. Tier: trade.
37. **Agency pricing blogs (Studio Blue Creative, 310 Creative, Nutshell).** https://studiobluecreative.com/?p=4510 ; https://www.310creative.com/blog/aeo-agency-pricing ; https://www.nutshell.com/blog/geo-costs. Sellers quoting their own category, $750-2,500/mo entry. Tier: vendor (UNSOURCED as market data).
38. **Presenc AI: GEO budget benchmarks 2026.** https://presenc.ai/research/geo-budget-benchmarks-2026. 412 marketers already spending; $4,200/mo average; SMB 3.2% of budget. Tier: vendor.

### Triangulation notes
- **"No answer engine reads llms.txt"**: triangulated across [1][3][5][6][7][8][9] (platform docs, none lists it as an input; Google explicitly excludes it), [14] (fetch logs), and [15] (citation correlation). All converge. The only countervailing signal is Lighthouse [4], an agent-readiness audit rather than an answer engine, and Google's own SEJ coverage frames it the same way [16]. **Confirmed.**
- **"Bing/Microsoft index feeds ChatGPT"**: [10] (Microsoft, primary) and [17] (Peec, vendor) converge on Microsoft grounding feeding ChatGPT. [17] adds that ChatGPT also uses its own index and Google results, and [18]'s 2024 "mostly Bing" is now incomplete. OpenAI does not name providers. **Confirmed that Microsoft is *a* provider; unverified that it is the dominant one.**
- **"Profiles (GBP / Bing Places / Yelp) matter for AI local answers"**: [1] (Google), [8] (Bing), [11] (Yelp 8-K) are three independent primaries. [20] (vendor) adds that Gemini's accuracy tracks Google Maps grounding. **Confirmed.**
- **"SMBs pay for AI-visibility services"**: [37][38] are sellers only; [22][24][25] show *enterprise/tool* demand. No independent SMB evidence. **Unverified. It carries no decision in this brief.**
- **"Consumers use AI for local recommendations"**: [18] says 45% and [19] says 58%, from one vendor with likely different questions. Disagreement surfaced, not averaged. Directionally real, magnitude **unverified**.
- **"Title buyers are referral-led"**: [31] (primary) cuts slightly the other way ("normally able to select"); the reliance language is secondary only. Consistent with Auctus's 2026-09-12 brief. **Unverified at primary level.**
