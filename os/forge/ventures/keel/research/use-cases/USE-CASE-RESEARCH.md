# Keel use cases: synthesis (2026-11-07)

This file merges lanes 1–4 and tests the chair's `USE-CASES.md`.
- **Codes.** `L1·S22` is lane 1's source S22, and `L2·`, `L3·`, `L4·` work the same way. `F§n` is FACTS.md. Each code resolves to a URL and a 2026-11-07 read date in that file's Sources list.
- **New reads (N1–N4).** I ran three searches because two rankings depended on crowdedness that lane 3 hadn't checked: Money, and Investors on the founder side.
- **Bias, carried from lane 1.** The voices come mostly from vendor-heavy forums, and none is confirmed to be a founder with no EA.

## 1. The answer

1. Prototype **Investors (3.0), Pipeline (2.5) and Meeting Brief (2.0)**. No other job scores above 1.67.
2. **Investors:** founders pay salaried staff to do it (11/16 postings), and only one founder-side tool turned up (Visible, $0–249/mo, N4). The weak spot is that it runs monthly.
3. **Pipeline:** it has the strongest, most recent voice (8 sources, 6 of them from 2026), and that voice already asks for draft-then-tap (L1·S25). The field is crowded, so the edge is narrow: stage, promise and draft held in one place (L3 F2).
4. **Meeting Brief:** the cheapest to build (S), it acts alone with zero taps, and it's where the shared memory shows.
5. **The edge is one memory under three assistants, not any single job.** Cut Customers, Inbox, Money's nudges, writing back to the CRM, and anything that books, pays, phones or speaks for the founder.

## 2. Ranked catalog

**Score = N × P / (E × C).**
- **N, needle:** 3 = moves revenue or fundraising directly; 2 = feeds that work; 1 = saves time; 0 = none.
- **P, pain (0–5 points):**
  - Lane 1 organic voices (VENDOR excluded): 5 or more = 2; 2–4 = 1.
  - Lane 2 postings, out of 16: 8 or more = 2; 4–7 = 1.
  - Lane 2 menus: 4 or more of 6 = 1.
- **E, effort:** lane 4's own grades. S = 1, M = 2, L = 3.
- **C, crowdedness:** 1 = no founder-side tool; 2 = one tool, or partial overlap; 3 = several funded products.
- **Google classes:** R = Restricted, S = Sensitive, NS = Non-sensitive. S† = Sensitive per secondary sources only (L4, F§A3).
- Every job reads `gmail.readonly` (R), so the CASA gate is paid once, whichever jobs are built (L4 F1).

