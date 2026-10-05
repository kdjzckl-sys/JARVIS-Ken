---
agent: extro
mode: campaign
date: 2026-10-05
supersedes: 2026-10-04-extro-daily-refire.md
network: s-and-t
people_count: 4
top_priority: Michael Carswell (send Wed 10-14, existing thread, owns the 08-15 pitch)
---

# extro re-fire: four send-ready S&T notes, full text

This brief covers the same four people as the 10-04 re-fire, and this time the message text is in it. You can send each one from this page without opening another file. All four are filed under `areas/network/connect/drafts/2026-10-04.md` and in each contact file. I rescored every message today with `py -3 os/career/outreach/cli.py score --stdin --level analyst`, and all four come back **SEND**. The gate is MASS ≤ 40 and SIGNAL ≥ 60. Nothing has been sent.

**Changed today:** I rewrote Waldron's closing line. It used to read "reading rivals from data is the version I've never seen", which doesn't parse. The new line still scores SEND 5/69. I also changed his self-intro line so it no longer repeats a sentence from Malik's draft word for word. Nobody new was sourced on this pass. Why is in the last section.

## Send order

| # | Send | Who | Seat | Channel | Length | Gate |
|---|---|---|---|---|---|---|
| 1 | **Wed 10-14** | Michael Carswell, SHU Stillman '26 | Corporate Treasury Analyst, Morgan Stanley | LinkedIn message, existing thread | 57 w / 331 ch | SEND 5/69 |
| 2 | **Tue 10-20** | Izaac Brook | US Rates Strategy Analyst (Desk Strategy), RBC Capital Markets | LinkedIn connection note | 41 w / **238 ch** (≤300) | SEND 5/69 |
| 3 | **Tue 12-01** | Michael Waldron, SHU Stillman '26 | CADP Analyst, Competitive Intelligence Insights, JPMorganChase | LinkedIn message (1st-degree since 2025-09-10, 0 messages) | 64 w / 387 ch | SEND 5/69 |
| 4 | **Tue 12-08** | Malik Olayiwola | Middle Market Banking & Specialized Industries Analyst, JPMorganChase | LinkedIn message (1st-degree since 2026-01-10, 0 messages) | 54 w / 337 ch | SEND 3/69 |

The two JPMorgan notes wait until December because JPM already has outreach booked from 10-08 to 11-17, and the rule is at most one JPM send per week. Waldron goes out first and Malik a week later, so the two never land in the same week.

---

## 1. Michael Carswell (Morgan Stanley), send Wed 10-14

**Why the opener is an apology.** Kenneth has exactly one message in this thread. On 2026-08-15 he pitched a side venture: "I started something new with a company ... Could you jump on a Zoom call with my trainer and me". Carswell never replied (`py -3 bin/network/linkedin_graph.py thread "Michael Carswell"`). If the next note asked about his seat and ignored that pitch, it would read as round two of the same pitch.
**Hook (rung 1, shared affiliation).** He's a Seton Hall Stillman grad, Class of 2026. He was Transportation Manager for the 2025 NCAA Men's Basketball East Regional and is now in Morgan Stanley corporate treasury. Source: https://www.shu.edu/news/celebrating-the-seton-hall-university-class-of-2026.html
**Give.** The FOMC walk-forward model (36 years of decisions, ordered-logit), which is the `fomc` give the queue asked for.

> Hey Michael,
>
> My August note pitched you a side venture. Wrong first message to send another Pirate, so I'm starting over.
>
> You went from running transport for the 2025 East Regional to corporate treasury at Morgan Stanley. How closely does treasury track the Fed path? I built a 36-year walk-forward FOMC model and can send it.
>
> Kenneth

