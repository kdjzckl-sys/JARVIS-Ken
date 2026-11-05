# Hoffman lens — round 1

**Restatement:** A consumer dating app for autistic adults ("Plainly") that matches people on profile answers within 25 miles, shows every match reason as your answer beside theirs, offers messaging and scheduled calls, and sells tokens to search another city or state.

The lens covers distribution and scale. It draws on *Blitzscaling* (Hoffman and Yeh, 2018), which names market size, distribution, gross margin and network effects as the growth factors, and missing product/market fit and operations that can't scale as the growth limiters. It also draws on a recurring *Masters of Scale* theme: distribution is designed before launch, not discovered after it.

## Through this lens

**1. What exact channel gets the first 100 users, and has Kenneth already worked it?**
The pitch doesn't name one. `PITCH.md` has no distribution line, and both "Why him" and "What they do today" are UNKNOWN.

- **The only distribution artifact for this idea** is a January 2026 Make.com blueprint for faceless Instagram content. There's "no record of an account, a post or any reach" (FACTS §5).
- **Kenneth's consumer channels so far** (FACTS §5):
  - @altdotego: `reels_posted: 0`, `ig_reach: null`. 41 reels rendered, 0 posted.
  - The WARRANT/MUSTER launch kit: 0 impressions, 0 signups.
  - Auctus on LinkedIn: 17 posts, 0 replies.
  - Cold calls: 53 connects, 0 booked.
- **The one channel that has worked for him** is LinkedIn-opened S&T conversations (89/213). That's a one-to-one professional channel with no route to autistic singles.
- **Ties to the autistic community:** "none on record" (FACTS §5).
- **The obvious community channel is closed.** r/AutisticWithADHD bans promotion, free apps included, and the penalty is a permanent ban. In December 2025, r/autism's moderators were drafting a rule on apps made with AI (my search; URLs in the vote block).

"First 100" is also the wrong unit for dating. The prototype matches only within 25 miles of Montclair, NJ. A hundred users spread across the US would leave most of them with zero matches. The first channel has to deliver a dense cluster in one metro, and nothing in the pitch does that.

**2. Does the product spread itself, or does every user cost a sale?**
Not as designed.

- **The incumbents already have the network.** Dating has a local two-sided network effect, and in this niche the network already exists elsewhere. Hiki claims "nearly 200,000 active users" and launched in 2019. Wable raised $1.5M, entered the US and UK in late 2025, and has an endorsement from a *Love on the Spectrum* cast member, the strongest word-of-mouth asset in the category (FACTS §1). In *Blitzscaling*'s terms, a network effect rewards whoever is already biggest. A new entrant gets the cold-start penalty instead.
- **There's no sharing surface.** The prototype has no invite, share or referral feature anywhere (grep of `index.html`: none).
- **The privacy promises cut off re-engagement.** "No one is told that you searched" and "[Name] is not told" are right for these users. They also switch off the notification loops that bring people back.
- **Users may not tell others.** The Aspect study's "disclosure dilemma" (FACTS §1) suggests people won't announce that they use an app labelled for autism, which damps word of mouth on social media.
- **Success shrinks the network.** A match that works takes two users off the app.

**3. What's the gross margin at scale? Can it pay for distribution if organic growth stalls?**
The margin can't be estimated, so paid acquisition can't be justified.

- **Revenue per user is unknown.** The only revenue line is tokens, and their price is UNKNOWN (`PITCH.md`).
- **The market reference is small and soft.** The clerk's US reference for the whole category is $20.6M–$34.9M a year. It rests on an UNSOURCED assumption that autistic adults use and pay at general-population rates (FACTS §2).
- **The one thing tokens sell is given away elsewhere.** Hiki Premium includes "view profiles in other cities," and Tinder Passport and Bumble Travel Mode already exist (FACTS §1). The token also charges for local density being thin. If density is good, nobody needs a token. If it's bad, the core product is empty.
- **The closest failure died on this.** Spoony reached 65,000+ users on $1M raised. Its CEO said ads only pay past about 1M users, and it shut down in 2026 when investors wanted earlier revenue (FACTS §3).

**4. Is the market winner-take-most? If so, is speed possible on Kenneth's hours?**
Locally, yes: dating liquidity pools in whichever app has the people near you. Blitzscaling is the play in that kind of market, but it takes speed, and speed takes capital and hours.

- Kenneth's hours are UNKNOWN (`PITCH.md`).
- This venture isn't in `compass.md`, which ranks Alt. Ego and Auctus first.
- Auctus has zero paying clients and a kill check on 2026-12-01.
- Four other ventures carry kill checks in November and December, and S&T recruiting is live (FACTS §5).

