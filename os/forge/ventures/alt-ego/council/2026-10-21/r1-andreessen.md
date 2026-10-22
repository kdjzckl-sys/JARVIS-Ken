# Andreessen lens, round 1

**Restatement:** A 30-minute-a-day, $0 founder loop for 10-22 to 10-31 (10 reels, 80 tagged sends, 2 event QRs, plus deploying the funnel-friction fixes). It bets that Alt. Ego's ~36-answer identity test has a volume problem, not a pull problem.

## Through this lens

Lens corpus: "The Only Thing That Matters" (pmarca, 2007) puts market and product/market fit ahead of everything else, and says you can feel fit when it arrives because users pull the product out of you. If you have to ask whether you have it, you don't.

**1. Is anyone pulling?** Not measurably. In the last 7 days there were 13 landings and 0 starts (FACTS §1, n<30). Over 30 days, 62% of the 72 landings left before the CTA (GTM §1 line 37). There are 0 card shares and 0 real-user fit-check labels (FACTS §1, §5). The one pull-like signal is depth: everyone past prompt 2 finished all 37 screens (FACTS §3, **n=5**). People who commit stay. Strangers don't commit. That reads as a problem with the promise at the door, not only a reach problem. Volume can't tell those two apart, because 0 reels have ever been posted (FACTS §2).

**2. Strongest segment?** I can't answer this from the data. FACTS carries no split by segment. The 80 sends go to Kenneth's warm-not-close network (GTM §2 #2), so the segment gets picked by who's convenient, not by evidence.

**3. What I would change about the promise:** I'd test it now instead of deferring it to v3. As written, the engine's only A/B/C is on the reel's first frame (GTM §6). That measures views, not conversion (FACTS §4, decision 10-08 line 54). It also runs at ~60% power with ~27% false positives (FACTS §4). So the engine will spend its 10 days learning about reach, then name "the promise" as the fix on 11-01 without ever having tested it. The 80 sends are the cleanest conversion instrument it has, and they're aimed at nothing.

Under this lens the engine isn't "scaling distribution before pull" (the KILL trigger). At $0 with paid creators gated (GTM §2 #8), it's the minimum probe. So I vote CHANGE, not KILL. One caveat: reel traffic cannot get past Google OAuth inside Instagram's browser until W3.5 ships (GTM §1, W3.5). Any reel posted before that deploy measures nothing about pull.

## The one change

Split the 80 tagged sends into two promise arms of 40 each, with two `?via=` tags, the same 10 a day, and no added time. Arm A uses today's offer, the deep 12-archetype read. Arm B uses a promise built for the first 60 seconds: one easy sentence that gets an early read, and a card to send a friend. Drop the reel A/B/C to a single hook. The thing to read is tagged finishers per arm, not starts.

## Volume, hook or promise?

**Promise.** 62% leave the landing before they meet any friction, and those who get past prompt 2 all finish (n=5). So the product holds people it has already earned and fails to earn strangers. The Instafest comparable (FACTS §6) pulled with zero typing and an instant social object. Alt. Ego asks for ~25 minutes before it pays anything back (FACTS §5). Every n here is under 30, so this is directional.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "A 10-day, 30-min/day, $0 founder loop (10 reels, 80 tagged sends, 2 QRs, plus funnel-friction deploys) betting Alt. Ego's 36-answer identity test has a volume problem rather than a pull problem.",
  "vote": "CHANGE",
  "confidence": "MEDIUM",
  "evidence": [
    "FACTS.md §1: 13 landings, 0 intake starts, 1 finisher in 7d (n<30)",
    "GTM §1 line 37: 72 landings, 27 CTA taps (62% leave the landing), 15 starts, 6 finishers over 30d",
    "FACTS.md §3: everyone past prompt 2 finished all 37 screens (n=5)",
    "FACTS.md §1/§5: 0 card shares, 0 real-user fit-check labels",
    "FACTS.md §4: reel effects measure views, not conversion; 5v5 hook test ~60% power, ~27% false positives",
    "GTM §1 W3.5: Google sign-in is a dead end inside Instagram's in-app browser until the guest-flow fix deploys",
    "FACTS.md §6: Instafest pulled with no typed input and an instant shareable output"
  ],
  "one_change": "Split the 80 tagged sends into two 40-send promise arms on separate ?via= tags (A: today's deep-archetype offer; B: 'one sentence, early read in a minute, send your card to a friend'), drop reel A/B/C to a single hook, and read tagged finishers per arm, so the promise gets tested by 10-31 instead of deferred to v3.",
  "falsifier": "By 10-31, with W3.5 and W4 deployed and all 80 sends out, both arms finish within 1 of each other AND the combined tagged finishers reach 10 or more: then the promise isn't the binding constraint, and the engine as written (volume plus hook) was right.",
  "kill_condition": "By 2026-11-01, if 80 tagged sends (both promise arms) produce fewer than 5 non-founder finishers and 0 friend-link (?c=) starts, then no pull exists for the current or the short promise. Stop GTM spend and rework the offer before any further distribution.",
  "fix_is": "promise",
  "changed": false,
  "new_evidence": ""
}
```
