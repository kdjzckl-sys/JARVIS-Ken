# Call cards: the five fixed-income decision-makers (verified emails)

**Built:** 2026-10-26 by OUTCRY. **Use:** the minute one of them replies yes, open his card. Kenneth's rule (10-07): short, 6-8 questions, story under 20 seconds, end early.
**Status on 10-26:** none of the five has been emailed yet (SHU Sent Items shows no S&T send since 10-22). Their first touches are in `areas/network/outbox/send-day/SEND.html` and the `2026-10-22-shu-fi*` batches. These cards sit ready ahead of any reply.
**Every fact below is from the contact file's first-party source.** Nothing on these cards goes past what the source says.

---

## The 20-second story (same for all five, ~50 words)

> I'm a sophomore at Seton Hall studying Mathematical Finance, and I'm co-VP of our student fund, the Hall Street Fund. Outside class I built a model of how the Fed reacts to data, and I intern at Acquisition Network sourcing M&A deals. I'm trying to learn how fixed income desks actually work, from the people running them.

**If asked how good the Fed model is:** it calls the decision about 65% of the time (recall 64.6%), and fed funds futures get 83%. "The market still beats it, which is the interesting part." Never say 66%, never imply it beats futures.
**Don't claim** "covered 10 names", "sized a 5-name allocation" or "cover a sector" until Kenneth confirms them (still open since 10-22).

**Close every call the same way (about the 15-minute mark, whether or not the questions are done):**
1. "I said I'd keep this short, so I'll let you go. Thank you."
2. "Is there one person you'd suggest I talk to next?"
3. Same day: a two-line thank-you that names one thing he said, then `py -3 bin/network/mark_reply.py <id> --booked --date <YYYY-MM-DD>` if not already logged.

---

## 1. Alan Greco: Samuel A. Ramirez & Co. (`alan-greco`)

