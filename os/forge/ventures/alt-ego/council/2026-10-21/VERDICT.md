# Alt. Ego VC Council: GTM engine v2, verdict

**Run:** 2026-10-21/22, chaired by ANVIL (non-voting) for PRISM (os/altego/routed/2026-10-21-vc-council-gtm-v2.md). **Seats:** six source-grounded lenses (os/altego/vc-council/lenses/), each isolated in round 1. **Count:** by code (`tally.py --council council.json`, tally.json). The rule was fixed before any vote: 4 of 6 BACK or KILL wins, anything else is CHANGE.
These are lenses built from each person's published work. They are not the people and never speak for them, and none may be named outward as backing Alt. Ego.

## 1. Unresolved (read first)
- **Which promise.** Three seats say the binding constraint is the test's promise (andreessen, chen, hoffman). They disagree on the replacement: a short "early read in a minute" offer (andreessen arm B), or a two-player "compare with your friends / guess my shadow" offer (chen, hoffman). Only Andreessen's split test settles it, and only if both arms actually go out.
- **Where the first network is.** Thiel says Seton Hall only. Chen says 3 small groups (chats or club rosters). These are compatible if the 3 groups are SHU groups, but no seat said so.
- **Time.** Graham's 3 in-person sit-alongs a day compete with the sends and the reels for the same 30 minutes. FACTS records ferrari's estimate of 5-6 h/week for founder reels alone. No seat resolved Kenneth's real hours, and compass.md has no weekly budget (its refresh was due 09-18).
- **Every input number is n < 30** except the 72-landing figure. All six votes are MEDIUM confidence for that reason.
- **Six seats on one model are correlated.** A 6-0 here means the lenses agree the engine as written tests the wrong thing. It is not six independent experts.

## 2. The call
**CHANGE, 6-0** (BACK 0 / CHANGE 6 / KILL 0, no voids, one round). Not close. No seat backed the engine as written, and none would kill it.
**The plan's own question ("volume, hook, or promise?") got no "volume" and no "hook" from any seat.** promise: 3 (andreessen, chen, hoffman). other: 3 (thiel: market definition; graham: watching real users; gurley: the measurement plus the sign-in wall).

