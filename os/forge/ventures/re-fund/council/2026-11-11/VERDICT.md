# RE-FUND: Pitch Council verdict (2026-11-11)

Chair: ANVIL (did not vote). Count: `tally.py` (tally.json in this dir). One round; a 0-7 split skips round 2.
Idea-stage forge venture with no ratified decision behind it, so `tally.py --apply` parks it.

Run conditions:
- **The prototype was built by the chair, not stark.** The ram-floor hook refused both stark launches (1,122 and 1,351 MB free, floor 1,500). On Kenneth's "continue", ANVIL wrote `../../prototype/index.html` inline: an LP soft-circle page for "Fund I (working name)", with track record, property type, fees and carry, target market and offering documents as visible placeholders, an emerging/established strategy toggle quoting the pitch, and an amount slider. Its brackets balance and all five CDN scripts are pinned. It was **never render-tested**, because a headless browser can't run under the RAM floor.
- **A chair error in the prototype.** Screen 1 reads "Raising now" (index.html:69), while the result screen reads "no raise has started" (index.html:145). jobs caught the contradiction. It is the chair's copy, not Kenneth's claim. No raise has started. jobs' deciding reason (nothing in the pitch has been cut) doesn't rest on that line, and the other six seats didn't cite it. The file is left as judged so the record matches what the seats read.
- **Seat timing.** All seven seats were dispatched together at 2,126 MB free, after two earlier attempts were refused by the RAM floor at 1,106-1,192 MB. They ran in parallel, and no seat saw another's file. All seven restatements describe the same product: a $5-10MM first-time real estate fund that Kenneth and one college-student friend raise from accredited angels and institutions, for an untapped or fast-growth market, with property type, strategy, market and fees not yet chosen. So the restate check passed.
- Fact pack: FACTS.md, 36 sources cited, 12 UNSOURCED. These figures stay UNSOURCED and none of them is used below as fact: the management-fee rate (1-2% is an assumption), formation legal cost ($15k-$50k+, snippet only), typical sponsor terms, and spend per accredited buyer on private real estate.

## 1. Unresolved
- **Do Kenneth and his friend know enough accredited investors personally?** Nobody knows. FACTS.md §7: whether either founder is accredited is unknown, the friend is unknown, and no LP relationship or soft commitment was found. Every seat's test starts at the same place: list the accredited people you already know. Floors set by seats: graham 10, jobs 5, hoffman 40. This is the one fact the council most needs, and **producing it contacts no one**. It's a list Kenneth writes himself.
- **What is the fund?** Property type, market, strategy, and fee and carry are all UNKNOWN (PITCH.md:12, 24), and the pitch keeps both sides of "emerging vs. established". jobs, thiel and bezos each turn their vote on a one-sentence thesis naming one type, one market and one strategy. The council can't write that sentence for him.
- **Would a sponsor wrapper change the answer?** The one working comparable, IU Kelley's Sample Gates ($4.2M Fund I, $7.83M Fund II from 73 investors after 200+ meetings), raised behind a university, a faculty advisor and an investment committee of experienced executives. It co-invests in established sponsors' deals rather than buying property directly. bezos, hoffman and musk each name the same flip: a named experienced co-GP, investment committee or anchor LP turns "two students" into "sponsor plus students". **The council did not judge that version.**
- **Is there an information edge the pitch didn't name?** thiel and musk, separately, point at one candidate: Kenneth's own data tooling (PropSignal-style distress signals) surfacing deals below comparable sales. It isn't in PITCH.md. FACTS.md records that PropSignal has never had a real client org. **The council did not judge a data-edge fund.**
- **Securities posture.** 506(b) vs. 506(c), the entity, and counsel are all unchosen (FACTS.md §7). hoffman, citing the SEC's general-solicitation page: under 506(b), offers are limited to people with a pre-existing relationship. A 506(c) raise allows general solicitation but needs verified accredited status: the March 2025 SEC staff letter accepts $200k individual / $1M entity minimums (FACTS.md §4), which caps $5-10MM at 25-50 individual LPs. The council doesn't give legal advice. Four seats (graham, andreessen, bezos, hoffman) require a securities-counsel check before any investor conversation, and the tests below inherit that.

