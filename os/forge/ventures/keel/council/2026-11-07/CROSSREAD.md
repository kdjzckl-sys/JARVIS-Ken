# Cross-read, round 2 (Keel PITCH v2, 2026-11-07)

Seven round-1 positions, anonymized A-G in a shuffled order. Seat and founder names are replaced with [lens].
Mode --full: round 2 runs whatever the split. You may change your vote ONLY by citing evidence you did not have in
round 1 (a line in FACTS.md, PITCH.md, USE-CASES.md, the snapshot, or a URL). Agreement with other positions is not evidence.
A flip with an empty new_evidence is void, and your round-1 vote stands.

## Position A

**Vote:** PASS (HIGH)

**Restatement:** Keel is a phone-first app at $20-50 per user per month in which a founder or executive talks one or more assistants into existence by voice (Pipeline, Calendar, Investors), each with a one-page editable charter; they track and remember inside his own accounts on their own, and anything addressed to another person waits as a draft for one tap.

**Evidence:**
- PITCH.md: 'What changed since the KILL ... the product changed. There is no new customer fact.' The pitch has a Revenue line and no channel or acquisition line.
- FACTS.md §7: 'Founder test 0/10. The TEST.md log has 10 blank rows and a blank score.'
- FACTS.md §7 Channel record: Auctus calls 53 connects, 0 booked; cold email 0/66; LinkedIn-opened conversations 89/213 (S&T, not founders); WARRANT/MUSTER founder launch 0 rows.
- prototype: every draft is signed 'Rae', and Approve 'opens it in your mail app to send', so no recipient ever sees Keel. The page has no share, invite, referral or charter export. 'Adding a fourth isn't part of this prototype.'
- FACTS.md A2: Calendly reminders go out 'automatically before meetings'; Howie 'sends invites and follow-ups itself' (competitors touch the counterparty, Keel doesn't).
- FACTS.md §4: Fyxer realizes about $7.9/user/mo against $30-50 list; Cora's inference is under $5/user/mo; speech-to-text cost per user is unpriced.
- FACTS.md §7: JARVIS costs about $1,970/mo for one user, the only measured serving cost; v1.3 is 'Nothing deployed or pushed'.
- FACTS.md §1: Claude Duet takes setup 'through text or voice', has 6,000+ connectors and is included in Pro, Max and Ultra; Town raised a $108M Series B at $1B.
- FACTS.md §3: Google Testing mode allows 'up to 100 test users' with refresh tokens expiring 'in 7 days'; restricted scopes need verification plus a yearly third-party assessment; Slack non-Marketplace apps are limited to 1 request/min and 15 objects.
- FACTS.md §7: hours for Keel UNKNOWN; Auctus 0 qualified calls/wk against 15 (13th consecutive miss); Alt. Ego HALTED Day 99, 0 reach.

**Falsifier:** One repeatable channel that puts Keel in front of founders at a measured cost: at least 10 named founders with no human EA, not friends of the project, booked into walkthroughs within 14 days at an hour or less of Kenneth's time each, with at least 3 of them asking to run it on their own inbox or offering $20+/mo. Or a designed spread loop (for example, a published charter another founder clones) that produces measured sign-ups.

**Kill condition:** By 2026-11-28 (the registry kill check), fewer than 3 of 10 named non-friend founders with no EA ask to run it on their own inbox or offer $20+/mo; or fewer than 10 founder walkthroughs could be booked at all by 2026-11-24, which means there is no first channel to scale.

**Cheapest test:** 14 days (2026-11-08 to 2026-11-21), a budget of 10 hours of Kenneth's time and $0. Run the one channel with a nonzero record (LinkedIn-opened conversations, 89/213 on S&T) at 40 named founders with no human EA who are not friends of the project, offering a 15-minute walkthrough of PROTOTYPE-SNAPSHOT.html. Log hours spent and every outcome in TEST.md. Pass: 10 or more walkthroughs booked (an hour or less of Kenneth's time per qualified conversation) and 3 or more of them ask to run it on their own inbox or offer $20+/mo. Fewer than 5 booked means there is no first channel.

## Position B

**Vote:** PASS (MEDIUM)

