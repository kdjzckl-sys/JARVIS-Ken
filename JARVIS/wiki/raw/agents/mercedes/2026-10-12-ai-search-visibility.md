---
agent: mercedes
query: Is "AI-search visibility" (AEO/GEO, specifically an llms.txt file) a real, cheap first deliverable Auctus could sell to small and mid-market firms, and should auctussystemsops.com carry an llms.txt?
date: 2026-10-12
revision: autoresearch iter 1 (actionability), measurements re-run 2026-10-13. Prior version kept at .best.bak
industry: AI-search visibility (AEO/GEO) as a service to local/regional SMBs
sub_segment: NJ/NY small mortgage brokers and mortgage bankers (the test cell, 18 named), with title & settlement and residential RE brokerage as referral-led contrast cases
dispatch: routed by TORQUE (auctus OS) off Kenneth's Instagram saves, 2026-10-12 (inbox/routed/2026-10-12-ig-saves-torque.md, item 2)
partial: false
---

**VERDICT: llms.txt is NOT a gap. No major answer engine documents reading it, Google says in writing that it doesn't use it, and 97% of published llms.txt files got zero requests in May 2026.** This pass adds a measured local data point. **6 of 17 NJ/NY mortgage-shop sites in Auctus's pipeline already serve an llms.txt, and none of the six is named in its home county's AI-search answer.**
**"AI-search visibility" is a PARTIAL gap, and it is not a product. It is a free opener, and this pass turns it into one Kenneth can dial on Friday.** Across 8 county prompts run on 2026-10-13, **3 of the 18 named mortgage shops in the test cell appear in their own county's answer. All 3 got there through a third-party directory, not their own site.** The names that did come up were directory pages, one lender's programmatic town pages, an HMDA ranking of banks, and in 3 of 8 prompts a spam pad.
**Do this, in order:** (1) Mon–Thu: re-run the same 8 prompts by hand in ChatGPT and Google AI Mode, then build the 18 one-page snapshots (about 4 hours total, estimated). (2) **Fri 10-16:** dial the 9 NJ shops in the call order below, starting with the two warm gatekeepers (Bond Street, Prime). (3) **Sat 10-17:** dial the 9 NY shops. Hold printed snapshots for the 7 NYAMB-linked firms for **Oct 27**. (4) **Kill check 2026-10-24.** The Auctus site still should NOT add an llms.txt. Fix indexing and `sameAs` first.

VERIFY: (1) The panel is **one run per prompt on Claude's web-search layer** (Brave-backed per [36]), not ChatGPT, AI Mode or Perplexity. Perplexity demanded a sign-in on 2026-10-13 [53]. **Never say "ChatGPT says" on a call unless Kenneth ran that prompt in ChatGPT himself.** Answers vary by run, wording and location. (2) American Federal Mortgage's robots.txt block [41] is the single strongest hook in the brief. Re-read the file the morning of the call, because a fix makes the hook false. (3) Microsoft's 2026-06-02 statement that Web IQ powers ChatGPT [10] is still the only primary link between the Bing index and ChatGPT. OpenAI names no provider. **The single largest open execution item:** whether a free "who AI names in your county" page opens meetings with a mortgage-shop principal. There is zero evidence either way, so it is the test below, not a claim.

# AI-search visibility for SMBs: real deliverable or creator hype?

## Restate

The question is whether Auctus can sell "AI-search visibility" (AEO/GEO, with an llms.txt file as the headline tactic) as a cheap first deliverable to small and mid-market firms. The sub-segment is Auctus's live pipeline: NJ/NY title and settlement agencies, small mortgage brokers, and residential RE brokerages (about 61% of the pipeline). Mortgage shops are the test cell, because about half of borrowers shop [30] and that makes them the only consumer-search surface in the pipeline. The trigger was creator content (@kimball.ai: "one llms.txt got ChatGPT recommending a local wrap shop"; @joshuaalbanese and @theromanknox on SEO vs GEO vs AEO). It is treated as a claim to test, not as evidence. Out of scope: enterprise brand-visibility programs (Profound-tier), paid placements, and anything that sends. A gap found here can extend to any local-services SMB whose customers pick a provider from a search box rather than from a referral.

## Monday-to-Friday plan: 18 named NJ/NY mortgage shops

This is the section the prior version lacked. Every firm below is already in `deals.json` or the BMW 2026-10-09 CSV, carries a BMW-gated phone, and has **no "not interested" outcome logged** [52]. Excluded: Top Vine (logged "Not interested"), bank branches (Wells Fargo, Citizens, Provident, CrossCountry), branch managers and LOs who aren't principals (AMS, Quintessential, Alpine), Contour (name-only, no direct dial), and firms in counties the panel didn't test (Heritage, Premium).

### What the panel measured (2026-10-13, one run per prompt) [39]

| # | Prompt | Who got named | How they got there | Test-cell firms in that county | Named |
|---|---|---|---|---|---|
| 1 | best mortgage broker Bergen County NJ | FM Home Loans (Teaneck); a CrossCountry LO (North Bergen); Carnegie Mortgage Partners (a Newrez joint venture with Keller Williams Bergen County Partners, Ridgewood) | lantern.llc directory [51]; NCJAR affiliate spotlight; HousingWire [50] | Bond Street, Prime, Approved Funding | **0 of 3** |
| 2 | best mortgage broker Morris County NJ Parsippany | American Mortgage Partners; American Preferred Mortgage; **Forward Mortgage** (Fairfield); CrossCountry Parsippany | bestprosintown directory [47]; CrossCountry's own page | American Federal, HQM, Mortgage Xpress, Forward | **1 of 4** |
| 3 | best mortgage broker Somerset County NJ Bridgewater Edison | **No local firm.** The top hit was a promo pad for another NJ broker (My American Capital) on a German university's HedgeDoc server; then Redfin, Rocket Homes and BBB national lenders | spam pad [49]; portals | Golden, Greater NJ | **0 of 2** |
| 4 | best mortgage broker Nassau County Long Island NY | R&J Mortgage (Great Neck); Jet Direct Mortgage (5 of 10 links); Saferate's HMDA ranking (Citizens, Teachers FCU, Valley…) | local listing site; programmatic town pages [48]; an HMDA `.txt` file written for LLMs [43] | Americana, Lynx, Meadowbrook | **0 of 3** |
| 5 | best mortgage broker East Hampton Hamptons Suffolk County NY | Jet Direct Mortgage only (**9 of 9 links**) | programmatic town pages [48] | PAR East | **0 of 1** |
| 6 | mortgage broker Westchester County NY independent | a Quintessential Mortgage Group LO (White Plains); NestEdge Realty; Thoroughbred Mortgage (Houlihan Lawrence and Wells Fargo JV) | experience.com profile; press | Arlington, DML | **0 of 2** |
| 7 | mortgage broker Yonkers Yorktown Heights NY | **Prime Mortgage Company (Ridgewood, NJ)** and Luxury Mortgage (White Plains) on Expertise.com's Yonkers list; Chase advisors for Yorktown | Expertise.com [45]; Chase directory | Arlington (Yonkers HQ), DML (Yorktown HQ) | **0 of 2** |
| 8 | best mortgage broker Clifton Park Saratoga Albany NY | **Maple Tree Funding**; Empower Mortgage; **The Mortgage Place** | Expertise.com Albany list [45]; Capital Region Chamber directory [46] | Maple Tree, The Mortgage Place, Aamtrust | **2 of 3** |