## 2. The call
**KILL, 0-7.** All seven HIGH. Not close.

It kills the fund as pitched: a first-time, blind-pool fund with no thesis, no named LPs, no co-GP, no track record, and an edge ("because we are college students") that every seat that weighed it read as a discount, not a draw. The facts that recur across seats:
- **No outside capital ever raised, no property ever owned or syndicated** (FACTS.md §5): graham, bezos, hoffman, musk, thiel
- **The category is crowded and shrinking for newcomers:** about 2,590 real estate Reg D offerings a year (computed from the SEC-hosted McCann deck), and first-time managers' share of RE capital fell from 26% (2019) to 12% (2025) per Preqin via a secondary source: andreessen, thiel
- **Every LP is one high-touch meeting.** On Sample Gates' ratio, $5-10MM means about 128-256+ meetings (computed). hoffman reads no network effect and no virality in a fund raise. FACTS.md §5 puts Kenneth at about 3.5 h/day available
- **The scale runs backwards.** A $5-10MM fund at an assumed 1-2% fee (rate UNSOURCED) grosses $50k-$200k a year before expenses. The average first-time RE fund is $136mn (Preqin 2024). musk: at that size the fund costs an LP more than Fundrise's ~1% wrapper
- **The prototype's one moment asks an LP to soft-circle against an empty set** of placeholders (jobs, bezos)

## 3. What would reopen it
A KILL has no 14-day test. These tests are listed because a real customer signal overrides a KILL (COUNCIL.md §1). Re-pitching needs a new customer fact or a changed product named in a new PITCH.md (§7.6).

All seven seats converge on one shape, with the same 2026-11-25 date: **write the thesis (one property type, one market, fees and carry) on one page, list the accredited people Kenneth and the friend already know, get securities counsel's view, then hold feedback conversations (not offers) and count written, non-binding indications.**

**Every test past the list contacts a person about a security.** Kenneth holds every conversation himself, only with people he already knows, and only after counsel. Nothing here sends.
- **The list (graham, hoffman). No contact needed:**
  - graham: by day 3, 10 named accredited people Kenneth or the friend already know. Then 10 discovery conversations with no offer, no terms and no dollar ask. Pass: at least 3 of 10 describe an unmet private-RE need unprompted and ask to see a deck once one exists.
  - hoffman: a 10-hour budget, both founders list every accredited contact. Pass: at least 40 names and at least $500k in non-binding indications from at least 3 people. Kill: under 15 names or under $250k.