On spare hours, he can't win a race for local density against a funded incumbent with a six-year head start.

**5. What breaks first at 10x the users?**
Trust and safety, and it breaks at 1x, not 10x.

- **Safety is the users' main worry.** It is the most-endorsed disadvantage of online dating in the Roth & Gillis study. Aspect flags safety concerns "particularly for women and LGBTQIA+ participants" (FACTS §1).
- **The prototype has none of it.** It has no verification, reporting or blocking (FACTS §6). Hiki already verifies location, age and ID, and Wable has AI selfie verification (FACTS §1).
- **The work scales with people, meaning Kenneth.** Verifying and moderating a user base that may include vulnerable adults is operations work. Here that means his hours. The legal requirements weren't researched (FACTS §7).

**Instant-PASS patterns this pitch trips:**
- **No distribution plan.** The only artifact is "post content" through a faceless IG account.
- **No network effect or virality,** against competitors that have both.
- **Trust-and-safety work that grows in step with Kenneth's hours.**

**What the prototype gets right:** it's cheap, clear and honest. There's one screen, one action, and the answer ledger shows differences on purpose. The lens's launch-early principle forgives a rough first version. It doesn't forgive an empty one. A dating v1 can be embarrassing. It can't have nobody nearby.

## The deciding reason
A dating product's first problem is local density. On day one it needs enough autistic singles within 25 miles of one place that a search returns real people. The pitch names no channel to build that cluster, and nothing in Kenneth's record suggests he can: he has no tie to the community, his consumer channels have produced 0 posts, 0 impressions and 0 signups, and the main community forums ban promotion. The incumbents already own the network (Hiki's claimed ~200k users) and the category's best word of mouth (Wable's *Love on the Spectrum* endorsement). With no built-in spread and an unpriced token selling what rivals include for free, there's also no margin to buy that density.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "A consumer dating app for autistic adults that matches on profile answers within 25 miles, shows each match reason as your answer beside theirs, offers messaging and scheduled calls, and sells tokens to search another city or state.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: no distribution channel stated; 'Why him. UNKNOWN.'; token 'Price: UNKNOWN.'",
    "FACTS.md §5: the only marketing artifact is a Jan 2026 faceless-IG Make.com blueprint with 'no record of an account, a post or any reach'",
    "FACTS.md §5: @altdotego reels_posted 0 / ig_reach null; WARRANT/MUSTER launch kit 0 impressions, 0 signups; Auctus LinkedIn 17 posts, 0 replies; cold calls 53 connects, 0 booked",
    "FACTS.md §5: 'Ties to the autistic community: none on record'",
    "FACTS.md §1: Hiki claims 'nearly 200,000 active users' and includes 'view profiles in other cities' in Premium; Wable raised $1.5M, entered the US/UK late 2025, endorsed by a Love on the Spectrum cast member",
    "FACTS.md §3: Spoony reached 65,000+ users on $1M; ads only make sense past ~1M users; shut down 2026",
    "FACTS.md §6: the prototype has no verification, reporting or blocking",
    "prototype: matching only within 25 miles of Montclair, NJ; no invite, share or referral surface; 'No one is told that you searched'",
    "https://redlib.iamkroot.duckdns.org/r/AutisticWithADHD (Reddit mirror: promotion, including free apps, means a permanent ban)",
    "https://reddit.sentinel-team.org/subreddits/autism/snapshots/2025-12-24T00%3A20%3A30.647479Z (r/autism mods drafting a rule on AI-made apps, Dec 2025)"
  ],
  "falsifier": "A named distribution partner with direct reach to autistic adults in one metro (an adult autism program, a college disability-services office or a self-advocacy group) agreeing to share a waitlist; or a measured 14-day result of 60+ self-identified autistic adults within 25 miles of one metro at no more than $5 per sign-up.",
  "kill_condition": "If by 2026-11-30 no single channel has put 60 or more self-identified autistic adults within 25 miles of one metro on a waitlist at a measured cost of $5 or less each, the idea is dead.",
  "test": "Turn the Plainly page into a waitlist (zip code, self-identified autistic yes/no, 'would you pay $X for a token') and run one named channel for 14 days on a fixed budget of 10 hours and $300. Pass: 60+ self-identified autistic adults within 25 miles of one metro at no more than $5 measured cost per local sign-up, with 20%+ saying they would pay the stated token price. Fewer than 30 local sign-ups is a kill.",
  "changed": false,
  "new_evidence": ""
}
```
