# Instagram competitors vs Auctus: board verdict (TORQUE, 2026-11-08)

**STATUS: STAGED, not ratified.** Nothing in this file posts, sends, dials, quotes or dispatches. Every action below is Kenneth's, by hand. Kenneth decides.

> **TORQUE check, 2026-11-08 (read this before the moves).** I checked the board's first-party claims against the files. Confirmed: the log.csv count (528 rows 10-07..11-08: 355 drafted, 102 routed, 24 LinkedIn invites, 7 sent, 3 failed, 0 `call`); the Stanton post-trial fee is blank (`stanton-trial-scope-2026-11-05.md` line 45, "$3,000-$10,000/month" discussed verbally); free-call slots for Fri 11-13 (10/10) and Sat 11-14 (13/13) are all open, so 0 bookings are on the calendar (Calendly public API). Three corrections:
> 1. **Unresolved #8 and BR-1's two prerequisites are already settled.** `physical_address` has been set in `bin/outbound/gate.config.json` since 2026-10-19 (Kenneth's residential address, by his choice; a PO box is recommended). The 10-20 sends weren't autonomous: Kenneth started `auctus_autosend.py run --live` himself, and `auto-send cdp` is just the transport tag. The JARVIS memory line "never run" is stale (TORQUE memory 2026-10-20, 2026-10-27).
> 2. **BR-1's real blocker is one the board never saw: `bin/outbound/KILLSWITCH`, written 2026-10-27.** 5 of the 7 delivered-looking sends from 10-20 hard-bounced (71%; the kill condition is 3%). The cause is that a gate "verified" email meant MX plus a dyno pass, with no mailbox evidence. The drafted queue sits on the same address set. **Hand-sending ~150 drafted emails from it would likely burn the domain.** Run BR-1 on LinkedIn (by hand) and the phone. Email waits until the queued addresses are re-verified at the mailbox level (a verifier API is Class A egress, so Ultron vets the vendor first). Removing the killswitch is Kenneth's call (`os/auctus/2026-10-27-bounce-kill.md`).
> 3. **"0 calls" means 0 *logged* calls.** Dial logging has been the measurement gap since 10-17 (1 call event in 1,429 rows then). Separately, the first-three price is said on calls as "$1,250 instead of $2,499" (TORQUE memory 2026-10-18), not $1,249.50.

Inputs: three IG research streams (landscape 28 findings, content 29, model 21; logged-out WebFetch reads on 2026-11-08), four seats (skeptic, business_model, brand_marketing, product), three directed streams (two on buyer lead spend, one on IG buyer behavior). The chair re-read one first-party source: `areas/auctus/lambo/log.csv`, 2026-10-07 to 2026-11-08. Other first-party figures (lambo board.md, deals.json) are as the seats and directed streams cited them.

Survival rule: a move survives only if the skeptic's challenges against its evidence were answered by the directed research. **Upheld** = the directed research answered the challenge in the challenger's favor, so the move as proposed dies. **Unanswered** = no directed stream addressed it, so the move is unproven and the challenge is quoted under Protected dissent.

---

## What the board could NOT resolve

1. **Whether the free-call front door has produced anything since 10-07, and whether any buyer has ever heard $2,499.** This was the skeptic's research gap, and no directed stream read Calendly or call dispositions. Chair re-count of log.csv (2026-10-07 to 2026-11-08, 528 rows): 355 `drafted`, 102 `routed`, 7 `email-sent` + 3 `email-send-failed` (all on 10-20), 24 `linkedin-invite-sent`, **0 `call` events, 0 new meetings**. Every stage change into `meeting` since 10-07 is BHS Hoboken or EFK being flipped by /pipeline board edits (lost->meeting 10-19, ->lost 10-22, ->meeting 11-06, BHS ->proposal 11-06). There is zero buyer data on price, offer or objection. Every pricing move below is blind until the next calls are coded (BM-2).
2. **What NJ/NY brokerages with 1-15 agents actually spend on leads, and whether the agents or the office pays.** Only national, agent-level proxies exist (NAR 2025 REALTORS Technology Survey, primary PDF, n=1,241). deals.json has no lead-spend data for Stanton, Woodhold or the lender (directed stream 1, read 2026-11-08). Working answer (inference, unverified): for most of this segment an Auctus offer asks for new money. It replaces a budgeted line only where the firm already pays a human ISA (about $1,600-8,000/mo, vendor claims) or a managed lead package (about $300-1,900/mo before ad spend).
3. **Whether Instagram matters to this buyer at all, even as the place they look Auctus up.** Saves, DMs, link clicks and following lists are private or don't render logged out. The 4 NJ/NY broker-owner accounts sampled (n=4, not random) use IG to sell: listings, SOLD posts, agent recruiting. None of them tags a vendor. Only the call question can settle this: "Where do you look when you vet a vendor? Did you look us up?"
4. **Whether the commercial lender is a deal.** There's no name, no decision-maker and no deposit, and the figure is the client's own. Kenneth logged that it "can't be delivered on current hardware" (os/auctus/2026-11-01-hot-pipeline.md). The chair confirmed it is double-counted in log.csv (`[UNNAMED] Commercial Capital Lender` intake on 11-02, `Unnamed Commercial Lending Client` sourced on 11-07). Cost per verified lead has never been measured, there's no legal entity, and TCPA exposure hasn't been checked. The directed research settled only the price. $0.70-1.00 a lead is 2-4x raw list pricing (about $0.25/record at 50K) and below the roughly $1.40 effective cost per usable contact (vendor sources). It holds only for verified, contactable records.
5. **What legal form a performance fee can take.** N.J.S.A. 45:15-3 / 45:15-3.1 and P.L. 2018 c.71 may bar an unlicensed party from taking a share of a commission (directed stream 3, from search summaries; unverified, not legal advice). No per-closing or rev-share price goes to an NJ brokerage until counsel clears it. Entity formation is still open (TORQUE memory 2026-11-01).
6. **Leads-first or Diagnostic-first as the front door.** The only demand with a price on it is for leads. The ratified front door (2026-10-07) is the free call, then the $2,499 Diagnostic. That fork is Kenneth's call, not a seat's. If BM-1 and BM-3 point to leads, it goes to `/decide` (or `/board`), and to `/compass refresh` if it shifts the Auctus bet.
7. **Founder on camera.** The reach evidence offered for it is confounded (see Protected dissent). Nothing in the set shows a face converting an SMB owner. Only a buyer test can settle it, and breaking the faceless rule is Kenneth's call (TORQUE memory 2026-10-21).
8. **Outbound compliance.** log.csv tags all 10 sends on 10-20 `auto-send cdp` (chair confirmed: 7 sent, 3 failed). JARVIS memory says Auctus email auto-send was ratified on 09-28, blocked on physical_address, and never run. One of those records is wrong. Separately, CAN-SPAM requires a postal address on hand-sent commercial email too, and none is in place. No outbound move below runs until both are cleared.
9. **Factual conflicts left open:**
   - Sean Purvis's $295 /map page: one source, read once, launch date unknown, no evidence anyone has bought it.
   - Sean's newest post: Oct 16 per the 11-03 brief, against Nov 3 and Oct 6 on today's grid.
   - AttentionOS founders: the 10-19 spotter brief already listed Jake Davids and Colton Dean alongside Sean, so the landscape stream's "contradiction" isn't new.
   - Demarly ownership: no page names Sean as founder.
   - Keyword-DM prevalence: the content stream read captions and found it on 9 of 10 accounts; the model stream couldn't render captions. The content stream wins, but it doesn't matter because Auctus can't automate it.
   - Ravi Abuvala's Trustpilot: his site shows 4.8 from 120+ reviews; Trustpilot's own pages show 187-188 reviews and one snippet shows 4.4.

