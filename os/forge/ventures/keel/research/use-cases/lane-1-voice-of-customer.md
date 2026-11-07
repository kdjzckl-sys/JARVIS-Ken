# Keel use cases, lane 1: voice of customer (2026-11-07)

This lane asks what founders and solo execs with no human EA want off their plate, and what they refuse to hand over. It tests the chair's draft `council/2026-11-07/USE-CASES.md` against what these people say in public.

**Method.** WebSearch and WebFetch, all read 2026-11-07.
- Hacker News (HN) comes from the Algolia API, cited by item.
- Reddit comes from the mirror reddit.sentinel-team.org, marked **MIRROR**. Its dates mean "on or before the snapshot".
- Indie Hackers returned 403.
- **VENDOR** means the poster sells a tool in that thread. Their words count as language, not as demand.
- **SINGLE** means one source only. No handles appear in this file.
- The trust and send-permission evidence is already in `marketing/research/voice-of-customer.md` (R11: T1 "I read it first", T2 trust failures, T6 Ping). It is cited here, not redone.

**Bias.** Most voices come from vendor-heavy AI-agent communities that lean toward autonomy. No source confirms that a speaker is a founder with no EA.

---

## 0. The three findings that matter

1. **Follow-ups that slip have the most recent and most consistent voice.** 8 sources, 6 of them from 2026, 3 of them VENDOR or maker. What they want is the chair's rule: "drafts and queues, then pings you for a one-tap approve before anything actually sends" (S25). Pipeline is the right lead assistant.
2. **People already hold the act-alone/draft line. The threat to it is fatigue, not trust.**
   - Where they draw the line: "anywhere a bad action creates cleanup work with another person" (S34); "no outbound, no send-on-behalf, no money touching anything" (S22).
   - The other side: "the moment you make them sign off on forty obvious yeses a week the whole thing collapses" (S21, SINGLE thread).
   - The two founders who did delegate say autonomy was earned by track record (S38, S39). Keel's rule never promotes a task from draft to alone.
3. **Four catalog assistants have far more sellers than buyers:** meeting prep, promise tracking, hiring logistics and investor-pipeline tracking. In HN's "meeting prep" search, 12 of 19 hits were VENDOR (S10). The job that does come up a lot, personal admin (bills, forms, appointments), isn't in the catalog, and doing it means acting in the world.

---

## 1. Jobs, and how often each appears

The count is distinct threads or articles, with VENDOR/maker in brackets.

