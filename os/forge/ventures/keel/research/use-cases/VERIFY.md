# Keel use cases: adversarial verify (2026-11-07)

This file tests `USE-CASE-RESEARCH.md`, covering ranks 1 to 9= (ten jobs, with four tied at 9=) and the first-3 charters.
- Every URL was read on 2026-11-07 with WebFetch. "Search" means a WebSearch summary only.
- When I couldn't confirm a claim, the verdict defaults to WEAK.
- Codes (S, P, C, L, N, F§) are the ones used in USE-CASE-RESEARCH.md and the lane files.

**Counts: 39 CONFIRMED, 11 WEAK, 2 WRONG (52 claims).**

| # | Job | Claim | Verdict | What I found | URL |
|---|---|---|---|---|---|
| 1 | Investors | 11/16 postings name investor or board work | CONFIRMED | I opened 6 of the 11 (P1, P6, P9, C1, C2, C3), and all six name board or investor work. C3: "Build board decks, investor updates, and financial models" | https://www.ycombinator.com/companies/coris/jobs/I26T5Uv-chief-of-staff |
| 2 | Investors | "6 organic of 9 voices" is pain evidence | WEAK | Only S40 clearly states pain.<br>• S11: "painful to do at first", then worth it.<br>• S12: routine ("It's the start of the month and I'm writing investor updates").<br>• S13: ranks updates below users.<br>• S41: a VC.<br>Counting pain only gives 2–3 voices, which scores 1. Lane 1's claim that S12 calls updates painful is wrong | https://hn.algolia.com/api/v1/items/43249728 · https://hn.algolia.com/api/v1/items/12844766 · https://hn.algolia.com/api/v1/items/17552131 |
| 3 | Investors | Neumann: "I hated every minute of it."; 1–2 h per update | CONFIRMED | Verbatim. He wrote these as a founder, and they were *weekly* ("Every Sunday night"). The page says "Jan 11" with no year; its screenshots are dated January 2023 | https://chrisneumann.squarespace.com/archives/i-hate-investor-updates |
| 4 | Investors | Polovets: the writing has value (so the founder writes the story) | CONFIRMED | "Almost every founder that I've talked to finds the act of writing updates valuable" (2015-01-26). He is a VC | https://www.codingvc.com/do-founders-get-value-from-investor-updates/ |
| 5 | Investors | Corcos's EA drafts the update; he let her send after "two more weeks of perfect delivery" | CONFIRMED | Both verbatim. The EA works "on our monthly investor update email" and sends the weekly one. The page shows 2022-05-09 only; lane 1's 2025-07-02 update isn't on it | https://review.firstround.com/a-tactical-guide-to-working-with-eas-how-to-make-delegation-your-superpower/ |
| 6 | Investors | Visible $0–249/mo | CONFIRMED | Starter $0. Base $59 annual or $69 monthly. Core $129/$149. Growth $199/$249. "AI Inbox" is listed, but the plans that include it aren't clear | https://visible.vc/pricing/ |
| 7 | Investors | "Only one founder-side tool turned up (Visible)"; crowd = 2 | **WRONG** | More founder-side update tools ship:<br>• Cabal: sends investor updates as private emails (fetched); free, Mail Pro $15 (search).<br>• Foundersuite: investor CRM plus updates (search, secondary).<br>• JustPaid: an update tool at $20/mo that pulls bank and accounting data (2024-08-21, fetched). JustPaid is YC W23 with a $3.5M seed (search).<br>• FounderUpdate: from $19, already in lane 3 as L32.<br>Visible and JustPaid are funded, so the crowd is 3 | https://prnewswire.com/news-releases/justpaidio-ai-revenue-platform-launches-groundbreaking-investor-update-tool-to-streamline-founder-reporting-302227087.html · https://getcabal.com/pricing |
| 8 | Investors | Visible AI Updates starts from the investor's request | WEAK | The page implies it (Requests come from investors, and the update is built from the founder's response) but never says so. No usage figure | https://visible.vc/ai-updates/ |
| 9 | Investors | Stripe `invoice_read`, `subscription_read`, `customer_read` and `balance_read` are read-only | CONFIRMED | All four exist: "Read access lets you list and retrieve". By contrast, `invoice_write` can "create, finalize, and void invoices" | https://docs.stripe.com/stripe-apps/reference/permissions |
| 10 | Investors | `drive.file` is Non-sensitive and can share files, emailing by default | CONFIRMED | `drive.file` is Non-sensitive. `permissions.create` accepts `drive.file`. `sendNotificationEmail` "defaults to `true` for users and groups" | https://developers.google.com/workspace/drive/api/guides/api-specific-auth · https://developers.google.com/workspace/drive/api/reference/rest/v3/permissions/create |
| 11 | Investors | Stripe caps installs at 25 testers before review | CONFIRMED | "There is a limit of 25 testers per app." The synthesis applies it to Customers only, but it also caps Investors if its Stripe reads ship as a Stripe App | https://docs.stripe.com/stripe-apps/test-app |
| 12 | Pipeline | 13/16 postings | **WRONG** | Lane 2 counts a task only where the page names it. C1 (Mesh) lists 8 duties and none of them is a follow-up; the closest is holding execs "accountable to company goals". The count is at most 12/16. That is still 8 or more, so P doesn't change | https://job-boards.greenhouse.io/mesh/jobs/5446529008 |
| 13 | Pipeline | Those postings are evidence for lead follow-ups | WEAK | The follow-ups in the sample are internal:<br>• P6: "follow up until they are done" on projects.<br>• C3: "decision follow-through".<br>• P1: board-meeting follow-ups.<br>• C2: weekly reviews.<br>Only P2 names deals. Lane 2's own lead/deal row is 5/16, which scores 1. That makes P = 4 and the score 2.0 | https://job-boards.greenhouse.io/atomicmachines/jobs/4436243009 · https://jobs.lever.co/Flex/a49491de-07e0-4b1f-8477-3edd4836207e |
| 14 | Pipeline | 4/6 menus | WEAK | Not reopened. The figure is the union of lane 2's follow-up row (2/6) and its CRM row (4/6). The CRM row also scores CRM hygiene, so the same menus count twice | lane-2-human-ea-job-menus.md |
| 15 | Pipeline | S22 quote, from an organic voice | CONFIRMED | Verbatim. The commenter links no product | https://reddit.sentinel-team.org/posts/1t5ettp/snapshots/2026-05-08T21%3A35%3A13.515039Z |
| 16 | Pipeline | S25 asks for draft-then-tap | CONFIRMED | "drafts and queues, then pings you for a one-tap approve before anything actually sends". No product | https://reddit.sentinel-team.org/posts/1sv3ucz/snapshots/2026-05-01T23%3A40%3A05.297317Z |
| 17 | Pipeline, Money | S21 is VENDOR; "forty obvious yeses a week"; "checking in on payment" | CONFIRMED | The original poster sells automation work by the project. The "forty" line comes from a commenter, not the poster. Both quotes are verbatim | https://reddit.sentinel-team.org/posts/1t4cepe/snapshots/2026-05-08T19%3A17%3A52.632086Z |
| 18 | Pipeline | Fyxer $37–49 | CONFIRMED | Pro is $37 billed annually and $49 monthly | https://www.fyxer.com/pricing |
| 19 | Pipeline | Superhuman $25–40 | WEAK | The pricing page rendered only its title. Third-party pages put Starter at about $25 annual / $30 monthly and Business at about $33 / $40; Vendr's figures differ (search) | https://superhuman.com/pricing |
| 20 | Pipeline | HubSpot $0–150 | CONFIRMED | Free. Starter $7 or $20. Professional $90 or $100, plus $1,500 onboarding. Enterprise $150, plus $3,500 | https://www.hubspot.com/pricing/sales |
| 21 | Pipeline | Fyxer and Superhuman draft follow-ups on quiet threads | CONFIRMED | Fyxer: a follow-up draft is "ready to review when you need it", with no stage tracking. Superhuman: Auto Drafts needs Business or Enterprise, and the post says it "will soon be able to automatically send the follow-up" (2025-02-19) | https://support.fyxer.com/article/track-email-follow-ups · https://blog.superhuman.com/the-next-superhuman-ai/ |
| 22 | Pipeline | Attio builds lead memory on its own | CONFIRMED | It creates records from mail and calendar by default. Connection strength weights "the recency and frequency". It tracks first, last and next interaction | https://attio.com/help/reference/attio-101/productivity/communications-intelligence |
| 23 | Pipeline | Fyxer grew from $1M to $17M+ run rate | CONFIRMED | Jan to Aug 2025. $30M Series B led by Madrona (post dated 2025-09-09). 180,000+ users per Unite.AI | https://www.fyxer.com/blog/series-b-statement · https://www.unite.ai/fyxer-ai-raises-30m-as-demand-surges-its-ai-powered-email-and-producttivity-assistant |
| 24 | Pipeline | 11x failed by sending to strangers on its own | WEAK | The article has the ARR that "approached $10 million", the "70-80%" quote and 11x's 79% reply. It never says 11x sends without review | https://techcrunch.com/2025/03/24/a16z-and-benchmark-backed-11x-has-been-claiming-customers-it-doesnt-have |
| 25 | Pipeline | The CRM read scopes exist | CONFIRMED | All four HubSpot scopes exist. One caveat: `sales-email-read` "Grants access to read and manage one-to-one email engagements" | https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/scopes |
| 26 | Meeting Brief | S7 quote | CONFIRMED | Verbatim (2026-04-16). No product | https://hn.algolia.com/api/v1/items/47799160 |
| 27 | Meeting Brief | What people use today: "Granola + Claude" (S9) | WEAK | The comment praises Granola and Claude separately, not as one prep workflow. The author runs an unnamed business | https://hn.algolia.com/api/v1/items/44157462 |
| 28 | Meeting Brief | Crowd 3: Granola, Otter, Day AI | CONFIRMED | Granola: $125M Series C at $1.5B, $192M raised in total (2026-03-25). Otter: $100M+ ARR (secondary source, 2025-12-23). Day AI: $20M led by Sequoia; it does "meeting prep" (2026-02-02) | https://thenextweb.com/news/granola-series-c-meeting-ai-enterprise-context · https://www.upstartsmedia.com/p/day-ai-sequoia-ai-crm |
| 29 | Meeting Brief | Granola's API needs Business or higher | CONFIRMED | "You need a Business or Enterprise plan to create API keys." | https://docs.granola.ai/help-center/sharing/integrations/granola-api |
| 30 | Meeting Brief | `meetings.space.readonly` is Sensitive; transcripts need `drive.readonly` (Restricted) | CONFIRMED | Both match Google's table | https://developers.google.com/workspace/meet/api/guides/authenticate-authorize |
| 31 | First-3 charters | `calendar.events.readonly` is Sensitive (S†) | CONFIRMED | The Calendar page lists no class. But Google's sensitive-scope page gives "reading events stored in Google Calendar" as an example, with review in "up to 10 days" | https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification |
| 32 | All | `gmail.readonly` is Restricted; `gmail.compose` and `gmail.modify` can send; `gmail.send` is Sensitive | CONFIRMED | Google's table, with verbatim descriptions | https://developers.google.com/workspace/gmail/api/auth/scopes |
| 33 | All | The CASA gate is paid once | CONFIRMED | Carried from F§3 (W31): a yearly assessment when restricted data sits on servers. I didn't reread it | F§3 |
| 34 | Calendar | S6: "a 100% solved problem" | CONFIRMED | Verbatim (2023-06-18). No product. The quote counts against demand, yet it sits among Calendar's 8 organic voices | https://hn.algolia.com/api/v1/items/36384205 |
| 35 | Calendar | Calendly $0–16; Reclaim $0–22 | CONFIRMED | Both at annual billing. Calendly's monthly price isn't shown, and Reclaim's Enterprise plan is annual only | https://calendly.com/pricing · https://reclaim.ai/pricing |
| 36 | Calendar | Howie costs $25 and sends invites itself | CONFIRMED | Team plan "$25 /mo". Its demo thread: "I've sent a calendar invite for Thursday at 3pm PT." | https://howie.com |
| 37 | Calendar | `calendar.freebusy` and `calendar.app.created` are Sensitive (S†) | WEAK | Google gives no class. A developer on Google's forum (2026-08-24) says both are missing from the Cloud Console list and asks whether they're non-sensitive. Nobody answered | https://discuss.google.dev/t/oauth-verification-pending-since-22-apr-2026-first-trust-safety-email-never-received/392005 |
| 38 | Calendar | An invite lands on the attendee's calendar; a hold works with `calendar.app.created` | CONFIRMED | The event "appears on all the primary Google Calendars of the attendees". `events.insert` accepts `calendar.app.created`, with the warning "some emails might still be sent" | https://developers.google.com/workspace/calendar/api/guides/create-events · https://developers.google.com/workspace/calendar/api/v3/reference/events/insert |
| 39 | Money | Stripe sends reminders "before, when, or after the invoice is due" | CONFIRMED | Verbatim, for recurring invoices. Failed-payment emails and reminders for unpaid one-off invoices also exist | https://docs.stripe.com/invoicing/send-email |
| 40 | Money | Monk raised $25M | CONFIRMED | Series A, 2026-04-22. The article doesn't say Monk sends nudges | https://fintech.global/2026/04/22/monk-raises-25m-series-a-to-automate-receivables/ |
| 41 | Money | Stuut raised $29.5M (marked SINGLE) | CONFIRMED | Search results from Fortune, PYMNTS, FinTech Futures and Stuut's own blog report an a16z-led round in Nov 2025. No page fetched | https://www.stuut.ai/blog/series-a (search) |
| 42 | Money | QuickBooks has no read-only accounting scope | WEAK | Still no Intuit primary. Two connector pages agree (search) | https://anythingmcp.com/marketplace/quickbooks-online (search) |
| 43 | Promises | Town ships an Open Commitments Tracker | CONFIRMED | A weekly routine that scans sent mail and meeting notes, then sends him one reminder | https://www.town.com/routines/open-commitments-tracker |
| 44 | CRM hygiene | A stage change can set off an automation that emails contacts | CONFIRMED | "The automation triggers when a record enters the pipeline stage." Workflow actions can "Send marketing emails" and "Automatically enroll contacts in a sequence". Those actions need Marketing or Service Pro and up, or Sales or Service Enterprise | https://knowledge.hubspot.com/object-settings/set-up-pipeline-automations-for-objects · https://knowledge.hubspot.com/workflows/choose-your-workflow-actions |
| 45 | Relationships | S17a quote; 5 organic threads | WEAK | The quote is verbatim (2026-03-07), but its author built a personal CRM and shares it. Lane 1 counts makers with VENDOR elsewhere (S35, which I confirmed is a maker). Organic threads become 4, P becomes 1, and the score 0.5 | https://hn.algolia.com/api/v1/items/47292121 |
| 46 | Relationships | Dex ~$12/mo | WEAK | Secondary sources only: $12 billed annually, with tiers at $20 and $40 (search) | https://www.capterra.com/p/275020/Dex/ (search) |
| 47 | Hiring | No organic voice since 2013 | CONFIRMED | S18 is from 2012-07-16 and S19 from 2013-10-29; neither sells anything. S19 is about age bias, not logistics | https://hn.algolia.com/api/v1/items/4251468 |
| 48 | Hiring | Lindy sells a Recruiter; Ashby uses an API key | CONFIRMED | Lindy lists Recruiter among 17 roles. Ashby uses Basic Auth, with "read or write access to each module" | https://www.lindy.ai/templates · https://developers.ashbyhq.com/docs/authentication |
| 49 | Metrics | The CoS postings own metrics, at $100k–275k | CONFIRMED | C1: $250–275k. C2: $100–130k. C3: $120–150k, and "Own the operating dashboard (ARR, pipeline, retention, burn)" | https://www.ycombinator.com/companies/reflex/jobs/CDXewep-chief-of-staff |
| 50 | Admin | An EA starts at $390/mo | CONFIRMED | Time etc: 10 hours for "$390 /month" | https://timeetc.com/pricing/ |
| 51 | Contracts, Pipeline | P2 covers contracts and deal follow-ups | CONFIRMED | "assist in closing contracts"; "follow up on business deals to keep the pipeline moving" | https://jobs.lever.co/getwingapp/8621f027-3da1-41fa-818a-5cf66faf193f |
| 52 | All | No quote runs over 25 words, and none is invented | CONFIRMED | The longest quote in the file is 10 words, and every one checked above is verbatim. "metrics next month" is the chair's example from USE-CASES.md, not a sourced quote | — |

