# Chen lens — round 1

**Restatement:** A 10-day, 30-min/day founder engine (1 reel/day, 10 tagged one-to-one sends/day, 2 event QRs, plus funnel fixes) that bets on pushing more top-of-funnel traffic into Alt. Ego's ~36-answer identity test to get tagged starts and finishers by 10-31.

## Through this lens

Reasoning from *The Cold Start Problem* (the atomic-network and hard-side sections), "The Law of Shitty Clickthroughs" (andrewchen.com, 2012) and his viral-factor essays on andrewchen.com. Paraphrased, not quoted.

**1. Atomic network.** The engine doesn't name one. Its 80 sends go to "warm-not-close people" one at a time (GTM §2 item 2). That spreads the seed thin when it should be concentrated. In the Cold Start framing, a comparison product only becomes "stable" when a small group has *all* taken it and can compare results. A friend group of 5 who all have archetypes is that unit. Eighty scattered individuals are eighty dead ends. The dense groups Kenneth already sits in (E-Club, Unity Trendsetters, group chats under the reserved `ep120` tag) show up as items 2 and 4 in the plan, but never as the target.

**2. Loop or funnel.** As written this is a funnel: reel, landing, intake, reveal. The only loop links are W7 friend-challenge and W8 friend landing, and both are "spec" (GTM table W7–W8; FACTS §2). Card shares are 0 out of 1 finisher, which is "unmeasured, not zero" (FACTS §3, n=1). Viral factor needs both halves: invites per finisher × conversion per invite. The conversion half is the weak one. A friend who lands on a card is asked for ~25 minutes and 36 answers (FACTS §5). Instafest's invite cost was one Spotify login (FACTS §6). Neither half has been measured, so k is unknown. A loop with no measured link is a funnel.

**3. Channel decay.** Generic personality-quiz reels are a crowded channel, which is exactly where the clickthrough law says returns are worst. The 7.88x/3.09x lab effects are external, measure views rather than conversion, and Alt. Ego has 0 IG data (FACTS §4; n=14, n=6, n=9 for the key cells). Worse, W3.5 says Google OAuth refuses Instagram's in-app browser, so until feat/funnel-friction is gated and deployed, reel traffic **cannot** start the test. Ten reels before that deploy buy nothing. The channel that is still early for Alt. Ego is in-person groups and group chats, where clickthrough runs on trust rather than on a feed.

## The one change

Stop counting 80 one-to-one sends. Seed **3 atomic networks** instead: 3 group chats or club rosters of 5–10 people. The ask in each is "everyone take it this week, then we compare cards." The CTA is the live `?c=` link with the W8 line ("X got The Sovereign. What would you get?"), which is copy only. Measure per group: members started, members finished, and cards shared per finisher. Same 10 minutes a day. Reels continue but come second, and only after the sign-in wall and prompt-1 fixes are live.

## Volume, hook, or promise?

**Promise.** More volume on a decaying channel, aimed at a funnel with no loop, is the plan Chen's work warns against. A better first frame fixes only the top of a 7-surface path. The fix is what the test promises: change it from "learn who you are, alone, in 25 minutes" to "find out how you compare with your friends." That comparison is the reason a second person in the group shows up.

```vote
{
  "seat": "chen",
  "round": 1,
  "restatement": "A 10-day, 30-min/day solo-founder engine (daily reel, 10 one-to-one tagged sends, 2 event QRs, funnel fixes) betting that more top-of-funnel traffic into a ~36-answer identity test yields tagged starts and finishers by 10-31.",
  "vote": "CHANGE",
  "confidence": "MEDIUM",
  "evidence": [
    "GTM W7-W8: friend-challenge and friend landing are 'spec'; the only loop links are unbuilt",
    "FACTS §1/§3: card shares 0 of 1 finisher, 'unmeasured, not zero' (n=1)",
    "FACTS §5: live intake still 36 answers, ~25 min, so conversion per invite is the weak half of k",
    "FACTS §6: Instafest spread via friends' story reposts with a one-login input",
    "GTM W3.5: Google OAuth fails in Instagram's in-app browser, so reel traffic can't start until feat/funnel-friction deploys",
    "FACTS §4: reel-lab effects are external, views not conversion, 0 IG data (n=14 / n=6 / n=9)",
    "GTM §2 item 2: 80 sends are one-to-one to warm-not-close people, with no group or atomic-network target"
  ],
  "one_change": "Replace the 80 one-to-one sends with seeding 3 atomic networks (3 group chats or club rosters of 5-10 people), each asked to all take it this week and compare cards, using the live ?c= link with W8 copy as the only CTA; measure starts, finishes and shares per group. Reels continue but come second, after the sign-in-wall and prompt-1 fixes are live.",
  "falsifier": "By 10-31 the one-to-one sends plus reels produce at least 10 tagged starts and card shares per finisher of at least 0.5 with no group seeding, OR the 3 seeded groups produce fewer finishers per invite than the one-to-one sends.",
  "kill_condition": "By 2026-10-31, if none of the 3 seeded groups has 3+ members who finished and compared, and measured shares-per-finisher x friend-landing-to-finish is below 0.2, the comparison loop is dead in this form and Alt. Ego must be run as a paid/content funnel, not a viral product.",
  "fix_is": "promise",
  "changed": false,
  "new_evidence": ""
}
```
