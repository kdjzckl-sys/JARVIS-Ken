# Hoffman lens: round 1

**Restatement:** This is a 10-day, $0, 30-minute-a-day founder loop: one face-on identity reel and 10 tagged warm sends a day, plus four funnel fixes. It bets that a working distribution habit, and not a better product, is what takes Alt. Ego from 0 tagged starts to at least 10.

## Through this lens

**1. Where is the network effect?** As written, the engine is a single-player loop sold as a viral one. The reels are broadcast and the sends are one-to-one. The one part that is actually two-player is the friend challenge ("Send it to a friend: guess my shadow" plus the `?c=` landing that says "Kenneth got The Sovereign. What would you get?"). The plan calls it "the k-factor loop", but it is still a spec (GTM W7–W8, lines 32–33; FACTS §2). Card shares are 0, and that number can't be read yet because every finisher came before the share button shipped (FACTS §3, n=1). *Blitzscaling* (Part II, on growth factors) treats virality built into the product as the lever that gets a company to scale. Here that lever is the piece left unbuilt. The closest comparable, Instafest, spread because the output was the post and friends reposted it (FACTS §6). That is one data point.

**2. Has the first version embarrassed you yet?** No, and this is the stronger failure. The product is live, yet the prompt-1 fix (cff68d6) is built and still waiting on "Kenneth's click" (FACTS §2). No reels have ever been posted (SB line 18), and the 7-day window shows 0 intake starts (SB line 7, n=0). His much-cited line about being embarrassed by your first version, if you aren't, you launched too late, describes exactly this: the funnel is being polished while nobody is in it. The engine is right to put shipping first. Three earlier plans said the same thing and none of them ran (FACTS §2).

**3. Who gets the first 50 sends?** The plan says "warm-not-close people" and stops there. It names nobody (GTM line 44), and FACTS §9 lists sends to date as UNKNOWN. *The Start-up of You* (ch. 4, on building your network) argues that the weak ties one step out are where new opportunities come from. Kenneth already has that tier written down in his own records: Unity Trendsetters chapters, the E-Club list and Seton Hall group chats. The engine never tells him to use it. A send with no name on it is a send that doesn't go out.

## The one change

Make every send a friend challenge. Kenneth deploys the prompt-1 fix and the W7/W8 copy (one string on the live `?c=`) by 10-24. Each of the 80 sends then goes out as his own Origin Card with the `?c=` link and the line "guess my shadow, then see yours." Before the first send, he writes the 50 recipients by name into the send log, drawn from his weak ties. The send stops being an ask for a 25-minute favor and becomes a two-player game, so every send also tests the k-factor.

## Volume, hook, or promise?

Volume at zero can't be diagnosed. Ten reels and 80 sends is the minimum needed to read anything at all. Past that, the fix is **the promise**. "Spend about 25 minutes learning who you are" (FACTS §5) is a single-player promise. "Your friend says you're X, prove them wrong" is a social one. The hook A/B (5v5, ~60% power, FACTS §4) can't separate those two.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "A 10-day $0 founder loop (one face-on identity reel plus 10 tagged warm sends a day, plus four funnel fixes) betting that executed distribution, not product, moves Alt. Ego off 0 tagged starts.",
  "vote": "CHANGE",
  "confidence": "MEDIUM",
  "evidence": [
    "GTM W7-W8 lines 32-33: friend-challenge and ?c= friend landing, the plan's own 'k-factor loop', are spec only",
    "FACTS §2: prompt-1 fix cff68d6 built, not deployed, waiting on Kenneth's click",
    "FACTS §1 / SB line 18: 0 reels ever posted; SB line 7: 0 intake starts in 7d (n=0)",
    "FACTS §3: card shares 0 but unmeasured, since every finisher predates the share ship (n=1)",
    "GTM line 44: sends go to 'warm-not-close people' with no named list; FACTS §9: sends to date UNKNOWN",
    "FACTS §6: Instafest spread through the output being reposted by friends (single comparable, n=1)"
  ],
  "one_change": "Ship the prompt-1 fix plus W7/W8 friend-challenge copy on the live ?c= by 10-24, name 50 weak-tie recipients in the send log before sending, and send every one of the 80 sends as Kenneth's own Origin Card with the ?c= 'guess my shadow, then see yours' link instead of a plain tagged link.",
  "falsifier": "By 10-31, plain tagged sends (ep110/ep120) convert to intake starts at a rate equal to or higher than ?c= challenge sends, or finishers who reached the reveal after 10-24 produce 0 card shares. Either result would mean the two-player framing adds nothing and the issue is volume or the hook.",
  "kill_condition": "By 2026-10-31: if 60 or more ?c= challenge sends have gone out and ?c=-attributed intake starts are under 8, the friend loop is not the growth engine, and v3 must change the offer itself (shorter test or different promise).",
  "fix_is": "promise",
  "changed": false,
  "new_evidence": ""
}
```