| Rank (score) | Job (assistant) | For | Pain evidence | Today, price | ACTS ALONE | DRAFTS | NEVER | Connectors (class) | E | Needle | Crowd | Keel's edge |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **1** (3×4/2×2 = **3.0**) | Update + round asks (**Investors**) | Founders with investors | 6 organic of 9 voices; 11/16 postings. "I hated every minute of it." (Chris Neumann, L1·S40) | By hand, 1–2 h per update (L1·S40); EA drafts (L1·S38); Visible $0–249/mo (N4) | Logs asks from mail; tracks the round; pulls Stripe numbers; reminds him of the date | Update with numbers filled (he writes the story, L1·S41); follow-ups | Send to the list; share a file; give an unsourced number | `gmail.readonly` R; `calendar.events.readonly` S†; Stripe `*_read`; `drive.file` NS (optional) | M | 3, fundraising | 2: Visible updates, CRM, dashboards (N4) | Narrow: asks come from his mail, not CRM entry |
| **2** (3×5/2×3 = **2.5**) | Follow-ups + lead memory (**Pipeline**) | Founders who sell | 8 voices (3 VENDOR); 13/16 postings; 4/6 menus. "forgetting to follow up quietly kills sales, partnerships, hiring, support" (L1·S22) | Memory; CRMs dropped (L1·S35); Fyxer $37–49 and Superhuman $25–40 (F§1); HubSpot $0–150 (F§A2) | Lead memory in Keel (last touch, promise, stage); flags quiet threads; ranks who's warm; pre-call context | Follow-ups, recaps, last tries; times in the body (L1·S2) | Auto-send; CRM write by default; LinkedIn; negotiate | `gmail.readonly` R; `calendar.events.readonly` S†; CRM read scopes | M (+M per CRM) | 3, revenue | 3: Superhuman, Fyxer quiet-thread drafts (L3·L3, L5); Attio memory (L3·L22) | Narrow: stage + promise + draft together (L3 F2) |
| **3** (2×3/1×3 = **2.0**) | Brief before, actions after (**Meeting Brief**) | Anyone with outside meetings | 6 organic of 8; 6/16 postings. "pre-meeting prep notes about what was discussed last time" (L1·S7) | Granola + Claude (L1·S9; price not checked) | Brief (who, last thread, open asks); action list; tracks what's done | Recap email | Send the recap; read Drive transcripts | `calendar.events.readonly` S†; `gmail.readonly` R; `meetings.space.readonly` S (optional) | S | 2, feeds sales and investor meetings | 3: Granola, Otter, Day AI (L3) | Only through the shared memory |
| 4 (1×5/1×3 = 1.67) | Scheduling (**Calendar**) | Everyone | 8 organic of 9, mostly 2015–23; 10/16 postings; 6/6 menus. "a 100% solved problem" (L1·S6) | Calendly $0–16, Reclaim $0–22 (F§A2); Howie $25 (L3·L13) | Finds slots; holds time on Keel's own calendar, 0 attendees; flags clashes | Proposed times, invites, declines | Send an invite alone (it lands on their calendar, L4·L11) | `calendar.freebusy` S†; `calendar.app.created` S† | S | 1, time (0/5 CoS, L2 F4) | 3: Reclaim, Motion, Calendly, Howie, Blockit | None |
| 5= (3×2/2×3 = 1.0) | Invoices, failed payments (**Money**) | Founders billing on Stripe | 1 organic of 2; 6/16 postings; 5/6 menus. "the awkward 'checking in on payment' email" (L1·S21, VENDOR) | Personal email; Stripe's own reminders (N1) | Watches unpaid and failed invoices and odd spend | Nudges | Issue, void, refund; QuickBooks (its scope can write, L4·L36, SINGLE) | Stripe `*_read`; Xero `.read` | M | 3, cash | 3: Stripe reminds "before, when, or after the invoice is due" (N1); Monk $25M (N2); Stuut $29.5M (N3) | None |
| 5= (2×2/2×2 = 1.0) | Promises he made | Everyone | 3 organic; postings bundled with follow-ups (half credit) | Nothing named | Catches "I'll send it Friday"; reminds him | — | Change a commitment (L1·S34) | `gmail.readonly` R | M | 2 | 2: Town (L1·S44) | Field in Pipeline/Investors memory |
| 5= (2×3/2×3 = 1.0) | CRM hygiene, written back | CRM users | 4 organic of 6; 5/16 postings; 4/6 menus | Dragging deals by hand (L1·S21) | Nothing: a stage change triggers his automations, which email contacts (L4·L30–31) | Proposed change | Write without a tap | CRM write scopes | M per CRM | 2 | 3: Attio, Day AI, HubSpot | None |
| 5= (1×2/1×2 = 1.0) | Contacts going cold (**Relationships**) | Networkers | 5 organic threads; 0 postings. "I kept losing track of people" (L1·S17a) | Monica, Airtable, Dex ~$12/mo (L1) | Logs touches; flags named people gone quiet | Check-ins (demand UNSOURCED) | Automate LinkedIn (L4·L43) | `gmail.readonly` R | S | 1 | 2: Dex, Attio (L3·L22) | Shares Pipeline's memory |
| 9= (1×2/2×2 = 0.5) | Candidates (**Hiring**) | Scaling teams | 2 organic, from 2012–13; 7/16 postings | Nothing named | Tracks stages; flags waits | Outreach, rejections | Send an offer | `gmail.readonly` R; Ashby key | M | 1 | 2: Lindy Recruiter | None |
| 9= (2×1/2×2 = 0.5) | Operating metrics | Board-backed founders | 0 voices; 5/16 postings, all CoS (L2·C3) | CoS at $100k–275k (L2); Visible (N4) | Dashboard from Stripe, Notion, Linear reads | — | — | Stripe, Notion, Linear read | M | 2 | 2: Visible | Folds into Investors |
| 9= (1×1/1×2 = 0.5) | Renewals, filings (**Admin**) | Everyone | 4/6 menus; 2/16 postings | EA from $390/mo (L2·M10) | Tracks dates | Vendor replies | Pay | `gmail.readonly` R | S | 1 | Not researched | None |
| 9= (1×1/1×2 = 0.5) | Contract deadlines | Dealmakers | 4/16 postings (L2·P2) | UNSOURCED | Tracks dates | — | Sign | `gmail.readonly` R | S | 1 | Not researched | None |
| 13 (1×2/2×3 = 0.33) | Sort and summarize (**Inbox**) | Everyone | R11 (count not carried); 7/16 postings; 3/6 menus | Fyxer, Superhuman, Cora (F§1) | Sorts inside Keel | Replies | Label or archive (`gmail.modify`: R, can send) | `gmail.readonly` R | M | 1 | 3: Fyxer at $17M+ run rate (L3·L1) | None |
| 13= (1×3/3×3 = 0.33) | Bills, forms, errands | Founders with no EA | 5 organic; 4/6 menus | Athena $3,000/mo; Wing $999/mo (SINGLE) | — | — | Pay, phone | — | L | 1 | VA firms | None |
| 15 (1×1/2×3 = 0.17) | Writing in his voice | Everyone | 6/16 postings (L2·P6) | ChatGPT copy-paste (F§1) | — | Every draft | Send | the hand-off | M | 1 | 3 | Shared engine, not an assistant |
| 16= (0) | Travel, events | Execs who travel | 8/16 and 6/16 postings. "I book my own flights" (Sam Corcos, L1·S38) | Human EA | Itinerary | Plans | Book | `gmail.readonly` R | S | 0 | Not researched | None |
| 16= (P 0) | Support, churn (**Customers**) | SaaS founders | 0 voices; 0/16 postings | HubSpot agent, $0.50 per resolution (L3·L19) | Groups issues | Replies | Issue credits | Slack `channels:history`; Stripe read | L | 2 | 3 | None |
| 16= (P 0) | Research | Everyone | 3/16 postings; 0 voices | UNSOURCED | Researches | — | — | — | — | 1 | Not researched | None |
| cut | Social, phone, outside contact | — | 7/16 postings want a human contact | EA or CoS at $90k–275k (L2) | — | — | Speak for him | — | — | n/a | — | None |