**Restatement:** A phone-first app where a founder or exec talks an assistant into existence for one job (e.g. Pipeline for sales follow-ups), Keel writes its charter as one editable page, he can add one assistant per job, and each tracks and remembers on its own while drafting anything to another person for a one-tap approve, at $20-50/user/month.

**Evidence:**
- PITCH.md line 10: 'have like multiple assistants if you want to, each taking care of different tasks'; USE-CASES.md lines 22-31: ten assistant types needing CRM, Stripe, Slack, ATS and bank connectors; neither file names a v1 scope
- PITCH.md line 29: v1.3 has 'no voice, no charters, no lead memory, a single assistant', so the ask is a new build of all of v2
- prototype (PROTOTYPE-SNAPSHOT.html): Rae Calder's scripted setup is dictated in the charter's own section order; typed input is 'sorted by keyword ... not understood'; the clearest moment is 'Make it five days of quiet' adding Owen Achebe to the queue
- prototype: the setup's most valuable output, 'Read 30 days of your sent mail. Logged 23 leads and 2 things to remember.', needs no voice
- prototype: roster shows Calendar and Investors as 'Suggested next' and 'Adding a fourth isn't part of this prototype': the stage is focused, the pitch is not
- FACTS.md §1 line 11 and https://claude.com/product/claude-duet: 'through text or voice with no prompts or setup'; 'asks you before sensitive operations like sending messages or paying'
- FACTS.md §1 lines 17-18: Fyxer 'learns from your corrections'; Town 'Learns how you work'
- FACTS.md §2 lines 36-47: Chrome Web Speech sends audio to a web service; Safari uses Siri's engine; Anthropic's API takes no audio; repo promise 'user mail never leaves Anthropic'
- FACTS.md line 187: no founder reaction to either prototype; line 128: founder test 0/10 with a blank log
- 2026-10-29 VERDICT.md line 28: jobs passed because the pitch dropped the vertical; v2 is more horizontal, not less

**Falsifier:** Kenneth writes a one-assistant v1 (Pipeline only) with an explicit list of what it refuses to do, AND unguided founders who do their own cold outreach, setting it up in their own unscripted words, accept the resulting charter with two or fewer edits and prefer the version with the spoken setup over the same queue built from sent mail with defaults. That would show the setup is the moment, not a cost.

**Kill condition:** By 2026-11-28 (the ratified registry kill check): fewer than 3 of 10 named founders with no human EA, not friends of the project, each walked through the snapshot, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo.

**Cheapest test:** 14 days, $0: 5 founders who do their own cold outreach (not friends of the project) use the snapshot unguided, but each speaks or types their own setup instead of pressing play on Rae's script, with Kenneth writing their charter by hand (Wizard of Oz). Then show each the same 'Pipeline is running' queue with no setup, built from sent mail and defaults. Pass: at least 4 of 5 reach the queue without help, at least 3 of 5 prefer the spoken-setup version, and at least 2 ask to show it to someone. Fewer than 3 of 5 preferring the setup confirms this PASS.

## Position C

**Vote:** PASS (HIGH)

**Restatement:** Keel is a phone-first app where a founder or executive talks one or more named assistants (Pipeline first) into existence by voice; Keel writes each one's charter as an editable page, and each assistant tracks and remembers inside the founder's own accounts while drafting anything to another person for a one-tap send, at $20-50/user/mo.

