---
agent: spotter
query: Marketing-motion decode (attract, capture, qualify, convert) across 12 AI consulting/automation firms, 8 buyer-audience and 4 builder-audience, weighted to LinkedIn/IG founder-led marketing
date: 2026-10-07
standing_target: sureflow
rotating_peer: none (12-firm motion decode; buyer set Tenex, Brainforge, Section, Endeavors AI, Astucia, Enterprise DNA, Justin Harris AI, Xpand Digital)
top_finding: Among 8 buyer-audience firms the qualify step is the founder's free call itself. 5/8 put a free audit/consult call at the front door, only 2/8 gate the calendar with a revenue/budget form, and 0/8 use comment-keyword DMs or an AI chat qualifier. Auctus is the only firm in the set that makes the first step a paid $2,500 Diagnostic.
threat_level: medium
---

VERIFY: (1) **Endeavors AI publishes a $2,500 AI Readiness Audit sitting behind a free "Book a Free Audit" call, plus an AI Receptionist at $397/mo + $497 setup.** Single primary source (endeavorsai.com, read through a summarizing fetch). This is the closest peer to Auctus's $2,500 Diagnostic and it is load-bearing for Steer 1. (2) **Enterprise DNA sends prospects who pick under $1,000/mo to a free guide instead of the calendar.** Single primary source. (3) **0/8 buyer firms use comment-keyword DM automation.** This is an absence finding from site and public pages only. IG and most LinkedIn pages were walled (HTTP 999 / no readable content), so a refutation pass should check IG directly.

# Marketing-motion decode: how AI consulting firms get buyers to come to them

## Answer first: the 5 most common tactics among BUYER-audience firms (n=8)

1. **A free audit or consult call is the front door (5/8).** Endeavors AI ("Book a Free Audit", "No pitch, just honest scoping"), Justin Harris AI ("Find out where AI fits your business. One 30-minute call."), Astucia (free 20-min strategy call), Enterprise DNA (free 60-min "Omni AI Systems Audit", claimed to find "$60K-$250K of automatable work"), Xpand Digital ("SHOW ME WHAT TO FIX FIRST").
2. **Proof leads with a number (5/8).** Brainforge ("$300K+ Savings", "95% Accuracy"), Section (Horizon Media "85% of employees certified AI proficient"), Justin Harris ("300+ businesses", "$50M+ revenue generated", 17 Google reviews), Astucia ("booked 5 new appointments", 5.0 Google), Xpand ("300+ businesses, 40+ industries"). Every one of these numbers is the firm's own marketing claim.
3. **A gated diagnostic asset sits beside the call (5/8).** Brainforge "AI Readiness Report" PDF, Section "2026 AI Proficiency Report", Endeavors 2-minute "Free AI Readiness Report" form, Astucia missed-call ROI calculator, Justin Harris library of 8 guides ("Revenue Leak Framework", "Speed to Lead Guide"). The asset is almost always framed as *readiness* or *leakage*, not as education.
4. **Booking goes straight to the calendar with no form in front (6/8).** Brainforge (HubSpot Meetings, founder's own link), Section (/book-a-demo), Endeavors (Calendly with the founder), Astucia, Justin Harris, Xpand. The exceptions are Tenex (form, then a human replies in 1-2 business days) and Enterprise DNA (4-step qualifier first).
5. **The founder is the brand (4/8 visible, 2/8 observed posting).** Alex Lieberman (Tenex) posts 2-3x/week on personal LinkedIn, 221K followers. Greg Shove (Section) posts several times a week, 21K followers. Collin McKee (Endeavors) hosts a podcast whose guests are his buyers. Sam McKay (Enterprise DNA): "You talk to me, not a sales team." Posting by the Brainforge and Justin Harris founders could not be observed (LinkedIn returned HTTP 999).

**Which qualify step they use:** the dominant qualify step is **the human call itself.** 6/8 send the prospect to a calendar with nothing in front of it and qualify live. Only 2/8 qualify before the calendar: Tenex (required Annual Revenue dropdown, <$1M to >$100M, plus a free-text needs field) and Enterprise DNA (4-step form whose budget answer under $1,000/mo sends the prospect to a free guide). One firm uses an AI voice line as a qualifier, Astucia's "call our AI receptionist" demo, and there the product is the qualifier. **Not observed at any buyer firm:** comment-keyword magnets, DM automation, site AI chat qualifiers, webinars aimed at SMB buyers (Section's conference is enterprise). The keyword/DM machinery is a *builder-audience* pattern, so weight it down.

