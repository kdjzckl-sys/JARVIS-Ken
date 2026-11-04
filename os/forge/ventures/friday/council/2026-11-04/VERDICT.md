# FRIDAY: Pitch Council verdict (2026-11-04)

Chair: ANVIL (did not vote). Count: `tally.py` (tally.json in this dir). One round; a 0-7 split skips round 2.
Judged as a pre-revenue idea (Kenneth's all-ideas run, os/forge/2026-11-04-all-ideas-council.md).
The pitch was corrected before round 1. It had said Kenneth "runs it on his own calls", but the record shows it has never
been used in a real meeting (decision 2026-09-01 line 146; open P0 at inbox.md:207). All seven restatements describe the
same product, so the restate check passed.

## 1. Unresolved
- **Would its own builder use it?** Nobody knows, because it has never run on a real call. The open P0 (the fast lane sends
  live transcripts to third-party endpoints) forbids that until ultron clears it. Settled by graham's and jobs's test: after the
  P0 clears, Kenneth uses it on his next 8 real desktop calls and notes each time whether a live answer helped.
- **Can a connector-grounded answer arrive while it still matters?** The distinctive lane takes 22-67 s (README). jobs:
  "too late to count as a live moment." Unknown whether that can fall below ~5 s. That's an engineering question the council
  can't settle.
- **The legal footing of an assistant that's hidden from the other party.** FACTS.md cites an Otter class action over
  recording without consent, and some states require every party to consent. Nobody checked how that applies to a hidden
  overlay. It would need counsel before any outside user.

## 2. The call
**KILL, 0-7.** All seven HIGH. Not close. This kills FRIDAY *as a product for other people*. It says nothing about whether
Kenneth keeps it as a personal tool, and the P0 binds that use either way.

## 3. What would reopen it
A KILL has no 14-day test. These are listed because a real signal overrides a KILL (COUNCIL.md §1). The seats split into two
tests:
- **Founder pull first (graham, jobs):** once ultron clears the P0, Kenneth uses a live answer in at least 5 of his next 8 real
  desktop calls, and at least 2 recaps feed an actual follow-up.
- **Outside pull (andreessen, bezos, thiel, musk, hoffman):** at least 3 of 20 named people who run back-to-back calls and
  don't use JARVIS commit to pay about $20-30/mo for a one-page offer. Or 150+ waitlist signups and 10+ pre-orders from one
  channel (hoffman).
- The founder-pull test comes first. Without it, the outside test is a pitch for a product nobody has used.

## 4. Votes
| Seat | Vote | Conf. | Deciding reason (short) |
|---|---|---|---|
| graham | PASS | HIGH | Nobody wants it urgently, the founder included; it can't hear his handset cold calls; his real ask (post-call context) is a commodity |
| thiel | PASS | HIGH | No secret: the README calls it "the same idea as Cluely"; the connector edge is already sold by Zoom and shipped by Granola |
| bezos | PASS | HIGH | The only quotable customer is Kenneth, and that need is already met; what's unique (his fleet, stealth) doesn't travel or compound |
| jobs | PASS | HIGH | Never used in a real meeting; the fast moment is generic, the distinctive one takes 22-67 s; nothing cut |
| andreessen | PASS | HIGH | A big market whose budget already goes to bundled Zoom/Workspace AI; the hidden slice shows $5.2M ARR at its leader, plus free clones |
| hoffman | PASS | HIGH | Invisibility removes the category's only cheap acquisition loop (the visible bot and the shared recap); no channel, price or CAC |
| musk | PASS | HIGH | No cost edge at a floor set by free clones; once unowned requirements are deleted, only his own Auctus recap is left, an internal tool |

## 5. Protected dissent
None. Seven of seven voted PASS. No minority position exists to protect.

## 6. Opportunity cost (chair, non-voting)
Alt. Ego and Auctus are the compass's ranked bets, and FRIDAY appears in neither. The one real need on record is Kenneth's own
post-call context for Auctus follow-ups (his 10-21 ask through TORQUE). Several seats pointed out that an off-the-shelf
notetaker already meets that need at $0-20/mo. That is TORQUE's tooling call, not a venture. Two separate points stand
whatever this verdict says. The open P0 still binds any real-meeting use. And musk's vote cites Anthropic's Agent SDK terms as
barring third-party products from running on users' claude.ai subscriptions without approval. ANVIL hasn't verified that;
check it before FRIDAY goes to anyone but Kenneth.

## 7. Kill condition
**Kill condition:** FRIDAY stays parked as a venture unless, after ultron clears the inbox.md P0, Kenneth uses a live answer in at least 5 of 8 real desktop calls (the founder-pull test in §3). The outside-pull test opens only after that passes.
**Kill check:** 2026-12-04
