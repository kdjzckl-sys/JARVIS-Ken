# Graham lens — round 1

Lens: `os/altego/vc-council/lenses/graham.md`, built from paulgraham.com essays. This is a lens on those essays, not Graham's view.

**Restatement:** A 30-minute daily founder loop for 10-22 to 10-31: one reel, 10 tagged sends, comment replies and a scoreboard read, plus funnel fixes (sign-in wall removed, easiest prompt first, share as the main action). It bets that more top-of-funnel volume through a shorter funnel produces at least 10 tagged intake starts.

## Through this lens

**1. How many people did Kenneth sit next to while they took the test?** Zero, as far as the record shows. Nothing in the plan or FACTS.md logs a single observed session. *Do Things That Don't Scale* says the step founders resist most is recruiting users one at a time by hand, and that the move is to set the product up for the person yourself (the Collison installation) rather than ask them to try it. The engine's daily loop (GTM §3) gives 15 of its 30 minutes to filming and posting, into an Instagram account with "no data at all" (FACTS §4, PLAYBOOK line 9). It gives 10 minutes to sending links. Neither involves watching anyone. Campus surfaces rank fourth and get two QR placements, which is still a broadcast.

**2. The one weekly number, and did it grow 5%+?** The plan tracks five numbers. SB line 15 names the right one: finishers from non-friend tags, 25 by Nov 1. *Startup = Growth* says to pick one number. At a base of 1 finisher (FACTS §1, n=1), a weekly growth rate means nothing yet. The usable number this week is a count, not a rate.

**3. Which ten users love it?** Unknown. There are 0 real-user fit-check labels (FACTS §5, line 24) and 0 card shares (FACTS §1). The plan has no step that would identify even one user who loves it.

**What the funnel says (GTM line 37, 30 days):** 72 landings, then 27 CTA taps, then 24 hit the sign-in wall, then 15 starts, then 6 finishers. Only the 72 is n≥30. Prompt 1 lost 5 of 11 (n=11). The biggest measured losses come before anyone has judged the test's promise. Pushing reel volume into those losses repeats what *Do Things That Don't Scale* warns against: pouring launch traffic onto a product before the founder has learned, one person at a time, where people stop.

## The one change

Replace the 15-minute film-and-post slot with **sit-alongs**. Each day, hand the phone to 3 people Kenneth is physically with (dorm, class, E-Club, Unity) and watch them through prompt 2, where the measured leak ends (FACTS §3: everyone past prompt 2 finished). That takes about 5 minutes each. Log three things per person: the second they hesitate, the moment they quit if they do, and their exact words. That gives 27 or more observed starts by 10-31. Keep the 10 tagged sends. Ship the two built fixes first (W3.5 and W4 are one deploy away, GTM lines 28–29). Hold the reels until 10 sit-alongs are logged.

## Volume, hook or promise?

**Other: friction you can see, and only hand-recruiting shows it.** Volume can't be the answer while 62% leave the landing and 38% are lost at the wall (GTM line 37). The hook can't be tested on an account with zero posts. Whether the promise is the problem is unknowable until someone has watched real strangers reach prompt 1. After about 20 sit-alongs, the watching itself will show whether it's the hook or the promise.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "A 10-day, 30-min/day founder loop (1 reel, 10 tagged sends, replies, scoreboard) plus deployed funnel fixes, betting that more top-of-funnel volume through a shortened funnel yields 10+ tagged intake starts by 10-31.",
  "vote": "CHANGE",
  "confidence": "MEDIUM",
  "evidence": [
    "GTM §3: 15 of the 30 daily minutes go to film+post; 0 minutes to watching a user take the test",
    "FACTS §4 / PLAYBOOK line 9: Alt. Ego has posted 0 reels; Instagram has no data at all, so the lab effects are external and measure views, not conversion",
    "GTM line 37 (30d): 72 landings -> 27 CTA -> 24 wall -> 15 starts -> 6 finishers; 62% leave the landing, 38% lost at the wall (only n=72 is >=30)",
    "FACTS §3: 5 of 11 lost at prompt 1; everyone past prompt 2 finished (n=11, n=5)",
    "FACTS §5 line 24: 0 real-user fit-check labels; FACTS §1: 0 card shares, 1 finisher in 7d (n=1)",
    "GTM lines 28-29: sign-in wall removal and prompt-1 fix are BUILT, not deployed"
  ],
  "one_change": "Swap the daily 15-min film+post slot for 3 in-person sit-alongs a day (hand over the phone, watch through prompt 2, log hesitation, quit point and their words); 27+ observed starts by 10-31; deploy W3.5 + W4 first; hold reels until 10 sit-alongs are logged. Keep the 10 tagged sends.",
  "falsifier": "If the reel lane as written produces 25+ tagged non-friend intake starts by 10-31 with a finish rate of 40% or better, broadcast was already working and the sit-along slot cost real reach.",
  "kill_condition": "By 2026-10-31: with W3.5 and W4 deployed and 20+ logged sit-alongs, if fewer than 10 of those 20 reach the reveal, the test's length or promise is the problem and this engine is dead; v3 changes the offer, not the channel.",
  "fix_is": "other",
  "changed": false,
  "new_evidence": ""
}
```
