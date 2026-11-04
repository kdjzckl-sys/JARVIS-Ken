# Hoffman lens — round 1

**Restatement:** A browser-based paper-trading simulator in which S&T and markets candidates practise market making and parent-order execution on one synthetic, calibrated limit order book, then get a debrief that scores the decision (spread capture net of adverse selection, implementation shortfall, a luck gate) rather than the P&L.

Lens: *Blitzscaling* (Hoffman and Yeh, 2018), which names market size, distribution, gross margin and network effects as the growth factors, and product/market fit and operational scalability as the limiters. Also the *Masters of Scale* theme that distribution gets designed before launch, not discovered after it. This seat's question is distribution and scale only. Whether the product is good, whether the market is big, and whether Kenneth should be the one building it belong to other seats.

## Through this lens

**1. What exact channel gets the first 100 users, and has Kenneth shown he can work it?**
The pitch names no channel. "Who outside Kenneth would use it: UNKNOWN" (PITCH.md). The only channel action on record for this product is a LinkedIn post drafted on 10-20. It's still "DRAFT, READY. Kenneth posts by hand", and nothing on disk shows it was published (FACTS.md §5). It's also aimed at "people who actually trade", meaning desk professionals giving feedback, not the candidates who would use or pay (os/career/posts/2026-10-20-trading-floor.md line 10). One channel does have evidence behind it: student finance societies. The incumbent ran 1,461 students through 49 of them (FACTS.md §1), and Kenneth sits inside that channel as HSF Co-VP and a member of four other clubs (FACTS.md §5). He hasn't run it for this product. His record on getting outside users to products he built himself is zero in all four cases: Interview Desk "no outside users", Sales Trainer "0 reps logged", WARRANT "Still 0 conversations", MUSTER "0 customers, 0 conversations" (FACTS.md §5). The 31% alumni reply rate came from asking for recruiting calls. That channel has never delivered a user to a product.

**2. Does it spread itself, or does every user cost a sale?**
It doesn't spread. The code in app/, components/, lib/ and hooks/ has no share, invite, seed-in-a-link, leaderboard, multiplayer or accounts. All state sits in browser localStorage (hooks/useSessionLedger.ts, usePlayer.ts, useCampaign.ts). The "one shared limit order book" is shared between the player's own two seats ("The orders your execution desk sends arrive as flow your market-making desk has to price", README line 7), not between players, so there is no network effect. Seeded, replayable tapes are exactly what a fair head-to-head challenge needs, but today the seed is typed by hand in a drawer. The competitors do spread: TradingInterview has multiplayer tournaments and a 16-country inter-society competition, RITC draws 35-40+ universities, and Jane Street gives Figgie away (FACTS.md §1, §4). This matches the seat's instant-PASS pattern: no virality where competitors have it.

**3. What's the gross margin at scale, and can it fund paid distribution?**
The percentage margin is high, because the engine runs client-side with no backend (FACTS.md §6, "No accounts, no database"). The dollars are small. Price and payer are UNKNOWN (PITCH.md). The comparable price is about $130 for six months (FACTS.md §1), from a user who leaves once they land a seat. The B2C arithmetic tops out at $0.75-1.87M a year, and the shares behind it are UNSOURCED (FACTS.md §2). Two walls stand before the first dollar: Vercel Hobby is non-commercial, and Yahoo's terms are open as P2-4 (FACTS.md §4, §6). That can't fund buying users. The B2B route, a $15k site licence like StockTrak's or an institutional deal like RIT's (FACTS.md §1), is a high-touch academic sale, and Kenneth has no record there.

**4. Is the market winner-take-most, and is speed possible on Kenneth's hours?**
No. It's a small, fragmented prep niche. The incumbents have been there since 2020, and the employers give their own sims away free (FACTS.md §1). *Blitzscaling*'s case for trading efficiency for speed doesn't apply, because there's no prize at the end to justify it. Speed isn't available anyway: the YC W27 file says "Auctus comes first" with a leave of absence ticked Yes, his evenings already go to other projects, and his hours per week are UNKNOWN (FACTS.md §5; PITCH.md).