| # | Job | Count | Their words (≤25) | Today | Alone or draft (their stance) |
|---|---|---|---|---|---|
| 1 | **Follow-ups that slip** | 8 (3) | "forgetting to follow up quietly kills sales, partnerships, hiring, support" (S22). "All my follow-ups lived in my head." (S35, maker) | Memory. Notion, sheets and CRMs, tried and dropped (S35). Gmail copy-pasted into ChatGPT (R11 T4) | **Draft.** "isn't autosending follow-ups, because that backfires the moment a prospect replies" (S21). "You haven't replied to this lead in 3 days, here's a draft." (S25) |
| 2 | **Scheduling ping-pong** | 9 (1), mostly 2015–23 | "the whole back and forth dance of scheduling a meeting takes up way too much time." (S5) | Calendly; the Levels CEO uses it, not his EA (S38). "The scheduling is a 100% solved problem." (S6) | **Split.** "Duet made an appointment with my doctor and put it into my calendar" (S4). Scheduling "need[s] explicit approval" (S34) |
| 3 | **Meeting prep and post-meeting actions** | 8 (2), plus 12 VENDOR hits (S10) | "I should be given pre-meeting prep notes about what was discussed last time and who had what to do items assigned." (S7) | Granola + Claude (S9); an agent reading the calendar and chat logs (S8) | **Brief alone**: nobody asked to approve one. **Recap drafted**: "pre-draft these five emails" (S39) |
| 4 | **Personal admin** (not in catalog) | 5 (0; S39's Athena sells EAs) | "She pays my bills, responds to emails, cleans up the apartment, walks my dog, manages grocery shopping" (S1) | A human EA; "accountancy… government" delegated first (S37); EA = rung one (Martell via S43) | Means phoning, forms and paying. Outside Keel. |
| 5 | **Relationships going cold** | 9 HN comments, 6 threads (1) | "I kept losing track of people — who I met at conferences, what we discussed, when I last followed up." (S17a) | Monica, Obsidian, Airtable, Dex (~$12/mo), Contacts | **Log and remind alone.** The pain is upkeep: "adding someone was boring and unrewarding. It still is." (S17c) |
| 6 | **Investor updates** | 9 (3) | "Every Sunday night, I dutifully spent 1-2 hours… writing them." "I hated every minute of it." (Chris Neumann, ex-founder, S40) | By hand; the Levels CEO's EA drafts it (S38) | **Draft, but writing it has value:** "Almost every founder that I've talked to finds the act of writing updates valuable" (Leo Polovets, VC, S41, SINGLE) |
| 7 | **CRM hygiene** | 6 (2) | "Every CRM I've ever used, assumed I'd spend hours inside its UI, filling out forms and updating fields." (S15; also S16) | Dragging deals by hand in HubSpot or Pipedrive (S21); Sheets over Salesforce (S14, VENDOR) | **Alone, with review:** "founder approves or edits CRM/Sheet/Slack gets updated" (S22) |
| 8 | **Chasing invoices** | 2 (1) | "the awkward 'checking in on payment' email" (S21) | Personal email. UK: 22% of firms spend staff time chasing; micro firms average 20 h/yr, 75 h if affected (S42, primary, SINGLE) | **Wants it alone:** "invoice reminders ship without approval, cold vendor declines ship without approval" (S21) |
| 9 | **Promises made in email** | 3 organic | "tracks all my deadlines across email, WhatsApp, and notes and reminds me *before* I forget" (S25) | Nothing named. It's already built: Town's "Open Commitments Tracker" (S44); Cortana in 2016 (S45) | **Remind alone.** Changing a commitment needs approval (S34) |
| 10 | **Hiring logistics** | 2 organic (2012–13); 6 VENDOR hits | "phone screens and in-person interviews and arranging travel for candidates is a huge distraction" (S18; also S19) | Nothing named | No stance found |

Inbox triage is in R11 (T1, T5).

**Per-job notes**
- **Follow-ups.** S25 describes Keel's exact loop: lead memory from HubSpot, email and LinkedIn, then a draft, then a tap. A VENDOR builder says autonomous setups get "ripped out after the first 2am misfire" (S26).
- **Scheduling.** Some read a booking link as a power move: "if I was doing any kind of jockeying for power and someone sent me their calendly, I'd ignore it" (S2). What they suggest instead is what a Keel draft does: "the sender should do the extra work of embedding the times in an email" (S2). So the drafted "here's a time" reply fits the voice. Sending invites without a tap doesn't.
- **Investor updates.** It comes 12 times a year. A Product Hunt (PH) maker asked about it and got 0 replies (S36). Two founders call it painful (S11, S12); one commenter would drop it first under pressure (S13).
- **Relationships.** Counter-evidence: one person won't keep "my friends' and colleagues' private data on a third-party server" (S17f).
- **Invoices.** The voices run service businesses, not venture-backed startups.

---

## 2. What they refuse to hand over

These are new voices; R11 T1 holds 7 more.
- "Recommandation is something. Action on my behalf is something else." (S3)
- "Irreversible actions (sending, deleting, spending) always require confirmation." (S30)
- "The judgment 30%, prospect conversations, partner emails, board stuff, still goes to the founder." (S21, VENDOR post)
- Their own time trade-offs: "I book my own flights because I've found that travel usually involves prioritization tradeoffs." (Sam Corcos, Levels CEO, S38). That cuts against making calendar holds alone.
- Money last: "give email and calendar access at first and bank account later." (S39, SINGLE)
- Recipients: "If I received an AI-generated email, I would permanently banish the sender to the deepest pit in my spam folder." (S3)
- No assistant at all: "I cannot think of a single thing in my life that I would rather talk to a local AI about than just do it myself" (S4)

## 3. Approval fatigue, and the path from draft to alone

- **Volume kills it:** "review fatigue, not trust" (S21); "the bottleneck stays the founder approving every reply" (S22).
- **Rubber stamps:**
  - "users start rubber-stamping everything within a week" (S20a).
  - "you start clicking Approve on autopilot and stop reading the diffs." (S20b)
  - 15 HN hits on approval fatigue, mostly about coding agents (S20).
- **Checking costs as much as doing:** "double-check all of the work for confidently wrong mistakes is worse than useless." (S32)
- **Opting out:** "I never get approval fatigue because I don't do approvals." (S20d)
- **Ping (consumers, not founders):** 47% say checking an agent's work worries them more than its mistakes (R11 T6).
- **Earned autonomy:**
  - Corcos had his EA send the investor email to him first. "After two more weeks of perfect delivery, I had the confidence to hand off the task." (S38, SINGLE)
  - "I wouldn't try and pull this off on day 1 of the relationship" (S1).
  - "anything under, say, 0.75 gets turned into a draft for me." (S27)

---

## 4. What this does to USE-CASES.md

- **Lead with Pipeline**: follow-ups plus lead memory. It has the strongest voice, and that voice already wants draft-then-tap.
- **Keep, narrowed:**
  - Calendar, as a drafted reply that proposes times. No source asked for automatic holds.
  - Meetings, with briefs alone and recaps drafted. The demand is real and the field is crowded.
- **Unproven:**
  - Investor updates: monthly, and the writing has value.
  - Relationships: people want reminders, and nobody asked for drafted check-ins.
  - Hiring: no organic voice since 2013.
  - Promises: plenty of products, little demand.
- **The rule collides with Money.** Invoice nudges are the one job where voices want sending without a tap. Holding every nudge for a tap is how a founder ends up with "forty obvious yeses a week".

## 5. UNSOURCED and gaps

1. UNSOURCED: whether founders with no EA would pay to have personal admin cleared.
2. UNSOURCED: demand for drafted relationship check-in notes.
3. UNSOURCED: whether venture-backed founders with no EA chase invoices themselves.
4. UNSOURCED: whether founders want a path from draft to acting alone, per charter.
5. UNSOURCED: hiring-logistics pain from founders since 2024.
6. UNSOURCED: how founders split across the tools they use today, by count (FACTS.md §9).

Not reachable: Indie Hackers (403), X, and Reddit directly. The mirror captures only part of each thread.

---

## Sources

All read 2026-11-07. "HN n" = https://news.ycombinator.com/item?id=n

- S1 HN 29336234, "Ask HN: I'd like to hire a personal/executive assistant" (2021-11-24; comments 29336340, 29351973)
- S2 HN 29260468, "Is Calendly Rude?" (2021-11-17; 29261477, 29261803)
- S3 HN 41314364, "Ask HN: Would you use an AI that makes calls and sends emails for you?" (2024-08-21; 41315857, 41324016)
- S4 HN 50186037, Claude Duet launch (2026-10-21; 50195311, 50187761)
- S5 HN 9546341 (2015-05-14) · S6 HN 36384205 (2023-06-18) · S7 HN 47799160 (2026-04-16) · S8 HN 47028381 (2026-02-15) · S9 HN 44157462 (2025-06-02)
- S10 Algolia "meeting prep" comments: https://hn.algolia.com/api/v1/search?query=%22meeting%20prep%22&tags=comment
- S11 HN 12844766 (2016-11-01) · S12 HN 43249728 (2025-03-04) · S13 HN 17552131 (2018-07-17)
- S14 Algolia "investor updates" and CRM searches (VENDOR 23417851, 37860980, 43840865): https://hn.algolia.com/api/v1/search?query=%22investor%20updates%22&tags=comment
- S15 HN 44953406 (2025-08-19) · S16 HN 7401938 (2014-03-14)
- S17 HN personal-CRM comments, 2025–26: a 47292121 · c 49179453 · e 49523986 · f 46042184; also counted: 49534893, 49182021, 49527086, 6906288 (2013), 47395527 (VENDOR)
- S18 HN 4251468 (2012-07-16) · S19 HN 6631049 (2013-10-29)
- S20 HN approval fatigue: a 49054579 · b 48830674 · c 46594168 · d 50187187 (2026)
- S21 r/AI_Agents, "highest-ROI work to automate is the founder's own" (≤2026-05-08; VENDOR post), MIRROR: https://reddit.sentinel-team.org/posts/1t4cepe/snapshots/2026-05-08T19%3A17%3A52.632086Z
- S22 r/automation, "What AI automation would you build first for a 2-person startup?" (≤2026-05-08), MIRROR: https://reddit.sentinel-team.org/posts/1t5ettp/snapshots/2026-05-08T21%3A35%3A13.515039Z
- S25 r/artificial, "What automation would you create just by typing…" (≤2026-05-01), MIRROR: https://reddit.sentinel-team.org/posts/1sv3ucz/snapshots/2026-05-01T23%3A40%3A05.297317Z
- S26 r/automation, MCP email thread (≤2026-05-22; VENDOR post), MIRROR: https://reddit.sentinel-team.org/posts/1tgu4f7/snapshots/2026-05-22T21%3A52%3A38.863292Z
- S27 r/AI_Agents, "Ive automated my email/sms/phone" (≤2026-04-18), MIRROR: https://reddit.sentinel-team.org/posts/1sly7fh/snapshots/2026-04-18T04%3A07%3A17.675088Z
- S30 r/LocalLLaMA, "Are you giving your AI agents full access to Slack or Gmail?" (≤2026-03-27), MIRROR: https://reddit.sentinel-team.org/posts/1s4lhec/snapshots/2026-03-27T22%3A19%3A49.793866Z
- S32 r/ITManagers, "If you had an AI agent you actually trusted…" (≤2026-01-28), MIRROR: https://reddit.sentinel-team.org/posts/1qodjoj/snapshots/2026-01-28T04%3A41%3A30.871857Z
- Counted, not quoted (MIRROR): r/AI_Agents 1tgm53q, 1rj4cvt (VENDOR) and 1s2dssk; r/ArtificialInteligence 1rswnon (VENDOR); r/Entrepreneur 1pf1p2a
- S34 PH, "What area would you never trust to AI in your inbox?" p.2 (~5 months old): https://www.producthunt.com/p/dirac-3/what-area-would-you-never-trust-to-ai-in-your-inbox?page=2
- S35 PH, Startr maker post (~8 months old): https://www.producthunt.com/p/introduce-yourself/i-built-startr-because-i-kept-forgetting-to-follow-up
- S36 PH, investor-updates discussion (0 replies): https://www.producthunt.com/p/undefined/do-any-founders-here-struggle-with-writing-monthly-investor-updates-consistently-2
- S37 PH, "When is the right time to delegate…": https://www.producthunt.com/p/general/when-is-the-right-time-to-delegate-work-tasks-to-another-person
- S38 First Round Review, Sam Corcos (2022-05-09, updated 2025-07-02): https://review.firstround.com/a-tactical-guide-to-working-with-eas-how-to-make-delegation-your-superpower/
- S39 a16z podcast with Athena's co-founder (2025-12-10; transcript, secondary): https://rosetta.to/u/a16z/the-unicorn-founder-who-delegated-everything?t=0
- S40 Chris Neumann, "I Hate Investor Updates": https://chrisneumann.squarespace.com/archives/i-hate-investor-updates
- S41 Leo Polovets, Coding VC (2015-01-26): https://www.codingvc.com/do-founders-get-value-from-investor-updates/
- S42 London Economics for UK DBT, "Late Payments Research" (July 2025, Table 14): https://assets.publishing.service.gov.uk/media/688a089a6478525675738ff9/late_payments_research_impact_on_uk_economy.pdf
- S43 Next Big Idea Club on Martell's *Buy Back Your Time* (2023-02-13, secondary): https://nextbigideaclub.com/magazine/buy-back-time-get-unstuck-reclaim-freedom-build-empire-bookbite/39964/
- S44 Town, Open Commitments Tracker (search result, not fetched): https://www.town.com/routines/open-commitments-tracker
- S45 Techspective on Cortana promises (2016-01-25, search result): https://techspective.net/2016/01/25/windows-10s-cortana-makes-sure-you-keep-your-promises/
- R11 repo `os/forge/ventures/keel/marketing/research/voice-of-customer.md`

Count: 58 web sources (32 HN items plus 2 Algolia searches, 12 Reddit threads via MIRROR, 4 PH threads, and 8 articles, reports and pages), plus 1 repo file. UNSOURCED lines: 6.