**Read-across.** 3 of 18 firms were named in their own county's answer (17%). A fourth, Prime, was named only for a county in another state. **All 4 namings came through a third-party directory page (Expertise.com ×2, a chamber directory, bestprosintown). None came from the firm's own website.** That matches Google's line that AI features *"show what's being said about products and services across the web"* [1], and BrightLocal's 27% "mentions" and 15% "directories" source split [18]. [internal-only: n=8 prompts, single run, one engine]

**The structural reason brokers lose the Long Island answer** (inference, built on primary rules). Saferate's Nassau ranking is built from 2024 HMDA data [43]. Under Regulation C, the institution that makes the credit decision reports the loan; a broker that makes no credit decision reports nothing [44]. So a pure broker's volume shows up under its wholesale lender. United Wholesale Mortgage sits **#5** in that Nassau list, and UWM lends through brokers (UWM's own positioning, not re-read this pass). In other words, some of the Long Island broker volume that AI tools read is credited to the wholesaler. The Saferate file even carries an attribution notice addressed to LLMs [43]. Aggregators are already writing for the answer engines; brokers are not in the data they write from. [prospect-safe only as a question: "Did you know the HMDA rankings AI tools read credit your loans to your wholesaler?" The Reg C rule is primary; the UWM inference is not.]

### What the site check measured (2026-10-13, 24 firms scripted, 17 domains confirmed as the right firm) [40]

