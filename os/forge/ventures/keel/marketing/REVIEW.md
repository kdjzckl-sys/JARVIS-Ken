# Keel marketing plan and kit: fresh-eyes review (2026-11-07)

Reviewer: a skeptic who wrote none of it. Read in full: `STRATEGY.md`, `research/competitor-gtm.md`, `research/audience-playbooks.md`, `research/voice-of-customer.md`, every file in `kit/` (page sources in `kit/src/`, all drafts, all outreach, the launch drafts, the SVG text), `brand/BRAND.md`, `ANGLE-2026-11-06.md`, `founder-test/TEST.md`, `council/2026-10-29/VERDICT.md`, `v1/DEPLOY-READY.md`. I grepped `v1/lib`, `v1/app` and `v1/supabase` read-only.
Every source below was re-opened with WebFetch on **2026-11-07**. Nothing was posted, sent, DM'd, scheduled or submitted. No sign-in, no connector. No browser render ran, so the heavy lock wasn't taken. Nothing outside `marketing/` was edited.

---

## Verdict: ready with fixes. Nothing goes out until M1 to M11 are done.

Most of the work holds up. 18 of the 22 sourced claims I re-opened held. The four core product claims are true in the code. All 23 drafts re-score 0.0 clean. The plan keeps Keel's claims inside the claims table better than most launch plans do.

Three things stop it shipping today:

1. **The 14-day plan rests on a LinkedIn mechanic that doesn't exist.** LinkedIn's own help page says a free account can attach a note to **3** connection requests a month, at 200 characters each. "100 hand-written openers to founders he doesn't know" therefore means about 97 blank connection requests, and then a message to whoever accepts. The plan's funnel has no acceptance step. With one added, the plan's own assumptions give about 3 to 5 calls by 11-15, not 10 (§4 below).
2. **Four public lines are false today.** "A prototype in a test with 10 founders" and "10 founders are testing it this month" (0 names are written down). "Keel keeps nothing about you that you can't see" and "Keel doesn't keep your mail" (the database keeps subject lines, addresses, drafts and a per-user cost ledger). And the landing page's example card shows a calendar check that the reply path doesn't do.
3. **The one link in every message leads to a dead form.** Principles and the manifesto link to `landing.html#seat`. That form posts to `/api/waitlist`, which doesn't exist.

None of this needs a rebuild. It is about a day of edits plus one decision from Kenneth about the target date.

---

## Must-fix list