---

## The verdict in one paragraph

The IG research answered a question Auctus isn't stuck on. Since 10-07 the scoreboard shows 355 drafted, 31 sent, 0 calls and 0 new meetings, and the only demand with a number on it is for leads. So the board ranks four moves:
1. Put a written per-seat price on the realtor lead feed before lead 11 ships.
2. Once the address and auto-send questions are cleared, send what's already drafted, by hand.
3. Hold $2,499 and code every call outcome, so the next pricing argument runs on buyer data.
4. Make the IG profile pass a ten-second look-up, and stop there.

The $295 entry tier, the revenue floor, the keyword carousels and the IG lead magnet don't survive.

---

## Moves

Moves are ranked within each area, and all dates are 2026. Every send, quote, post and dial is Kenneth's, by hand. Nothing auto-sends or auto-posts, and there are no automated IG or LinkedIn actions.

### (1) Business model

**BM-1. Price the realtor lead feed in writing, per agent seat, deposit-backed, before lead 11 ships. SURVIVES.**
*Proposed by skeptic, business_model and product (merged).*
- **Move.** Fill the blank post-trial fee in `areas/auctus/lambo/stanton-trial-scope-2026-11-05.md` with one number. Quote it either per agent seat per month (directed-research bracket: $300-500 per agent per month) or as one fixed 30-day pilot total, 50% up front. Two forms are out:
  - a flat $3-10K/month broker retainer;
  - a per-closing or commission-share fee, until NJ counsel clears it (unresolved #5).

  Sign anything in Kenneth's name only after he decides the entity question. Woodhold (BHS Hoboken) gets the built proposal only if Kenneth reverses the 10-22 deprioritization.
- **Evidence.**
  - lambo board.md and deals.json (2026-11-07/08): Stanton's 08-24 "$3,000" verbal close never paid. The trial fee was floated as "$3k/mo, then 5-10k monthly" for Stanton plus 2 realtors, unsigned. No Diagnostic proposal exists anywhere on the board.
  - NAR 2025 REALTORS Technology Survey (primary PDF, read 2026-11-08), agent lead-gen spend per month: 24% under $50, 27% $50-250, 15% $251-500, 19% over $500. Agents carry the budget.
  - A 10-agent independent keeps about $16-19K/month in company dollar and about $4K/month net (NAR 2018 / RealTrends 2018, estimated). A flat $3-10K retainer would be 16-60% of company dollar.
  - Portals charge $0 upfront and 15-40% at close: Zillow Preferred, Realtor.com, StreetEasy (third-party sources, read 2026-11-08).
  - Buyer-facing peers get paid on leads and calls. Lobo Brothers (lvl-ai-automations.vercel.app, 2026-11-08) proves itself with cost per lead from a lead-gen product. Ravi Abuvala (scalingwithsystems.com, 2026-11-08) sells 15+ qualified calls at a $12,500 minimum.
- **Challenge status.** The skeptic's only point against the realtor-trial evidence was "unsigned, unpaid, mostly unnamed. This is intent, not revenue," and the falsifier tests exactly that. Directed stream 1's company-dollar arithmetic kills the flat-retainer form.
- **Falsifier.** By 11-22 no trial realtor pays a deposit or signs a scope with a number in it. That means the demand only exists while the leads are free: drop lead supply as the model and stay Diagnostic-led.
- **14-day test.**
  - 11-09 to 11-12: Kenneth sets the number and writes a one-page quote.
  - At lead-10 delivery: hand it over and ask the four spend questions word for word: "What do you pay each month for leads, and to whom? Who pays it, you or your agents? Do you pay anyone to call or text leads back? Do you give up a referral fee at closing on any of them?" Log the answers in a new `lead_spend` field in deals.json.
  - Follow-up calls Fri/Sat 11-13/14 and 11-20/21.
  - Pass: at least 1 deposit or signed scope with a number by 11-22. Metric: deposits per quote sent.

**BM-2. Hold $2,499, kill the $295-495 IG-page entry test, and code every call outcome. SURVIVES.**
*Proposed by business_model. Skeptic, brand_marketing and product all challenged the $295 test.*
- **Move.**
  - Keep the $2,499 list price and the $1,249.50 first-three price. The Diagnostic is already credited toward the Build (spotter 2026-09-12, site read), so say so on every call.
  - Over the next four Fri/Sat sessions: work the 22 overdue next-touches and the 5 proposal rows, and log the outcome of the 09-02 meeting with Randy Morales (EFK).
  - Give every outcome one code: no answer / not now / price / wants leads / wants ops / no fit.
  - Add the four BM-1 spend questions and "Did you look us up? Where?" to the call script.
  - Test any sub-$500 step on calls, never on the IG page, and only if "price" shows up as a reason.
  - Optional anchor line, only if Kenneth approves it, with the assumption said out loud: "about one month of an outsourced ISA" (MyOutDesk $1,988/mo, vendor claim) or "less than one portal referral fee on a $500K sale" (about $4,400 at 35%, illustrative). Never on the website or IG.
- **Evidence.**
  - info.sureflowautomation.com/map and /agency (read 2026-11-08): the $295 map is a paid gate in the slot where Auctus offers a free 20-minute call. Qualified applicants ("at least $5k/month", "ready to invest from $2.5k") still get the map free. The rung that actually compares to the Diagnostic is Sean's $2,500-5,000 single-agent build.
  - Ylopo's $295 is a third-party, platform-only figure that leaves out ad spend (directed stream 3).
  - lambo board 2026-11-07: 250 contacted, 5 proposal, 22 overdue (oldest 66-71 days), and no price objection recorded anywhere.
- **Challenge status.** Both skeptic challenges were upheld by directed streams 1-3: the major one ("compares different units, and it rests on one source") and the fatal one (a test on an IG page with 25 followers "cannot be falsified"). The original move dies; this replacement stands.
- **Falsifier.** Once the 27 open leads are worked, at least 2 prospects decline citing the $2,499 price, credit included. Then price is the binding constraint, and a sub-$500 step gets tested on calls. If "price" never appears, the $295 question is closed.
- **14-day test.** Sessions on Fri 11-13, Sat 11-14, Fri 11-20 and Sat 11-21. Pass: all 27 coded by 11-21. Read on 11-22 and apply the rule above.

**BM-3. Split the brokerage dial opener: leads-first sample vs diagnostic-first. SURVIVES.**
*Proposed by business_model.*
- **Move.** On cold dials to independent brokerages with 1-15 agents:
  - Arm A opens with the current free-call / Diagnostic ask.
  - Arm B opens with a capped sample of 3-5 verified leads in the broker's market, and offers the instant-follow-up build as the second purchase.

  Keep the sample cap hard, because Stanton's free close never paid. Don't sell "AI follow-up" as the product: Follow Up Boss already includes AI at $0 (followupboss.com/pricing, 2026-11-08). What sells is leads worked and appointments set.
- **Evidence.**
  - Reprise AI (reprisesai.com, 2026-11-08) leads its proof with a property manager whose lead response went from 3-4 hours to 18 seconds.
  - Lobo sells AI employees that "answer inquiries, qualify leads, book appointments", with cost-per-lead proof (2026-11-08).
  - Woodhold and Stanton both asked for leads (lambo board 2026-11-07).
  - NAR 2026 REALTORS Technology Report (nar.realtor, 2026-10-20): 48% of agents plan to add AI lead generation and follow-up within 12 months.
- **Challenge status.** The skeptic raised nothing against this evidence.
- **Falsifier.** Over about 150 dials split evenly, B books no more calls or written sample requests than A (baseline 0.4-0.8%). It also fails if people take the sample but nobody accepts a price at follow-up.
- **14-day test.** Fri/Sat 11-13/14 and 11-20/21: about 75 dials per arm from `areas/auctus/lambo/cold-call-queue.csv`, with the arm logged on each dial. Pass for B: at least 3 booked calls or written sample requests out of 75. That happens by chance only about 2% of the time at a 0.8% baseline. If dial volume falls short, read the result as directional only.

**BM-4. Lender pilot at $0.70-1.00 per lead. UNPROVEN.**
The skeptic's major challenge ("This is a number, not a deal") was answered on price only. Name, decision-maker, deliverability, cost, entity and TCPA are all still open (unresolved #4). It is gated on PR-2: no quote goes out until cost per verified lead is measured. If it goes ahead, quote per verified, contactable record with $0 charged for bounces, take a deposit, and size it to the measured capacity (directed stream 1).

**Killed in this area:**
- The flat $3-10K/month broker retainer: 16-60% of a small brokerage's company dollar (directed stream 1).
- The $295-495 "AI Workflow Map" SKU on the IG link page: challenges from all four seats upheld.
- The $30K+/month revenue floor: see the brand and marketing killed list.

### (2) Brand and marketing

**BR-1. Hand-send what's already drafted: about 150 touches to brokerage owners. SURVIVES (blocked on two prerequisites).**
*Proposed by skeptic.*
- **Move.** Send from the existing drafts, about 15 a day Mon-Thu. Each touch is 60-90 words of plain copy with one ask: a free 20-minute Fri/Sat call. Two things come before the first send:
  - a postal address in the footer (a PO box works);
  - Kenneth settles whether the 10-20 `auto-send cdp` sends were really auto-sent (unresolved #8).
- **Evidence.**
  - log.csv since 10-07, chair re-count 2026-11-08: 355 drafted against 31 sends (7 email, 24 LinkedIn invites), and 0 calls.
  - TORQUE memory 2026-09-16: 2 meetings from 244 contacted (about 0.8%). At about 31 sends a month that rate can't produce one call a week, let alone 15.
  - Kenneth 2026-10-07: Mon-Thu is for marketing.
  - JARVIS memory `feedback_cold_outreach_plain_copy` (10-18): keep cold copy short and plain.
- **Challenge status.** This is the skeptic's own move, and no seat challenged it.
- **Falsifier.** 150 hand-sent touches book 0 free calls in 14 days. Then volume isn't the bottleneck; the message or the offer is.
- **14-day test.** Send 11-09 to 11-12 and 11-16 to 11-19, logging every send and booking in log.csv. Expect about 1.2 bookings at the base rate. Pass: at least 3 booked by 11-22.

**BR-2. Test an outcome-first first line against the current mechanism line, inside BR-1's cohort. SURVIVES.**
*Proposed by brand_marketing.*
- **Move.** aston drafts two openers that differ only in the first line:
  - A: the current mechanism line (installs AI workflows, automations and software; the person on your first call builds it).
  - B: one owner outcome first ("Every lead your agents get answered in under a minute, and your past-client list worked every month."), then the same builder line.

  Keep "the person on your first call is the one who builds it" in both. Maker School graduates and $25/month bots can't copy that line. No ranking claims (banned 2026-10-21).
- **Evidence.**
  - Seller side (all read 2026-11-08): Reprise's 3-4 hours to 18 seconds, Lobo's "Turn More Leads Into Customers", Ravi's "15+ Qualified Calls Guaranteed", and Reprise borrowing Dan Martell's "buy back your time".
  - Buyer side, primary: NAR 2025 survey, 66% adopt technology mainly to save time. NAR 2026 report, 81% to save time and 12% to cut overhead or team size.
- **Challenge status.** brand_marketing's major challenge to the ratified positioning is answered in direction by the NAR primary data, and the test decides. The ratified line stands unless Kenneth changes it.
- **Falsifier.** B doesn't beat A at equal sample size, or both stay near 0.8%. Then the line isn't the bottleneck.
- **14-day test.** Split BR-1's roughly 150 first touches about 75/75 by list order, logging the arm on each touch. This split is separate from the follow-up split in PR-1. Pass: B gets at least 2x A's positive replies, with at least 5 in B. Agree before starting that a tie means "not the line."

**BR-3. Make the IG profile pass a ten-second look-up, and nothing more. SURVIVES (capped at 1-2 h/week).**
*Proposed by skeptic, brand_marketing and product (merged).*
- **Move.** Done in one sitting, by hand:
  - Replace the stale Linktree with one UTM-tagged link to free-call booking. The PR-1 Sample Diagnostic becomes the second link once it's built.
  - Bio: one vertical line plus the builder line, e.g. "AI systems for independent brokerages in NJ/NY. The person on your first call builds it." Naming Kenneth in the text is his call; it isn't a face on camera.
  - Pin 3 pieces from the 305 already rendered.
  - Give the email signature a different UTM.

  No new production, no price and no revenue floor.
- **Evidence.**
  - TORQUE memory 2026-10-23: 25 followers, newest post April 2026, stale Linktree.
  - Directed stream 2 (instagram.com reads, 2026-11-08): the 4 sampled NJ/NY broker-owner accounts have 147-1,196 followers and all posted in the last 30 days. Auctus is smaller and staler than its own prospects.
  - Peers have cut down to one call to action: @seanpurvis.ai has one call link, and @nicholas.puru has one UTM-tagged link.
- **Challenge status.** All three seats proposed it, and nobody challenged it. Whether owners look vendors up on IG at all is unverified (unresolved #3); the falsifier tests that.
- **Falsifier.** With BR-1 live, all three of these happen: fewer than 5 profile visits per 100 owners contacted, 0 taps on the UTM link, and at most 2 of the first 20 conversations mention IG. Then freeze IG and park the 305 reels.
- **14-day test.** Edits on 11-09 (2 hours at most). Kenneth reads IG Insights on Sun 11-15 and Sun 11-22 against lambo's contacted count, and logs the look-up question on every call. Pass: at least 5 visits per 100 contacted, or at least 1 caller who says he checked the profile.

**BR-4. Turn the first lead delivery into Auctus's first proof asset. SURVIVES (pairs with BM-1).**
*Proposed by business_model. It replaces the landscape stream's "AI Makeover" idea, which brand_marketing pointed out is a lead delivery, not an AI install.*
- **Move.** At lead delivery, agree a dated readout with Stanton: of the 10 leads, how many were reached, how many led to conversations, and how many appointments were set by day 10. Ask in writing for permission to publish the numbers anonymized. No faces. aston drafts a one-page case only after a pass. It then becomes an outbound attachment and one of the three IG pins.
- **Evidence.**
  - Lobo's before/after cost per lead (lvl-ai-automations.vercel.app, 2026-11-08; their own claims, unverified).
  - Sierra Interactive's grid carries posts written by its customers' team leaders (instagram.com/sierrainteractive, 2026-11-08).
  - TORQUE memory 2026-11-01: 0 clients, so Auctus has no proof to show today.
  - The Stanton scope disclaims any outcome guarantee, so the readout has to be agreed up front.
- **Challenge status.** The skeptic raised nothing against it.
- **Falsifier.** The 10 leads produce 0 conversations or appointments by the broker's own count, or he refuses permission. Then the lead product itself is unproven, and BM-1 gets revisited before anything scales.
- **14-day test.** Agree the readout at delivery. Pass by 11-22: at least 1 appointment, with written permission. If the scope isn't signed by 11-12 the test can't run, and that tells BM-1 something too.

**Unproven in this area (what would move each one):**
- **Founder on camera, argued from reach** (749 vs 26.8K; every first-person handle above 25K). The skeptic's and brand_marketing's major challenges are unanswered (quoted below). The face arm of any test needs Kenneth's explicit OK to break the faceless rule. The voice-only arm runs inside PR-1. *What would move it:* BR-P1 beating arm (b), then a face arm Kenneth authorizes.
- **12 carousels with keyword alt text, 3 a week.** Major challenges from the skeptic, brand_marketing and product are unanswered (quoted below). *What would move it:* BR-3 showing that owners check IG, plus any evidence that brokerage owners search IG for vendors. Even then, take them from the 305 already rendered rather than producing new ones.
- **"The NJ/NY buyer-facing AI-ops lane on IG is unclaimed."** This is an absence found through search that indexes Instagram poorly, plus one LogicLoom page. An empty lane can mean the buyers aren't there. *What would move it:* the call question showing that owners use IG for vetting.
- **A keyword-comment CTA answered by hand.** It's common on IG (content stream: 9 of 10 caption-read accounts), but comment counts there measure CTA compliance, and at 25 followers it produces nothing. *What would move it:* an audience, which this verdict doesn't build.

**Killed in this area:**
- **A $30K+/month revenue floor on the bio and booking form, and an apply gate before the calendar.** Challenges from the skeptic, business_model, brand_marketing and product were upheld by directed stream 1: a 10-agent independent keeps about $16-19K/month in company dollar. Replace it with revenue-band and agent-count fields on the booking form, used for scoring, not gating. Kenneth adds them by hand, because the Calendly connector is blocked on keys and an Ultron audit (memory).
- **Borrowed authority ("Partnered with OpenAI, Anthropic").** @adamstewartmarketing and @theaiagents use it. Auctus has no such partnership, so it falls under the 2026-10-21 ban.

### (3) Product (each paired with its brand move)

**PR-1. One reusable Sample Diagnostic for an illustrative brokerage. SURVIVES.**
*Proposed by product and brand_marketing (merged).*
- **Move.** Kenneth builds an anonymized Sample Diagnostic, 6 hours at most, for an illustrative independent NJ brokerage with 6-10 agents.
  - It is labeled "Illustrative, not a client" on its face, and every number comes from assumptions printed on the page.
  - It shows where leads leak (response time, the unworked past-client list, listing intake), the hours per week and dollars per month at stake, and the three fixes in build order.
  - It says what the Diagnostic delivers that a one-hour map doesn't, and includes a 60-second screen recording of a working lead-response automation on dummy data.
  - No price.

  It replaces the $295 tier, the per-client POC and the Free AI Ops Plan form. Personal plans are written only for prospects who reply.
- **Evidence.**
  - info.sureflowautomation.com/map (2026-11-08) sells with a clickable example map and "Watch what we mapped and built for a client", and shows no testimonials.
  - promptible.io shows a sample audit: "18.5 hours per week and $5,500 per month".
  - reprisesai.com/ai-business-growth-plan uses a fixed four-part plan.
  - TORQUE memory 2026-11-01: 0 clients, so Auctus can show a deliverable but not a result.
  - Follow Up Boss includes AI at $0 (2026-11-08), so the sample has to show leads worked and hours back, not "AI features".
- **Challenge status.** The skeptic raised nothing against it. product's minor challenge (a made-up example is fabricated proof unless labeled) is met by the label.
- **Falsifier.** Follow-ups carrying the sample get no more positive replies than plain ones, and 0 of at least 3 free calls where it's shown move to a Diagnostic. Then proof isn't the blocker; price or fit is.
- **14-day test.** Build 11-09 to 11-12. Split follow-ups to BR-1's non-repliers by list order into three arms of about 45-50 each:
  - (a) plain follow-up;
  - (b) sample link;
  - (c) sample link plus the voice walkthrough (BR-P1).

  Show the sample on every Fri/Sat call and pitch the Diagnostic. Kenneth sets the pass bar before starting, e.g. (b+c) at least 2x (a) in positive replies, or at least 1 Diagnostic commitment. At this sample size, read it as directional.

  **Paired brand move, BR-P1. A 90-second voice-over walkthrough of the sample, no face. SURVIVES.**
  - **Move.** Kenneth's voice over a screen share of the Sample Diagnostic ("I'm Kenneth, I'd be the one building this"). The faceless rule holds. It's used only in outbound arm (c) and never posted. If BR-3 later shows IG matters, the same recording gets cut into 2-3 faceless "watch me fix a brokerage" posts. A version that opens on Kenneth's face is a separate arm, and it runs only if Kenneth explicitly OKs breaking the faceless rule.
  - **Evidence.** The positioning promises a person: "the person on your first call is the one who builds it" (TORQUE memory 2026-10-16/17). The "watch me fix a business" format carries proof without a client logo: aimakeover.com (Ottley), Ravi's "Constraint Calls" on scalingwithsystems.com/links/ig, and Sean's "what we mapped and built" videos (all read 2026-11-08).
  - **Challenge status.** This rests on positioning coherence, not on the reach claim the skeptic challenged, and it measures buyers directly.
  - **Falsifier.** Arm (c) doesn't beat arm (b) on positive replies. Then founder presence isn't a big lever at this stage, and Auctus can stay faceless on its own evidence.
  - **14-day test.** Record by 11-12 (one take, 2 hours at most) and read on 11-22. Pass: (c) gets at least 2x (b), with at least 4 replies in (c). At about 45 per arm, a null result rules out a big lift; it doesn't prove that going faceless costs nothing.

**PR-2. Measure cost per verified lead before quoting any volume. SURVIVES (the gate for BM-4).**
*Proposed by skeptic.*
- **Move.** Run one 500-lead batch through bmw and bosch to the lender's spec: businesses that need capital, sourced from SEC filings and web signals. Log wall-clock hours, Kenneth's hours, dollars spent and verified-phone yield. The output is a cost per verified lead and a weekly throughput ceiling. Kenneth authorizes the run; this verdict dispatches nothing.
- **Evidence.**
  - os/auctus/2026-11-01-hot-pipeline.md: "Can't be delivered on current hardware".
  - The bmw gate requires a verified phone (memory).
  - List pricing: about $0.25/record at 50K, $0.30-0.58 published, about $1.40 effective per usable contact (directed stream 1, vendor sources, 2026-11-08).
  - No cost per verified lead exists anywhere in the record.
- **Challenge status.** Nobody challenged it.
- **Falsifier.** The batch costs more than $0.35 per verified lead (half the lender's floor), or takes more than 1 Kenneth-hour per 1,000 verified leads. At that rate 50K a month would take over 50 hours a month, against 15-25 hours a week for all of Auctus. The lender deal is then undeliverable at the quoted price, and Auctus quotes only small realtor feeds.
- **14-day test.** Finish by 11-15, so any BM-1 or BM-4 quote carries a real number.

  **Paired brand move, BR-P2. If PR-2 passes, the measured yield becomes the proof line in the lender quote. SURVIVES (conditional).**
  - **Move.** Quote per verified, contactable record, $0 for bounces, deposit up front, volume capped at the measured ceiling. The pitch is "you pay for contacts that answer," set against raw lists that win on price. Get a TCPA review before any list of mobile numbers is sold to someone who dials it.
  - **Evidence.** Directed stream 1: the list pricing above, plus C-Loans selling commercial-loan leads at $1-9 each plus 37.5 bps at close (vendor claim, read 2026-11-08).
  - **Falsifier and test.** Same as PR-2 and BM-4. No quote goes out until both pass.

**Unproven in this area:**
- **A working proof-of-concept agent inside every $2,499 Diagnostic** (the Promptible pattern). product's major challenge is unanswered (quoted below). PR-1's single reusable POC replaces it until a Diagnostic has sold. *What would move it:* a sold Diagnostic, plus a buyer asking to see something working.
- **A listing-to-post or recruiting-funnel automation as the Build demo.** Directed stream 2 found 2 of the 4 sampled owners recruiting agents through IG highlights. n=2 and never checked with a buyer, so it's parked.
- **A self-serve tier under $2,499 to answer Demarly or "Ravi AI".** Ravi AI is "Coming Soon", Demarly has 96 IG followers and no usage data, and there's no capacity for it at 15-25 hours a week. Positioning is the answer (the builder line in BR-2).

**Killed in this area:**
- **A "Free AI Ops Plan" self-serve form as the IG bio link** (the Reprise pattern). product's challenge was upheld by directed stream 2: a lead magnet converts traffic, and the IG buyer traffic isn't there.
- **The $295-495 "AI Workflow Map" SKU** (see BM-2).

### Capacity check (14 days, inference)

Estimated hours over the 14 days:

| Work | Hours |
|---|---|
| BR-1 sends | 5-8 |
| Address setup and auto-send check | about 1.5 |
| BR-2 review | 1 |
| BR-3 | about 2.5 |
| PR-1 | up to 6 |
| BR-P1 | up to 2 |
| Follow-ups | about 3.5 |
| BM-1 quotes | 1-2 |
| BM-2 and BM-3 dials (four sessions) | about 12 |
| PR-2 oversight | about 2 |
| **Total** | **about 36-41** |

Available is 30-50 hours (15-25 a week), so it fits only at the top of that range. If the weeks run short, cut from the bottom of the ranking: BR-P1 first, then the BM-3 opener split (keep the dials), then PR-2 slips to week 2. BM-1, BR-1 and BM-2 don't get cut.

---

## Protected dissent

These are the fatal and major challenges the directed research left unanswered, quoted word for word and attributed to their seats. **No fatal challenge went unanswered.** All three fatal ones (two from the skeptic, one from brand_marketing) were upheld by directed stream 2 and by the chair's re-count of log.csv, and the verdict is built on them. Where the verdict adopts a challenge below, it says so.

**skeptic (major)**, against "Claim that IG reach sits with first-person founder handles, offered as evidence for founder-on-camera (landscape category finding)". *Adopted: that reach claim is unproven.*
> The sample was biased by how it was built. The seed list is Apify's ranking of 125 'individual' creators, so faceless brand accounts were excluded before anyone counted. The only two brand handles sampled (@sureflowsystems 749, @attentionos.ai 1,711) are side accounts of a founder account and small by design, so they are not a control. Nobody looked for a faceless account that books SMB calls. Reach is also not sales: buyer-facing posts on these same founder accounts get 2-42 likes (content stream). The stream marked the claim unverified itself. It cannot settle the founder-on-camera call either way.

**brand_marketing (major)**, against "The 'founder handles carry the reach' finding as evidence for putting Kenneth on camera (landscape category finding and steer 4; content stream's Sean and Lobo splits)". *Adopted: BR-P1 tests on buyers, on the coherence argument.*
> The 749 vs 26.8K gap is confounded. It compares one operator's neglected second handle with his main one, and there are only 2 brand handles in the set. That measures where the operator posts, not whether a face beats faceless. The reach on those founder handles is builder and giveaway reach, by the research's own numbers. Sean's 'AGENT' giveaway reel got 3.1K likes. His buyer-facing Nov 3 reel got 42. Lobo's founder-journey reel got 240 likes. Their buyer carousel got 2. The in-house 3.09x for founder-on-camera (n=113; JARVIS memory feedback_content_visual_defaults 2026-10-08) is also reach, from Alt. Ego's consumer audience on TikTok and YT. Nothing in the set shows a face converting an SMB owner. The real case for the face is coherence. Auctus's line 'the person on your first call is the one who builds it' (TORQUE memory 2026-10-16/17) promises a person, and the faceless brand handle hides him. Argue it on that basis and test it on buyers, not on follower counts.

**skeptic (major)**, against "Lobo Brothers keyword-alt-text carousels as a 'tactic to steal': 12 carousels at 3/week (landscape, model)". *Adopted: the move is parked.*
> The board's own data shows this tactic failing. The content stream measured Lobo's Nov 3 buyer carousel at 2 likes and 2 comments on 46.2K followers, and followers fell from 47K to 46.2K across the posting burst. The Google-indexing rationale comes from trade blogs, with no Meta document, and there is no evidence that any Lobo post gets search traffic. Copying a high-volume tactic that shows no result for its originator is cargo-culting.

**brand_marketing (major)**, against "12 faceless carousels with keyword alt text, hand-posted 3 a week, as IG SEO (landscape steer 3; model stream, Lobo)". *Adopted.*
> This copies a tactic whose only observed result is bad. The carousel the streams read from Lobo's Nov 2-5 batch drew 2 likes, and Lobo's followers fell from 47K to 46.2K. The claim that Google indexes captions and alt text comes from trade press; no Meta document was read. Nobody checked whether brokerage owners search 'AI for real estate brokerage' at all. With no auto-posting and 15-25 h/week, 36 hand posts over 12 weeks is real founder time aimed at search behavior no one has shown exists. It may win indexing, not buyers. Park it until the research gap is answered.

**product (major)**, against "12 faceless keyword-alt-text carousels at 3/week (landscape steer 3, Lobo 'tactic to steal')". *Adopted.*
> The content stream's own data cuts against the tactic. Lobo's Nov 3 buyer carousel got 2 likes on 46.2K followers, and the account fell from 47K to 46.2K across the burst. The Google-indexing rationale comes from trade press, not a Meta document. Auctus also already holds 305 rendered, unposted reels (TORQUE memory 2026-10-23), so supply is not the bottleneck. The bottlenecks are posting time and the open founder-on-camera call. Ordering 12 more assets only grows the backlog (JARVIS memory: check backlog before raising volume).

**skeptic (major)**, against "The commercial lender at $35-50k/month as the pipeline headline (TORQUE 2026-11-01; lambo log)". *Partly answered (price only). Adopted: BM-4 is unproven and gated on PR-2.*
> This is a number, not a deal. No company name, no decision-maker, authority blank, no deposit, and the figure is the client's own. Kenneth logged that it "can't be delivered on current hardware" (os/auctus/2026-11-01-hot-pipeline.md). log.csv also carries it twice ('[UNNAMED] Commercial Capital Lender' on 11-02 and 'Unnamed Commercial Lending Client' on 11-07), which double-counts the pipeline. Nobody has ever measured Auctus's cost per verified lead. There is no legal entity to sign a $420-600K/yr obligation. (inference) If the lender cold-dials mobile numbers that Auctus supplies, TCPA exposure needs checking before anything is signed.

**brand_marketing (major)**, against "Research scope of all three streams (seller-side only), including the 'no IG account sells AI ops to brokerages / NJ-NY lane unclaimed' absence findings". *Partly answered: directed stream 2 confirmed that public data can't reach the buyer. The open-lane claim is listed as unproven.*
> The streams mapped over 20 seller accounts and zero buyers. Every engagement number is likes or comments, and the content stream itself shows those measure CTA compliance: on keyword-gated posts, comments run at or above likes and are mostly the bare keyword. The streams have no reel views, no saves, no DMs and no IG-sourced closes for any account. The 'open lane' claim rests on search that indexes instagram.com poorly plus one LogicLoom page. An empty lane can mean no buyers on the channel as easily as an opportunity. Nothing in the research reaches the sale, so it can't rank IG against the outbound paths that produced Auctus's only two meetings.

**product (major)**, against "Add a working proof-of-concept agent to every $2,499 Diagnostic (Promptible finding)". *Adopted: PR-1 builds one reusable POC instead.*
> This asks delivery scope to fix a pre-sale proof problem. No buyer has seen the Diagnostic deliverable yet, so making it richer does nothing for whether the first one sells, and it raises per-unit cost later. Build the proof once, before the sale, as a reusable sample (move 2). Add per-client scope only after a Diagnostic has sold.

---

## What Kenneth decides (nothing posts or sends)

1. The per-seat or fixed pilot number for Stanton, and whether anything gets signed before the entity decision (BM-1).
2. *(Corrected by TORQUE, see the check at the top.)* The address and auto-send questions are already settled. The real decision: run BR-1 on LinkedIn and phone only, or first re-verify the queued email addresses at the mailbox level (verifier vendor vetted by Ultron) and then lift `bin/outbound/KILLSWITCH`. Lifting it is Kenneth's call.
3. Whether the "one ISA month" and "less than one referral fee" anchor lines get used on calls (BM-2).
4. Whether the IG bio names him (BR-3), and whether a face-open arm runs (BR-P1).
5. Authorizing the PR-2 batch through bmw and bosch.
6. Whether to reverse the 10-22 deprioritization of Woodhold.
7. NJ counsel on fee structure before any per-closing or rev-share offer.
8. If BM-1 and BM-3 point to leads: `/decide` on the front door, and `/compass refresh` if it shifts the Auctus bet. TORQUE doesn't edit the compass.

---

## Competitor table

Followers are as displayed on the public profile, read 2026-11-08, unless another date is noted. Prices and proof are each account's own marketing. Audience classes: BUYER sells to SMB owners (Auctus's buyer); BUILDER sells courses or communities to would-be agency owners (not Auctus's buyer); ADJACENT is an educator or creator paid by sponsors, affiliates or SaaS.

| Account | Audience | Followers (dated) | Offer | Price | Funnel |
|---|---|---|---|---|---|
| Auctus (own IG) | BUYER | 25 (TORQUE memory 2026-10-23) | Free 20-min call -> Diagnostic -> scoped Build -> optional Managed | $2,499 Diagnostic ($1,249.50 for the first three); Build and Managed unquoted; no prices on site | Bio -> stale Linktree; newest post Apr 2026; 0 reels posted |
| @seanpurvis.ai (Sean Purvis / Sureflow) | BUYER | 26.8K (flat since 11-03) | 1-hour Custom Agent Map; builds sold separately | $295 map; free 30-min map for $5k+/mo applicants; builds $2.5-5K single agent, $8-15K multi-agent, $45-70K sprint | Bio "Book a 1-on-1 call" -> /map "Apply Now" (paid); /agency qualifier -> free map -> build; about 1-2 posts/mo |
| @sureflowsystems | BUYER | 749 | Same as Sureflow | Same | Bio -> /agency "Apply" |
| @demarly.ai | BUYER, self-serve SaaS (Sean as founder unverified) | 96 | Team of AI agents, self-serve | Free / $24.99 / $49.99 / $99.99 per mo; custom from $5,000 | Bio -> demarly.ai/lp/ig; only post is a collab reel with Sean |
| @attentionos.ai | Content ops (class disputed: BUYER vs creator-facing) | 1,711 | Done-for-you AI content team | Unlisted; prepaid term, "no monthly bill" | Apply for strategy call; grows on other creators' collabs |
| @nicholas.puru (Reprise AI) | BUYER | 83.9K | AI implementation for owners at $30K+/mo | None published; scoped on the call | Bio UTM -> free AI Growth Plan -> "Work with us" booking; free AI audit call; about 4 posts/wk |
| @liamjohnston.ai (Promptible) | BUYER bio, HYBRID content | 114K | 10-Day AI Audit Sprint with a working POC agent | None published | Bio -> free newsletter; site -> "AI Alignment Call"; sponsorships |
| @lvl_aiautomations (Lobo Brothers) | BUYER | 46.2K (47K on 10-19) | AI employees for service businesses at $10K+/mo | None published | Comment "AGENT" -> DM -> site -> Fillout qualifier -> call; batches of carousels with keyword alt text |
| @itstylergermain (Friday Labs) | BUYER (online coaches) | 47.9K (48K per CreatorFlow 09-24) | Done-for-you or done-with-you AI SDR plus admin | None published | Apply; no post since Sep 2 |
| @liamottley (Morningside AI) | HYBRID (builder-built audience, buyer bio) | 45.7K | AI Makeover, 7-day company rebuild | None shown | Comment keyword -> episode; bio -> newsletter + aimakeover.com application |
| @raviabuvala (Scaling With Systems) | BUYER-adjacent (agencies and coaches; not AI-first) | 120K | Sprint: done-for-you funnel + ads, 15+ qualified calls in 90 days guaranteed | $12,500 minimum + ad spend | Bio -> /links/ig two-path page -> booking form "Free Revenue System Diagnostic"; "Ravi AI" coming for under $10K/mo |
| @danmartell | Owner coaching, no implementation | 3.2M | Advisory, ventures, events | None | Threads link; revenue-band form on site |
| @adamstewartmarketing | ADJACENT educator | 80.1K (about 74K per undated third party) | Unread (Beacons returned 403) | Unknown | Beacons page |
| @farhannrakhangi | ADJACENT creator-affiliate | 87.2K | "AI agents for founders"; consulting as a side door | Not read | 22-link Linktree, mostly affiliate; TidyCal consult |
| @theaiagents (Zahir Aftab) | ADJACENT creator-sponsor | 88.4K | No service | None | Affiliate Linktree |
| @kallaway | ADJACENT educator + SaaS | 473K | Sandcastles, a short-form research SaaS | $39 / $79 / $399 per mo billed yearly ($49 / $99 / $499 monthly) | Bio -> sandcastles.ai |
| @leadgenman (Manthan Patel) | ADJACENT creator-sponsor | 390K | No service | None | Affiliate link; keyword DM |
| @tenfoldmarc | ADJACENT educator (builder per content stream) | 125K | Sign-up (destination unread) | Unknown | Short link; keyword DM |
| @nima.eslamloo (RAS AI) | HYBRID, Persian-language | 146K | Academy plus products | Not read | Skool |
| @samalytics | Leans BUILDER | 15.8K | Voice AI; Skool community | Not read | Skool referral link |
| @automatewithmarko (BooSend) | SaaS | 66K (no post since Jun 18) | IG keyword-DM automation tool | $15 / $29 / $45 per mo | Keyword "BOO" |
| @nick_saraev (Maker School) | BUILDER | 735K | "First paying AI client in 90d or your money back" | $184/mo, 2.8K members | Skool; about 1.7 posts/day, keyword-gated |
| @noevarner.ai | BUILDER | 106K | AI-agent employees community | $97/mo, 412 members | DM "READY"; Skool |
| @jordanplatten (Affluent) | BUILDER | 66.8K | Agency mentoring | Not shown | YouTube |
| @riteshkv_ (AgentRise) | BUILDER (bio sounds buyer-facing) | 54.4K | Mentorship for agency owners | Free call; no price; "If you don't get results, we don't get paid" | agentrise.io intake ("I have 0 paying clients...") |
| @nateherk | BUILDER | 9,173 | AI Automation Society | Free / Society Plus (no price shown) | nateherk.com |
| LogicLoom Systems (Essex County, NJ) | BUYER, local | No IG account | n8n workflows and agents; paid audit credited toward the build | "Transparent, one-time project fees" (no amounts) | Free feasibility check; LinkedIn only (one page, unverified) |

**What the buyer already pays for (substitutes, not IG competitors).** From directed streams 2-3, read 2026-11-08.

| Vendor | IG followers (2026-11-08) | Offer | Price | Pricing model |
|---|---|---|---|---|
| Follow Up Boss (@followupboss) | 18.4K | CRM with AI included | $69/user/mo (+$39 calling); Pro $499/mo for 10 users; AI features $0 | Subscription (primary page) |
| Real Geeks (@realgeeks) | 19.4K | Site + CRM + lead packages | $399/mo + $500 setup; packages $299-599/mo; Geek AI Text $49 or free with a package | 6-12 month terms (primary page) |
| Sierra Interactive (@sierrainteractive) | 775 | CRM / IDX | Not read | Reposts its customers' posts |
| Ylopo | Not read | Lead gen + AI | Suite $295-500/mo, managed $795+; all-in est. $3.8-5.5K/mo | No published price (third party) |
| CINC | Not read | Lead-gen platform | Conflicting: about $899 base; all-in $1.8-3.5K/mo | Third party |
| BoldTrail (ex-kvCORE) | Not read | Brokerage platform | $499-999/mo for teams of 5-10 | Third party |
| Zillow Preferred (ex-Flex) | n/a | Referrals paid at closing | 15-40% of the agent's side; 40% on seller leads; invite-only | Success fee (third party) |
| Zillow Premier Agent | n/a | Pay per lead | About $223 per lead in major metros, $139 elsewhere | Third party |
| Realtor.com ReadyConnect | n/a | Live transfer of leads | 28-40% at closing (unpublished) | Success fee (third party) |
| StreetEasy Experts | n/a | NYC referrals | 15-25%; 20% cap reported Sep 2026 | Success fee (third party) |
| MyOutDesk ISA | n/a | Virtual ISA | $1,988/mo | Vendor claim |

**Evidence quality:** the six streams produced 119 findings: 84 verified (71%), 16 third-party (13%), 19 unverified (16%). On the buyer side (the three directed streams), only 17 of 41 are verified (41%). "Verified" means the stream read the primary page itself on 2026-11-08. It does not mean the account's client counts, revenue, testimonials or review scores are true; every one of those is self-reported. Of the first-party figures, the chair re-read only log.csv. Not one finding observes an Auctus buyer making a decision.