**Seat:** Head of Municipal Institutional Sales and Trading (ramirezco.com/FixedIncome). About 200 people, minority-owned, NYC.
**The hook he opened on:** he told The Bond Buyer (2022) the firm has "a big following with accounts in taxable munis."
**Know before dialing:** a muni is tax-exempt because of the issuer, but some munis are taxable (e.g. issued for purposes that don't qualify, or advance refundings after 2017). Buyers of *taxable* munis aren't chasing the tax break, so they look like corporate-bond buyers: insurers, pensions, foreign accounts.

1. Who are the taxable-muni buyers that come to Ramirez, and why come to you over a bulge-bracket desk?
2. What does a normal morning on the muni desk look like before the market opens?
3. How much of the desk's business is new issues versus secondary trading?
4. What separates a good muni salesperson from a good muni trader?
5. Did the rate moves of the last two years change who's buying?
6. What does a junior person on your desk actually do in their first year?
7. If you were a sophomore again, what would you learn now that you didn't?

**Don't:** bring up the internships@ramirezco.com inbox note on this call. One door per house (file note).

---

## 2. Dan Davis: CastleOak Securities (`dan-davis`)

**Seat:** Managing Director, Head of Fixed Income (castleoaklp.com/leadership-team). About 75 professionals, minority-owned, 200 Vesey St.
**The hook:** his bio says he oversees fixed income *and* still originates and trades agency and supra securities and all money market instruments. Before CastleOak he ran the Treasury, Agency and Money Markets group at Finacorp.
**Know before dialing:** agencies = debt of Fannie, Freddie, FHLB, Farm Credit; supras = World Bank, IADB and similar. The front end (bills, CP, short agencies) is where the Fed's rate path shows up first, which ties to the Fed model.

1. How does running the division change the way you trade the front end yourself?
2. Who buys agency and supra paper from a firm CastleOak's size?
3. When the Fed is in play, what moves first on your screen?
4. How does a smaller dealer win allocations on new agency issues against the big banks?
5. What does the desk watch that someone outside it would miss?
6. What would make a student useful to a desk like yours?
7. If you were starting now, front end or further out the curve, and why?

**Hard rule:** CastleOak's careers page says not to contact employees about open positions. Do **not** ask about the internship on this call. The CastleOak summer S&T program is an application, which is hunter's job.

---

## 3. Rob Fine: Brean Capital (`rob-fine`)

**Seat:** CEO and principal owner (breancapital.com/Leadership). About 225 professionals after the Janney team acquisition (Brean newsroom, 2026-02-02).
**The hook:** he and Robert Tirschwell founded Descap Securities in 1991 as a specified pool trading house. He sold it to Gleacher (First Albany) in 2004 and later ran MBS, ABS and Rates there. Tirschwell still runs trading at Brean. He personally announced 2026 hires and spoke of "recent hires in sales and trading."
**Know before dialing:** specified pools are mortgage pools traded on their individual characteristics (loan size, geography, borrower type) instead of generic TBA. Investors pay up for pools that prepay slower.

1. How did a specified pool shop start in 1991, and what did you two see that others didn't?
2. How has the partnership with Tirschwell lasted through three firms?
3. What changed in the pool business between Descap and today?
4. You've been adding sales-and-trading people this year. What makes you say yes to a hire?
5. Brean posts no internship. Have you ever brought an undergrad onto the floor for a summer? (He's the owner, so this is the one call where it's fair to ask, and only once.)
6. What does a first-year person at Brean do that they wouldn't do at a big bank?
7. What should a sophomore read or learn to be useful on a mortgage desk?

**Note:** his address comes from 2021-22 press releases, so the file says to run `bin/network/deliverability.py` before sending.

---

## 4. Philip Day: Sound Point Capital Management (`philip-day`)

**Seat:** Head Trader, Performing Credit and CLO platform, at Sound Point since 2015 (soundpointcap.com/biography/philip-day). About 200 people (Form ADV). This is a buy-side trading seat, not a dealer.
**The hook:** high-yield trader at Gleacher NatWest and RBC, senior trader at Plainfield, head trader for Hudson Bay's distressed book, now head trader at Sound Point. He sits on the Best Execution and Allocation Committees.
**Know before dialing:** a CLO buys about 200 leveraged loans and funds them with tranches from AAA down to equity. A buy-side head trader executes the PMs' views across dealers. Best execution means proving the firm got the best price available. Allocation means splitting a fill fairly across funds.

1. How do the Best Execution and Allocation Committees change your day?
2. What's the difference between trading a CLO's loan book and trading high yield on a dealer desk?
3. How did trading a distressed book at Hudson Bay change how you trade performing credit?
4. How do you decide which dealers get your flow?
5. What does the loan market look like from your seat right now? (Listen; don't offer a view.)
6. Buy-side or sell-side trading for someone starting out, and why?
7. What would a junior trader on your platform need to know on day one?

**Note:** his address sits in a commented-out block on his own bio page. It's first-party but hidden by the firm, so keep the tone light, and if he asks how you found him, say "your bio page on Sound Point's site."

---

## 5. Greg Parsons: CAVU Securities (`greg-parsons`)

**Seat:** CEO (cavusecurities.com/team). FINRA "Small" (1-150 registered), Red Bank, NJ, within commuting distance. Underwrites and distributes IG corporates, taxable and tax-exempt debt, asset-backed and agency debt, and runs a money market fund portal.
**The hook:** Captain in the Marine Corps, then McKinsey, CP Capital Partners and Semper Capital Management, then founder-CEO.
**Know before dialing:** a small broker-dealer gets into big deals mostly as a co-manager on syndicates, often through issuer diversity programs. The money market portal is a distribution business, not trading. Freshness flag: the site footer reads (c) 2022, but BrokerCheck shows the firm Active.

1. How does a firm CAVU's size earn its place in those syndicates?
2. What did the Marine Corps teach you that McKinsey didn't, and the reverse?
3. Why build a broker-dealer after Semper rather than stay on the asset management side?
4. How does the money market portal fit with the underwriting business?
5. What does someone early in their career do at CAVU day to day?
6. Red Bank is close to me. Is the team in the office, and would a short visit ever make sense? (Ask only if the call is going well.)
7. What should I be learning now to be useful to a firm like yours by next summer?

**Note:** planned first touch is 11-11 per his file, so he's the last of the five to hear from Kenneth unless the send order changes.
