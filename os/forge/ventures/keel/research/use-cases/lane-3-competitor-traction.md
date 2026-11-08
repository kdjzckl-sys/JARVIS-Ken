# Lane 3: which assistant jobs already have traction, and where it's crowded

Research only. Read 2026-11-07.

How to read the tags:
- **W:** the page was fetched and read on 2026-11-07.
- **S:** a search-result summary only, 2026-11-07. The page wasn't fetched or refused the fetch, so S is weaker.
- **SINGLE:** only one source backs the claim.
- **UNSOURCED:** nothing was found.
- `F§n` cites a section of the council's `FACTS.md`. Prices and features already sourced there aren't repeated.
- Company figures (ARR, users) are company-reported unless the line says otherwise.

## Three strongest findings

1. **The traction is in products that draft. The public failures are in products that write to strangers on their own.**
   - Fyxer drafts and doesn't send (L1). Its run-rate revenue went from $1M in January 2025 to over $17M in August 2025, with 180,000+ users (L1, L2).
   - The best-documented AI SDR is 11x. It said its ARR "approached $10 million". A former employee put contracts past the trial at about $3M. A current employee said "We were losing 70-80% of customers that came through the door". 11x disputes this and gives 79% retention (L26).
   - So Keel's draft rule matches the market, but it doesn't set Keel apart. Fyxer, Superhuman, Cora, Lindy, Superhuman Go and Duet (F§A1) all draft or wait for approval.
2. **Both halves of the Pipeline assistant already ship, but in separate products.**
   - **Memory:** Attio builds lead memory from mail and calendar on its own. It creates records by default and computes "Connection strength" from recency and frequency, plus first, last and next interaction (L22).
   - **Follow-ups:** Superhuman (Business plan) and Fyxer both find sent mail with no reply and leave a follow-up draft for review (L5, L6, L3).
   - Not found in any one product: an assistant that holds a lead's stage, the promise made and the follow-up draft together. That gap is narrower than "lead memory" as USE-CASES.md frames it.
3. **Investors is the only job on the list with no funded specialist found.**
   - Visible's AI Updates turns a founder's answers to an investor's data request into an update (L31), so it starts from the investor's side.
   - Everything else found is free generators, templates and Claude skills (L32, S).
   - Few products doesn't mean demand: no traction number was found for any of them (UNSOURCED).

## Job by job

