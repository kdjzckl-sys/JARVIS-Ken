# Gurley lens — round 1

Reasoning lens built from Bill Gurley's published work. It is not Gurley and doesn't speak for him.

**Restatement:** A 10-day, $0, 30-minute-a-day loop (one founder reel a day, 10 tagged warm sends a day, 2 event QRs, plus funnel-friction fixes) that bets on organic founder video and warm sharing being enough to put strangers through the ~36-answer intake and onto the Origin Card, judged by "tagged starts ≥ 10" on 11-01.

## Through this lens

The essay "All Revenue Is Not Created Equal" (*Above the Crowd*, 2011) ranks organic demand, meaning customers who arrive without heavy spend or pushing, among the things that separate high-quality growth from low-quality growth. "On the Road to Recap" (2016) warns against metrics built to impress a financing event. Both apply here.

1. **Of the people who finish, how many came unasked?** The engine can't tell you. Its kill condition counts *tagged starts* (GTM §5 line 95), and 80 of the tagged inputs are warm sends Kenneth makes by hand (GTM §2 #2, §5). Ten starts can come entirely from people he asked. The earlier 42-view / 15-start / 6-complete week happened with 0 reels ever posted (FACTS §1, §2), so that traffic was almost certainly asked too. Counts also still include founder and test sessions (FACTS §1, SB line 4).
2. **Paid creators:** gated until prompt-1 submits clear 70% (GTM §2 #8). That's right. Nothing is bought yet, so the risk is friend-driven traction, not bought traction.
3. **Share events or finishers from shares?** The scoreboard reads "card shares / finishers" (GTM §5). That counts share *events*. The number that matters is starts and finishers arriving on `?c=` links, and nobody reads it.

The worst outcome is that 11-01 posts "12 tagged starts", the engine passes its own check, and the same line goes into the YC and speedrun applications (GTM line 96) while the real organic number is 0. That would be a manufactured metric.

Two more points sit inside my function. Reel traffic currently can't get past Google sign-in inside Instagram's browser (GTM W3.5). Until that fix ships, the reel channel's organic number is structurally zero, and reading it tells you nothing about the hook. Every funnel figure here is n < 30 (13 landings, n=11 at prompt 1, 1 finisher), and the reel-lab effects measure views on other accounts, not conversion (FACTS §4).

## The one change

Split the scoreboard and the kill condition by source. **Asked:** Kenneth's `ep110`/`ep120` sends and the event QRs. **Unasked:** reel, bio and brand tags, plus `?c=` card links Kenneth didn't send. Kill on *unasked starts* and *finishers from `?c=`*, not on total tagged starts. Exclude founder and test sessions. Start the reel clock only once the sign-in-wall fix is live. Report both numbers, separately, in YC and speedrun. This is a change to filters in `scoreboard.mjs`, it costs no extra founder minutes, and the tags already exist.

## Volume, hook or promise?

None of the three can be read yet. The current instrument blends asked and unasked traffic, and the wall blocks the reel path entirely, so the fix is **other: the measurement and the wall**. Once both are clean, unasked starts under 10 after 10 reels points to the promise, not volume. The asked lane will produce some starts whatever happens, and that proves only that friends are kind.

## The deciding reason

The engine's pass/fail number can be met entirely with traffic Kenneth asks for, and it is scheduled to become the traction line in two applications. Run as written, it can't answer the one question it exists to answer: does anyone come unasked? So run it, but change the scoreboard first.

```vote
{
  "seat": "gurley",
  "round": 1,
  "restatement": "A 10-day $0 founder-run loop (daily reel, 10 warm tagged sends/day, 2 event QRs, funnel-friction fixes) betting that founder video plus warm sharing gets strangers through the 36-answer intake and onto the Origin Card, judged on tagged starts >= 10 by 11-01.",
  "vote": "CHANGE",
  "confidence": "MEDIUM",
  "evidence": [
    "GTM §5 line 95: kill condition is 'tagged starts still under 10' after 10 reels AND 80 sends; the 80 warm sends alone can satisfy it (asked traffic)",
    "GTM line 96: the same numbers go into the YC (11-02) and speedrun (11-01) applications as the traction line",
    "GTM §5 output table: reads 'Card shares / finishers' (share events), not starts/finishers arriving via ?c=",
    "FACTS §1 / SB line 4: counts include founder/test sessions until G-2 lands; all funnel n < 30 (13 landings, n=11 at prompt 1, 1 finisher)",
    "FACTS §1-2: the 42-view/15-start/6-complete week happened with 0 reels ever posted, so that traffic was not reel-driven",
    "GTM W3.5: Google sign-in is refused inside Instagram's in-app browser, so reel traffic can't reach prompt 1 until the guest-flow fix ships (BUILT, needs ultron gate + deploy)",
    "FACTS §4: reel-lab effects are external accounts, views not conversion, n=14 / n=6"
  ],
  "one_change": "Split scoreboard.mjs and the kill condition by source: Asked (ep110/ep120 sends + event QRs) vs Unasked (reel/bio/brand tags + ?c= card links Kenneth didn't send); exclude founder/test sessions; kill on unasked starts and ?c= finishers, start the reel clock only once the sign-in-wall fix is live, and report asked and unasked separately in YC/speedrun.",
  "falsifier": "If by 10-31 the split shows unasked starts >= 10 and at least 1 finisher arriving on a ?c= link Kenneth didn't send, or shows unasked traffic making up most starts so the blended number told the same story, the split added nothing and BACK was the right vote.",
  "kill_condition": "By 2026-11-01: fewer than 10 unasked intake starts (reel/bio/brand/?c= tags, excluding Kenneth's sends, QRs and test sessions) after 10 reels posted with the sign-in-wall fix live means organic pull is absent; v3 changes the test's promise, not the volume.",
  "fix_is": "other",
  "changed": false,
  "new_evidence": ""
}
```