**Notes**
- **What the formula misses: cadence.** Investors runs monthly; Pipeline and Briefs run daily. That's question 3.
- **How stable the top 3 is.** It holds even if Investors is scored as crowded (2.0). Calendar passes it only if its needle is raised to 2, which lane 2 F4 argues against.

## 3. Jobs to cut

- **No evidence:**
  - Customers. It is also effort L behind Slack's gate (10 workspaces, up to 10 weeks of review, L4·L25) and Stripe's 25-tester cap (L4·L22).
  - Research.
- **Restricted scopes beyond the `gmail.readonly` baseline:**
  - Labelling or archiving (`gmail.modify`).
  - Drafts inside Gmail (`gmail.compose`). Both scopes can send (L4·L1).
  - Drive transcripts (`drive.readonly`, L4·L18).
  - Keep v1.3's hand-off.
- **Acting alone on writing:**
  - Calendar invites with attendees.
  - Untapped invoice nudges, which Stripe already sends (N1).
  - Writing back to the CRM by default.
  - LinkedIn.
  - Anything that books, pays, phones, posts or represents him.
- **Parked:** Calendar, Inbox, Hiring, Admin and Contracts as standalone assistants. Promises and Metrics fold into Pipeline and Investors.

## 4. The first 3 assistants

They share one memory: leads, investors and promises. Every draft leaves through a hand-off to the founder's own mail app.

**Pipeline: "No lead dies quietly."**
- **Job:** keep every lead moving after his first touch.
- **Alone:** remembers the last touch, the promise and the stage for each lead. Flags threads quiet past N days. Ranks who's warm. Moves the stage in Keel when a lead replies. Pulls context before a call.
- **Drafts:** follow-ups, recaps, the last try, and replies with times written in.
- **Never:** sends. Writes to the CRM without an opt-in that warns about his automations. Touches LinkedIn. Negotiates.
- **Connectors:** `gmail.readonly` R; `calendar.events.readonly` S†; CRM read (optional).

