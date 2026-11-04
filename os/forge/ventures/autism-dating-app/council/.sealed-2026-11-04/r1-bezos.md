# Bezos lens — round 1

**Restatement:** A dating app for autistic adults that matches people on profile answers and location, shows each match's answers beside yours marked same / close / different, offers messaging and scheduled calls, and sells tokens to search outside your own city or state.

Lens sources: the PR/FAQ method as documented in *Working Backwards* (Bryar and Carr, 2021); the 1997 shareholder letter (long-term leadership, customer obsession); the 2016 "Day 1" letter (customer obsession over competitor obsession and over proxies); the 2015 letter (Type 1 one-way doors versus Type 2 two-way doors); the 2012 re:Invent "what won't change in ten years" framing; and the Amazon flywheel, after Collins's *Good to Great*. All of these are paraphrased. Nothing here is quoted from Bezos.

## Through this lens

**1. The press release: does it describe a benefit the customer feels, or a feature?**
Following *Working Backwards*, I drafted the headline from the pitch's own one-liner: "AI matchmaking on profile and location, messaging and calls, tokens to match outside your city or state" (PITCH.md). That is three features and a toll, and the release's customer-quote slot stays empty because the problem and what customers do today are both `UNKNOWN` (PITCH.md) and the record has "Ties to the autistic community: none on record" (FACTS §5). The prototype does supply one benefit a customer would feel: *"See exactly why someone is a match, your answer and theirs word for word, differences included"* (prototype, ledger plus "Differences are shown on purpose"). That came from stark's build and not from any customer. Its first FAQ ("Why not Hiki?") has a thin answer: Hiki already matches on special interests, sells "view profiles in other cities" in Premium, offers ID verification and claims about 200k active users (FACTS §1).

**1b. Which customer pain does the release answer?**
The only evidence on what this customer feels says mainstream apps drain energy and self-esteem, create a disclosure dilemma and raise safety concerns, "particularly for women and LGBTQIA+ participants" (FACTS §1, Aspect 2025). Safety was also the most-endorsed disadvantage in Roth & Gillis (FACTS §1). The prototype answers energy (at most 3 matches, a suggested opener, calls with an exact end time). It answers disclosure only the way every niche competitor already does. It has nothing for safety: "No verification, reporting or blocking" (FACTS §6). A release written in this customer's words would have to answer safety in its first FAQ, and the pitch never mentions it.

**2. Which need here won't change in 10 years?**
Wanting a partner, and wanting to be understood without guessing what the other person meant, will both still be true in 2036. This is the strongest part of the pitch. The identified population is also growing: CDC reports 1 in 31 eight-year-olds in 2022 data, a cohort that turns 18 in 2032 (FACTS §2).

**3. Customer-obsessed or competitor-obsessed?**
Neither. The pitch names no rival, but it is obsessed with mechanisms (AI matching, tokens) rather than with a customer. The repo shows a requirements doc, a flowchart and a Make.com "Instagram AI Assistant" blueprint for this idea, and zero customer conversations (FACTS §5). In the 2016 letter's terms, the plan manages to the proxy (the matching engine) and never to the person.

**4. What's the flywheel?**
The generic dating loop is that more members in a metro make better local matches, better first dates and word of mouth, which bring more members. This pitch's only revenue line works against that loop. Tokens sell searches outside your city, so they earn most when the local pool is thin and less as the loop succeeds and local density rises (PITCH.md "How it makes money"; prototype: "Near me… Included"). In a working flywheel, the monetization feeds the loop, as lower prices bring more customers. Here the business is paid at the customer's worst moment ("no one near you, pay to look elsewhere"), while incumbents bundle the same feature into a subscription (Tinder Passport, Hiki Premium; FACTS §1). One compounding asset is possible: structured, literal answers that improve match reasons over time. But there is no model behind it yet ("No AI runs here", FACTS §6), and AI matching is already reaching the incumbents (Tinder "Chemistry", FACTS §4).