**Evidence:**
- PITCH.md L31: 'Why now. UNKNOWN.'; L20: 'What they do today. UNKNOWN.'; L35: whether JARVIS transfers to other founders is 'UNKNOWN'. No secret is stated
- PITCH.md L18 and USE-CASES.md L22-31: the buyer is 'founders and executives' across ten assistant types, a horizontal market rather than a small one to own
- FACTS.md L74: the only size is 100,000-200,000 founders without an EA, marked UNSOURCED
- FACTS.md A1 L227 and https://claude.com/product/claude-duet (read 2026-11-07): Duet takes 'text or voice' and 'asks you before sensitive operations like sending messages or paying', the same boundary as USE-CASES.md L11-14, from Keel's own model supplier (FACTS.md L47)
- FACTS.md L234, L239: HubSpot sequences auto-send and unenroll on reply or booking; Pipedrive's 'Send automatically' toggle off makes each step a draft, so drafts-only Pipeline equals an existing toggle
- FACTS.md L224-226, L228: custom GPTs, Gems and Claude Projects already hold several named assistants with instructions; Lindy already sets up a job by conversation
- FACTS.md L55, L70: Google's annual assessment for restricted Gmail scopes and Slack's 1 request/min cap on non-Marketplace apps tax a third party and not the platform owners
- prototype (PROTOTYPE-SNAPSHOT.html L1162-1170, L1189): turning setup into a charter is a keyword regex that 'doesn't read for meaning'; the one step FACTS.md L28 found unshipped is the step the prototype fakes
- prototype (PROTOTYPE-SNAPSHOT.html L615): Pipeline 'Read 30 days of your sent mail. Logged 23 leads' in one step, so lead memory is rebuildable by any rival with the same scope, which means no switching-cost moat
- FACTS.md L128-129: founder test 0/10, kill check 2026-11-28; PITCH.md L7: 'There is no new customer fact.'

**Falsifier:** Two things would flip this to INVEST together, and either alone moves it to MEDIUM. First, a named starting market of no more than about 50 identifiable buyers, of whom at least 5 say in their own words on a call that the sequencers and assistant platforms get something wrong that a spoken charter plus drafts-only fixes. Second, a mechanism that compounds and that a rival holding the same Gmail scope could not copy, such as data that crosses users, a network effect, or a distribution lock.

**Kill condition:** By 2026-11-28 (the registry kill check), fewer than 3 of 10 named founders with no EA, not friends of the project, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo. Or no call produces a founder who names, unprompted, a failure of the incumbents (HubSpot/Pipedrive/Apollo sequences, Duet, Lindy, Gmail plus ChatGPT) that the charter-plus-drafts model fixes.

**Cheapest test:** By 2026-11-21, name 20 founders who do their own cold outreach and have no EA or SDR, none of them friends of the project. On each call, first ask open questions about what they have tried for follow-ups and why it stopped, before showing anything, then walk them through PROTOTYPE-SNAPSHOT.html. Pass: at least 5 of 20 say in their own words that a sequencer or AI assistant failed them for a reason the spoken charter plus drafts-only fixes, and at least 3 of those 5 ask to run Pipeline on their own inbox or offer $20+/mo. Fewer than 5 means the premise isn't a secret, because the incumbents already serve these founders.

## Position D

**Vote:** PASS (HIGH)

**Restatement:** Keel is a phone-first app for founders and executives with no human EA: he talks each assistant (Pipeline, Calendar, Investors) into existence, Keel writes it a one-page editable charter, and the assistant tracks leads and holds time inside his own accounts on its own while drafting anything to another person for a one-tap send, at $20-50/user/mo.

**Evidence:**
- PITCH.md: 'There is no new customer fact.' and 'Revenue. $20-50 per user per month (Kenneth, 10-29)' with no cost line under it
- PITCH.md 'What exists': v1.3 has 'no voice, no charters, no lead memory, a single assistant, and no connectors beyond Google', so v2 adds five requirements and deletes none
- FACTS.md §1 / A1: Claude Duet takes 'text or voice', has 6,000+ connectors, waits for approval before it sends, included in Pro/Max/Ultra (W1); Pro is $20/mo (N3)
- FACTS.md §2: 'Anthropic models (Class A: user mail never leaves Anthropic)' (R17), so Keel's inference floor is its competitor's retail API price
- FACTS.md §4: Fyxer realizes about $7.9/user/mo against $30-50 list; Cora's inference cost fell to under $5 per user/mo
- FACTS.md §3: gmail.readonly is Restricted; CASA assessment repeated every 12 months, reported $540 to $15,000-75,000/yr; Testing mode capped at 100 users with 7-day refresh tokens
- FACTS.md §3: Slack apps outside the Marketplace limited to 1 request per minute and 15 objects on conversations.history
- FACTS.md A2: Pipedrive sequence steps have a 'Send automatically' toggle (off = draft), $14-79/seat; HubSpot Sequences auto-send on Professional, $90/seat
- FACTS.md A3: calendar holds need calendar.events, which v1.3 does not hold; events.insert warns 'some emails might still be sent'; labelling needs gmail.modify (Restricted)
- FACTS.md §7: JARVIS costs about $1,970/mo for one user; v1.3 'Nothing deployed or pushed'; founder test 0/10; compass does not name Keel
- USE-CASES.md: the Customers, Money and Hiring assistants need Slack, Stripe, bank/accounting and ATS reads, none owned by a Kenneth line
- prototype: roster shows one built assistant; Calendar and Investors are 'Suggested next' and 'Adding a fourth isn't part of this prototype'
- prototype: HubSpot line reads 'Not connected... Until then, Pipeline keeps its own list of leads from your mail', so the connector is deletable
- prototype: Approve 'opens it in your mail app to send'; the recurring unit is one drafted follow-up to a lead quiet N days
- https://costbench.com/stats/ai-transcription-apis-pricing-2026/ (search summary, secondary): speech-to-text about $0.003-0.017/min, so a 2:20 voice setup costs about one to four cents