**Investors: "The round and the update, on time."**
- **Job:** track every investor ask and get the monthly update out.
- **Alone:** logs asks ("metrics next month"). Tracks who met and who passed. Fills MRR and churn from Stripe. Reminds him on the date.
- **Drafts:** the update (numbers and open asks; the story is his), follow-ups, and deck replies.
- **Never:** sends to the list. Shares a file (it refuses `permissions.create`, L4·L19). Gives a number no source supplied.
- **Connectors:** `gmail.readonly` R; `calendar.events.readonly` S†; Stripe `invoice_read`, `subscription_read`, `customer_read`, `balance_read`; `drive.file` NS (optional).

**Meeting Brief: "Know the room."**
- **Job:** a brief before every outside meeting, and actions after it.
- **Alone:** 30 minutes before, writes a brief from the shared memory: who, the last thread, open asks and promises. Afterwards, writes the action list and tracks each item.
- **Drafts:** the recap.
- **Never:** sends. Reads Drive transcripts.
- **Connectors:** `calendar.events.readonly` S†; `gmail.readonly` R; a Granola API key on Business plans or above, or `meetings.space.readonly` S (both optional, L4·L41, L16).

## 5. What to ask on the founder-test calls

1. "Walk me through the last lead or investor thread that went quiet. How did you notice, and what did it cost?" It kills Pipeline if his sequences already catch it.
2. "How many follow-ups do you send a week? Would you tap each one?" No source measures tap volume (L2 F2). It kills the rule if he says dozens and wants them sent alone: the "forty obvious yeses a week" (L1·S21).
3. "When did you last send an investor update, how long did it take, and with what?" It kills Investors if he isn't raising, or if Visible's free tier already does the job.
4. "Before your last outside meeting, what did you look up, and where?" It kills the Brief if Granola or his CRM already covers it.
5. "Would you connect read-only Gmail and Stripe for this? What is that worth a month?" It tests Astra's failure, buyers reluctant to share data (F§5), and the kill check's $20+/mo bar (F§7).

## 6. What changes in USE-CASES.md

**Right**
- Pipeline as the lead.
- The draft rule. The traction is in tools that draft: Fyxer went from $1M to $17M+ run rate (L3·L1). The failures sent to strangers on their own: 11x (L3·L26).
- The NEVER list (L1 §2).
- Counting an invite as writing. An event lands on attendees' calendars even with `sendUpdates=none` (L4·L11). Note that human EAs do book on their own (L2·P3).

**Wrong**
- Calendar holds need `calendar.app.created` and zero attendees.
- "CRM read/write" should be read plus Keel's memory.
- `drive.file` can share, so Investors must refuse.
- Money's nudges duplicate Stripe (N1).
- Customers has no evidence.
- Inbox is the most crowded job and needs a Restricted scope to act in Gmail.
- Drafted relationship check-ins: UNSOURCED.
- Hiring: no organic voice since 2013.

**Missing**
- Metrics (5/5 CoS postings). It folds into Investors.
- Travel and Events. Rule them out on purpose.
- Contracts. Tracking only.
- Personal admin. Outside the rule.
- A path from draft to alone, which founders earned with human EAs (L1·S38, S27). That's Kenneth's call, and question 2 tests it.
- "Keel never writes to anyone without your tap" is guaranteed by the scopes only while the hand-off stays.

## UNSOURCED

1. Taps a day a founder accepts.
2. Demand for a path from draft to acting alone.
3. How often each task comes up.
4. Visible's traction, and what its "AI Inbox" does.
5. Granola's and Otter's prices.
6. Crowdedness for Admin, Contracts, Travel and Research.
7. The effort grades.
8. Calendar scope classes from a Google primary source.

## Sources

**Repo:** `research/use-cases/lane-1-voice-of-customer.md` (L1), `lane-2-human-ea-job-menus.md` (L2), `lane-3-competitor-traction.md` (L3), `lane-4-feasibility-permissions.md` (L4); `council/2026-11-07/USE-CASES.md`, `FACTS.md` (F).