| Job | Who does it | Acts alone or drafts | Price | Public traction | Src |
|---|---|---|---|---|---|
| **Inbox** | Fyxer | Sorts mail on its own. Drafts replies, and drafts follow-ups to sent mail with no reply, "ready to review when you need it". | F§1 | $30M Series B led by Madrona (Sept 2025). Run rate $1M → $17M+ (Jan–Aug 2025). 180,000+ users. 15M+ drafted replies. "90% of users still active after three months". | L1, L2, L3 |
| | Superhuman Mail | Auto Reminders plus Auto Drafts, for follow-ups and meeting asks: "You can simply edit, then send." Auto-send was announced as coming (2025-02-19). Whether it shipped: UNSOURCED. | F§1. Auto Drafts needs Business or Enterprise. | About $35M annual revenue and "tens of thousands" of users. Last valued at $825M (2021). Bought by Grammarly in July 2025, terms undisclosed. SINGLE (Reuters, via BusinessDay). | L4, L5, L6 |
| | Cora (Every) | Screens mail and writes briefs on its own. "pre-drafts responses in your voice". | F§1 | "over 2,500 beta users" at general availability (2025-06-26). Current count: UNSOURCED. | L9 |
| | Shortwave | Plain-English rules (F§1) | F§1 | $9M Series A in 2020 (S, SINGLE). G2: 4.4 from 68 reviews (S). User count: UNSOURCED. | L8, L43 |
| **Calendar** | Reclaim | Defends time on its own (F§A2) | F§A2 | 320,000+ users at 43,000+ companies. Had raised $9.5M+. Bought by Dropbox in Aug 2024, terms undisclosed. | L10 |
| | Motion | Auto-plans on its own (F§A2) | F§A2 | $38M Series C at a $550M valuation, Sept 2025 (S). ARR estimates conflict, from $10M to $50M (S). | L11, L12 |
| | Howie | **Sends invites itself**: "sent a calendar invite for Thursday at 3pm PT". No draft mode is described. | Team $25/mo in credits. +$20/mo for an assistant email on your domain. | "Trusted by thousands of customers" (its own site). $6M seed and 1,000+ paying customers, Sept 2025 (S; GeekWire returned 403). | L13, L14 |
| | Blockit | Its agent negotiates times with the other person's agent. You call it by CC on an email or in Slack. | $1,000/yr for one user. $5,000/yr for a team. | $5M seed led by Sequoia (2026-01-22). 200+ companies. | L15 |
| **Meetings** | Granola | Takes notes on its own. Nothing goes out. | not checked | $43M Series B at $250M (May 2025). $125M Series C at $1.5B (Mar 2026). $192M raised in total. Users and revenue: undisclosed (UNSOURCED). | L16, L17 |
| | Otter | Takes notes on its own. Its "SDR Agent" runs live demos "entirely on its own". | not checked | $100M+ ARR, 35M+ users, 1B+ meetings (Dec 2025). The source rewrites the company's release. | L18 |
| **Pipeline: CRM** | HubSpot Breeze | Sequences send on their own (F§A2) | Outcome pricing from 2026-04-14. Customer Agent: $0.50 per resolved conversation. Prospecting Agent: $1 per lead recommended. | Customer Agent activated by 8,000+ customers. Prospecting Agent by 10,000+ (Q4 earnings call). | L19 |
| | Apollo | Each step is automatic or manual (F§A2) | F§A2 | $150M ARR. The AI platform has 50,000+ weekly active users, with "500% year-over-year growth". The page is undated. | L20 |
| | Attio | Memory on its own: automatic records and connection strength. Sequences are on the Pro plan (F§A2). | F§A2 | $52M Series B led by GV (Aug 2025). $116M raised in total. 5,000 customers. | L21, L22 |
| | Clay | Enriches on its own. Can send through its sequencer (F§A2). | F§A2 | $100M Series C at $3.1B, led by CapitalG (Aug 2025). 10,000+ customers. About $100M ARR is Sacra's estimate (S). | L23, L24 |
| | Day AI | Builds pipeline and meeting prep from mail, Slack and meetings. Drafts are shown; whether it sends on its own isn't stated. | Priced per assistant. Amount not stated. | $20M Series A led by Sequoia (2026-02-02). About 120 customers. | L25 |
| | Outreach | "AI Revenue Agents" for follow-ups (S) | Not public (F§A2) | No primary figure. Aggregator estimates conflict (UNSOURCED). | L42 |
| **Pipeline: AI SDR** | 11x | Sends on its own | not checked | See finding 1 | L26 |
| | Artisan | "automates prospecting, messaging, and booking meetings" | not checked | $25M Series A (2025-04-09). About $5M ARR at the time, and "$6M+ ARR" on its YC profile (S). | L27, L28 |
| **Investors** | Visible AI Updates | Builds the update and the founder shares it. Whether he must review it first isn't stated. | not listed | Visible lists 950+ VC firms. No usage figure for AI Updates. | L31 |
| | FounderUpdate, templates, skills | One-off drafts | From $19 (S) | None found (UNSOURCED) | L32 |
| **Customers** | HubSpot Customer Agent | Answers customers on its own | see above | 8,000+ customers. Resolution rates in the "mid-60" percent range. | L19 |
| **"AI chief of staff"** (as a label) | Town (F§1), Quill, Aron (procurement), Otto (sales) | Town: F§1 | F§1 | Town: $108M Series B at $1B (F§1). Quill: $6.5M seed, Feb 2026 (S). Aron: $6M seed (S). Most rounds under this label cover a single function, not the founder. | L29, L30 |

**Money, Hiring, Relationships, Admin:** not researched in this lane (UNSOURCED). Two partial overlaps: Lindy sells Bookkeeper and Recruiter roles (L33), and Attio's connection strength covers part of Relationships (L22).