**5. What breaks first at 10x users?**
Compute doesn't break, since it's client-side. Measurement breaks first. There are no analytics, so 10x couldn't even be seen (FACTS.md §5, §6). Next come the licence and data walls the moment it charges. Then there are no accounts, so progress dies with the browser and a club or cohort can't be run on it. The desk is desktop-only above 1024 px (FACTS.md §6). All support goes to one student mailbox through a mailto link (lib/feedback.ts). Delivery doesn't grow with Kenneth's hours, which is a real plus. Distribution does: every club needs him to show up in person.

**Credit where due.** It launched early: it went public on 10-20 with no login (FACTS.md, corrections), and this lens rewards that. But it has been live 15 days with no instrumentation, and the one channel action was never taken, so the launch has taught nothing about distribution.

## The deciding reason

The pitch names no first channel, and the product has no way to spread. The incumbent's distribution is exactly what Trading Floor lacks: multiplayer competitions run through student societies. Kenneth has tried four times to get outside users onto a tool he built and got zero each time. The one channel action drafted for this product was never taken and aims at professionals, not buyers. The margin is high as a percentage but too small in dollars to buy users. On distribution, nothing in this record earns time beyond his own prep.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "A browser-based paper-trading simulator in which S&T and markets candidates practise market making and parent-order execution on one synthetic, calibrated limit order book, then get a debrief that scores the decision rather than the P&L.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'Who outside Kenneth would use it: UNKNOWN.' No channel named.",
    "FACTS.md §5: LinkedIn feedback-ask post drafted 10-20, 'DRAFT, READY. Kenneth posts by hand'; no repo record that it was ever posted",
    "os/career/posts/2026-10-20-trading-floor.md line 10: the post targets 'people who actually trade' (desk professionals), not candidates who would use or pay",
    "FACTS.md §5: Interview Desk 'no outside users', Sales Trainer '0 reps logged', WARRANT 'Still 0 conversations', MUSTER '0 customers, 0 conversations'",
    "FACTS.md §1: TradingInterview runs multiplayer tournaments and Global Market Making Games across 49 societies in 16 countries, 1,461 students; RITC 35-40+ universities; Figgie free from Jane Street",
    "prototype: no share, invite, seed-link, leaderboard, multiplayer or accounts in app/, components/, lib/ or hooks/; all state in localStorage (hooks/useSessionLedger.ts, usePlayer.ts, useCampaign.ts)",
    "prototype: README line 7, the shared book is shared between the player's own two seats, not between players",
    "prototype: lib/feedback.ts, feedback is a mailto to one student address; FACTS.md §6, no analytics, so outside use cannot be measured",
    "FACTS.md §2: B2C arithmetic $0.75M-$1.87M/yr at $129.95 per buyer, shares UNSOURCED",
    "FACTS.md §4, §6: Vercel Hobby licensed non-commercial; Yahoo terms P2-4 open, both block charging",
    "FACTS.md §5: YC W27 file, 'Auctus comes first', leave of absence = Yes; hours per week UNKNOWN"
  ],
  "falsifier": "A channel Kenneth actually runs pulls outside players with no further push from him: 25 or more distinct people outside his immediate circle complete a session from one club or post action within 14 days, or players pass a seed on to people he never contacted, or a club other than HSF asks to run it.",
  "kill_condition": "By 2026-12-05 (the project file's own check date), fewer than 25 outside people have completed a session through a channel Kenneth actually ran, and none of them has brought in another player. Then the product idea is dead, and Trading Floor stays his prep tool and an interview credential.",
  "test": "14 days, at most 6 hours of Kenneth's time, $0. Kenneth, not any seat, runs one seeded-tape challenge through HSF and one other SHU finance club: one scenario, one seed, players paste their debrief score into the existing debrief feedback mailto, which already carries scenario and seed. Pass: 25 or more distinct outside players submit, AND 5 or more of the submissions come from people outside those two clubs who got the seed second-hand. Kill: fewer than 10 submissions.",
  "changed": false,
  "new_evidence": ""
}
```