**If he replies:** send the model link the same day and ask one follow-up about treasury's rate-hedging calendar. Don't ask for a call in that message.
**If he's silent:** send one follow-up (followup-t1) on 10-28 with something new in it, such as the model's call for the next meeting from `/fed`. Then stop.
**Don't:** use him as a route to D'Alessandro (Advancement-only) or Glory (pirate's open row, alumni pipeline row 829). The other Morgan Stanley send is Hoffman on 11-04. Keep the two at least 3 weeks apart.

## 2. Izaac Brook (RBC Capital Markets), send Tue 10-20

**Why him.** Blake Gwinn, RBC's Head of US Rates Strategy, is already in the CRM (`blake-gwinn.md`, md tier). His file is blocked on channel and says to try one alternative, not eight. Brook is that one alternative: a junior on the same desk, which matches the source-down-the-desk rule. Sources: listed as "US Rates Strategy Analyst (Desk Strategy)" in RBC's own archive at https://www.rbccm.com/en/insights/podcasts/macro-minutes-archive. FINRA BrokerCheck shows him active in NY, so he's still at RBC.
**Before sending:** search LinkedIn for "Izaac Brook RBC" and send this as the connection note.

> Hey Izaac, you're on RBC's US rates desk strategy team. I built a walk-forward ordered-logit model of 36 years of FOMC decisions. Where does a desk strategist's Fed call part ways with a model like that? Seton Hall Math Finance sophomore.

**If he accepts and stays silent for 14 days:** send one message with the model link. **If he hasn't accepted by 11-20:** don't send a second request. **If you can't find his profile:** treat RBC as having no working LinkedIn channel and park the file. Don't go looking for an eighth RBC name.

## 3. Michael Waldron (JPMorganChase), send Tue 12-01

**Hook (rung 1).** Stillman '26. He was VP of engagements for SHU's Consult Your Community chapter and turned a JPM corporate-analyst internship into a full-time offer. Sources: https://www.shu.edu/news/celebrating-the-class-of-2026.html. His seat comes from Kenneth's LinkedIn export (09-06): https://www.linkedin.com/in/michael-waldron-339257255
**Why December and low priority.** It isn't a markets seat, and pirate's row 830 says "not this semester." He's a 1st-degree Stillman alum inside JPM who has never been messaged, and that is what the note is for.

> Hey Michael,
>
> You led engagements for Seton Hall's Consult Your Community, then turned a JPMorgan internship into the corporate analyst program. What does the competitive-intelligence team hand leadership each week?
>
> I'm a Seton Hall Math Finance sophomore. I built a model of 36 years of Fed decisions, so reading a market from data is the part of your job I'd most like to understand.

**If he replies:** ask who he'd point a markets-curious Stillman student to inside JPM. That's the advocacy path into the S&T SA class. **If he's silent:** no follow-up. Park the file on 2027-01-15.

## 4. Malik Olayiwola (JPMorganChase), send Tue 12-08

**Hook (rung 4, his seat).** "Middle Market Banking and Specialized Industries Analyst, JPMorganChase", from Kenneth's export: https://www.linkedin.com/in/malikolay. This is the weakest hook in the batch, and I'm saying so. Searching his name only turns up an Everton footballer, a different person, so the note claims nothing beyond his seat. The line about Kenneth checks out against his own resume lines in `areas/career/apply-queue.md`: "screened 300+ lower middle-market targets" at Acquisition Network.

> Hey Malik,
>
> You're an analyst in JPMorgan's Middle Market Banking and Specialized Industries group. What makes a client "specialized industries" rather than plain middle market once you're covering it?
>
> I'm a Math Finance sophomore at Seton Hall. As an intern at Acquisition Network I ran 300-plus M&A target screens, all from the deal side.

**If he's silent:** no follow-up. Park the file on 2027-01-15.

---

## Before you send any of these

- The FOMC model shows up in three of the four notes. That's fine across three firms, but if any of them replies, the link has to open. Check that `/fed` loads before 10-14.
- I tested one fix and dropped it. I tried changing Malik's line to the exact resume wording, "screened 300-plus lower middle-market M&A targets", and the scorer dropped it to SIGNAL 59, a REWRITE. The current wording says the same fact and scores 69, so it stays.
- Two-minute habit: when you send one, add a dated line to that contact's Touchpoints. If you don't, the 10-28 and 11-20 follow-up triggers can't fire.

## Why no one new was sourced

Today's three goal-run passes already used up the public surfaces. They tried firm-spotlight searches at Jefferies, Guggenheim, Mizuho, Natixis and Daiwa, and found no citable individual. They tried the recruiter tier: names sit behind Handshake or Symplicity logins, and the only hit, Courtney Storz at Citi, comes from 2015 sources, so she was rejected (les-00039). And they tried looking up LinkedIn URLs for Brennan, Notaro and Becker, which search engines don't index. Running those searches again with nothing new to go on would cost money without telling us anything. What's actually blocking more volume is on the send side: 446 people are on file, and none of the drafts has been sent.

Sources: shu.edu Class of 2026 features (two pages), rbccm.com Macro Minutes archive, FINRA BrokerCheck, Kenneth's LinkedIn export (09-06), `linkedin_graph.py thread` (Carswell), `areas/career/apply-queue.md` (the Acquisition Network claim).
