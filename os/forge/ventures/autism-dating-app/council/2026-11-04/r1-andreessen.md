# Andreessen lens — round 1

**Restatement:** A self-serve US dating app for autistic adults that matches on profile answers and location, shows every match as your answer next to theirs (same / close / different), offers messaging and scheduled calls, and charges tokens to search outside a 25-mile radius.

## Through this lens

The frame is market-first, per "The Only Thing That Matters" (pmarchive, 2007). Of team, product and market, market matters most. A good market pulls the product out of the startup. Product/market fit means a good market plus a product that satisfies it, and you can see it when customers buy as fast as you can supply.

**1. How many real potential customers exist, and what do they spend on this problem today?**
FACTS §2 gives 5,437,988 US autistic adults. That figure is modeled by CDC from 2017 data, not counted. The clerk's reference pool of ≈$20.6M–$34.9M/yr rests on an `UNSOURCED` assumption that autistic adults use and pay at general-population rates. The share who are single and looking is `UNKNOWN`, and Pew's 35% means "ever paid," not "paying now."

What the dedicated category actually collects is much smaller. AppGoblin estimates the category leader, Hiki, at about 9.7K iOS and 17K Android monthly actives, with "$<10K monthly revenue est." on each store ([iOS](https://appgoblin.info/apps/1466184914), crawled 2026-11-03; [Android](https://appgoblin.info/apps/com.hiki), crawled 2026-11-04). Hiki's own claim is "nearly 200,000 active users" (FACTS §1). A company-level estimate of about $599K/yr appeared in a search snippet I didn't open, so it is `UNSOURCED`. Even that number is under $1M.

**2. Is the market growing, flat or shrinking?**
The headcount is growing slowly and the spend is flat. Diagnosed prevalence is rising: 1 in 31 eight-year-olds in 2022 data, a cohort that turns 18 in 2032 (FACTS §2). The dating spend it would feed into is flat, though. Match Group's FY2025 revenue was flat and its Payers fell 5% (FACTS §1). FACTS §4 found no change in the last 24 months specific to autistic adults' dating, and PITCH.md says "Why now. UNKNOWN."

**3. If the product were good, would the market pull it, or would it have to be pushed?**
It would be pushed. The market has already run this test. At least four dedicated apps have existed since 2019, and the documented ones are all at tens of thousands of users:
- Wable: "over 10,000" users on $1.5M raised.
- Atypikoo: 7,000+ Premium members, bootstrapped, self-reported.
- Hiki: under about $20K/month estimated revenue on $1.3M+ raised.

The adjacent Spoony shut down in 2026 with 65,000+ users. Its stated reasons were that ads only pay past about 1M users and that investors wanted revenue earlier (FACTS §3). Hiki Android's steady +8.9K installs a month shows real curiosity, but that curiosity has not turned into spend.

**4. What would PMF look like here, concretely?**
Pick one launch metro. PMF there would mean autistic adults sign up without paid acquisition, each user sees at least 3 local matches, and at least 5% of monthly actives buy a token each month at a stated price. The pitch can't give that number yet: the token price is `UNKNOWN` (PITCH.md), and the prototype says "Buying tokens is not part of this prototype."

The token also sells something competitors already include in their paid tiers: Hiki Premium's "view profiles in other cities," Tinder Passport and Bumble Travel Mode (FACTS §1). It is worth most where the local network is thinnest, which is exactly where a new app loses users first. The prototype confirms this structure: "Near me" is tagged "Included," and a token only unlocks a place more than 25 miles away.

**5. Is this a non-software industry about to be eaten by software, and is this the software that eats it?**
No. Per "Why Software Is Eating the World" (*WSJ*, 2011), the opportunity is software moving into an industry that wasn't software. Dating was eaten by software long ago. AI matching is now reaching the incumbent itself (Tinder "Chemistry," FACTS §4) and funded startups (Sitch, Amata, Keeper, Ditto, FACTS §1).

The only non-software segment here with a proven budget is human neurodivergent matchmaking and coaching: packages from $5k to over $75k, and coaches at $80–$120 an hour (FACTS §1). This pitch, a self-serve app selling tokens, doesn't target that segment.

## The deciding reason

A good market pulls the product out of the startup. This one has had seven years and at least four dedicated products to do that. Its leader is estimated at about 27K monthly actives and under about $20K/month of app revenue, against a self-reported 200,000 users.

Even on the clerk's generous and `UNSOURCED` assumption, the whole US pool is $20–35M/yr. That isn't venture scale even at 100% share. The pitch monetizes only out-of-city matching, which competitors already include in their paid tiers, and it is most valuable in the thin networks where users churn.

The prototype's side-by-side ledger is careful product work. On this lens, though, a good product in a small market that isn't hungry still loses. I wouldn't put my own time into the next step.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "A self-serve US dating app for autistic adults that matches on profile answers and location, shows each match as your answer next to theirs, offers messaging and scheduled calls, and charges tokens to search outside a 25-mile radius.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §2: 5,437,988 US autistic adults (CDC-modeled, 2017); reference pool of about $20.6M-$34.9M/yr rests on an UNSOURCED general-population use/pay assumption; share single and looking UNKNOWN",
    "https://appgoblin.info/apps/1466184914: Hiki iOS est. 9.7K MAU, '$<10K monthly revenue est.', 181K installs (crawled 2026-11-03)",
    "https://appgoblin.info/apps/com.hiki: Hiki Android est. 17K MAU, '$<10K monthly revenue est.', 356K installs, +8.9K/month (crawled 2026-11-04)",
    "FACTS.md §1: Hiki developer claims 'nearly 200,000 active users' and raised a $1.3M pre-seed (Built In, 2020); Wable 'over 10,000 users' on $1.5M; Atypikoo 7,000+ Premium, bootstrapped",
    "FACTS.md §3: Spoony, an adjacent ND social app, shut down in 2026 at 65,000+ users and $1M raised; ads need about 1M users; investors want earlier monetization",
    "FACTS.md §1: Hiki Premium 'view profiles in other cities', Tinder Passport and Bumble Travel Mode already bundle the token's function",
    "FACTS.md §1: Match Group FY2025 revenue flat, Payers down 5%",
    "PITCH.md: 'Why now. UNKNOWN'; token 'Price: UNKNOWN'",
    "prototype: 'Near me' tagged 'Included'; a token only unlocks a place outside 25 miles; 'Buying tokens is not part of this prototype'"
  ],
  "falsifier": "Verified (not self-reported) evidence that a dedicated autistic or neurodivergent dating app earns at least $1M ARR, or that the AppGoblin Hiki estimates understate revenue by 5x or more; or a priced demand test that clears the pass number in the test below. Either would show spend in this niche far above what the category leader's numbers imply.",
  "kill_condition": "Dead if by 2026-11-19 a page stating the token price draws fewer than 15 email signups from at least 300 targeted autistic adults in NJ/NY and zero paid token pre-orders.",
  "test": "14 days: one landing page with a stated price (for example $4.99 per city unlock, plus a founding-member price), shown to at least 300 targeted autistic adults in NJ/NY through a channel Kenneth approves (a capped $150 ad buy or an approved community post). Pass: at least 5% of visitors (15 or more) leave an email at the stated price AND at least 5 place a refundable $5 token pre-order. Below that, the PASS stands.",
  "changed": false,
  "new_evidence": ""
}
```
