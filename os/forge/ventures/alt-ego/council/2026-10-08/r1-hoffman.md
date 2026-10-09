# Reid Hoffman lens — round 1

**Restatement:** Alt. Ego is a free web app for ambitious 18-24-year-olds that reads you into an archetype, turns it into a plan, and promises archetype-matched peer "Houses" that hold you to it (not yet built), with a shareable Origin Card as the next step to spread it through Instagram Stories.

Lens: distribution and scale, from *Blitzscaling* (Hoffman and Yeh, 2018: growth factors are market size, distribution, gross margin and network effects; growth limiters are missing product/market fit and operations that don't scale) and the *Masters of Scale* theme that distribution is designed into the product, not found after launch. Paraphrased, not quoted.

## Through this lens

**1. What channel gets the first 100 users, and has Kenneth worked it before?**
The named channel is the GOLDEN-GTM seeding rings: Kenneth posts his own card to his personal Story, sends 30 one-to-one DMs, and posts in the Seton Hall group chats. After that, users' own Stories take over (`os/altego/GOLDEN-GTM-STRATEGY.md` §3d). His record on channels he owns is not "worked and failed". It is "built and never sent": @altdotego has 0 of 41 rendered reels posted, 0 of 126 VC drafts have gone out, LinkedIn has 17 posts and 0 replies, and the Origin Card itself had WEB SHIP but was still undeployed at 2026-10-08 23:20 (FACTS §5, §6). The only first-party channel evidence is the friends beta: 42 visitors, 15 starts and 6 completes in 7 days, test sessions included (FACTS §5). That is warm and tiny.

**2. Does it spread itself, or does every user cost a sale?**
Spreading is designed in and built. The reveal draws a 1080×1920 card and calls `navigator.share` (app L11857-11871). The `?c=` landing rewrites the hero to "Your friend is The Sovereign. Which one are you?" (index.html L1049-1091, `landing-c-sovereign.png`). That is the artifact-as-ad shape. But the code blocks the loop at three points:
- A referred friend hits a Google or magic-link sign-in gate before the first question (app L4696).
- The Share button sends the image only. The card carries no URL (`card-ink.png`), and the hint tells the sharer to paste bare "alt-ego.org" (L5127). The `?c=` referral hook and the `ref=card` attribution therefore fire only through the separate "Copy link" button (L11895), which logs a copy as `share_card_shared`.
- Time-to-card after P2 is unmeasured, and the measured intake was about 25 minutes before P2 (FACTS §5, §7).

There is no working network effect. Brotherhood shows a hardcoded "47 active members" to every user (L6190, L12111), and no multi-user server route exists (FACTS §6).

**3. Gross margin at scale, and can it buy growth if organic stalls?**
Cost per user is near zero: the model read costs about $0.005 per intake and is off in production (FACTS §4). Revenue per user is also zero. There is no paid tier, the price is UNKNOWN, and the monetization plan is unconfirmed (PITCH). The adjacent players that scaled did it with paid distribution: Finch's paid-led growth (610 Meta creatives, `UNSOURCED`, FACTS §1) and Cal AI's paid creators (GTM §6). So if the card stalls there is no paid fallback. Organic is the only lane.

**4. Winner-take-most, and is speed possible on Kenneth's hours?**
The personality-read layer is not winner-take-most so much as commoditized. 16Personalities reports 1.58B+ tests for free, and general AI assistants can produce a read on request (FACTS §1). The only part that could become winner-take-most locally is Brotherhood's House graph, and it is unbuilt. Kenneth's hours aren't logged and are split across Auctus, S&T recruiting, Hall Street Fund, the IB internship, WARRANT, Holdfast and school (FACTS §5). Blitzscaling is off the table. The card loop doesn't need it, because if it works the users do the acquiring.

**5. What breaks first at 10x users?**
Not infrastructure: 10x is about 420 visitors a week. The Brotherhood promise breaks first. A card-referred user who enters the House sees a fake member count, an empty feed and an empty Inner Circle (FACTS §6). Content operations break second. The plan has 1 reel a day plus Kenneth hand-resharing every tagged card (GTM §3c), and that work grows linearly with his hours on a channel where he has posted 0 times.

## The deciding reason

This pitch has the one thing this lens weighs most, and Kenneth's other ventures don't: a spread mechanism built into the product, where each user does the acquiring instead of Kenneth's hours. The Origin Card goes to a Story and brings friends to a "Which one are you?" landing. It is built and reviewed, and the genre has outside precedent (Wrapped 2022's 16 personality share cards, 156M+ engaged, reported, FACTS §1). All of that evidence is external, his first-party share data is zero, and his record on owned channels is zero sends, so confidence is low. Still, the test this lens demands (run the channel for 14 days and measure it) costs one deploy, one Story and 30 texts, and it is what the ask proposes. The path from 1,000 users to a million does not exist in the code: no Brotherhood network effect and no revenue to buy growth. If card k comes in under 0.1, the distribution case for "biggest bet" is gone. I make no call on the speedrun/YC applications. That is outside this seat's function.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "Alt. Ego is a free web app for ambitious 18-24-year-olds that reads you into an archetype, turns it into a plan, and promises archetype-matched peer Houses that hold you to it (not yet built), with a shareable Origin Card as the next step to spread it through Instagram Stories.",
  "vote": "INVEST",
  "confidence": "LOW",
  "evidence": [
    "prototype: alt-ego-app.html L11857-11871 + index.html L1049-1091: Origin Card share via navigator.share and a ?c= landing that reads 'Your friend is The X. Which one are you?' are built (landing-c-sovereign.png)",
    "prototype: alt-ego-app.html L4696: sign-in gate (Google or magic link) before the first question; L5127: hint says paste bare 'alt-ego.org', so the ?c= hook only fires via Copy link (L11895), which also counts as share_card_shared",
    "prototype: alt-ego-app.html L6190/L12111: Brotherhood shows hardcoded '47 active members'; FACTS.md §6: no House, feed or multi-user server route",
    "FACTS.md §5: @altdotego 0 of 41 reels posted; 0 of 126 VC drafts sent; LinkedIn 17 posts, 0 replies",
    "FACTS.md §6: Origin Card got WEB SHIP but was not on live www.alt-ego.org as of 2026-10-08 23:20",
    "FACTS.md §5: 7-day funnel 42 visitors -> 15 intake starts -> 6 completes, 0 waitlist, 0 fit-check submits (test sessions included)",
    "PITCH.md: free beta, no paid tier, price UNKNOWN; FACTS.md §4: model read about $0.005/intake, off in production",
    "FACTS.md §1: Spotify Wrapped 2022 shipped 16 Listening Personality share cards, 156M+ users engaged (reported)",
    "os/altego/GOLDEN-GTM-STRATEGY.md §4: own odds 25-35% for a working loop, about 40% that the card is a feature, not a channel"
  ],
  "falsifier": "Any one of these flips this to PASS: Kenneth's own card is not on his Story and the 30 DMs are not sent within 3 days of the card going live; on the first 40+ reveal completes, Share-button share rate (copies excluded) is under 15% or card k is under 0.1; median time to card after P2 is over 10 minutes; or non-test completes in the 7 days after seeding don't beat the pre-card 6 per week.",
  "kill_condition": "By 2026-11-06, with at least 40 reveal completes since the card went live: share rate under 15% or card k under 0.1, meaning the card is a feature and not a channel, and Alt. Ego has no distribution that doesn't scale with Kenneth's hours. Also dead as a distribution bet if the card is not live and Kenneth's own card is not posted to his Story by 2026-10-17.",
  "test": "14 days from card deploy, capped at 6 founder hours of distribution work. Before seeding: put the ?c= link in the share payload or the sticker hint, and count share rate from Share-button posts only. Run Ring 0 (own Story with link sticker), Ring 1 (30 hand-sent DMs) and Ring 2 (SHU group chats). Pass: at least 100 non-test reveal completes, share rate of at least 25%, and card k of at least 0.2 (at least 1 new complete from ref=card per 5 shares), all measured in events and not projected. That works out to at most about 3.6 founder-minutes per acquired complete.",
  "changed": false,
  "new_evidence": ""
}
```