## Restate

This was a marketing-motion run, not an offer/pricing diff. It covered 12 firms: 8 sell to buyers (enterprise/mid-market: Tenex NYC, Brainforge NYC, Section NYC; SMB/vertical: Endeavors AI FL law firms, Astucia Chicago home services, Justin Harris AI Las Vegas multi-vertical, Enterprise DNA, Xpand Digital Santa Monica mortgage/SMB) and 4 sell to builders (Liam Ottley, Nick Saraev, Sean Purvis, Jordan Platten), tagged so their tactics can be down-weighted. There are 60 JSONL rows (44 buyer / 16 builder; 41 observed / 17 claimed / 2 inferred) at `os/auctus/inbound/market/staging/2026-10-07-spotter.jsonl`. No NJ firm could be sourced to a live funnel: Bridges AI Consulting (Basking Ridge) has a parked domain at bridgesai.com, and Halyard / RedGate (Jersey City) were found only in directories, so I dropped them rather than infer.

## What changed since last run

- **Sureflow: no material change, ninth consecutive run.** The funnel (info.sureflowautomation.com/agency/) is identical: "Get your free Custom Agent Map", a multi-step form with a $5k/mo revenue floor, Calendly, $2,500-$5,000 / $8,000-$15,000 / $45,000-$70,000 tiers. The homepage fetch returned only the title tag ("Agentic Marketing Engines for B2B Services").
- **New to the corpus this run:** Endeavors AI's published SMB price card ($397/mo receptionist, $2,500 audit), Enterprise DNA's budget-gate-to-free-guide, and Tenex's attribution dropdown that names creator partners (JJ Englert, Claude Code Community).
- **Builder metrics moved:** Liam Ottley's Skool is now 333,800+ (Aug 2026, aifunnelinsider) vs 332,700 in the 08-24 brief; other sources say 311,500+ and 255,000+. His YouTube is 730,000+ (aifunnelinsider, Apr 2026) vs 713K (ippei, May 2026) vs 400K (Automation Atlas, Dec 2025). Nick Saraev's Maker School reads **$184/mo, 2,500 members** off the Skool page today, while an older third-party snippet says $28/mo.

## Findings (sorted by bucket)

### Competitive threats
1. **A law-firm AI shop sells the same $2,500 audit Auctus sells, with a free call in front of it and a $397/mo entry product behind it.** Endeavors AI (Collin McKee, St. Petersburg FL, founded 2025): "Book a Free Audit" leads to a $2,500 AI Readiness Audit, and the entry product is AI Receptionist $397/mo + $497 setup / "Never Miss" $597/mo + $497 (single primary source, unverified). A buyer who compares the two sees Auctus charging $2,500 for the step this peer gives away. [endeavorsai.com] → **Auctus move:** keep the $2,500 Diagnostic as step two and put a free 20-minute "where AI fits" call in front of it as the front door (see Steer 1).
2. **Buyer-side firms own vertical shelf space Auctus hasn't claimed.** Endeavors runs its whole site on "AI Automation for Law Firms & Professional Services". Justin Harris runs separate law / dental / CPA / medical / home services / real estate pages. Enterprise DNA runs a dedicated real-estate audit page. Auctus's pipeline is 61% RE brokerage (memory), with Keel aimed at NJ title & settlement, yet the site has no vertical page. [endeavorsai.com; justinharris.ai; enterprisedna.co/resources/omni/audit/real-estate] → **Auctus move:** one real-estate/title vertical landing page with its own audit CTA. Queue to aston.