## 3. Where the six converge (chair's synthesis, non-voting; not a seventh vote)
1. **Fix the wall before buying traffic.** Graham, Hoffman, Chen and Gurley put the sign-in-wall fix and the prompt-1 fix before reels, and Andreessen makes it a precondition. The wall fix exists today: PRISM's guest run, ultron **SHIP-WITH-FIXES for web** on 10-22 (os/forge/audits/2026-10-22-altego-guest-run.md). Prompt 1 is built and not deployed. Both are Kenneth's deploy click.
2. **The share loop has to be a real two-player link, not a spec.** Four seats route growth through the live `?c=` card link: Thiel (SHU finishers share via ?c=), Hoffman (every send is Kenneth's card + challenge), Chen (groups compare cards), and Gurley (kills on ?c= finishers).
3. **Measure asked vs unasked.** Gurley: the engine's own kill line, "10 tagged starts", can be hit by Kenneth's 80 warm sends alone, and that number is headed into YC/speedrun as traction. Split the scoreboard into Asked (Kenneth's sends, QRs) and Unasked (reel, bio, brand, ?c= links he didn't send). Report both separately.

A composite that honours all six (for PRISM and Kenneth to accept, cut, or reject):
- **First, before any reel counts:** deploy the guest-run web fix with its P2-1, and deploy the prompt-1 fix.
- **Sends:** seed 2-3 SHU group chats or club rosters with Kenneth's own Origin Card plus a ?c= challenge link (Thiel + Chen + Hoffman). Split the 80 sends into two promise arms on separate ?via= tags (Andreessen).
- **Sit-alongs:** add 3 a day inside those groups until 10 are logged (Graham).
- **Scoreboard:** split it Asked/Unasked and kill on Unasked + ?c= (Gurley).

## 4. Votes
| Seat | Vote | Conf. | fix_is | Deciding reason |
|---|---|---|---|---|
| thiel | CHANGE | MEDIUM | other | The only built-in distribution is the card share loop, which compounds only inside a dense network. The engine scatters effort, so SHU should be the only market. |
| andreessen | CHANGE | MEDIUM | promise | There is no measured pull: 62% of landings leave before the CTA and 0 card shares. The only A/B measures views, not conversion, so test the promise in two arms. |
| graham | CHANGE | MEDIUM | other | Every measured loss is mechanical and before prompt 2, yet half the 30 minutes goes to reels on an account with no data. Watch people instead. |
| hoffman | CHANGE | MEDIUM | promise | The "k-factor loop" (W7/W8) is only a spec, so this is a single-player loop sold as viral. Make every send a two-player challenge. |
| chen | CHANGE | MEDIUM | promise | It's a funnel with no working loop, each invite costs a friend about 25 minutes, and reel traffic hits a sign-in that fails in IG. Seed small networks. |
| gurley | CHANGE | MEDIUM | other | The kill line can be hit by warm sends alone and would become a misleading YC traction line. Split asked vs unasked. |

## 5. The one change per seat (verbatim from each vote block; the council has no minority, so each seat's position is preserved instead)
- **thiel:** "Make Seton Hall the only market through 10-31: all 80 tagged sends to SHU students on a distinct kenneth-ep1xx tag, both QR placements at E-Club/Unity meetings before 10-31, reels scripted for a campus audience, an in-person ask to every SHU finisher to send the card via the live ?c= link; drop @altdotego brand reels, the creator email and Reddit for the window."
- **andreessen:** "Split the 80 tagged sends into two 40-send promise arms on separate ?via= tags (A: today's deep-archetype offer; B: 'one sentence, early read in a minute, send your card to a friend'), drop reel A/B/C to a single hook, and read tagged finishers per arm, so the promise gets tested by 10-31 instead of deferred to v3."
- **graham:** "Swap the daily 15-min film+post slot for 3 in-person sit-alongs a day (hand over the phone, watch through prompt 2, log hesitation, quit point and their words); 27+ observed starts by 10-31; deploy W3.5 + W4 first; hold reels until 10 sit-alongs are logged. Keep the 10 tagged sends."
- **hoffman:** "Ship the prompt-1 fix plus W7/W8 friend-challenge copy on the live ?c= by 10-24, name 50 weak-tie recipients in the send log before sending, and send every one of the 80 sends as Kenneth's own Origin Card with the ?c= 'guess my shadow, then see yours' link instead of a plain tagged link."
- **chen:** "Replace the 80 one-to-one sends with seeding 3 atomic networks (3 group chats or club rosters of 5-10 people), each asked to all take it this week and compare cards, using the live ?c= link with W8 copy as the only CTA; measure starts, finishes and shares per group. Reels continue but come second, after the sign-in-wall and prompt-1 fixes are live."
- **gurley:** "Split scoreboard.mjs and the kill condition by source: Asked (ep110/ep120 sends + event QRs) vs Unasked (reel/bio/brand tags + ?c= card links Kenneth didn't send); exclude founder/test sessions; kill on unasked starts and ?c= finishers, start the reel clock only once the sign-in-wall fix is live, and report asked and unasked separately in YC/speedrun."

Each seat's falsifier and kill condition is in its r1-<seat>.md vote block.

## 6. Opportunity cost (chair, non-voting)
The same 30 minutes a day compete with:
- the Teams install, which ultron cleared and Kenneth now does by hand;
- Auctus calls (Fri+Sat);
- S&T recruiting (the SHU Journey is Mon Nov 9);
- the YC/speedrun applications (11-01 / 11-02).

All six seats ask for fewer channels (Thiel and Chen cut brand reels, creator email and Reddit), not more. That shrinks the load, not grows it.

**Separate and binding regardless of this verdict:** FACTS records two ratified decisions whose kill check is **2026-10-25**, and whose condition (a), fewer than 34 of 42 reels posted, is already met at 0 posted. That is JARVIS/`/board`'s to act on, not this council's.

## 7. Kill condition
**Kill condition:** by 2026-11-01, with the sign-in-wall (guest-run) fix and the prompt-1 fix both live, if Unasked intake starts (reel/bio/brand/?c= links Kenneth didn't send; founder and test sessions excluded) are under 10 AND ?c=-attributed finishers are under 3, then neither organic nor friend pull exists for the current promise. v3 changes the offer, not the volume.
**Kill check:** 2026-11-01

Nothing executes on this verdict. PRISM files the summary into os/altego/vc-council/runs/, and Kenneth ratifies.