## Generalists and template galleries

**Lindy sells by job, not by template.**
- /templates shows no template count. It lists 17 roles you can hire.
- Two of them: "Executive Assistant" ("Runs your inbox, calendar and meetings like a great assistant") and "Sales Development Rep" ("Turns leads and lists into booked meetings").
- No role shows usage numbers (L33).
- Its control rule is close to Keel's: "Read-only lookups just happen. Anything that changes data waits for you." (L33)
- **Traction:**
  - "400K+ professionals as of June 2026": company-reported, from a secondary page. SINGLE (L34).
  - About $49.9M raised, which includes its Teamflow years. Sources give conflicting dates (S, L35).
  - Revenue of $5.1M in 2024 is a Latka estimate (S, L41).

**Zapier**
- About 481 entries under "All templates". This is my count of the page, which states no total.
- 7 use-case groups, led by Lead management and Sales pipeline.
- Follow-up templates exist ("Write a personalized follow-up email for a new lead").
- No template mentions founders or investors, and no install counts are shown (L36).

**Make**
- No total template count.
- Category counts are shown: CRM 1,113; Scheduling & Booking 397; Meeting Notes 12; Agentic AI 2. The page doesn't say whether these count templates or apps.
- No founder template. "FoundersCart" shows 0 (L37).

**GPT Store**
- OpenAI reported 3M+ GPTs built when the store launched in Jan 2024 (S, L39).
- A Dec 2023 forum analysis of about 65,000 GPTs found "~50 GPTs have 1000+ conversations", and about 300 with 100+ (L38). SINGLE, and it is a community analysis, not OpenAI's.
- The current Productivity ranking didn't render (L40; UNSOURCED).
- **What it suggests:** custom assistants are easy to build, and almost none get used. That is a risk for Keel's "talk an assistant into existence" setup.

**Superhuman Go** (2025-10-29)
- It launched with 100 permission-aware agents and an Agent Store.
- It suggests actions, such as scheduling a meeting, and the user approves or dismisses each one (L7).

## The gap