**Falsifier:** A measured variable cost at or under $10/user/mo on 3 or more non-Kenneth inboxes, together with at least 2 of those 3 founders paying $20+/mo while knowing a $20 Claude plan or Lindy does a similar job. That would prove the price holds above the bundle on a cost Keel controls. Or a source showing a Keel cost component that runs below Anthropic's API price while staying inside Class A.

**Kill condition:** By 2026-11-28 (the ratified kill check): fewer than 3 of 10 named no-EA founders ask to keep using it, ask to run it on their own inbox, or offer $20+/mo; or no per-user cost has been measured on any non-Kenneth inbox; or the measured variable cost is above $10/user/mo.

**Cheapest test:** 14 days, 2026-11-08 to 2026-11-22: run v1.3 as already built (gmail.readonly, drafts only) in Google Testing mode on 3 non-Kenneth founders' inboxes, with one quiet-lead rule each founder writes by phone keyboard dictation. Build no Keel voice, no roster and no new connectors. Log tokens per user per day and Kenneth's hands-on hours per user. Pass: median variable cost at or under $10/user/mo extrapolated, at most 1 hour per user per week of Kenneth's time, AND at least 2 of 3 founders commit in writing to $20+/mo after being told Claude Pro/Duet and Lindy are the alternatives. Missing any one of the three means the price-over-cost gap isn't there.

## Position E

**Vote:** PASS (HIGH)

**Restatement:** Keel is a phone-first app where a founder or executive with no human EA talks one or more job-specific assistants (Pipeline, Calendar, Investors and so on) into existence by voice, edits each one's one-page charter, and lets them track, remember and hold time inside his own accounts on their own while anything written to another person waits as a draft for his tap, at $20-50 per user per month.

**Evidence:**
- PITCH.md: 'What changed since the KILL: the product changed. There is no new customer fact.'
- PITCH.md: 'What they do today. UNKNOWN. No founder conversation is logged.' Who has it: 'founders and AI executives', a category with no named person
- FACTS.md §7: founder test 0/10; the TEST.md log has 10 blank rows and a blank score (R8); registry target moved to 10 calls by 11-24
- FACTS.md §7 channel record: cold email 0/66, Auctus calls 53 connects 0 booked, WARRANT/MUSTER founder launch 0 rows; LinkedIn-opened 89/213 were S&T, not founders
- FACTS.md §7: JARVIS, 1 of 43 daily notes had human writing, about $1,970/mo for one user
- FACTS.md A1: Claude Duet takes setup 'through text or voice', has 6,000+ connectors, waits for approval before it sends, and is included in Pro, Max and Ultra
- FACTS.md A2: HubSpot sequences auto-send and unenroll on reply; Apollo automatic email steps; Pipedrive 'Send automatically' toggle
- FACTS.md §1: Town $108M Series B at $1B on 2026-10-19
- USE-CASES.md: ten assistant types (Pipeline, Calendar, Investors, Inbox, Customers, Money, Hiring, Meetings, Relationships, Admin); 'no founder has validated any of it'
- prototype: invented founder Rae Calder talks a Pipeline charter into existence at 8x; a voice change moves the quiet-lead line from 7 to 5 days and adds drafts; 'Approve opens it in your mail app to send'; Calendar and Investors sit on the roster as 'Suggested next'
- https://github.com/mimurchison/claude-chief-of-staff: 487 stars, 96 forks; a free, hand-configured Claude Code chief of staff (CLAUDE.md, goals.yaml, Gmail and Calendar MCP)
- https://build-your-agent-sf.vercel.app/: a founder's March 2026 walkthrough of hand-building his own personal agent