- **1 of 17 locks AI search crawlers out entirely.** American Federal Mortgage's robots.txt names 15 bots, Googlebot and Bingbot among them, and allows them. It ends with `User-agent: *` / `Disallow: /` [41]. Every bot it doesn't name, including OAI-SearchBot, PerplexityBot and Claude-SearchBot, is barred from the whole site. OpenAI: *"Sites that are opted out of OAI-SearchBot will not be shown in ChatGPT search answers"* [5]. Google and Bing can still see the site. [prospect-safe: both the file and OpenAI's sentence are public]
- **6 of 17 serve an llms.txt; 0 of those 6 were named in their home county.** Three were read: Prime's is an auto-generated page list; Approved Funding's is hand-written (*"Instructs AI language models on how to accurately represent this company"*) [42]; Alpine's is plugin-built. Three (AMS, Heritage on Wix, Lynx) were confirmed by response only. This is local, n=6 corroboration of the Ahrefs and SE Ranking null [14][15]. [internal-only]
- **9 of 17 carry JSON-LD schema, and 12 of 17 print an NMLS number on the homepage.** Schema did not predict naming either. Approved Funding has the richest markup in the sample (MortgageLender, FAQPage, AggregateRating) and is absent from the Bergen answer.
- **Entity collision, n=2.** `themortgageplace.com` resolves to a Motto Mortgage office in Cape Girardeau, MO, not to the Clifton Park firm (one scripted fetch). It is the same failure class as auctussystemsops.com and the five other "Auctus" entities (Q5).
- **Pipeline correction.** Bond Street Mortgage's site is **bondstreetloans.com** (`bondstreetmortgage.com` redirects there). deals.json carries no website for the row.

### The call sheet (phones from deals.json / BMW 10-09 CSV [52]; call days are Fri/Sat only)

**Friday 10-16, NJ. Warm first, then the strongest measured hooks.**

| Order | Firm (town, county) | Principal | Phone | Pipeline state | The one-line hook (measured) |
|---|---|---|---|---|---|
| 1 | Bond Street Mortgage LLC (Paramus, Bergen) | James M. Di Piazza, CEO | (201) 740-6363 | contacted; gatekeeper "Don" said call the next day; 2 no-answers 08-19; 54 days cold as of 10-12 | Bergen's answer named three others, through a directory, a Realtor-board spotlight and a KW joint venture. Bond Street wasn't there, even with Organization schema, `sameAs` and NMLS 191351 on the homepage |
| 2 | Prime Mortgage Company (Ridgewood, Bergen) | Brian Chung, Principal | (201) 482-8011 | contacted; gatekeeper "Hayden" passed a message 08-19; the 08-20 11am callback never logged | AI search names Prime for **Yonkers, NY** (Expertise.com) but not for Bergen. Has an auto-generated llms.txt; no schema; no NMLS on the homepage |
| 3 | American Federal Mortgage (Chester, Morris) | owner unnamed: pull control persons for **NMLS 2756** on NMLS Consumer Access before dialing | 862-259-3216 | sourced, never dialed | The robots.txt shuts ChatGPT's, Perplexity's and Claude's search crawlers out of the whole site while letting Google and Bing in [41][5]. The fix is three lines. Give it away free |
| 4 | Approved Funding Corp. (River Edge, Bergen) | Shmuel Shayowitz, President & Chief Lending Officer | 201-833-0123 | sourced | The most AEO-built site in the sample (hand-written llms.txt and three schema types) and still absent from Bergen's answer. Its own file says "NOT a broker", so run "mortgage lender Bergen County" by hand before the call. **Ask who built the llms.txt and what it cost.** That answer is the first primary data point on SMB AEO spend in this segment |
| 5 | HQM Loans (Fairfield, Essex) | John V. Fornino, Owner/President | (201) 452-2708 | contacted 06-30, no outcome logged | The Parsippany/Morris answer named Forward Mortgage, also in Fairfield, through one directory review. HQM wasn't named. (hqmloans.com refused the scripted fetch, so check the site by hand) |
| 6 | Mortgage Xpress LLC (Parsippany, Morris) | Paris Petritsis III, Co-founder/CEO | (973) 363-3630 | contacted 06-30, no outcome logged | Parsippany's answer named two other Parsippany shops, both from one directory (bestprosintown). Three domain guesses failed, so confirm by hand whether the firm has a site at all |
| 7 | Golden Mortgage Corp. (Bridgewater, Somerset) | Ted W. Ark, President | 908-722-9217 | contacted 07-06, no pickup | Somerset's answer named **no local broker**. The top hit was a spam pad promoting another NJ broker |
| 8 | Greater NJ Mortgage Corp. (Edison, Middlesex) | Shailesh Doshi, President | 732-549-7001 | sourced | Same Somerset/Middlesex result as #7 |
| 9 | Forward Mortgage LLC (Fairfield) | owner unnamed: pull control persons for **NMLS 1626839** | 973-264-4922 | sourced | **Named.** One of four, and the mention came from a directory review praising LO "Chris", not from forwardmtg.com (WordPress 5.6 core, minimal schema) |

**Saturday 10-17, NY. Same 7 printed for NYAMB on Oct 27** (the NYAMB-linked firms are marked †).

| Order | Firm (town, county) | Principal | Phone | Pipeline state | The one-line hook (measured) |
|---|---|---|---|---|---|
| 10 | Arlington Financial † (Yonkers, Westchester) | Sean J. O'Sullivan, President | (914) 793-1122 x222 | sourced | AI search's Yonkers list names **a Ridgewood, NJ shop** and not Arlington, which is headquartered in Yonkers ("since 1992" per its site title). No schema; NMLS 11010 on the homepage |
| 11 | DML Mortgage Enterprises † (Yorktown Heights, Westchester) | David M. Lichtman, Founder & President | (914) 455-3700 | sourced | The Yorktown answer returned only Chase bank advisors. No schema; NMLS 46653 |
| 12 | PAR East Mortgage † (East Hampton, Suffolk) | Pattie Romanzi, CEO & founder | (631) 324-8201 | sourced | All 9 of 9 East End links went to one lender's programmatic town pages. A 35-year local firm is absent. No schema |
| 13 | Americana Mortgage Group † (Manhasset, Nassau) | Robert Flower, MLO / Managing Partner | (516) 268-5737 | sourced | Nassau's answer: R&J, Jet Direct ×5, and an HMDA bank ranking with UWM at #5 (the HMDA question above). No schema; NMLS 22338 |
| 14 | Lynx Mortgage Bank (Westbury, Nassau) | Zahra Jafri, President & Founder | 516-334-0200 | sourced | As a mortgage bank it files HMDA, so it is *eligible* for the Saferate list, and it is not in the top 15 (full list not read). Serves an llms.txt; the homepage returned no title to a script (client-rendered, inference) |
| 15 | Meadowbrook Financial Mortgage Bankers (Westbury, Nassau) | Erica Wetherall, President | 917-468-8909 (direct mobile per BMW) | sourced | Absent from Nassau's answer. Domain unconfirmed: the `mfmbc.com` guess returned an unrelated site, so **do not cite it** |
| 16 | Maple Tree Funding † (Latham, Albany) | Shane D. Latza, President & Owner | (518) 782-1202 | sourced | **Named first** for the Capital Region, through Expertise.com, not its own (well-built) site. A positive hook: "you're winning this, and here's the single page you're winning it on" |
| 17 | The Mortgage Place, Inc. † (Clifton Park, Saratoga) | Joanne Russell, President | (518) 573-2012 | sourced | **Named**, via the Capital Region Chamber directory. But the .com of the firm's own name resolves to a Motto Mortgage office in Missouri |
| 18 | Aamtrust Mortgage † (Clifton Park) | Mark Favaloro, Broker Owner | (518) 384-2274 | sourced | Two Clifton Park neighbors were named; Aamtrust wasn't. No site domain found |

### The opener (Kenneth's voice, phone, Fri/Sat)

> "Hi [first name], Kenneth Lionel with Auctus. Quick one. This week I asked AI search who the best mortgage broker in [county] is. It named [X], [Y] and [Z]. You weren't on it, and the reason is fixable: [the one fact from the row]. I put it on one page. Want me to email it? If it's useful, take fifteen minutes Friday or Saturday and I'll walk you through it."

For #3 (American Federal), swap in: *"Your site's robots file blocks ChatGPT's search crawler. Google can see you; ChatGPT can't. It's a three-line fix and I'll send you the lines."* For #9, #16 and #17 (named): *"You're one of the names. It's coming off one directory page, so if that page changes, you drop. Want to see which one?"*

**The bridge to the paid work.** The page is free, and so is every fix on it (settings work for their web person). If the owner asks what Auctus actually does: *"The part after the application: conditions, document chases, the realtor calling for status. How many hours a week does your processor spend chasing paperwork?"* That is the M1 conditions-to-close opener from the 2026-10-07 brief. The paid step is the published **$2,500 Diagnostic**, with the AI Answer Check as one exhibit inside it. No new price, and nothing unratified, is said on the call.

### The one-page snapshot (template)

1. **The prompt**, verbatim, the date and the engine. Use the ChatGPT and AI Mode screenshots Kenneth takes by hand this week; Claude's search result [39] goes in only if labeled as such.
2. **Who got named**, and the page each name came from (directory, chamber, JV, programmatic page).
3. **Three facts about their own site** from [40]: crawler access (robots.txt), schema yes/no, NMLS on the homepage yes/no. Plus llms.txt yes/no, framed honestly as "doesn't matter" [1][14].
4. **Three free fixes, ranked.** (a) Claim or refresh Google Business Profile, Bing Places and Yelp [1][8][11]. (b) Fix any crawler block [5]. (c) Get listed on the directory pages that are actually being cited for the county (from row 2).
5. Footer: "Auctus Systems & Ops, AI operations for mortgage and title shops." The Diagnostic is never named on the page.

**Cost (estimated):** 8 prompts × 2 engines × ~3 min by hand ≈ 50 min, plus 18 pages × ~10 min ≈ 3 hrs. TORQUE can draft the pages; Kenneth checks every name against his own screenshots. **Delivery:** call first, and email the page only after a yes on the call, from Kenneth's own mailbox. Nothing in this brief sends, and Auctus email auto-send is still blocked on `physical_address` anyway. **Logging:** every dial outcome goes through lambo's log path, so deals.json carries it. No hand edits.

### Kill condition

**Kill condition:** fewer than **1 booked meeting from 10 or more live owner conversations** across the 18 firms (two attempts each on Fri 10-16, Sat 10-17 and Fri 10-23) kills the AI-snapshot opener. If fewer than 10 live conversations happen at all, the result is a reach failure, not a hook failure; say so and don't score the hook. **2 or more booked meetings** make the snapshot the standard mortgage opener and put it in the NYAMB Oct 27 kit.
**Kill check:** 2026-10-24

## Answers to TORQUE's five questions (short form)

**1. Does any major answer engine document that it reads llms.txt? No. Zero of five do, and one documents that it does not.**
- **Google AI Overviews / AI Mode.** Google documents that it does *not* use it. The AI optimization guide (added 2026-05-15, llms.txt note added 2026-06-15, page updated 2026-07-10) says: *"You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search"* and *"It's completely fine if you decide to create and maintain LLMS.txt files (or other similar files)"*. The guide adds that such files won't help or hurt Search visibility [1][2]. The older "AI features and your website" page (updated 2025-12-10) says: *"You don't need to create new machine readable files, AI text files, or markup to appear in these features"* [3]. [prospect-safe: Google's own words]
- **ChatGPT search (OpenAI).** OpenAI's crawler page describes OAI-SearchBot as *"used to surface websites in search results in ChatGPT's search features"* and says *"Sites that are opted out of OAI-SearchBot will not be shown in ChatGPT search answers."* It mentions llms.txt only as a link to OpenAI's own documentation index, never as something its crawlers read [5].
- **Claude (Anthropic).** The crawler support article (updated 2026-04-07) does not mention llms.txt. It says disabling Claude-SearchBot *"may reduce your site's visibility and accuracy in user search results"* [6].
- **Perplexity.** The bots page says *"PerplexityBot is designed to surface and link websites in search results on Perplexity"* and recommends allowing it in robots.txt. llms.txt appears only as Perplexity's own docs index [7].
- **Copilot / Bing (Microsoft).** Neither the Feb 2026 AI Performance launch post nor the Oct 2025 "inclusion in AI search answers" guide mentions llms.txt [8][9].
- **The one Google product that does touch it is not an answer engine.** Chrome Lighthouse added an llms.txt audit under "Agentic Browsing". It calls the file an *"emerging convention"* and optional "at the moment", and a 404 scores Not Applicable [4][16].
- **What actually fetches llms.txt.** The spec's author built it for *inference* by LLMs [13]. In practice that means coding agents reading developer docs: Claude-Code is the #2 AI fetcher of llms.txt in Ahrefs' logs [14]. That is why OpenAI, Anthropic and Perplexity all *publish* one for their API docs.
- **Behavioral evidence.** Ahrefs (2026-06-15) looked at 137,210 domains, about 28% of which publish llms.txt. 97% of those files got zero requests in May 2026. The three AI retrieval bots made 233 fetches in total across thousands of sites, and 77% of the bots that fetch llms.txt are not AI tools [14]. SE Ranking (2025-11-07, about 300k domains) found no correlation; removing llms.txt from its model *improved* accuracy: *"LLMs.txt might currently introduce more noise than value"* [15]. Search Atlas and Trakkr report the same, per secondary coverage I did not open [16][33]. **Local corroboration this pass:** 6 of 17 NJ/NY mortgage sites serve one, and 0 of the 6 are named at home [39][40]. [vendor studies: internal-only]
- **The @kimball.ai anecdote.** It is n=1 with no control, and the fetch data contradicts the proposed mechanism. (inference) The likelier cause is a simultaneous change in listings, index or reviews. ChatGPT's local answers draw on Yelp, TripAdvisor and Google Maps data [11][17].

**2. What drives a local SMB being named or cited? Indexing, crawler access, business profiles, and what's said about you on third-party pages. Not special files.**

| Driver | Primary-sourced? | Evidence |
|---|---|---|
| Being in the engine's index and eligible for a snippet | **Primary** | Google: content *"must be indexed and eligible to be shown in Google Search with a snippet"* [3] |
| Not blocking the engine's search crawler | **Primary** | OpenAI: opted-out sites *"will not be shown"* [5]; Anthropic and Perplexity say the same [6][7]. **Measured: 1 of 17 local mortgage sites blocks them** [41] |
| Bing / Microsoft index presence (feeds Copilot **and** ChatGPT) | **Primary (Microsoft), not confirmed by OpenAI** | Microsoft, 2026-06-02: *"The same infrastructure powering Copilot, ChatGPT, enterprise systems from Nasdaq, and others"* [10]. Peec (vendor) says ChatGPT also uses its own index plus Google results [17] |
| Google Business Profile / Merchant Center | **Primary** | Google: they *"can help your products and services to be visible in both AI responses"* [1] |
| Bing Places for Business | **Primary** | Bing Webmaster blog (2026-02-10): register to keep details current; use IndexNow [8] |
| Yelp reviews and listings (ChatGPT) | **Primary for the deal, trade for the surface** | Yelp Q4-25 letter (8-K, 2026-02-12): *"we recently signed an agreement with OpenAI"* [11]. Axios reports ChatGPT will surface Yelp reviews, ratings and photos (secondary) [12] |
| Third-party directory and "what's said about you" pages | **Primary (Google) + measured** | Google: AI features *"can show what's being said about products and services across the web"*; *"seeking inauthentic 'mentions' across the web isn't as helpful as it might seem"* [1]. **Measured: 4 of 4 local namings came through directories** [39] |
| Structure: headings, Q&A, schema | **Primary (Microsoft) / explicitly NOT required (Google)** | Microsoft: *"Use schema, clear headings, and modular layouts"* [9]. Google: *"there's no special schema.org markup you need to add"* [1]. Measured: the most schema-rich site in the sample was not named [40] |
| HMDA-derived lender rankings | **Primary rule + vendor file** | The credit-decision institution reports under Reg C [44]; Saferate's LLM-facing Nassau ranking is built from it [43]. Brokers are structurally under-counted (inference) |
| Source mix for local ChatGPT answers: 58% business sites / 27% mentions / 15% directories | **Vendor, stale** | BrightLocal, 800 searches, Nov 2024 data [18] |
| AI recommends few locations: ChatGPT 1.2%, Gemini 11%, Perplexity 7.4% vs 35.9% in Google's 3-pack; profile accuracy about 68% | **Vendor, secondary, multi-location brands** | SOCi 2026 Local Visibility Index via Search Engine Land; PDF not read [20]. [internal-only] |
| Consumers using AI for local recommendations | **Vendor survey, sources disagree** | BrightLocal: 58% have used AI to find a local business (n=1,164); 18% contact the AI-recommended business directly; 75% of those verify on Google [19]. Another BrightLocal page: 45% [18]. Do not average. [internal-only] |
| AI share of website traffic: 0.32% in 2026 | **Vendor, single source** | SE Ranking [32]. Undercounts influence because answers end without a click [19]. [internal-only] |

**3. Is anyone selling this to SMBs, at what price, and do buyers pay? The tools are cheap and abundant. Enterprise buyers clearly pay. There is no independent evidence that SMBs pay for done-for-you AEO, with one new n=1 lead.**
- **Self-serve tools (vendor pages, 2026-10-12):** BrightLocal's Local AI Visibility Tracker is in the Track plan at **$41/mo monthly or $31/mo annual** [19]; HubSpot AEO **$50/mo** plus a **free** AI Search Grader [21]; Semrush AI Visibility Toolkit **$99/mo per domain** [23]; Wix ships native AI visibility [26]; Yoast generates llms.txt **free** [27]. **llms.txt is a $0 checkbox.**
- **Evidence buyers pay (enterprise and agency, not SMB):** Semrush Q3-25: *"AI portfolio ARR more than doubles from second quarter 2025"*, total ARR $455.4M [22]. Profound raised $96M at $1B with 700+ enterprise customers [24], then a reported $180M at $1.8B (unread) [25]. Yelp is paid by AI providers to license data [11].
- **Done-for-you SMB services: UNSOURCED as market data.** Agency blogs quote $750-2,500/mo entry retainers and $1,500-7,500 audits [37], all sellers quoting their own category. The only "budget survey" is from a GEO-tool vendor [38].
- **New n=1 lead:** Approved Funding (River Edge, NJ) runs a hand-written llms.txt and three schema types [40][42]. Somebody built that, and it may have been paid work. **The call (#4) asks who built it and for how much.** Until that's answered it is a question, not evidence.

**4. Fit with Auctus (answer first): (c) as a product it distracts. (b) It fits inside the Diagnostic as one exhibit. (a) As an opener it is now a named, dated test on 18 mortgage shops.**
- **Pricing pressure.** A buyer can run BrightLocal's tracker for **60 months for $2,460**, less than one $2,500 Diagnostic [19]. A standalone AI-visibility SKU is priced against $0-99/mo tools.
- **The demand AI visibility touches is a minority of Auctus's segments:**
  - **RE brokerage:** 43% of buyers used a referred agent and 18% a prior agent; 66% of sellers did the same (NAR 2025 via Virginia REALTORS) [29].
  - **Title:** referral-led. CFPB's 2017 Meridian release says consumers are *"normally able to select the title insurance provider"* [31], but the "they rely on professionals" language is secondary only (unverified).
  - **Mortgage:** *"Close to half of consumers did not shop before taking out a mortgage"*; 16.0% considered 3+ lenders (CFPB NSMO via secondary) [30]. The half who shop is the only consumer-search surface in Auctus's pipeline, and that's why the test cell is mortgage only.
- **The binding constraint is conversations, not leads.** TORQUE puts contact-to-meeting below 1%. The snapshot is a reason to call that's specific, true and free. The panel and the site checks already exist for all 18 firms, so the remaining prep is about 4 hours (estimated).
- **Inside the Diagnostic,** the AI Answer Check (about 45 min, estimated) produces one exhibit page. It is not a Build.

**5. Should auctussystemsops.com carry an llms.txt? No, not now. Fix discoverability first.** (PROPOSE ONLY. The site repo is outside JARVIS.)
- **State observed 2026-10-12:** robots.txt `User-agent: * / Allow: /` with a sitemap (200); llms.txt 404; sitemap.xml 200; homepage JSON-LD (ProfessionalService + Person + WebSite, the $2,500 Diagnostic Offer, areaServed NJ/NY) with **no `sameAs`**; Vercel serves no X-Robots-Tag [35].
- **Measured problem:** Brave returns no results for `site:auctussystemsops.com`, while a control domain did return pages [34]. Brave is the web-search vendor behind Claude (secondary) [36]. The exact brand name surfaced 5+ other "Auctus" entities instead. Bing was unchecked (scripted queries scramble). The domain is about 7 weeks old (inference: some lag is normal).
- **Five things that matter more than llms.txt, in order:**
  1. Verify in **Google Search Console** and **Bing Webmaster Tools**, submit the sitemap, and turn on **IndexNow**. Bing WMT's free AI Performance report then shows Copilot citations directly [8].
  2. Add **`sameAs`** to the existing JSON-LD: the LinkedIn company page, Kenneth's LinkedIn, and a GBP/Bing Places URL once claimed. One line, and it disambiguates the brand.
  3. Claim **Google Business Profile** and **Bing Places**, as a service-area business if the address shouldn't be public [1][8].
  4. Earn **real third-party mentions**: the panel shows directory and chamber pages are what get local firms named [39]. Join the NJ chamber that serves Kenneth's town and get listed. Google discounts manufactured mentions [1].
  5. Only then, an llms.txt if Kenneth wants one. It's harmless, and its expected citation effect is about zero [1][14][15].

## Top gaps (ranked, all buckets)

| # | Gap (workflow -> buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **AI-answer presence for consumer-shopped local services (mortgage > RE brokerage > title).** The owner or office manager keeps GBP current at best. Nobody checks Bing/Yelp claim status, crawler access, or what the county answer says. **Measured: 3 of 18 NJ/NY mortgage shops named at home, all via directories** [39]. AI referral traffic is ~0.32% of visits [32] (vendor), and about half of borrowers don't shop [30], so the buyer doesn't feel this yet | Make-more | 2 |
| 2 | **Regulated-fact accuracy in AI answers (NMLS ID, license status, fees, hours, service area).** A compliance-minded principal has no idea what AI engines state about the firm. Listing tools sync name, address and phone, not licensed facts (inference). Profile accuracy is reported at ~68% [20] (vendor, multi-location, unverified for SMBs). Not tested this pass | Tooling BROKEN | 2 |
| 3 | **Entity footprint for firms with generic or colliding names.** Measured n=2: `themortgageplace.com` resolves to a Missouri Motto Mortgage office [40], and Brave returns zero pages for auctussystemsops.com with 5+ other "Auctus" entities competing [34]. Only real listings and mentions move it [1] | Make-more | 1 |

### Killed (tested, not gaps)
- **llms.txt install as a deliverable.** No answer engine documents reading it [1][3][5][6][7][8][9]; 97% of files get zero requests [14]; no correlation across ~300k domains [15]; 0 of 6 local llms.txt sites named at home [39][40]. **Dead.**
- **AI-visibility monitoring as "Tooling MISSING".** Exists at $0, $31-41, $50 and $99/mo, plus Wix native [19][21][23][26].
- **"Your CDN/robots is hiding you from ChatGPT" as a market pitch.** Cloudflare's 2026-09-15 defaults keep *"Search ... allowed"* [28], and **measured incidence in the segment is 1 of 17 sites (6%)** [40]. It's a per-firm hook (call #3), not a market.

### Bucket counts
- **Make-more:** 2 (gaps #1, #3)
- **Save-time:** 0
- **Tooling MISSING:** 0
- **Tooling BROKEN:** 1 (gap #2)

## Why these (evidence)
- Google's 2026-05-15 guide and 2026-06-15 llms.txt clarification say no special files, Markdown or schema are needed, and that GBP and Merchant Center help in AI responses [1][2]. [prospect-safe]
- OpenAI, Anthropic and Perplexity each document that blocking their *search* crawler removes or reduces visibility. None lists llms.txt as an input [5][6][7]. [prospect-safe]
- Microsoft says its grounding infrastructure powers Copilot and ChatGPT [10]. [prospect-safe, with VERIFY flag 3]
- Yelp disclosed an OpenAI agreement in an SEC filing [11].
- Ahrefs and SE Ranking behavioral data [14][15]. [internal-only: vendor]
- **This pass:** the 8-prompt panel [39] and the 17-site check [40] in the exact NJ/NY segment and pipeline Auctus sells into. [internal-only as statistics; each firm's own row is prospect-safe for that firm, labeled with engine and date]

## Product hypotheses
- **Gap 1: "AI Answer Check".** A free opener page (the template above), plus the same check as one Diagnostic exhibit. Pitch to the owner of a mortgage shop. ACV: **$0 standalone**, inside the $2,500 Diagnostic. Why now: Google's May 2026 guide, the Yelp–OpenAI deal and Bing's Feb 2026 AI Performance report made the inputs documentable [1][8][11], and aggregators (Saferate, Jet Direct) are already filling local answers [43][48].
- **Gap 2: "Licensed-Fact Watch."** A monthly check of AI-stated NMLS ID, license and fees against the firm's source of truth, flagging drift. ACV $50-150/mo (estimated). **Hold** until the hand-run ChatGPT/AI Mode prompts this week show a wrong licensed fact for a real test-cell firm. If they're accurate, the gap dies.
- **Gap 3: no hypothesis.** It's PR and listings. The only Auctus action is its own site (Q5).

## Where I'm uncertain
- **Engine coverage.** The panel ran on Claude's search layer only. ChatGPT, AI Mode and Copilot may name different firms, and Perplexity was gated [53]. That's why the hand re-run is step 1, before any call.
- **Run-to-run variance.** One run per prompt. A firm "not named" today may be named tomorrow. The snapshot says "this week, this prompt", never "AI never names you".
- **The UWM/HMDA read** rests on Reg C via a search summary [44] (comment number not re-read) and on UWM's wholesale model, which wasn't re-read this pass. Use it as a question only.
- **Four principals are unnamed or unconfirmed** (American Federal, Forward: owner unknown; Meadowbrook and Aamtrust: no confirmed domain). Two minutes on NMLS Consumer Access before dialing fixes the first two.
- **SMB willingness to pay** for done-for-you AEO: still zero independent evidence. The Approved Funding question is the cheapest way to get the first data point.
- **The title "relies on professionals" quote** is still secondary only [31].

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**
- **Gap 1 (AI Answer Check), as a free opener and a Diagnostic exhibit.** It takes hours, needs no client AI team, and gives Kenneth a specific, true reason to call 18 named shops this week. As a standalone SKU it fails, because it's priced against $41/mo tools.
- Gap 2 is technically in-envelope. Hold it until the hand-run prompts show a wrong licensed fact.

**Out of envelope today, worth tracking:**
- A **standalone GEO/AEO retainer** would need content and PR capacity, competes with $750-2,500/mo agencies and $0-99/mo tools, and pulls Auctus from ops toward marketing. Revisit only if (a) OpenAI or Google document a paid or structured local-data input, or (b) the test above books 2+ meetings.
- **Agent-readiness for transactions** (Lighthouse "Agentic Browsing", Yelp's planned Request-a-Quote in ChatGPT [12]). If AI agents start booking consults, structured intake becomes ops work. Watch.

**Recommended wedge:** do **not** sell AI visibility. **Use it to open.** Run the 18-firm cell on Fri 10-16 and Sat 10-17, re-dial Fri 10-23, and score it on 2026-10-24 against the kill condition. Every yes bridges to the M1 conditions-to-close chase and the published $2,500 Diagnostic. Nothing sends from this brief; it all goes through the existing gates.

## Next pass
- **Score the cell on 2026-10-24**: live conversations, meetings booked, and the Approved Funding answer on who built its llms.txt and what it cost.
- **Add the ChatGPT and AI Mode columns** to the panel table from Kenneth's hand runs, and note where they disagree with Claude's search layer. That disagreement is a finding, not noise.
- **Confirm Auctus's own index status** in GSC and Bing WMT (owner access), then re-run the Brave `site:` check after `sameAs` and the listings ship.

## Sources

Accessed 2026-10-12, with [39]–[53] on 2026-10-13. Tiers: **primary** (gov, association survey, SEC filing, platform documentation, own measurement), **trade** (industry press), **vendor** (vendor blog/study/directory; use with caution).

1. **Google Search Central: optimizing for generative AI features.** https://developers.google.com/search/docs/fundamentals/ai-optimization-guide. llms.txt not needed and neither helps nor hurts; GBP/Merchant Center help; no special schema; "what's being said ... across the web"; updated 2026-07-10. Tier: primary.
2. **Google Search Central: documentation updates changelog.** https://developers.google.com/search/updates. 2026-05-15 new guide; 2026-06-15 "Clarifying guidance on llms.txt files". Tier: primary.
3. **Google Search Central: AI features and your website.** https://developers.google.com/search/docs/appearance/ai-features. Must be indexed and snippet-eligible; updated 2025-12-10. Tier: primary.
4. **Chrome for Developers: Lighthouse llms.txt audit.** https://developer.chrome.com/docs/lighthouse/agentic-browsing/llms-txt. "Emerging convention", optional. Tier: primary.
5. **OpenAI: overview of OpenAI crawlers.** https://developers.openai.com/api/docs/bots. OAI-SearchBot; opted-out sites "will not be shown in ChatGPT search answers". Tier: primary.
6. **Anthropic: does Anthropic crawl data from the web.** https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler. Claude-SearchBot; no llms.txt mention. Tier: primary.
7. **Perplexity: crawlers.** https://docs.perplexity.ai/guides/bots. PerplexityBot surfaces sites in search. Tier: primary.
8. **Bing Webmaster Blog: AI Performance in Bing Webmaster Tools, 2026-02-10.** https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview. Copilot citations report; Bing Places; IndexNow. Tier: primary.
9. **Microsoft Advertising: optimizing content for AI search answers, 2025-10-08.** https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers. Tier: primary.
10. **Microsoft (Knut Risvik): grounding system for the agentic web, 2026-06-02.** https://commandline.microsoft.com/grounding-system-agentic-web-engineering-retrieval/. "The same infrastructure powering Copilot, ChatGPT…". Tier: primary.
11. **Yelp Q4 2025 shareholder letter, 8-K Ex. 99.2, 2026-02-12.** https://www.sec.gov/Archives/edgar/data/1345016/000134501626000011/yelpq42025ex992lettertos.htm. OpenAI agreement. Tier: primary.
12. **Axios: Yelp partners with ChatGPT, 2026-07-23.** https://www.axios.com/2026/07/23/yelp-reviews-chatgpt-geo-partnership. Read via search summary (403). Tier: trade.
13. **llmstxt.org.** https://llmstxt.org/. Spec; inference-time purpose. Tier: primary (spec).
14. **Ahrefs: 97% of llms.txt files never get read, 2026-06-15.** https://ahrefs.com/blog/llmstxt-study/. Tier: vendor.
15. **SE Ranking: does LLMs.txt impact AI visibility, 2025-11-07.** https://seranking.com/blog/llms-txt/. Tier: vendor.
16. **Search Engine Journal: llms.txt guidance; 300k-domain coverage.** https://www.searchenginejournal.com/googles-llms-txt-guidance-depends-on-which-product-you-ask/575431/ ; https://www.searchenginejournal.com/llms-txt-shows-no-clear-effect-on-ai-citations-based-on-300k-domains/561542/. Tier: trade.
17. **Peec AI: ChatGPT search result providers, Sept 2026.** https://docs.peec.ai/research/chatgpt-search-result-providers. Tier: vendor.
18. **BrightLocal: ChatGPT search sources, 2024-12-12; local SEO statistics.** https://www.brightlocal.com/research/uncovering-chatgpt-search-sources/ ; https://brightlocal.com/reports/local-seo-statistics/. Tier: vendor.
19. **BrightLocal: Local AI Visibility tool and pricing.** https://www.brightlocal.com/local-seo-tools/local-ai-visibility ; https://www.brightlocal.com/pricing/. $41/mo ($31 annual). Tier: vendor (primary for price).
20. **SOCi 2026 Local Visibility Index (via Search Engine Land).** https://searchengineland.com/ai-local-visibility-report-2026-468085. PDF not read. Tier: vendor.
21. **HubSpot AEO Grader.** https://www.hubspot.com/aeo-grader. Tier: vendor (primary for price).
22. **Semrush Q3 2025 earnings release.** https://s27.q4cdn.com/202248034/files/doc_financials/2025/q3/SEMR-Q3-2025-Earnings-Release.pdf. Tier: primary.
23. **Semrush KB: AI Toolkit.** https://www.semrush.com/kb/1493. Tier: vendor.
24. **Fortune: Profound raises $96M, 2026-02-24.** https://fortune.com/2026/02/24/exclusive-as-ai-threatens-search-profound-raises-96-million-to-help-brands-stay-visible. Tier: trade.
25. **CMSWire: Profound nabs $180M, 2026-09-15.** https://www.cmswire.com/digital-experience/profound-nabs-180m-to-scale-ai-marketing-platform/. Unread. Tier: trade.
26. **Wix: AI Visibility Overview, 2025-07-16.** https://www.wix.com/press-room/home/post/wix-launches-ai-visibility-overview-with-full-generative-engine-optimization-support-for-ai-powered. Tier: vendor.
27. **Yoast: enable llms.txt.** https://yoast.com/help/enable-llmstxt/. Tier: vendor.
28. **Cloudflare docs: Block AI bots; bots changelog.** https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/ ; https://developers.cloudflare.com/bots/changelog/. "Search will remain allowed". Tier: primary.
29. **Virginia REALTORS: NAR 2025 Profile takeaways.** https://virginiarealtors.org/2025/12/08/key-takeaways-from-nars-2025-profile-of-home-buyers-and-sellers. Tier: trade.
30. **CFPB NSMO mortgage-shopping working paper, 2017 (via HousingWire / Public Citizen).** https://www.housingwire.com/articles/cfpb-borrowers-dont-shop-for-mortgages/ ; https://clpblog.citizen.org/cfpb-report-nearly-half-of-borrowers-do-not-shop-for-a-mortgage/. Primary PDF not opened. Tier: trade.
31. **CFPB: Meridian Title action, 2017-09-27.** https://www.consumerfinance.gov/about-us/newsroom/cfpb-takes-action-against-real-estate-settlement-services-provider-steering-consumers-affiliated-business/. Tier: primary.
32. **SE Ranking: AI traffic study, 2026.** https://seranking.com/blog/ai-traffic-research-study/. Tier: vendor.
33. **Search Atlas and Trakkr llms.txt studies (secondary).** https://searchatlas.com/blog/limits-of-llms-txt-for-ai-search-citation-study/ ; https://topify.ai/blog/llms-txt-correlate-ai-citations. Not opened. Tier: vendor.
34. **Direct observation: Brave `site:auctussystemsops.com` vs control, 2026-10-12.** https://search.brave.com/search?q=site%3Aauctussystemsops.com. Tier: primary (own measurement, single check).
35. **Direct observation: auctussystemsops.com robots/llms/sitemap/JSON-LD, 2026-10-12.** https://auctussystemsops.com/robots.txt. Tier: primary (own measurement).
36. **TechCrunch and Simon Willison: Claude web search uses Brave, 2025-03-21.** https://techcrunch.com/2025/03/21/anthropic-appears-to-be-using-brave-to-power-web-searches-for-its-claude-chatbot/ ; https://simonwillison.net/2025/Mar/21/anthropic-use-brave/. Tier: trade.
37. **Agency pricing blogs.** https://studiobluecreative.com/?p=4510 ; https://www.310creative.com/blog/aeo-agency-pricing ; https://www.nutshell.com/blog/geo-costs. Tier: vendor (UNSOURCED as market data).
38. **Presenc AI: GEO budget benchmarks 2026.** https://presenc.ai/research/geo-budget-benchmarks-2026. Tier: vendor.
39. **Direct observation: 8-prompt AI-search panel, Claude web-search tool, 2026-10-13.** The prompts are in the panel table verbatim. Cited pages include https://lantern.llc/b/fm-home-loans-cedar-ln-teaneck ; https://www.experience.com/reviews/anthony-12692637 ; https://www.bestprosintown.com/nj/parsippany/mortgage-brokers/. Tier: primary (own measurement, one run each, one engine).
40. **Direct observation: scripted site check of 24 pipeline firms (robots.txt, llms.txt, JSON-LD, NMLS on homepage), 2026-10-13.** 17 domains confirmed as the right firm; `themortgageplace.com` resolved to mottomortgage.com (Cape Girardeau); `mfmbc.com` resolved to an unrelated site (excluded); `bondstreetmortgage.com` redirects to bondstreetloans.com. Tier: primary (own measurement).
41. **American Federal Mortgage robots.txt.** https://www.americanfedmortgage.com/robots.txt. 16 user-agent groups; Googlebot, Bingbot and others allowed with cart/search disallows; final group `User-agent: *` / `Disallow: /` / `Crawl-delay: 60`. Read 2026-10-13. Tier: primary.
42. **Approved Funding Corp. llms.txt.** https://www.approvedfunding.com/llms.txt. "Instructs AI language models on how to accurately represent this company"; NMLS 5411; "NOT a bank, NOT a broker". Read 2026-10-13. Tier: primary.
43. **Saferate: Best Mortgage Lenders in Nassau County, 2026 (txt); Albany (txt).** https://saferate.com/rankings-txt/nassau-county/best-mortgage-lenders/all.txt ; https://saferate.com/local/albany/best-mortgage-lenders.txt. 2024-HMDA, updated 2026-02-05; top 15 are banks, credit unions and IMBs; UWM #5; includes an attribution notice addressed to LLMs. Tier: vendor.
44. **CFPB Regulation C official interpretation (broker and credit-decision reporting).** https://www.consumerfinance.gov/rules-policy/regulations/1003/2024-01-01/interp-4/. The entity that makes the credit decision reports, regardless of whose name the loan closes in; a broker making no credit decision does not report. Read via search summary; comment number to re-read. Tier: primary (via summary).
45. **Expertise.com: mortgage brokers, Albany NY and Yonkers NY.** https://www.expertise.com/home-improvement/mortgage-brokers-lenders/new-york/albany ; https://www.expertise.com/home-improvement/mortgage-brokers-lenders/new-york/yonkers. Maple Tree Funding (Albany); Prime Mortgage Company and Luxury Mortgage (Yonkers). Via search summary. Tier: vendor (directory).
46. **Capital Region Chamber directory: The Mortgage Place, Inc.** https://members.capitalregionchamber.com/activememberdirectorytest/Details/the-mortgage-place-inc-2634947. 646 Plank Road, Clifton Park. Tier: trade (directory).
47. **bestprosintown: mortgage brokers near Parsippany.** https://www.bestprosintown.com/nj/parsippany/mortgage-brokers/. Tier: vendor (directory).
48. **Jet Direct Mortgage programmatic town pages.** e.g. https://jetdirectmortgage.com/reverse-mortgage-east-hampton-ny/. 9 of 9 East End links; 5 of 10 Nassau links. Tier: vendor.
49. **HedgeDoc pad promoting My American Capital.** https://hedgedoc.stusta.de/s/Gy2I3RJZK. Surfaced in 3 of 8 prompts (Bergen, Morris, Somerset). Cited as an observed artifact, not as evidence. Tier: spam.
50. **HousingWire: Newrez mortgage JV with 4B Keller Williams group in NJ.** https://housingwire.com/articles/newrez-launches-mortgage-jv-with-4b-keller-williams-group-in-new-jersey. Carnegie Mortgage Partners, Ridgewood. Via search summary. Tier: trade.
51. **lantern.llc: FM Home Loans, Teaneck.** https://lantern.llc/b/fm-home-loans-cedar-ln-teaneck. Tier: vendor (directory).
52. **Internal: `areas/auctus/lambo/deals.json` (90 mortgage-tagged rows) and `JARVIS/wiki/raw/agents/bmw/2026-10-09-njny-title-mortgage-ops.csv`.** Principals, phones, gatekeeper notes, NYAMB linkage. Tier: internal.
53. **Direct observation: Perplexity anonymous query, 2026-10-13.** Returned "Sign up and repeat your request". Tier: primary (own observation).

### Triangulation notes
- **"No answer engine reads llms.txt"**: [1][3][5][6][7][8][9] (platform docs), [14] (fetch logs), [15] (correlation), and now [39][40] (0 of 6 local llms.txt sites named). All converge. **Confirmed.**
- **"Third-party pages, not the firm's own site, get local SMBs named"**: [1] (Google, primary), [18] (BrightLocal mentions + directories = 42% of sources, vendor), [39] (4 of 4 namings via directories, own measurement). Three independent lines converge. **Confirmed directionally; magnitude unverified** (one engine, one run).
- **"Bing/Microsoft index feeds ChatGPT"**: [10] (Microsoft) and [17] (Peec) converge; OpenAI names no provider. **Confirmed as *a* provider; unverified as dominant.**
- **"Profiles (GBP / Bing Places / Yelp) matter"**: [1][8][11], three independent primaries. **Confirmed.**
- **"Brokers are under-counted in HMDA-based rankings"**: [44] (Reg C rule, primary via summary) + [43] (the ranking's data source and UWM at #5). The mechanism is primary; the magnitude for any one broker is **unverified**. Use it as a question only.
- **"SMBs pay for AI-visibility services"**: sellers only [37][38]; enterprise demand [22][24][25]; one n=1 lead [42]. **Unverified. It carries no decision.**
- **"Consumers use AI for local recommendations"**: [18] 45% vs [19] 58%, one vendor, different questions. **Unverified magnitude.**
- **"Title buyers are referral-led"**: [31] cuts slightly the other way. **Unverified at primary level.**