**Key lane sources (read 2026-11-07)**
- L1·S21 https://reddit.sentinel-team.org/posts/1t4cepe/snapshots/2026-05-08T19%3A17%3A52.632086Z
- L1·S22 https://reddit.sentinel-team.org/posts/1t5ettp/snapshots/2026-05-08T21%3A35%3A13.515039Z
- L1·S38 https://review.firstround.com/a-tactical-guide-to-working-with-eas-how-to-make-delegation-your-superpower/
- L1·S40 https://chrisneumann.squarespace.com/archives/i-hate-investor-updates
- L3·L1 https://www.fyxer.com/blog/series-b-statement
- L4·L1 https://developers.google.com/workspace/gmail/api/auth/scopes
- L4·L11 https://developers.google.com/workspace/calendar/api/guides/create-events
- L4·L30 https://knowledge.hubspot.com/workflows/choose-your-workflow-actions

**New reads (2026-11-07)**
- N1 Stripe, "Send customer emails" (fetched): https://docs.stripe.com/invoicing/send-email
- N2 FinTech Global, Monk $25M Series A, 2026-04-22 (fetched): https://fintech.global/2026/04/22/monk-raises-25m-series-a-to-automate-receivables/
- N3 Fortune, Stuut $29.5M Series A, 2025-11-20 (search summary only, SINGLE): https://fortune.com/2025/11/20/stuut-raises-29-5-million-series-a-led-by-andreessen-horowitz-to-automate-accounts-receivable
- N4 Visible founder pricing (fetched): https://visible.vc/pricing/

## Verification (2026-11-07)

`VERIFY.md` tested 52 claims: those behind ranks 1 to 9= and the first-3 charters. **39 are CONFIRMED, 11 WEAK and 2 WRONG.** The ranking above is left as written.

**WRONG, with corrections**
1. **Investors' crowding is 3, not 2.** The claim was that only one founder-side tool turned up. These also ship founder-side investor updates:
   - Cabal: private-email updates.
   - Foundersuite: an investor CRM with updates.
   - JustPaid: an update tool at $20/mo that pulls bank and accounting data. JustPaid is YC W23 with a $3.5M seed.
   - FounderUpdate: from $19, and already in lane 3 as L32.

   Investors scores 3×4/(2×3) = **2.0**, not 3.0.
2. **Pipeline has 12 postings out of 16, not 13.** Mesh (C1) names no follow-up duty. Under lane 2's own counting rule the total is at most 12, which still scores 2, so Pipeline stays at 2.5.

**Does a WRONG change the top 3?** The three jobs stay; their order changes. Pipeline (2.5) moves to #1, and Investors and Meeting Brief tie at 2.0. Calendar stays 4th at 1.67.

**Where the top 3 is fragile (WEAK, not WRONG)**
- **Pipeline's postings.** The follow-ups in the sampled postings are internal follow-through, not lead follow-ups. Lane 2's lead and deal row has 5 of 16. On that count, Pipeline scores 2.0, a three-way tie.
- **Investors' voices.** Only 2–3 of its 6 voices state pain:
  - S12 is routine.
  - S13 puts updates below users.
  - S41 is a VC saying the writing has value.

  Scored that way, with crowding at 3, Investors is 1.5 and **falls below Calendar (1.67)**. Calendar's voices weren't tested the same way, and one of them (S6) calls scheduling "a 100% solved problem".
- **In short:** the top 3 survives the two WRONGs. It doesn't survive the WRONGs plus the strictest reading of the WEAKs.

**Notes for the charters**
- **Stripe.** The 25-tester cap before Marketplace review also limits Investors (#1), not only Customers.
- **Calendar scopes.** Google's sensitive-scope page gives "reading events stored in Google Calendar" as an example of a Sensitive scope, so `calendar.events.readonly` is now sourced as S. `calendar.freebusy` and `calendar.app.created` are still unsourced; one developer reports they don't appear in the Cloud Console list.
- **Cadence.** Neumann and Corcos both describe *weekly* investor emails, which weakens "it runs monthly".
- **Relationships.** S17a's author built a personal CRM. Counting that author as a maker, as lane 1 does for S35, drops Relationships to 0.5.
- **Other WEAK claims:**
  - 11x as a sender acting alone: the source never says it sends without review.
  - "Granola + Claude" as one workflow.
  - The Superhuman, Dex and QuickBooks figures, which have secondary sources only.
