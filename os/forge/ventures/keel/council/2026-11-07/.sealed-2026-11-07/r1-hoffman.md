# Hoffman lens — round 1

**Restatement:** Keel is a phone-first app at $20-50 per user per month in which a founder or executive talks one or more assistants into existence by voice (Pipeline, Calendar, Investors and so on), each with a one-page charter he can edit; the assistants track and remember inside his own accounts on their own, and anything addressed to another person waits as a draft for one tap.

**The lens.** This seat covers distribution and scale. It reads the pitch through *Blitzscaling* (Hoffman and Yeh, 2018). That book names four growth factors (market size, distribution, gross margin, network effects) and two growth limiters (no product/market fit, and operations that don't scale). It also uses a recurring theme of the *Masters of Scale* podcast: distribution gets designed before launch, not found after it. These are paraphrases. Nothing here quotes or speaks for the person. No web searches were run, because FACTS.md settles every fact this vote depends on.

## Through this lens

**1. What channel gets the first 100 users, and has Kenneth already worked it?**
The pitch doesn't name one. PITCH v2 has a revenue line but no acquisition line, and it says "There is no new customer fact" (PITCH.md, "What changed since the KILL"). Every founder-facing channel in FACTS §7 has returned zero:
- Auctus calls: 53 connects, 0 booked.
- Cold email: 0 of 66.
- The WARRANT/MUSTER founder launch: 0 rows.
- The current founder test: 0 of 10 calls, with "10 blank rows and a blank score".

One channel has a nonzero yield: LinkedIn-opened conversations, 89 of 213. But those went to S&T contacts, not founders, and the pitch doesn't propose using it. This lens requires a pitch built on channels that converted at zero to say what will be different this time. v2 doesn't say.

**2. Does the product spread itself?**
No. The snapshot shows the design closes off the one surface that could carry it.
- Every draft is signed by the founder ("Rae").
- **Approve** "opens it in your mail app to send". The person on the other end never sees Keel.
- The page has no share, invite, referral, charter export or template gallery. "Adding a fourth isn't part of this prototype."
- Products doing the same job do reach the counterparty. Calendly's reminders go out "automatically before meetings", and Howie "sends invites and follow-ups itself" (FACTS A2).
- Several assistants per founder (the roster's "Suggested next": Calendar, Investors) is expansion inside one account. It can raise revenue per user, but it acquires no one.
- There is no network effect: one founder's charter doesn't improve another founder's Keel.
- The nearest thing to a loop would be a charter one founder publishes and another clones. It isn't in PITCH.md, USE-CASES.md or the snapshot.

**3. What is the gross margin at scale, and can it pay for growth?**
It's unknown, and the numbers we do have point against it.
- List price is $20-50 (PITCH.md, "Revenue").
- The category's best-distributed seller, Fyxer, realizes about $7.9 per user per month against $30-50 list prices (FACTS §4).
- Cora got inference under $5 per user per month (FACTS §4).
- Keel's own serving cost has never been measured, and speech-to-text is unpriced (FACTS §4, §9). The only measured cost is the precursor, JARVIS, at about $1,970 a month for one user (FACTS §7).

At Fyxer's realized price and Cora's cost, gross margin is roughly 37% (my arithmetic: (7.9 − 5) / 7.9). That is before speech-to-text and before Google's annual restricted-scope assessment (FACTS §3). No acquisition cost exists yet because no user has been acquired. Nothing here shows a margin that can buy growth.

**4. Is the market winner-take-most, and can Kenneth move at the speed it needs?**
Bundles dominate it.
- **Claude Duet** sets up "through text or voice", reaches "more than 6,000 connectors" and is included in plans the buyer may already pay for (FACTS §1, W1). v2's headline feature therefore reaches the buyer through someone else's subscription, at zero acquisition cost to them.
- **Town** raised a $108M Series B at a $1B valuation (FACTS §1, via R11), so it can buy distribution.
- **HubSpot and Pipedrive** already run the Pipeline job, including steps that send automatically (FACTS A2).

*Blitzscaling* argues for speed only when the founder can actually be fast. FACTS §7 shows the opposite:
- Hours for Keel: UNKNOWN.
- Auctus: 0 of 15 qualified calls, for the 13th straight week.
- Alt. Ego: halted at Day 99 with 0 reach.
- Career: two application deadlines on 11-15.

Speed isn't available here.

**5. What breaks first at 10x the users?**
Permissions break first, and v2 multiplies them.
- **Google.** Testing mode allows "up to 100 test users", and refresh tokens expire "in 7 days" (FACTS §3, W32). So the first-100 mark is exactly where restricted-scope verification and a yearly third-party security assessment begin (FACTS §3, W31).
- **Each added assistant brings its own gatekeeper:**
  - Slack limits non-Marketplace apps to 1 request a minute and 15 objects per request (FACTS §3, W38).
  - Stripe no longer allows new Connect extensions; a Stripe App is required instead (W35).
  - HubSpot shows as "Not connected" in the snapshot.
- Some of these gatekeepers ship a competing assistant themselves.

In *Blitzscaling*'s terms, both growth limiters are open at once. There is no product/market-fit evidence, and operations scale with platform approvals rather than with users.

## The deciding reason

v2 changed the product and left distribution where the 10-29 KILL found it:
- no named first channel;
- zero conversions on every founder-facing channel Kenneth has run, including 0 of 10 calls in the live test;
- no built-in spread, since the design deliberately hides Keel from every recipient;
- no measured margin to buy growth with.

Voice setup and multiple assistants deepen what one founder gets, but they don't bring in a second founder. Meanwhile v1.3 has 312 of 312 tests passing, 186 mutants caught and "Nothing deployed or pushed" (FACTS §7). That is engineering depth with zero exposure: the reverse of the launch-early principle this lens leans on, and of designing distribution first.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "Keel is a phone-first app at $20-50 per user per month in which a founder or executive talks one or more assistants into existence by voice (Pipeline, Calendar, Investors), each with a one-page editable charter; they track and remember inside his own accounts on their own, and anything addressed to another person waits as a draft for one tap.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'What changed since the KILL ... the product changed. There is no new customer fact.' The pitch has a Revenue line and no channel or acquisition line.",
    "FACTS.md §7: 'Founder test 0/10. The TEST.md log has 10 blank rows and a blank score.'",
    "FACTS.md §7 Channel record: Auctus calls 53 connects, 0 booked; cold email 0/66; LinkedIn-opened conversations 89/213 (S&T, not founders); WARRANT/MUSTER founder launch 0 rows.",
    "prototype: every draft is signed 'Rae', and Approve 'opens it in your mail app to send', so no recipient ever sees Keel. The page has no share, invite, referral or charter export. 'Adding a fourth isn't part of this prototype.'",
    "FACTS.md A2: Calendly reminders go out 'automatically before meetings'; Howie 'sends invites and follow-ups itself' (competitors touch the counterparty, Keel doesn't).",
    "FACTS.md §4: Fyxer realizes about $7.9/user/mo against $30-50 list; Cora's inference is under $5/user/mo; speech-to-text cost per user is unpriced.",
    "FACTS.md §7: JARVIS costs about $1,970/mo for one user, the only measured serving cost; v1.3 is 'Nothing deployed or pushed'.",
    "FACTS.md §1: Claude Duet takes setup 'through text or voice', has 6,000+ connectors and is included in Pro, Max and Ultra; Town raised a $108M Series B at $1B.",
    "FACTS.md §3: Google Testing mode allows 'up to 100 test users' with refresh tokens expiring 'in 7 days'; restricted scopes need verification plus a yearly third-party assessment; Slack non-Marketplace apps are limited to 1 request/min and 15 objects.",
    "FACTS.md §7: hours for Keel UNKNOWN; Auctus 0 qualified calls/wk against 15 (13th consecutive miss); Alt. Ego HALTED Day 99, 0 reach."
  ],
  "falsifier": "One repeatable channel that puts Keel in front of founders at a measured cost: at least 10 named founders with no human EA, not friends of the project, booked into walkthroughs within 14 days at an hour or less of Kenneth's time each, with at least 3 of them asking to run it on their own inbox or offering $20+/mo. Or a designed spread loop (for example, a published charter another founder clones) that produces measured sign-ups.",
  "kill_condition": "By 2026-11-28 (the registry kill check), fewer than 3 of 10 named non-friend founders with no EA ask to run it on their own inbox or offer $20+/mo; or fewer than 10 founder walkthroughs could be booked at all by 2026-11-24, which means there is no first channel to scale.",
  "test": "14 days (2026-11-08 to 2026-11-21), a budget of 10 hours of Kenneth's time and $0. Run the one channel with a nonzero record (LinkedIn-opened conversations, 89/213 on S&T) at 40 named founders with no human EA who are not friends of the project, offering a 15-minute walkthrough of PROTOTYPE-SNAPSHOT.html. Log hours spent and every outcome in TEST.md. Pass: 10 or more walkthroughs booked (an hour or less of Kenneth's time per qualified conversation) and 3 or more of them ask to run it on their own inbox or offer $20+/mo. Fewer than 5 booked means there is no first channel.",
  "changed": false,
  "new_evidence": ""
}
```
