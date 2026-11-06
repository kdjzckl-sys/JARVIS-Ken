# DEFENSE-INTEL (MUSTER): Pitch Council verdict (2026-11-06)

Chair: ANVIL (did not vote). Count: `tally.py` (tally.json in this dir). One round; a 0-7 split skips round 2.
Judged as a pre-revenue idea (Kenneth's all-ideas run, os/forge/2026-11-04-all-ideas-council.md). Run dir dated 11-04, when the pitch was
written; clerk on 11-05, seats on 11-05 and 11-06.
**Advisory.** MUSTER stands on a ratified Kenneth decision (decisions/2026-10-13-warrant-muster-distribution-first.md, cited in the registry
status). So this KILL is an input to `/board`, not a park, and `tally.py --apply` writes the council field and leaves stage `prototype` alone.

Run conditions: the seats ran **sequentially**, gated per dispatch on AC power and two RAM reads 30 s apart (>= 1,500 MB). The run was split
across a session death (11-06 ~09:59) and a 12-hour gap between seat 2 (11-05 19:41) and seat 3 (11-06 08:03). Each r1 vote was sealed
byte-exact in `../.sealed-2026-11-04/` until all seven were in. At unseal 6/6 hashes matched their seal-time hashes (log:
os/forge/2026-11-04-all-ideas-council.md). musk ran last and was never sealed. The clerk found no pitch error to correct before round 1
($58.0B of $137.4B = 42%, 20 tickers, ~90-day lag, the 10-28 NO-READ all checked). All seven restatements describe the same product (a
ticker-mapped tape of DoD contract obligations from USAspending, ~90 days late, sold to buy-side and sell-side A&D analysts and defense-tech
investors), so the restate check passed.

## 1. Unresolved
- **Does anyone on the buy side want this, at any price?** Zero conversations are on record. Every buyer count is `UNSOURCED`
  (FACTS.md:39-42: distinct A&D sell-side analysts, buy-side A&D analysts and PMs, defense-tech investors). So is the pitch's core pain line,
  "an analyst rebuilds the entity-to-ticker mapping by hand every quarter" (FACTS.md:27). All seven falsifiers turn on what named buyers say
  or pay, and nobody has asked one.
- **Is there an information edge at all?** berkshire's event study is null at announcement (423 awards of $100M+, mean 2-day abnormal return
  -11bp, t -1.06). The one positive pocket (SMID, days 63-83) fails Bonferroni across ~30 tests (thiel). The pre-registered out-of-sample
  H-SMID test and the consensus-revision test (H1) have not been run, and H1 needs consensus data the box doesn't have. thiel, andreessen
  and musk each name these tests as a way to flip their vote. The council can't run them.
- **Can Kenneth reach 10 named A&D investors in two weeks?** Whether he holds any contact at an A&D desk, fund or defense-tech VC is UNKNOWN
  (graham, from FACTS.md §1/§5). The routes the seats name (Hall Street Fund/SMIF, Seton Hall alumni) belong to OUTCRY's institutional lane,
  not to forge.