**5. Two-way door or one-way?**
The next step, a one-page PR/FAQ in front of 10 customers, is a cheap two-way door, and that lowers the bar for trying it. Building and launching is closer to a one-way door. Real users would come from a population the evidence flags for safety risk, and the safety, verification and legal obligations for this population are "Not researched" (FACTS §7). A two-sided niche network also takes years to build density: Hiki launched in 2019 with about 1,000 users and claims about 200k active today (FACTS §1). Per the 1997 letter, the long game is the only game in this category. Nothing in the record commits to it: the idea is absent from `compass.md` and has been dormant since Q1 2026 (FACTS §5).

## The deciding reason

The release has no customer in it. The problem, today's behavior and why now are all `UNKNOWN`. The one benefit a customer would feel, the word-for-word reason ledger, was invented by the prototype builder rather than heard from a user, and the most-cited pain of this population, safety, is missing from both pitch and prototype. On top of that, the only revenue line sells the emptiness of the local pool, so the business earns most when the flywheel is failing. The durable need is real, and the PR/FAQ test is cheap enough that it could flip this vote. On the evidence today, though, the INVEST bar fails on two of its three legs: no release a real customer would forward, and no flywheel.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "A dating app for autistic adults that matches people on profile answers and location, shows each match's answers beside yours marked same / close / different, offers messaging and scheduled calls, and sells tokens to search outside your own city or state.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "PITCH.md: Problem UNKNOWN, What they do today UNKNOWN, Why now UNKNOWN; product line is 'AI matchmaking on profile and location, messaging and calls, tokens to match outside your city or state' (features plus a toll, no customer quoted)",
    "FACTS.md §5: 'Ties to the autistic community: none on record'; the record holds a requirements doc, a flowchart and an IG AI-assistant blueprint, and no customer conversation",
    "FACTS.md §1: Aspect 2025 (n=102) finds apps take a toll on energy and self-esteem, create a disclosure dilemma and raise safety concerns 'particularly for women and LGBTQIA+ participants'; Roth & Gillis: safety was the most-endorsed disadvantage",
    "FACTS.md §6: the prototype has 'No verification, reporting or blocking'; 'Not for me' only hides a card",
    "prototype: the reason ledger (your answer vs theirs, = / ≈ / ≠, 'Differences are shown on purpose') is a real customer-felt benefit, but it is hand-written ('No AI runs here') and came from the builder, not from a user",
    "PITCH.md + prototype: 'Near me… Included', 'Each new place uses 1 token'. The only revenue line earns from thin local density, which runs against the network flywheel",
    "FACTS.md §1: Hiki already matches on special interests, puts 'view profiles in other cities' in Premium, has location, age and ID verification and claims ~200k active users; Tinder Passport bundles location change",
    "https://apps.apple.com/us/app/id1466184914",
    "https://www.aspect.org.au/our-research/latest-research/dating",
    "FACTS.md §2: CDC 1 in 31 eight-year-olds (2022 data). The need is durable and the identified cohort is growing; this is the leg that passes"
  ],
  "falsifier": "A one-page PR/FAQ shown to 10 autistic adults who are single and looking: at least 4 say unprompted that they'd switch or pay and name the app they'd stop using (Hiki, Tinder, Hinge, etc.), and at least 2 of them name the side-by-side reason ledger or the explicit call scheduling as the reason. Separately, evidence that searching outside your city is a top want even where local supply is adequate would answer the flywheel objection.",
  "kill_condition": "By 2026-11-18: if the PR/FAQ can't be put in front of 10 autistic adults who are single and looking, or fewer than 4 of 10 say unprompted that they'd pay or switch and name what they'd stop using, the idea is dead and goes back to parked.",
  "test": "Kenneth writes a one-page PR/FAQ for 'Plainly': a headline about plain, word-for-word match reasons; a first paragraph in a customer's words; and FAQs on safety and verification, the price of a token, and why not Hiki. He shows it to 10 autistic adults who are single and looking, recruited only through channels whose moderators or organizers consent (for example a campus disability-services group or an autistic self-advocacy community), and asks no leading questions. Pass: at least 4 of 10 say unprompted that they'd pay or switch and name what they'd stop using. Kill: 3 or fewer, or fewer than 10 reached by 2026-11-18.",
  "changed": false,
  "new_evidence": ""
}
```