| ID | Where | Issue | The exact fix |
|---|---|---|---|
| **M1** | `STRATEGY.md` §4 (rank 1, the funnel), §6 (11-08 to 11-12 batches, the 11-10 checkpoint), `kit/outreach/README.md`, `kit/outreach/linkedin-note-b.txt` | LinkedIn: "You can add a personalized message to up to three connection requests per month", and "Each message can be up to 200 characters" (https://www.linkedin.com/help/linkedin/answer/46662, page says "Last updated: 6 months ago", read 2026-11-07, primary, SINGLE). The plan has 100 openers to strangers going out 11-08 to 11-12, and its funnel skips the acceptance step. D1b is 250 characters, so it can't be a connection note even inside the 3. | Rewrite §4 rank 1 as a two-step funnel: blank connection request, then acceptance (rate A, an ASSUMPTION, measured from the first batch), then the `linkedin-note.txt` message. Send every connection request on 11-07 or 11-08 so acceptance lag runs early. Save the 3 notes for the three best-fit pool rows. Add warm rungs ahead of strangers (§4 below: first-degree founders, and intro asks to people Kenneth already knows). At the 11-10 checkpoint, count acceptances as well as replies. Restate the target as "10 calls done by 11-24, test closed by 11-28" (§4 shows the arithmetic). The kill check stays 11-28. |
| **M2** | `kit/src/landing.html` "Where Keel is today" (Stage); `kit/src/principles.html` "What Keel doesn't do yet"; `kit/src/one-pager.html` "Where Keel is today"; `kit/content/drafts/2026-11-08-X-01b.txt` | "A prototype in a test with 10 founders" and "10 founders are testing it this month." Today 0 of 10 names are written down (TEST.md log is empty). The principles page opens with "Every line on this page is true in Keel's code today". | Pages: "Stage: a prototype, being tested with founders by hand. Calls done: [[fill: n]] of 10. The hosted beta is not live." X-01b, last line: "I'm testing it with 10 founders this month and I'll post the count." |
| **M3** | `kit/src/principles.html` (headings "Keel keeps nothing about you that you can't see." and "Keel doesn't keep your mail."); `kit/src/landing.html` pillar 3 heading; `kit/src/one-pager.html` pillar 3 and "Keel can't … Keep your mail"; `kit/social/carousel-4-kept.svg`; `STRATEGY.md` §2.3 pillar 3 name | Not true in code. `keel.inbox_items` keeps `subject`, `counterpart_addr` and `payload` (participants) after the body is purged. `lib/profile/refresh.ts:44` says headers "outlive the purged bodies". `keel.decisions` keeps drafts. `keel.usage_ledger` keeps per-user model cost, which ANGLE §4 change 3 says is "not shown to the user". The claims table only says the profile is visible and deletable, and that bodies go within 24 hours. | Rename pillar 3 everywhere to **"What Keel learned about you, on one page"**. Principles row 3 heading: "Keel shows everything it learned about you." Principles row 4 heading: "Mail bodies are gone within 24 hours." One-pager "Keel can't" row 3: delete it, and move "Bodies are gone within 24 hours" to "Keel does". Carousel 4 headline: "What it learned, on one page." Proposal for Kenneth and the brand owner, not this lane: add a claims-table row that says what Keel keeps (Proton's lesson, which STRATEGY §3 already cites). |
| **M4** | `kit/src/landing.html`, section "One decision, as Keel shows it" | The example is a **Reply** whose "why" says "Your calendar is free at 10", and its draft commits to the time. Reply drafting gets no calendar data. In `lib/model/prompts.ts`, calendar data is fenced only into `calendarNote`, which is drafted from conflict events. The page shows a capability the product doesn't have. | Replace it with a nudge, which is built (14 days, `lib/connectors/google.ts` around line 794). Chip "Nudge". Title "No answer from an investor in 15 days". Why: "You sent the deck on Oct 23. Nothing has come back since." Draft (serif): "Following up on the deck I sent on the 23rd. Glad to walk you through it if that's useful." Keep the "If you approve" line and the control bar as they are. |
| **M5** | `kit/src/landing.html` "Check it yourself" step 2; `kit/src/principles.html` step 2; `kit/src/one-pager.html` step 2; `STRATEGY.md` §2.5 | The quoted label "See details and review the access it has" isn't on Google's page. The page's control is **"See details"**, and removal is **"Remove access"** (https://support.google.com/accounts/answer/13533235, undated, read 2026-11-07). A founder who follows the quoted label won't find it. X-03 already gets it right. | Step 2: 'Under "Access to your Google Account", pick Keel and choose "See details". Google lists the access it holds.' Step 3: 'Choose "Remove access" to remove it, any time.' |
| **M6** | `STRATEGY.md` §3 table rank 3, §6 (Fri 11-20 row), §8 budget table | Superscout lists the "NYC B2B: AI Founders & Investors Meetup" on **Tue 11-24, 18:00**, not Fri 11-20. "NYC Coffee Club \| Early-Stage B2B Founders & Funders" is Fri 11-20, 10:00, free (https://superscout.co/events/city/new-york-city, live page, read 2026-11-07, secondary). | Fri 11-20: NYC Coffee Club only. Add Tue 11-24: AI Founders & Investors Meetup. Confirm both on the organizers' own Luma pages. |
| **M7** | `kit/src/principles.html` and `kit/src/manifesto.html` headers ("Request a beta seat" goes to `landing.html#seat`); `kit/src/landing.html` form (`action="/api/waitlist"`) | D8 is "the one link in every message", and it will be shared as a claude.ai link (STRATEGY §5.1). Its call to action leads either to a missing page or to a form that posts to an endpoint that doesn't exist (STRATEGY addendum). The founder's details are lost, or they see an error. | Until stark ships `/api/waitlist` and the page is hosted with it: remove the "Request a beta seat" link from the principles and manifesto headers, and don't share `landing.html`. The principles footer gets one line: "To try the prototype, reply to Kenneth's message, or find him on LinkedIn: [[fill: LinkedIn URL]]." |
| **M8** | `kit/src/landing.html` (#seat heading, lede and button) | "Request a beta seat" plus "A seat follows a 15-minute call" reads as a seat for anyone who asks. Seats exist only if the test passes (#seats is hidden for that reason), they are capped at 100 by Google Testing mode, and on a KILL there are none. | Heading: "Ask about the beta". Lede: "There is no beta to join yet. If Keel's founder test passes, up to 100 seats go out, each after a 15-minute call with Kenneth. Leave your details and he'll write back." Button: "Send". No date anywhere. |
| **M9** | `kit/content/drafts/2026-11-13-LI-03.txt`, `2026-11-20-LI-05.txt`; `STRATEGY.md` D6 | "The hosted build is still waiting on Google's test-user setup." DEPLOY-READY (2026-11-07) lists the real blockers: ultron's re-gate, Kenneth's accounts (OAuth client, Anthropic key, Vercel, domain, cron), the live checks and on-device checks. A build log that gives the wrong reason breaks STRATEGY's own rule (§2.6, stop rule 4). | "Live for testers: not yet. The hosted build is waiting on a security re-review and its live checks, and I won't connect anyone's inbox before both pass." |
| **M10** | `kit/content/drafts/2026-11-12-LI-02.txt`; `STRATEGY.md` D7 and its §6 note ("must post before 11-15") | "I'm testing it with 10 founders before Nov 15." The plan's own schedule runs calls 9 and 10 on 11-16, and M1 pushes them later still. A dated public promise that misses breaks the "numbers only from a log" rule. | "…and I'm testing it with 10 founders this month. I'll post the count either way." |
| **M11** | `kit/content/calendar.md` (X-01a bio, X-01b pinned, LI-01, LI-02, X-04 all run while calls run; LI-04 on 11-16); `STRATEGY.md` §8 "Instrument contamination" | X-01a's stated goal is that opener recipients "look Kenneth up" and see the read-only pitch before the call. ANGLE §5 puts Q4 and Q5 after the scoring window so the angle doesn't leak into the asks. The public posts leak it anyway, and no log column records it. LI-04 publishes Q5 tallies on 11-16, the day calls 9 and 10 run, so the last founders can read the expected answer first. | (a) Kenneth adds a TEST.md column, `saw a Keel post before the call (y/n/unknown)`, asked after Q6 so the scoring window doesn't change. (b) Hold LI-04 until the 10th call is logged, or cut its Q5 sentence. (c) Kenneth decides on 11-07 whether X-01a and X-01b go up before call 1 or after call 10. It's the same kind of call as ANGLE §7 Q5. |

---

## Everything else

### 1. Sources re-opened (22 claims, weighted to what STRATEGY leans on)

Read date for every row: 2026-11-07. Verdicts: **held**, **wrong**, **stale**, **unreachable**.

| # | Claim as used | Source (pub date) | Verdict |
|---|---|---|---|
| 1 | Linked-apps check: path, the "Access to your Google Account" filter, remove access | support.google.com/accounts/answer/13533235 (undated) | Path and filter **held**. The quoted label "See details and review the access it has" is **wrong** (M5). |
| 2 | `gmail.readonly` = "View email messages and settings"; compose, modify and full access all include send; restricted vs sensitive | developers.google.com/workspace/gmail/api/auth/scopes (undated) | **Held.** The live text reads "View *your* email messages and settings". |
| 3 | Testing mode ends connections after 7 days | developers.google.com/identity/protocols/oauth2 (undated) | **Held**: "issued a refresh token expiring in 7 days" for external + Testing. |
| 4 | 100 named testers in Testing mode | support.google.com/cloud/answer/15549945 (undated) | **Held**: "limited to up to 100 test users". STRATEGY cites ANGLE for this; cite Google directly. |
| 5 | Cora: "Cora will never send an email for you", 2024-12-17 | every.to/p/introducing-cora-manage-your-inbox-with-ai | Quote **held**. The date is **stale** by a day: the page says 2024-12-16, 19:00 ET (Dan Shipper). |
| 6 | Cora "doesn't have the ability or permissions to send or delete emails"; "$150,000 chief of staff that only costs $20 per month" | cora.computer (undated) | **Held.** Prices: $20/mo and $39/mo, billed annually. |
| 7 | Town: "not allowed to send an email, only to leave a draft in your outbox" | workos.com/blog/jean-denis-greze-town-agent-trust-draft-only (2026-08-07) | **Held.** SINGLE (a vendor's write-up of a talk). |
| 8 | Duet "shows you exactly what it's about to do and waits for your approval" | claude.com/resources/articles/claude-duet (2026-10-21) | **Held.** |
| 9 | Spark is "designed to ask you first before … sending emails"; Gemini "more than 900 million" monthly | blog.google/…/next-evolution-gemini-app/ (2026-05-19) | **Held.** |
| 10 | Instinct sent an email without checking, and it "had broken my trust" (the founder of Moxxie Ventures, on X) | techcrunch.com/2026/08/24/instincts-powerful-ai-assistant-… (2026-08-24) | **Held.** |
| 11 | Granola: every term-sheet investor "had been using this for a while"; word of mouth through investors and peers; 70% week-one return; about 5,000 weekly users | techcrunch.com/2024/10/23/vcs-love-using-… (2024-10-23) | **Held.** |
| 12 | Superhuman onboarding: 100% to 15% attendance, "over 65%" switched fully, about 2x referrals | review.firstround.com/superhuman-onboarding-playbook/ (undated) | **Held.** Undated, by Gaurav Vohra. Treat it as an insider account. |
| 13 | Superhuman PMF: 40% bar; 22% → 33% → 58% | blog.superhuman.com/how-superhuman-built-an-engine-… (2018-11-27; FRR 2018-11-13) | **Held.** |
| 14 | Linear: "over 50 changelogs", "over 1,000 people", "most angel investors and VCs" had followed | linear.app/now/startups-write-changelogs (2020-05-18) | Substance **held**, but the quotes are **wrong**. The text says "over a thousand people" and "**Likely the majority** of angel investors and VCs that I met mentioned…". STRATEGY §3 drops the hedge. Quote it verbatim. |
| 15 | Kagi: 210 day-one customers, 121 still customers | blog.kagi.com/first-three-years (2025-06-02) | **Held.** |
| 16 | Buttondown is $0 for the first 100 subscribers | buttondown.com/pricing (undated) | **Held**: "Absolutely nothing for your first 100 subscribers." The page says nothing about unsubscribe or import rules (UNSOURCED). |
| 17 | Ship 'n Run, Hoboken, 11-13 and 11-20; AI Demo Night $8 | luma.com/techunited (live) | **Held.** The year comes from event URLs only, and no price is shown for the run. |
| 18 | NYC Coffee Club and AI Founders & Investors Meetup, both Fri 11-20, free | superscout.co/events/city/new-york-city (live, secondary) | Coffee Club **held**. The Meetup is **wrong**: it's Tue 11-24 (M6). |
| 19 | Product Hunt Dirac thread: "goes out with my name on it…"; "Money and trust…"; "Sending, auto-CC'ing…" | producthunt.com/p/dirac-3/what-area-would-you-never-trust-to-ai-in-your-inbox (relative "5mo ago" only) | **Held**, verbatim. The date is still relative only. |
| 20 | Ping Identity: 47% say checking an agent's work worries them more; 5% comfortable acting with approval; 21% (Australia) would grant read access | itwire.com/…/ping-identity-survey-… (2026-10-07) | **Held.** 11,000 consumers in 12 countries. Consumers, not founders. |
| 21 | Fyxer: "You were either building product or you were speaking to customers"; asked 10,000+ follower customers to post and sometimes drafted the post | saasclub.io/podcast/fyxer-richard-hollingsworth-454 (no date shown) | **Held**, with a nuance: they "steer[ed] them towards authenticity". competitor-gtm's "the first 10 customers at least" credits the host's figure to the founder, which is **wrong** attribution (STRATEGY doesn't rely on it). |
| 22 | Fyxer: $1M to $17M ARR in 8 months; $50 credit per teammate; trial needs a card | growthunhinged.com/p/fyxer-ai-growth (2025-09-24) | **Held.** |

Tally: 18 held, including two with notes (#5's date, #21's attribution). Wrong in part: #1, #14, #18, #21. Unreachable: 0.
Not re-checked: Lindy's 70,000 waitlist, Every's 10,000+ signups, Superhuman's 275,000, Signal and Proton receipts, Muse, Ollie, Cluely. STRATEGY uses them only as "what not to copy", so they don't move the plan.

### 2. Product claims vs BRAND.md's claims table and the code

| Claim in kit or strategy | Code today | Verdict |
|---|---|---|
| Can't send, forward, label or delete; a token with any other scope is revoked and refused | `lib/auth/google.ts:28-33` (`GOOGLE_SCOPES`); `scopeViolation` at :52-56, checked at the callback (:216) and on refresh (`lib/connectors/google.ts:599`) | Holds |
| Never picks who a reply goes to; address from the thread's headers | `lib/worker/pass.ts:700,739` (`to` = `counterpart_addr`); `lib/send/handoff.ts` `allowedRecipients`/`buildHandoff` refuses anyone else; Reply-To excluded (`connectors/google.ts:355`) | Holds |
| Shows everything it learned, with sources, deletable | `app/profile/page.tsx`, `app/api/profile/[id]/route.ts` (tests not re-run) | Holds |
| Bodies gone within 24 hours | `BODY_RETENTION = "24 hours"` (`pass.ts:152`), swept each cron tick (every 15 minutes per DEPLOY-READY §5) | Holds, with up to about 15 minutes of margin. True only once hosted. |
| "Shows the loops you left open" | Nudge, 14 days (`connectors/google.ts` around 794). By-role tabs are local-only. | Holds as the positioning line. Never say "by role". |
| "A long one becomes a Copy button" | `handoff.ts` (`MAX_COMPOSE_URL`, mode `copy`) | Holds |
| "Keel keeps nothing … you can't see" / "doesn't keep your mail" | `inbox_items.subject`, `counterpart_addr`, `payload`; `decisions.draft`; `usage_ledger` | **False** (M3) |
| Example: "Your calendar is free at 10" on a Reply | Reply prompts get no calendar data (`lib/model/prompts.ts`) | **False** (M4) |
| Fill-in gate | `handoff.ts:184` denies `needs_fill_in`; still no test in `tests/handoff.test.ts` | Correctly kept out of every draft |
| Never claims list (drift, Outlook, sending, "the only", "safer") | grep of kit: none used | Clean |

### 3. Voice and slop

Re-ran `py -3 -I bin/slop/score.py <file> --json --no-limits` on all 23 drafts (13 calendar drafts, 8 outreach, show-hn, product-hunt). **All 23 scored 0.0 clean**, which matches `kit/checks/drafts.json`. Every one is short-document floored, so a tie at 0.0 says little. The worst five, ranked by distance from a structural threshold (lower variance reads as more machine-like):

| Rank | Draft | Closest feature | Margin |
|---|---|---|---|
| 1 | `outreach/thank-you.txt` | paragraph-length CV 0.359 vs 0.35 | 0.009 |
| 2 | `drafts/2026-11-18-X-06.txt` | sentence-length CV 0.468 vs 0.45 | 0.018 |
| 3 | `drafts/2026-11-09-X-02.txt` | paragraph-length CV 0.378 vs 0.35 | 0.028 |
| 4 | `drafts/2026-11-08-X-01b.txt` | paragraph-length CV 0.384 vs 0.35 | 0.034 |
| 5 | `content/show-hn.txt` | paragraph-length CV 0.384 vs 0.35 | 0.034 |

Next in line: LI-03, sentence-length CV 0.486. The one clarity hit is "it is" in LI-04.

Read aloud, these lines are where Kenneth's plain voice slips. None of them is a must-fix.
- `outreach/follow-up.txt`: "in case it got buried under everything else" is stock filler. Plainer: "Following up once on the 15-minute call. If it's not a fit, no reply needed. I won't send another."
- LI-04: "because what they miss is part of the result" is a performed insight. Cut it, or say it as a fact: "I don't explain anything they miss."
- X-03: "Worth a look before you trust any inbox tool, mine included." is a soft hook closer. "You can remove it there" already ends the post.
- X-01a and the email draft name Seton Hall, math finance and Auctus. All are permitted facts, but in a founder opener "freshman" invites the "student project" read. That's Kenneth's call.

Keel's own voice (BRAND §3) is clean across the pages: third person, no "I", no banned words, sentence case, serif only for drafts.

### 4. The numbers: does the plan yield 10 named, in-segment, non-friend founders by 11-15?

**On the plan's own assumptions it misses at the center, before any correction.** 100 openers × 20-25% reply × 80% pass the screen × 50% book = **8 to 10 calls**, central 9. The 1-2 intros it adds come *from* calls, and most calls happen 11-10 to 11-16, so few intros can book by 11-15. To reach 10 from 100 openers, the reply rate has to sit at the top of its own range (10 ÷ (100 × 0.8 × 0.5) = 25%).

**With the missing LinkedIn step it misses by about half.** The openers are strangers, and only 3 notes a month are allowed (M1), so the real funnel is requests × A (acceptance, UNSOURCED for Kenneth) × R × 0.8 × 0.5. Every input is an ASSUMPTION except the 3-note limit.

| Acceptance A | Reply R | Calls from 100 requests | Requests needed for 10 |
|---|---|---|---|
| 0.5 | 0.225 | 4.5 | 222 |
| 0.3 | 0.225 | 2.7 | 370 |
| 0.5 | 0.42 (prior holds in full) | 8.4 | 119 |

LinkedIn doesn't publish its weekly invitation cap (third-party figures conflict, UNSOURCED), and every request also carries an acceptance lag of days. 222 to 370 requests in a five-day window, booked by 11-15, is not a plan.

**The priors cut further.** The 89/213 counts *replies* on threads Kenneth opened in S&T recruiting. STRATEGY §4 already says it mixes channel with relationship. The plan converts 40% of replies into booked calls with no source. Kenneth's only record with strangers who aren't recruiters is 53 cold-call connects to **0** booked, and 66 cold emails to 0 calls. A conversation with a stranger has not turned into a booking for him yet.

**What would add up (ASSUMPTIONS, recompute on 11-10):**
1. **Warm rungs first.** (a) First-degree connections who are founders or solo execs. No acceptance step, so the 42% prior applies most directly. Kenneth counts them on 11-07. If N1 = 20: 20 × 0.42 × 0.4 ≈ 3.4 calls. (b) An intro ask to people Kenneth already knows, who aren't subjects themselves (Seton Hall faculty and mentors, E-Club, prior S&T contacts; Auctus clients and prospects stay out): "Who is one founder with no EA you'd introduce me to?" If 30 are asked, 1 in 3 introduce, and half book: about 5 calls. STRATEGY's own rule lets a contact's founder friend count.
2. **Strangers, sent early.** All 100 connection requests on 11-07 and 11-08, with the 3 notes on the best-fit rows: 100 × 0.4 × 0.225 × 0.4 ≈ 3.6 calls.
3. **Rooms:** Ship 'n Run 11-13 (a Friday, Auctus call day), Coffee Club 11-20, the Meetup on 11-24: 0 to 3 names each.

Total ≈ 12 calls. The 11-15 date can't carry that, because acceptances and intros lag. **Honest target: 10 calls done by 11-24, test closed by 11-28.** If fewer than 4 calls are booked by 11-13, that's the finding, as STRATEGY §6 already says.

### 5. Rules check

- **Nothing auto-posts or sends.** Held. `tools/build.py` and `tools/check.py` make no network calls (stdlib plus local Playwright). The calendar and every draft say Kenneth sends by hand. There is no scheduler.
- **No private individual named.** Held in the kit and the outward drafts. The research names public founders and investors speaking on the record (Stanton, Vo, Lemkin, Vembu, Greze), which the rules allow.
- **Beta not over-promised past the 100-tester cap.** Partly. "Where Keel is today" states the cap and the 7-day reconnect correctly (Google, rows 3 and 4 above). The #seat form copy over-promises (M8).
- **Waitlist doesn't promise access dates.** Held. No date appears on landing, D9, D12 or #seats. Keep it that way in the M8 rewrite.
- **Claims only from the table.** Broken by M3 and M4. Otherwise held, and the fill-in gate is correctly absent.

### 6. Missing on day 1 (11-07)

1. **The frozen pool file** in `founder-test/` (name, role, source, why in-segment, date). It doesn't exist, and nothing goes out without it. Kenneth also has to accept or reject the pool rule (STRATEGY §4) today, because it changes graham's mechanics.
2. **An opener log**, one row per request: sent, accepted, messaged, replied, screened, booked, ask version, source. The 11-10 checkpoint can't be computed without it. TEST.md's log only starts at the call.
3. **The TEST.md columns** STRATEGY §6 asks for, plus M11's `saw a Keel post` column. Kenneth adds them. This lane doesn't edit TEST.md.
4. **The principles page hosted, with a URL.** X-06 still has `[[fill: principles page link]]`. Confirm that the claude.ai share link opens on a phone in a logged-out browser before it goes into 100 messages. The same check applies to the prototype link in TEST.md.
5. **A LinkedIn headline and About line written for founders.** The plan expects strangers to look Kenneth up, and the kit drafts a banner but no profile text.
6. **A postal address for the list.** FTC: "Your message must include your valid physical postal address", with no B2B exception (https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business, Aug 2023, edited Jan 2024, read 2026-11-07). A build log promoting Keel is likely commercial. A registered PO box or private mailbox counts. It's needed before build log #1 on 11-13.
7. **The 3 personalized notes**, each under 200 characters, picked from the pool.
8. **Kenneth's decision on X.** Seven X drafts exist, but STRATEGY §4 doesn't rank X, its hours aren't in the 22, and whether Kenneth has an X audience is UNSOURCED.

### 7. Smaller notes

- `kit/social/weekly-receipt-1080x1350.svg` is named after BRAND §4's "weekly receipt", a product feature that isn't built. Its content is the build log. Rename it to `build-log-1080x1350.svg` so nobody posts it as the feature.
- "Bodies gone within 24 hours" is true to within one cron tick (about 15 minutes) and only once hosted. Fine as written. Don't tighten it to "at 24 hours".
- STRATEGY's 90-day target (100 in-segment opt-ins) implies a list above 100 in total, past Buttondown's free tier. That's a small cost, but it's not $0.
- Ship 'n Run on 11-13 is a Friday, an Auctus call day. STRATEGY flags the clash, but the M1 timeline makes the run worth more than before.
- The Cora date in competitor-gtm, audience-playbooks and STRATEGY §2.6 should read 2024-12-16 (row 5).
- D1, TEST.md's own ask, is about 205 characters with "Hey [name]," and won't fit a 200-character note. Use it only as the post-acceptance message (`linkedin-note.txt`).

## Sources first cited in this review (read 2026-11-07)

- LinkedIn Help, "Personalize invitations to connect", https://www.linkedin.com/help/linkedin/answer/46662 ("Last updated: 6 months ago"), primary, SINGLE.
- Google Cloud Help, OAuth app Testing limits, https://support.google.com/cloud/answer/15549945 (undated), primary.
- Google Identity, "Using OAuth 2.0 to Access Google APIs", https://developers.google.com/identity/protocols/oauth2 (undated), primary.
- FTC, "CAN-SPAM Act: A Compliance Guide for Business", https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business (Aug 2023, edited Jan 2024), primary.
- Third-party reports of LinkedIn note and weekly invitation limits conflict (3, 5 or 10 notes a month; weekly cap unpublished). They aren't relied on, and the primary page above governs.

---

## Fixes applied (2026-11-07)

All 11 must-fixes are applied. Page copy is edited in `kit/src/`, drafts in `kit/src/drafts.py`, and SVG text in `kit/tools/build.py`. Then `tools/build.py` rebuilt the pages, the SVGs, every draft file, `content/calendar.md`, `outreach/README.md` and `index.html`. Nothing was posted, sent, DM'd, scheduled or submitted. No sign-in, no connector. Nothing outside `marketing/` was edited: `brand/`, `v1/`, `founder-test/` (TEST.md included) and the registry are untouched.

| ID | What changed, where |
|---|---|
| **M1** | `STRATEGY.md`: the answer point 3, §4 (rank 1 split into 1a first-degree founders, 1b intro asks, 1c strangers in two steps: a blank request, acceptance A as an ASSUMPTION measured from the first batch, then the `linkedin-note.txt` message; the LinkedIn 3-note / 200-character source; the arithmetic paragraph), §6 (warm rungs and every connection request on 11-07 or 11-08, the 3 notes on the best-fit rows, the opener log, the 11-10 checkpoint counting acceptances and recomputing A, the 11-13 undershoot line now "fewer than 4 booked"), §7 leading indicators, and the status line. Target restated: **10 calls done by 11-24, test closed by 11-28**. Kill check unchanged. New outreach drafts: `kit/outreach/first-degree.txt` (D1 unchanged), `intro-ask.txt`, `connect-note.txt` (163 of 200 characters with its fill marker; `build.py` now checks the character limit). `linkedin-note.txt` and `linkedin-note-b.txt` are relabeled as messages after acceptance, never notes (227 and 249 characters). `kit/outreach/README.md` regenerated with the funnel order. The calendar's day notes for 11-07 to 11-16 follow the new funnel. `research/audience-playbooks.md` (a) carries a dated correction note. |
| **M2** | `kit/src/landing.html` and `one-pager.html` Stage, and `principles.html` "What Keel doesn't do yet": "Stage: a prototype, being tested with founders by hand. Calls done: [[fill: n]] of 10. The hosted beta is not live." X-01b ends "I'm testing it with 10 founders this month and I'll post the count." The rest of X-01b was reworded to stay under 280 characters and clear the scorer (the first pass with the new line scored 99.4 heavy on length variance; final 0.0 clean, 276 characters). |
| **M3** | Pillar 3 is now "What Keel learned about you, on one page" in `landing.html`, `one-pager.html` and `STRATEGY.md` §2.3 (with a note on why). Principles headings: "Keel shows everything it learned about you." and "Mail bodies are gone within 24 hours." (the row 4 body now restates the purge instead of repeating the heading). One-pager: the "Keep your mail" row is deleted from "Keel can't", and "Mail bodies are gone within 24 hours." moved to "Keel does". Carousel 4 headline: "What it learned, on one page." The "what Keel keeps" claims-table row is proposed in `STRATEGY.md` §9 item 4, for Kenneth and the brand owner. BRAND.md is not edited. |
| **M4** | `landing.html` example card: chip "Nudge", title "No answer from an investor in 15 days", why "You sent the deck on Oct 23. Nothing has come back since.", draft "Following up on the deck I sent on the 23rd. Glad to walk you through it if that's useful." The "If you approve" line and the control bar are unchanged. |
| **M5** | "Check it yourself" in `landing.html`, `principles.html` and `one-pager.html`: step 2 'Under "Access to your Google Account", pick Keel and choose "See details". Google lists the access it holds.', step 3 'Choose "Remove access" to remove it, any time.' Source read date updated to 2026-11-07 on landing and principles. `STRATEGY.md` §2.5 rewritten with the real labels. |
| **M6** | `STRATEGY.md` §4 rank 3 (three rooms: Ship 'n Run Fri 11-13; NYC Coffee Club Fri 11-20, 10:00, free; AI Founders & Investors Meetup Tue 11-24, 18:00; confirm both NYC events on the organizers' Luma pages), §6 Fri 11-20 (Coffee Club only) and a new "after the 14 days" row for Tue 11-24, §8 budget row. The calendar's 11-20 note. `research/voice-of-customer.md` row corrected with a dated note. The Meetup's price is UNSOURCED. |
| **M7** | The "Request a beta seat" header link is gone from `principles.html` and `manifesto.html`. The logo there is no longer a link, and their "Keel home" footer links are gone, since both point at `landing.html`. Principles footer (and the manifesto footer, so neither page leaves a reader with no way to reach Kenneth): "To try the prototype, reply to Kenneth's message, or find him on LinkedIn: [[fill: LinkedIn URL]]." `landing.html` carries an HTML comment saying not to share it until `/api/waitlist` exists. The same rule is in the kit README, the index page's note and handoff, and the STRATEGY addendum. |
| **M8** | `landing.html` #seat: heading "Ask about the beta", the lede word for word, button "Send", hero button "Ask about the beta", page title "Keel beta". No date anywhere. |
| **M9** | LI-03 and LI-05 (and STRATEGY D6): "Live for testers: not yet. The hosted build is waiting on a security re-review and its live checks, and I won't connect anyone's inbox before both pass." LI-05 lost its `[[fill: yes, or not yet]]` and gained a note to swap in the real tester count if the build is live by 11-20. Both carry a note to re-read `v1/DEPLOY-READY.md` before posting. |
| **M10** | LI-02 and STRATEGY D7: "…and I'm testing it with 10 founders this month. I'll post the count either way." D7's "must post before 11-15" is gone from §6 and the appendix. |
| **M11** | (a) The `saw a Keel post before the call (y/n/unknown)` column, asked after Q6, is on Kenneth's 11-07 list (§6) and the index handoff, and it's a gate on X-01a, X-01b, LI-01, LI-02 and X-04. This lane doesn't edit TEST.md. (b) LI-04's Q5 sentence is cut: it now says the answers wait until all 10 calls are done, and its gate keeps any Q5 tally out of posts until the 10th call is logged. Its "because what they miss is part of the result" clause (§3 voice note) went with it. (c) X-01a and X-01b carry a gate: Kenneth decides on 11-07, before call 1 or after call 10. Also in §8 "Instrument contamination". |

**Re-scored** with `py -3 -I bin/slop/score.py <file> --json --no-limits`, 2026-11-07. All 26 drafts score **0.0 clean**: 13 calendar posts, 2 launch bodies, 11 outreach texts (3 of them new). Changed drafts: X-01a 0.0, X-01b 0.0 (99.4 on the first pass, reworded), LI-02 0.0, LI-03 0.0, LI-04 0.0, LI-05 0.0, first-degree 0.0, intro-ask 0.0, connect-note 0.0, linkedin-note 0.0, linkedin-note-b 0.0. Page copy, extracted from `kit/src/` and scored the same way: landing 0.0, principles 0.0, one-pager 0.0, manifesto 0.0. Every draft is short and floored at 150 words, so a 0.0 says little. Kenneth still reads each one aloud.

**Render check**, under the lock rule. `mkdir "$LOCALAPPDATA/jarvis/heavy.lock"` succeeded on the first try at 00:33:38. `py -3 -I os/forge/bench/preflight.py --json` returned **GO** (2,323 MB free, commit 86%, "one seat at a time"). Then `kit/tools/check.py GO`, then `rmdir` at 00:34:09. The render-queue PAUSE file wasn't touched, and nothing was installed. Results (`kit/checks/results.json`, 2026-11-07 00:33, Chromium 151.0.7922.34): 20 renders (5 pages × 390 and 1280 × dark and light). Horizontal overflow 0 px. Clipped text 0. Text touching the mark 0. Targets under 48 px 0. Lowest contrast 4.98:1, with 0 fails. Console errors 0. Network requests 0. One-pager prints to 1 US Letter page (`one-pager.pdf` regenerated). SVGs: 0 text out of bounds, 0 overlaps, lowest contrast 7.09:1, smallest margin 54 px. `index.html` was rebuilt with these numbers.

**Not done here** (not must-fixes, or not this lane's): the build-log SVG rename (§7), the Linear verbatim quote and the Cora date (§1 rows 5 and 14), the §3 voice notes on `follow-up.txt` and X-03, and everything in §6 "Missing on day 1", which is Kenneth's (the pool, the opener log, the TEST.md columns, the hosted principles link, the LinkedIn headline, the postal address, the X decision). `marketing/README.md` lists them as open.