- **The term sheet (andreessen):** one page naming property type, market, fee and carry, shown privately to 20 accredited people already known. Pass: at least 4 indicate at least $50k each, and at least $250k in total. Kill: fewer than 2, or under $100k.
- **The PR/FAQ (bezos):** one page with the headline and first paragraph in an LP's words, plus 5 FAQs (market, property type, fees and carry, track record, downside). Fewer than 10 known accredited names fails on day 3. Pass: at least 4 of 10 say unprompted they'd invest and name what they'd move the money from.
- **The cut (jobs):** one sentence (one type, one market, one strategy, the fee line, three things Fund I won't do), then the offer page rebuilt around one illustrative deal with zero placeholders, shown unguided to 5 accredited people already known. Pass: at least 4 of 5 restate the thesis without help, and at least 2 ask for a follow-up.
- **One real deal (musk):** underwrite ONE real property (address, asking price, rent roll, a lender's debt quote) and log every hour. Pass: at least $1MM in non-binding indications from at least 5 known accredited contacts for that one deal, in 20 hours or less. Kill: under $250k or zero contacts.
- **The secret (thiel):** one sentence naming one submarket and one property type, then a count of Form D filers raising for that niche in the last 24 months (pass: 5 or fewer). Then 20 market-premise calls. Pass: at least 5 of 20 call the niche underserved, and at least 3 off-market properties are surfaced through the claimed edge. thiel's Form D count is public EDGAR data and contacts no one.

## 4. Votes
| Seat | Vote | Conf. | Deciding reason (short) |
|---|---|---|---|
| graham | PASS | HIGH | No user wants this. The pitch names an investor class, not a person, and the problem is UNKNOWN. There's no LP relationship on record and no outside capital ever raised, and "because we are college students" is a reason for a backer to discount the fund |
| thiel | PASS | HIGH | No secret and no starting market. The college-student edge is already used by Sample Gates, whose raise rested on the university, not the founders' age, and still took 200+ meetings. "Any" market in about 2,590 RE Reg D offerings a year, with none of the four monopoly sources and fee scale that runs backwards. 0 of 7 questions strong |
| bezos | PASS | HIGH | Can't write a press release an LP would forward. Every benefit line is a placeholder, and "two college students" is a risk discount without a university wrapper. The fund-management flywheel can't start without a first realized deal, in a multi-year one-way door |
| jobs | PASS | HIGH | Nothing has been chosen. Type, market, strategy and fees are UNKNOWN or PLACEHOLDER, and both sides of emerging vs. established are kept. The prototype's one moment asks an LP to soft-circle $100k against an empty set, then shows them the empty set |
| andreessen | PASS | HIGH | The market isn't pulling a first-time manager with no record, no strategy and no terms. Crowded (about 2,590 RE Reg D offerings a year), shrinking for newcomers (26% to 12% of capital), won one meeting at a time, with $0 soft-circled and a $50k-$200k/yr gross fee pool |
| hoffman | PASS | HIGH | A fund is sold one relationship-gated meeting at a time, with no network effect and 506(b) limits on public marketing, so the only working first channel is a warm accredited network. The pitch names no channel, there's no outside capital on record, and the friend's network is UNKNOWN |
| musk | PASS | HIGH | The dominant cost is what LPs charge to trust a manager with no deals, no prior raise and no co-GP, and software doesn't collapse it. At $5-10MM, fixed costs make the fund pricier than Fundrise's ~1% wrapper, the payoff is ~5 years out, and fee-viable scale runs through a track record that doesn't exist |

## 5. Protected dissent
None. Seven of seven voted PASS. No minority position exists to protect.

## 6. Opportunity cost (chair, non-voting)
This venture isn't in the compass (FACTS.md §5, compass.md:7). The compass ranks Alt. Ego first and Auctus second as the cashflow engine. Auctus has zero paying clients, $0 in the ledger and 130 Outlook drafts unsent as of 11-11 (FACTS.md §5).

FACTS.md §5 puts Kenneth at about 3.5 h/day, against plans that asked for 5.5-7. The next five weeks already hold:
- the ECON midterm on 11-17
- kill checks on ai-baby-reels (11-18), Keel (11-28), WARRANT (11-15 tripwire, 12-15) and Holdfast (12-15)
- finals, 12-16 to 12-22

A fund is also a different kind of commitment from the rest of the registry. bezos calls it a multi-year one-way door. Raising one takes on a fiduciary duty to outside LPs, and FACTS.md §3's failures (Applesway's $229M default, Tides Equities' capital calls) are what that door looks like when it goes wrong.

Every reopening test above starts with a list Kenneth can write alone in an hour. Everything after the list (counsel, then conversations with investors) competes for the same scarce hours as the Auctus pipeline.

## 7. Kill condition / kill check
**Kill condition:** Parked. It reopens only on a new fact named in a new PITCH.md. One of two things must be true:
- (a) A named experienced co-GP, investment committee or anchor LP has agreed in writing to put its name, deal flow or capital behind the fund (the bezos / hoffman / musk flip).
- (b) Written, non-binding indications of at least $250k from at least 4 accredited, non-family investors who already know Kenneth or the friend, given after a securities-counsel check against a one-page term sheet that names one property type, one market, and fee and carry (andreessen's floor).

Otherwise it stays parked.
**Kill check:** 2026-11-25