### Tactics to steal
1. **The budget gate that routes out instead of rejecting.** Enterprise DNA asks about budget in step 3 of 4. Anyone under $1,000/mo gets "What we build usually needs a bigger monthly budget than that" and a free guide, not a calendar slot. This protects founder time without burning the lead. [enterprisedna.co/resources/omni/audit/real-estate] → **Auctus move:** add one required booking question, "Monthly budget for AI ops: <$1k / $1-2.5k / $2.5-5k / $5k+". Under $1k routes to The Bottleneck newsletter signup instead of Calendly.
2. **An attribution dropdown that names partners.** Tenex's required "How did you hear about us?" lists JJ Englert and Claude Code Community next to LinkedIn, YouTube and "AI App (ChatGPT, Perplexity)". The firm tracks creator partnerships and AI-search referrals as first-class sources. [tenex.co/get-started] → **Auctus move:** this is the inbound README's fix #2. Make the Calendly field required with options post / newsletter / referral / search / ChatGPT-Perplexity / other.
3. **A self-serve readiness asset next to the call.** Endeavors' 2-minute "Free AI Readiness Report" form, Astucia's missed-call ROI calculator and Brainforge's email-gated AI Readiness Report all capture the prospect who won't book yet. Every one is framed as *diagnosis*, which suits a firm that sells a Diagnostic. [endeavorsai.com; astucia.io; brainforge.ai] → **Auctus move:** a "Title/closing leak calculator" (files/month x days-to-close x hours chasing) that emails a 1-page result. Queue to mercedes for inputs, aston for the page.
4. **The buyer-guest podcast.** Every Endeavors AI Podcast guest is a target buyer (attorneys, managing partners, law-firm COOs), so each episode is also a warm first conversation. Episode count conflicts: the podcast page lists 30, the homepage claims 70+. [endeavorsai.com/podcast] → **Auctus move:** turn The Bottleneck into a recorded 20-min interview with one NJ title/RE operator per issue. Kenneth hosts, and the guest is a prospect.

### Market signals
1. **SMB-buyer firms publish prices; enterprise-buyer firms don't.** Published: Endeavors ($397-$597/mo, $2,500 audit), Sureflow (builder tag), and Xpand via a third-party directory ($1,500/mo, $6,000/mo retainers, claimed). Unpublished: Tenex, Brainforge (Crawl/Walk/Run structure only; discovery fee credited to the build), Section. Of 21 mortgage-automation agencies, Web Tonic counts 3 that publish a price. [webtonic.io]
2. **Revenue gating moves up with ticket size.** Tenex's revenue floor option is "<$1M", Sureflow's is $5k/mo, Enterprise DNA's is a $1,000/mo budget. The higher the ticket, the earlier the form asks for revenue.
3. **Builder-audience funnels run on outcome guarantees; buyer funnels run on "no pitch" risk reversal.** Builders: Nick Saraev ("first paying AI client within 90 days or full refund"), Jordan Platten ("Sign 10 New Clients, or You Don't Pay", $3,800-$4,500, price revealed on the call). Buyers: "No pitch, no pressure" (Justin Harris), "No credit card. No commitment" (Astucia), "No pitch, just honest scoping" (Endeavors). None of the buyer firms offers a guarantee on results.

## Steers I'm proposing

- **[torque/aston] Two-step intake test:** put a free 20-min "Where AI fits your brokerage/title shop" call on the site as the primary CTA and keep the $2,500 Diagnostic as the paid step two. It is reversible in under a week, so `/decide`, not `/board`. Kill condition: no lift in booked calls after 6 weeks of posting with UTMs.
- **[Kenneth] Calendly, two required fields:** "What made you book?" (with ChatGPT/Perplexity as an option) and a monthly budget band where under $1k routes to the newsletter. Blocked on the dead Calendly token (inbound README).
- **[aston] One vertical page:** RE brokerage / title, carrying a number-led proof line only once a real Stanton-style outcome exists. Until then, use a build receipt (architecture of what gets installed), Justin Harris /work/ style. No invented metrics.
- **[mercedes then aston] Closing-leak calculator** as the self-serve readiness asset, emailed result, UTM-tagged.

## Where I'm uncertain

- **Instagram is a blind spot.** instagram.com returned no readable content for @justinharrisai, and LinkedIn returned HTTP 999 for Uttam Kumaran, Justin Harris and Collin McKee. The "0/8 use comment-keyword DM" finding covers sites and readable pages only. It may undercount IG.
- Alex Lieberman (221K) and Greg Shove (21K) follower counts and hooks were read through a summarizing fetch of the public profile. Treat them as observed but single-read.
- All proof numbers (Brainforge $300K+, Justin Harris $50M+, Astucia 50+ businesses, Xpand 300+, Liam $18M+) are the firms' own marketing claims.
- Liam Ottley sub/member counts conflict across sources: 730K / 713K / 400K subs and 333,800 / 311,500 / 255,000 members. Nick Saraev's price reads $184/mo on the Skool page vs $28/mo in an older snippet.
- Astucia's founder is not listed on its site or on Built In. The Enterprise DNA founder's LinkedIn could not be confirmed: the fetch hit a different Sam McKay.
- Enterprise DNA is Australian-origin and Xpand Digital's founder is Australian-born. Neither is NJ/NY. No NJ/NY SMB-buyer firm with a live, fetchable funnel was found.