**Not a gap**, because each of these already ships:
- Lead memory built from mail and calendar (Attio L22, Day AI L25).
- Follow-up drafts on quiet threads (Superhuman L5–L6, Fyxer L3).
- A rule that the assistant drafts or waits for approval (Lindy L33, Superhuman Go L7, Duet F§A1).
- Assistants sold by job (Lindy's 17 roles, L33).

**Not found in any one product:** a founder-owned roster of assistants, one per job, each with a charter he can read. They would share one memory of leads, promises and investors, and their only way to reach another person would be a draft. FACTS §1 already found no product that turns a spoken setup into rules the user can edit. Not finding one doesn't prove there is none.

**Crowding:**
- **Least crowded job:** Investors (finding 3).
- **Most crowded and best funded:** Inbox and Meetings (Otter, Granola, Fyxer, Superhuman), then Pipeline (HubSpot, Apollo, Clay, Attio).

**Price check:**
- The Pipeline follow-up draft already comes with Fyxer Pro and Superhuman Business, at $25–49 per user per month (F§1). That overlaps Keel's planned $20–50.
- On Fyxer's own figures, $17M ÷ 180,000 users ≈ $7.9 per user per month, matching F§4.

**Pages read that don't describe lead stages:** Superhuman's and Fyxer's follow-up pages describe reminders on unanswered threads only. Whether either product tracks a lead's stage wasn't checked (UNSOURCED).

## Sources

W = read 2026-11-07. S = search summary only, 2026-11-07.

- L1 https://www.fyxer.com/blog/series-b-statement (W)
- L2 https://www.unite.ai/fyxer-ai-raises-30m-as-demand-surges-its-ai-powered-email-and-producttivity-assistant (W)
- L3 https://support.fyxer.com/article/track-email-follow-ups (W)
- L4 https://www.businessday.co.za/bd/companies/telecoms-and-technology/2025-07-01-email-start-up-superhuman-acquired-by-grammarly-in-ai-platform-push/ (W)
- L5 https://blog.superhuman.com/the-next-superhuman-ai/ (W, 2025-02-19)
- L6 https://blog.superhuman.com/auto-drafts-for-scheduling/ (W, 2025-10-22)
- L7 https://www.reworked.co/collaboration-productivity/grammarly-rebrands-as-superhuman-introduces-unified-ai-suite/ (W)
- L8 https://www.cbinsights.com/company/shortwave/financials (S)
- L9 https://every.to/on-every/cora-is-out-of-beta-give-ai-your-inbox-take-back-your-life (W)
- L10 https://techcrunch.com/2024/08/22/dropbox-acquires-index-ventures-backed-ai-scheduling-tool-reclaim-ai (W)
- L11 https://siliconangle.com/2025/09/08/motion-lands-38m-funding-expand-agentic-ai-suite-smbs/ (S; fetch refused)
- L12 https://sacra.com/c/motion (S)
- L13 https://howie.com (W)
- L14 https://www.geekwire.com/2025/ai-scheduling-assistant-howie-raises-6m-launches-publicly-with-1000-paying-customers/ (S; 403)
- L15 https://techcrunch.com/?p=3085412 (W; TechCrunch, 2026-01-22)
- L16 https://techcrunch.com/2025/05/14/ai-note-taking-app-granola-raises-43m-at-250m-valuation-launches-collaborative-features (W)
- L17 https://thenextweb.com/news/granola-series-c-meeting-ai-enterprise-context (W)
- L18 https://techintelpro.com/news/ai/enterprise-ai/otterai-hits-100m-arr-launches-ai-agents-expands-globally (W; secondary. The BusinessWire original returned 403.)
- L19 https://www.constellationr.com/insights/news/hubspot-price-breeze-customer-agent-breeze-prospecting-agent-outcomes (W, 2026-04-02)
- L20 https://www.apollo.io/magazine/apollo-reaches-150-million-arr-fueled-by-ai (W; undated)
- L21 https://builtin.com/articles/attio-raises-52m-series-b-20250827 (W)
- L22 https://attio.com/help/reference/attio-101/productivity/communications-intelligence (W)
- L23 https://builtin.com/articles/clay-secures-100m-20250808 (W)
- L24 https://sacra.com/research/clay-vs-apollo/ (S)
- L25 https://www.upstartsmedia.com/p/day-ai-sequoia-ai-crm (W)
- L26 https://techcrunch.com/2025/03/24/a16z-and-benchmark-backed-11x-has-been-claiming-customers-it-doesnt-have (W)
- L27 https://www.artisan.co/blog/artisan-series-a (W)
- L28 https://www.ycombinator.com/companies/artisan (S)
- L29 https://gamesbeat.com/quill-launches-sovereign-chief-of-staff-agent-and-raises-6-5m/ (S)
- L30 https://dealroom.co/news/161136-aron-lands-6m-seed-to-build-an-ai-chief-of-staff-for-procurement/ (S)
- L31 https://visible.vc/ai-updates/ (W)
- L32 https://peerpush.com/p/founderupdate (S)
- L33 https://www.lindy.ai/templates (W)
- L34 https://rywalker.com/research/lindy (W; secondary)
- L35 https://latent.space/wiki/lindyai-4d358bb8/ (S)
- L36 https://zapier.com/templates (W)
- L37 https://www.make.com/en/templates (W)
- L38 https://community.openai.com/t/some-more-gpt-analysis-only-300-gpts-gets-used-out-of-65-000/566841 (W, 2023-12-20)
- L39 https://www.tomsguide.com/news/openais-gpt-store-is-set-to-launch-this-week-heres-what-to-expect (S)
- L40 https://chatgpt.com/gpts (W; the page rendered empty)
- L41 https://getlatka.com/companies/lindyai (S)
- L42 https://yespress.io/outreach (S)
- L43 https://g2.com/products/shortwave-communications-inc-shortwave/reviews (S)
- F `os/forge/ventures/keel/council/2026-11-07/FACTS.md` (§1, §4, §A1, §A2)

43 web sources (29 W, 14 S) plus FACTS.md. 10 content lines are marked UNSOURCED, not counting the tag key or this line.
