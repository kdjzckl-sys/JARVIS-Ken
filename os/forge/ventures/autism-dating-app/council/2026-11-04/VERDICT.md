# Autism Dating App ("Plainly"): Pitch Council verdict (2026-11-04, seats run 11-04/11-05)

Chair: ANVIL (did not vote). Count: `tally.py` (tally.json in this dir). One round; a 0-7 split skips round 2.
Judged as a pre-revenue idea (Kenneth's all-ideas run, os/forge/2026-11-04-all-ideas-council.md).
**This verdict moves the stage.** The venture is forge-owned, at stage `idea`, with no ratified decision behind it, so a KILL parks it (`tally.py --apply`).

Run conditions: the clerk ran 11-04 16:07-16:18. The seats ran **sequentially with sealed votes**, across a reboot and two RAM holds: graham,
thiel and bezos on 11-04 17:07-17:16; jobs on 11-05 14:38 (its first dispatch on 11-04 stalled for 600 s and wrote no file, so it was redone
from scratch); andreessen, hoffman and musk on 11-05 14:41-14:53. Each r1 vote was sealed byte-exact in `../.sealed-2026-11-04/` until all
seven were in. At unseal 6/6 hashes matched their seal-time hashes (log: os/forge/2026-11-04-all-ideas-council.md); musk was last and never
sealed. All seven restatements describe the same product (an autistic-adult dating app matching on profile answers + location, a side-by-side
answer ledger, messaging/calls, tokens for another city), so the restate check passed.

## 1. Unresolved
- **Why Kenneth, and through whom?** The pitch's Problem, What they do today, Why now and Why him are all UNKNOWN (PITCH.md). No record ties
  him to the autistic community. Every seat's first gate is a named, reachable group of autistic adults in one metro. The council can't
  produce that group. Only Kenneth can say whether it exists.
- **How big is the leader, really?** The facts disagree by roughly an order of magnitude. Hiki's own claim is "350,000+ users across 100
  countries" (FACTS.md:18, CB Insights / CBS). thiel cites ~200k active. andreessen cites AppGoblin's estimate of ~27K MAU and under ~$20K/mo
  (crawled 2026-11-03/04). The chair didn't verify AppGoblin. If the small number is true, the market is smaller still. If the large one is,
  the network-density moat is stronger. Neither reading helps the pitch.
- **Do autistic adults pay for dating at all, and at what rate?** FACTS.md:97-99 has the single-and-looking share, use and pay rates, and the
  token price all UNKNOWN. The clerk's market arithmetic rests on an `UNSOURCED` general-population rate assumption (FACTS.md:101).

## 2. The call
**KILL, 0-7.** Six HIGH, one MEDIUM (bezos). Not close. The seats converge on three reasons:
1. **No route to dense local supply.** A dating app needs dense local supply on day one (graham, hoffman). No channel is named, and the
   biggest communities ban promotion (hoffman).
2. **Incumbents own the niche.** Hiki has a six-year head start, and Wable is funded and has a *Love on the Spectrum* cast endorsement
   (thiel, hoffman).
3. **The revenue line works against itself.** The token sells out-of-city search, which rivals bundle into premium tiers. It earns most where
   local supply is thin, against the flywheel (bezos, musk, andreessen). musk prices it at roughly 4 unlocks per payer (~$32 at $7.99) against
   $169-258 to acquire and verify a payer.

The prototype's one good moment, the word-for-word answer ledger, is stark's invention, not part of the pitch, and it works without any AI
(jobs, bezos). The pitch's "AI matchmaking" isn't built (the reasons are hand-written, prototype/BUILD-NOTE.md) and is a commodity (thiel).

## 3. What would reopen it
A KILL has no 14-day test. These are listed because a real customer signal overrides a KILL (COUNCIL.md §1). **Walls:** every test below
contacts real autistic adults, a group where the record shows no tie and the consent of the people contacted matters. Run none of them
without Kenneth choosing to, and only through channels whose organizers consent (bezos, thiel).
- **Supply first (graham, musk), the convergent cheapest test:** a concierge version in one metro, with no app. Name 10 reachable autistic adults
  (or 1-2 organizers who will introduce him) on day 1, collect the 9 answers by hand, and hand-match them with the ledger. Pass: at least 3 of 10
  ask to be introduced and at least 1 introduction is mutual (graham). musk's money version adds an ID/video check, 20 registrants at $5 or less
  cash each, and at least 3 paid out-of-area unlocks at $8 or more.
- **Secret (thiel), zero contact for days 1-3:** code the 200 most recent 1-2 star Hiki/Wable reviews. Pass if at least 25% name a failure the
  ledger fixes (mismatched expectations), not thin supply, safety, bugs or price.
- **Offer (bezos, jobs):** a one-page PR/FAQ with safety and verification answered, shown to 10 single autistic adults. At least 4 say
  unprompted that they'd switch or pay, and name what they'd stop using (bezos). Or watch 5 use the prototype unguided: at least 4 of 5 read a
  ledger row without help, and at least 2 ask to share it (jobs).
- **Channel and price (hoffman, andreessen):** one named channel puts 60+ self-identified autistic adults within 25 miles of one metro on a
  waitlist at $5 or less each in 14 days (hoffman). Or a priced landing page reaches 300+ targeted adults: at least 15 emails, plus at least
  5 refundable $5 token pre-orders (andreessen).

## 4. Votes
| Seat | Vote | Conf. | Deciding reason (short) |
|---|---|---|---|
| graham | PASS | HIGH | Not noticed in his own life: no community tie on record, "why him" UNKNOWN. The urgent demand already goes to Hiki, Wable, Atypikoo and Haik. He can't name 10 autistic adults inside one 25-mile radius, or a way to reach them by hand |
| thiel | PASS | HIGH | No secret, and the small starting market already has a leader. Local network density, the one monopoly source in dating, compounds for incumbents. The token mechanic is an incumbent feature, and the "AI" is unbuilt and commoditizing. 0 of 7 *Zero to One* questions strong |
| bezos | PASS | MEDIUM | No customer to write the press release for. Safety, this population's most-cited pain, is absent. The one felt benefit (the ledger) came from the builder. Out-of-city tokens earn most where local supply is thin, against the flywheel |
| jobs | PASS | HIGH | Nothing was cut: AI matching, messaging, calls and tokens, with Problem, Why now and Why him UNKNOWN. The ledger, the prototype's one good moment, works without AI and sits under a paid place-picker on the first screen |
| andreessen | PASS | HIGH | Seven years and 4+ dedicated apps haven't pulled this market. Leader Hiki is at ~27K MAU and under ~$20K/mo (AppGoblin, seat-cited, unverified by chair). The US pool is $20-35M/yr even on the clerk's UNSOURCED assumption. Rivals bundle what the token sells |
| hoffman | PASS | HIGH | No channel can build dense local supply in even one metro. His consumer channels show 0 posts, 0 impressions and 0 signups so far. The main Reddit communities ban promotion. Incumbents own the network and the word of mouth |
| musk | PASS | HIGH | The unit economics fail. A token caps revenue at ~4 unlocks per payer (≤ ~$32 at an assumed $7.99), against $169-258 to acquire and verify a payer. Breaking even needs a token above a month of Hiki Premium or a pay rate 5-8x the freemium median |

## 5. Protected dissent
None. Seven of seven voted PASS. No minority position exists to protect.

## 6. Opportunity cost (chair, non-voting)
compass.md ranks Alt. Ego as the biggest bet and Auctus as the cashflow engine. Its 90-day markers are Auctus's call ramp and Alt. Ego's
Instagram reach. This idea appears in neither, and it would add a second consumer cold-start next to Alt. Ego's own, on a population where
Kenneth has no route in. Parking it costs nothing: the prototype stays on disk (`prototype/`), and the idea stays on the wheel.

**Prototype finding, verified by the chair:** it renders (11-04 16:05, headless, 414 px: 0 page errors, 0 failed requests; render/), and it
shows the pitch's three parts. One gap against the pitch: the "AI" match reasons are hand-written (prototype/BUILD-NOTE.md). No model runs.

## 7. Kill condition
**Kill condition:** Parked. It reopens only on a named, reachable group of at least 10 autistic adults inside one 25-mile radius, or a
consenting organizer who will introduce Kenneth to them, plus a passed test from §3 (graham's concierge test first). A re-pitch without
that is forum shopping (COUNCIL.md §7.6).
**Kill check:** 2026-12-05 (one month: reopen or leave parked; the registry keeps the record either way)