- **The 2026-12-15 kill check is only "proposed".** It lives in TEST-PLAN.md, not in decisions/ (clerk flag; musk cites it as "TEST-PLAN's
  proposed kill check"). The ratified 10-13 decision itself requires a `/decide` entry naming what changes before any second window.

## 2. The call
**KILL, 0-7.** All seven HIGH. Not close. It kills MUSTER as pitched: a subscription feed sold on a 90-day-late tape, with no buyer contact and
no measured edge. The deciding facts recur across seats: ForcedAlpha already sells a same-day, ticker-mapped DoD tracker covering 40+ names
at $299/mo; Quiver ships a USAspending-to-ticker contracts dataset (748 equities) through QuantConnect; the data costs $0 to anyone; and the
only edge test so far is null. This verdict doesn't touch the ratified 10-13 terms: the 10-28 NO-READ stands as recorded, and any second
window still needs its own `/decide` entry.

## 3. What would reopen it
A KILL has no 14-day test. The tests are listed because a real customer signal overrides a KILL (COUNCIL.md §1). Six of seven seats converge
on **putting the tape, or a priced offer, in front of named buy-side A&D people within 14 days**. hoffman alone asks for a rerun of the posting
window. **Walls first:** every test below except thiel's desk half contacts a person. Each needs the `/decide` entry the 10-13 decision
requires for a second window, and Kenneth sends every message himself. Nothing here sends.
- **Hand delivery (graham, jobs):** the current tape reaches 10 named A&D investors (graham; buy-side, A&D sell-side, defense-tech VC
  associates). Passes if at least 3 ask to keep receiving it or ask when it ships, by 2026-11-19. jobs' variant: 5 target users in front of
  tape.html with no explanation. Passes if at least 4 of 5 reach the core moment within 30 s and at least 2 ask to forward it or for the next
  update, by 2026-11-20.
- **Pay (andreessen, musk, bezos):** a priced 30-day paid pilot at $300/seat/mo goes to 20 named buy-side A&D analysts or PMs; passes if at
  least 3 accept or sign an LOI (andreessen). A hand-built parent-resolved obligations CSV for SMID names goes to 3 buy-side analysts beside
  ForcedAlpha's free view; passes if at least 1 commits $300/mo or more and a weekly unit takes 2 h or less (musk). A one-page PR/FAQ that
  discloses the lag, the -11bp study and ForcedAlpha goes to 10; passes if at least 4 say unprompted they'd pay $300/mo or more and name what
  they'd stop using (bezos).
- **Edge (thiel):** run berkshire's pre-registered H-SMID out-of-sample test as written ($0, desk work). It must pass after correction, AND at
  least 5 of 20 named SMID A&D buy-side analysts must say in their own words that they lack modification-level obligation data by ticker and
  that Quiver, ForcedAlpha and BGOV don't provide it.
- **Channel (hoffman):** a 14-day window that actually runs (at least 14 of 16 staged posts, a working capture form, at most 10 founder-hours)
  and clears berkshire's GO floor (8,000+ impressions, 100+ form views) with at least 3 payer-role qualified signups.

## 4. Votes
| Seat | Vote | Conf. | Deciding reason (short) |
|---|---|---|---|
| graham | PASS | HIGH | No user pull and no hand-made route to users. MUSTER was chosen for Kenneth overnight (FACTS.md §5), 0 conversations, the core pain line UNSOURCED, any existing A&D contact UNKNOWN, and the event study is null |
| thiel | PASS | HIGH | No secret. Quiver already resolves USAspending to 748 tickers daily; ForcedAlpha maps the same-day announcements for $299/mo; HighGround raised $6.5M in the slice; the only positive pocket fails multiple-testing correction |
| bezos | PASS | HIGH | The customer outcome is missing. The tape's banner says "As of 2026-07-10, not today", the KPI cards are coverage stats, and many action cards are funding/admin modifications; nothing a PM would change a position on |
| jobs | PASS | HIGH | The core moment fails on first sight. The first thing shown is a ~90-day-late banner (the newest row is 119 days old), the "newest" cards are mostly admin mods, and the proposed fix adds a second source instead of cutting to one moment |
| andreessen | PASS | HIGH | No market pull and no budget line. The buyer pool is UNSOURCED, substitutes cost $239-300/mo or nothing, and with no price reaction at announcement funds have no reason to pay for a 90-day-late feed |
| hoffman | PASS | HIGH | No channel. The one named channel (founder posts) had a dated window and 0 posts; every channel Kenneth has worked shows 0 conversion; rows link out to usaspending.gov and the form reads [CONTACT TBD]; at ~$3k/yr there is no margin for a high-touch fund sale |
| musk | PASS | HIGH | No cost gap to close. The data is $0 and ForcedAlpha sells a daily ticker-mapped tracker for 40+ names at $299/mo; v1 is 90 days late on 20 tickers with no OTAs; the only edge test is null (-11bp, t -1.06) |

## 5. Protected dissent
None. Seven of seven voted PASS. No minority position exists to protect.

## 6. For Kenneth (chair-verified, not fixed here)
- The landing page carries "[CONTACT TBD]" and has no working form (clerk flag; hoffman). Any second window would read NO-READ again until
  that is fixed.
- If MUSTER continues at all, it continues as a content source under the 10-13 decision (jobs, musk). This verdict doesn't decide that.
  `/board` does.