## Sources

Accessed 2026-10-07.
1. **Tenex homepage.** https://www.tenex.co — headline, Ultrathink newsletter, workshop. Tier: primary.
2. **Tenex Get Started form.** https://www.tenex.co/get-started — 11 fields, revenue and attribution dropdowns, 1-2 day human follow-up. Tier: primary.
3. **Alex Lieberman LinkedIn.** https://www.linkedin.com/in/alex-lieberman/ — 221K followers, hooks, waitlist CTA. Tier: primary.
4. **Mixergy, Tenex interview.** https://mixergy.com/interviews/why-is-morning-brews-founder-selling-ai-transformation/amp/ — co-founders, model. Tier: trade.
5. **Brainforge homepage.** https://www.brainforge.ai — AI Readiness Report, HubSpot booking, proof tiles. Tier: primary.
6. **Brainforge pricing.** https://www.brainforge.ai/pricing — Crawl/Walk/Run, discovery fee credited. Tier: primary.
7. **Section homepage.** https://www.sectionai.com — Proficiency Report, AI:ROI conference, Horizon Media 85%. Tier: primary.
8. **Greg Shove LinkedIn.** https://www.linkedin.com/in/gregshove/ — 21K followers, hooks. Tier: primary.
9. **Endeavors AI homepage.** https://www.endeavorsai.com — free audit, $2,500 audit, $397/$597 pricing, law-firm vertical. Tier: primary.
10. **Endeavors AI podcast.** https://www.endeavorsai.com/podcast — 30 episodes, attorney guests. Tier: primary.
11. **Astucia homepage.** https://astucia.io/ — AI demo line, ROI calculator, risk-reversal copy. Tier: primary.
12. **Built In, Astucia.** https://builtin.com/company/astucia — URL, verticals, 15 employees. Tier: trade.
13. **Enterprise DNA real-estate audit / Book a Call with Sam.** https://enterprisedna.co/resources/omni/audit/real-estate — 4-step qualifier, budget gate. Tier: primary.
14. **Justin Harris AI homepage.** https://justinharris.ai/ — 30-min call headline, 8 guides, proof bar, social handles. Tier: primary.
15. **Justin Harris AI /work/.** https://justinharris.ai/work/ — build-receipt case studies. Tier: primary.
16. **Justin Harris AI /audit/.** https://justinharris.ai/audit/ — 30-min consultation page. Tier: primary.
17. **Xpand Digital homepage.** https://xpanddigital.io — "Show me what to fix first", published disqualifiers. Tier: primary.
18. **Web Tonic, 21 mortgage automation agencies.** https://www.webtonic.io/blog/best-marketing-automation-agencies-for-mortgage-brokerage — Xpand pricing, 3/21 publish. Tier: trade.
19. **Sureflow agency funnel.** http://info.sureflowautomation.com/agency/ — unchanged form, Calendly, tiers. Tier: primary.
20. **Sureflow homepage.** https://www.sureflowautomation.com — title only returned. Tier: primary.
21. **Maker School Skool about.** https://www.skool.com/makerschool/about — $184/mo, 2,500 members, 90-day guarantee. Tier: primary.
22. **Lucas James, Nick Saraev Skool tactics.** https://lucas-james.beehiiv.com/p/nick-saraev-skool-growth-hacks — wins channel, reframe. Tier: trade.
23. **AI Funnel Insider, AAA Hub review 2026.** https://aifunnelinsider.com/ai-automation-agency-hub-review-2026/ — 333,800 members, 730K subs, accelerator pricing. Tier: trade.
24. **Ippei, Agency Launch review.** https://ippei.com/agency-launch/ — Jordan Platten pricing, guarantee, Appointwise, 387K subs. Tier: trade.
25. **SponsorRadar, Jordan Platten.** https://sponsorradar.com/channels/jordanplatten — 399K subs, 4.3 videos/mo. Tier: scraped.
26. **Unreachable:** linkedin.com/in/uttamkumaran, /justinharrisai, /collinmckee (HTTP 999); instagram.com/justinharrisai (no content); tenex.co/resources (HTTP 410); bridgesai.com (parked); skool.com/ai-automation-agency-hub/about (404); youtube.com/@nicksaraev (no content). Tier: n/a.

Brief landed at JARVIS/wiki/raw/agents/spotter/2026-10-07-marketing-motion-decode.md — ready to /ingest when you want it processed.