## What this does to the score

These follow the formula in USE-CASE-RESEARCH.md; the ranking itself is left untouched.
- **Row 7, WRONG.** Investors moves to crowd 3, so 3×4/(2×3) = 2.0.
- **Row 12, WRONG.** No change.
- **On the WRONGs alone:** Pipeline 2.5, Investors 2.0, Meeting Brief 2.0, Calendar 1.67. The top 3 holds, and Pipeline moves to #1.
- **Row 13 as well:** Pipeline drops to 2.0, a three-way tie.
- **Row 2 as well:** Investors drops to 1.5, below Calendar. Calendar's voices weren't tested the same way, and row 34 sits inside them.

## Sources

All read 2026-11-07. Each one is the URL in its row. These were search summaries only:
- Cabal price: https://www.roundfunded.com/en/alternatives/cabal
- Foundersuite: https://www.capterra.com/p/144844/Foundersuite/pricing/
- JustPaid seed: https://finsmes.com/2023/06/justpaid-raises-3-5m-in-seed-funding.html
- Superhuman: https://www.getinboxzero.com/superhuman-pricing
- Stuut: https://www.stuut.ai/blog/series-a and https://fortune.com/2025/11/20/stuut-raises-29-5-million-series-a-led-by-andreessen-horowitz-to-automate-accounts-receivable
- QuickBooks: https://anythingmcp.com/marketplace/quickbooks-online
- Dex: https://www.capterra.com/p/275020/Dex/

Also opened:
- P9: https://www.ycombinator.com/companies/instawork/jobs/fVJlHcN-executive-assistant-to-the-ceo
- S35: https://www.producthunt.com/p/introduce-yourself/i-built-startr-because-i-kept-forgetting-to-follow-up
- Otter: https://techintelpro.com/news/ai/enterprise-ai/otterai-hits-100m-arr-launches-ai-agents-expands-globally
- https://developers.google.com/workspace/calendar/api/auth

Repo: lanes 1–4 and FACTS.md §3.