**Falsifier:** 3 or more of 10 named founders with no human EA, not friends of the project, shown the voice prototype, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo; or 3 or more of 10 executives who hand-built their own Claude Code chief of staff say they would replace it with Keel.

**Kill condition:** By 2026-11-28 (the registry kill check), fewer than 3 of 10 named founders with no human EA, not friends of the project, each shown the prototype, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo. Earlier tripwire: fewer than 5 of the 10 calls booked by 2026-11-21 means Kenneth cannot reach the user, which is the same death.

**Cheapest test:** By 2026-11-21, hand-deliver the voice prototype on live calls to 10 named founders who do their own outbound and have no EA, drawn from two named pools: executives publicly hand-building Claude Code chiefs of staff, and founders reached through the LinkedIn connect path that opened 89 of 213 S&T conversations. Ask first what they use for follow-ups today, then have each one talk his own Pipeline charter. Pass: 3 or more of 10 ask to keep using it, ask to run it on their own inbox, or offer $20+/mo. Kill signal inside the test: 5 or more of 10 name a sequencer or a DIY setup they are content with.

## Position F

**Vote:** PASS (HIGH)

**Restatement:** Keel is a phone-first assistant app for founders and executives: the founder talks one or more job-specific assistants into existence by voice (Pipeline first: lead memory, quiet-lead flags, calendar holds, call briefs), each gets a one-page charter he can edit, and each acts alone inside his own accounts while drafting anything addressed to another person for a one-tap send, at $20-50 per user per month.

**Evidence:**
- PITCH.md line 7: 'the product changed. There is no new customer fact.'
- PITCH.md line 20: 'What they do today. UNKNOWN. No founder conversation is logged.'
- FACTS.md section 4, line 74: 100,000-200,000 founders without an EA (UNSOURCED) x $240-600/yr = $24M-120M/yr at 100% penetration
- FACTS.md section 4, line 78: 'No primary count of the pitched buyer exists (UNSOURCED).'
- FACTS.md section 7, line 128: founder test 0/10, TEST.md has 10 blank rows and a blank score
- FACTS.md section 1, lines 11 and 25: Claude Duet takes instructions by 'text or voice', has 6,000+ connectors and is included in Pro/Max/Ultra; it is the only product checked that names voice as a way to instruct the assistant
- FACTS.md A2, lines 234-239: HubSpot sequences 'Automatically send an email' (Pro $90/seat), Apollo has automatic email steps, Pipedrive has a 'Send automatically' toggle
- FACTS.md section 4, line 76: Fyxer realizes about $7.9/user/mo against $30-50 list
- FACTS.md section 1, line 30: 'Right now I just use Gmail and copy paste into ChatGPT'
- FACTS.md section 1, line 18: Town, $55M Series A from a16z, then a $108M Series B at $1B on 2026-10-19
- prototype (PROTOTYPE-SNAPSHOT.html): Pipeline's activity strip says 'Logged 23 leads from 30 days of your sent mail'; 6 drafts each 'opens in your mail app only if you approve it'; HubSpot shows 'Not connected'; Calendar and Investors are only 'Suggested next'; 'Adding a fourth isn't part of this prototype'
- https://www.sec.gov/Archives/edgar/data/0001404655/000119312526447363/hubs-20260930.htm (search summary: HubSpot 311,704 customers at 2026-09-30, average subscription revenue per customer $12,038)
- https://www.gunder.com/en/news-insights/client-news/town-raises-dollar108-million-series-b-at-a-dollar1-billion-valuation (search result: Town $108M Series B at a $1B valuation)

**Falsifier:** By 2026-11-24, at least 3 of 10 named founders with no human EA who do their own sales (not friends of the project), shown PROTOTYPE-SNAPSHOT.html, ask to run Pipeline on their own Gmail or commit $20+/mo; or a page priced at $29/mo converts at least 5% of 200+ targeted founder visitors to an email signup. Either one is market pull toward Keel, which this vote says doesn't exist.

**Kill condition:** By 2026-11-28 (the registry kill check), fewer than 3 of 10 named founders or solo execs with no human EA (not friends of the project), shown the v2 prototype, ask to keep using it, ask to run it on their own inbox, or offer $20+/mo. Also dead if 6 or more of those 10 say they already get follow-ups from a tool they pay for (HubSpot, Apollo, Pipedrive) or an assistant inside a plan they already pay for (Duet, ChatGPT, Gemini), and wouldn't add $20+/mo for Keel.

**Cheapest test:** Over 14 days, Kenneth (not this seat) makes a priced pilot offer to 20 named founders who run their own outbound and aren't friends of the project. He shows the snapshot, offers Pipeline on their own Gmail at $29/mo with the first month paid up front and refundable, and logs what each one pays today for follow-ups and what they use. Pass: 3 or more of 20 pay or hand over a card. Kill: 0 or 1 of 20.

## Position G

**Vote:** PASS (HIGH)

**Restatement:** Keel is a phone-first app where a founder or executive with no human EA talks one or more assistants (e.g. Pipeline for lead follow-up) into existence by voice; Keel writes each an editable one-page charter, and each assistant tracks, remembers and holds time on its own while drafting anything addressed to another person for a one-tap send, at $20-50/user/mo.

**Evidence:**
- PITCH.md line 7: 'the product changed. There is no new customer fact.'
- PITCH.md line 20: 'What they do today. UNKNOWN. No founder conversation is logged.'
- USE-CASES.md line 3: 'no founder has validated any of it'
- FACTS.md §7: 'Founder test 0/10. The TEST.md log has 10 blank rows and a blank score'; ultron: 'A hosted build is not demand.'
- FACTS.md A1: Claude Duet sets up 'through text or voice' and waits for approval before it 'sends a message, makes a payment, signs a document, or deletes anything'; included in Pro/Max/Ultra (US waitlist)
- FACTS.md A1: Lindy 'Describe what you need in a conversation'; 'Anything with outside impact waits for your OK'
- FACTS.md A2: Pipedrive sequence steps have a 'Send automatically' toggle and are drafts with it off; Apollo has 'Manual email' steps; a HubSpot manual email task 'will not be sent automatically'
- FACTS.md §1 summary: no product found turning a spoken setup monologue into rules the user can read and edit (the one unclaimed element, an interface, not a validated benefit)
- FACTS.md §2: Anthropic's API takes no audio; Chrome's default Web Speech sends audio to a web service
- prototype: PROTOTYPE-SNAPSHOT.html shows the only founder as invented ('Rae Calder, an invented founder'); the HubSpot chip says Pipeline keeps its own lead list only 'until' HubSpot is connected; the roster suggests Calendar and Investors but adding a fourth 'isn't part of this prototype'

**Falsifier:** At least 4 of 10 named founders who do their own outbound and have no EA (not friends of the project), shown a one-page PR/FAQ plus the snapshot, say unprompted that they would pay $20+/mo or switch, and name what they would stop using (their sequencer, Duet, a VA, or a manual habit). Or any non-friend founder pre-orders or asks to run it on their own inbox. Either would flip this vote, especially if they name the readable charter as the reason to switch.

**Kill condition:** By 2026-11-28 (the ratified kill check), fewer than 3 of 10 named founders with no EA (not friends), shown the snapshot and a one-page PR/FAQ, ask to run it on their own inbox or offer $20+/mo. If so, the idea is dead, and a further re-pitch that changes only the product, with still no customer fact, should be refused under COUNCIL.md §7 rule 6.

**Cheapest test:** By 2026-11-21, Kenneth walks 10 named founders who do their own cold outreach and have no human EA (not friends of the project) through a one-page PR/FAQ plus PROTOTYPE-SNAPSHOT.html, at $0. The FAQ must answer 'why not my sequencer' and 'why not Claude Duet'. Pass: at least 4 of 10 say unprompted that they would pay $20+/mo or switch, and name what they would stop using. Kill: 1 or fewer.
