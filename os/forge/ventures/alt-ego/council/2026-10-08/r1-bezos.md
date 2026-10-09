# Bezos lens — round 1

**Restatement:** Alt. Ego is a free web app for ambitious 18-24-year-olds that reads their personality archetype, turns it into a personal plan, and promises peer "Houses" that hold them to that plan; the next 14 days ship a shareable archetype card (the Origin Card) and accelerator applications.

Works drawn on: the PR/FAQ process in *Working Backwards* (Bryar and Carr, 2021); the 1997 shareholder letter on the long term; the 2016 "Day 1" letter (customer obsession over competitor obsession, resist proxies, decide with about 70% of the information); the 2015 letter (one-way and two-way doors); the 2012 re:Invent fireside point about building on what won't change; and Amazon's flywheel, after Collins's *Good to Great*. Everything below is paraphrase applied to the files, not anyone's words.

## Through this lens

**1. The press release: is it a benefit the customer feels, or a feature the company is proud of?**
The *Working Backwards* method is to write the release first and stop if a customer wouldn't care. Here is the release the shipped copy implies. Headline: "Your plan, witnessed." First paragraph: "Alt. Ego opens its first wave to 18-24-year-olds tired of quizzes that label them and apps that forget them. It reads who you are, turns that into a 90-day plan, and puts you in a House of people built like you who can see whether you follow through" (`gtm/index.html` lines 1160-1163, 1359-1360, 1416). That's a real benefit, the kind people forward. But the method also asks for a customer quote, and there's nobody to quote. The funnel shows 0 feedback notes and 0 fit-check submits, and its 6 completes include test sessions (FACTS §5; `dashboard/latest.json`).

What a user can actually get on the day the card ships supports a different release: "A free 25-minute test gives you your archetype and a card for your Story." That's a feature release, and it describes the thing the landing page itself dismisses: "A quiz reveals you, then it's done with you" (`index.html` line 1187). Much of the copy is also founder vocabulary a customer would have to learn first: Astra, Higher-Self, Power Hexagon, Shadow map, Standing, Council (`index.html` lines 1243-1323).

**FAQ the release can't answer honestly.** Customers will ask "Who's in my House?" The honest answer today is "no one." `server/routes/` has no House, feed or multi-user route, and Brotherhood state lives only on the user's own profile (FACTS §6). The prototype covers the gap with hardcoded figures that every new user sees:
- Home: "House of Iron · 14-day Discipline Forge. Day 6 of 14. Your contribution: 5/5. House standing: 3rd of 12" (`alt-ego-app.html` line 5324, static, touched by no script).
- The House tab: "211 / 235" proofs, "3rd of 12", and a feed item, "Marcus completed his 30-day strength block. His Circle witnessed the proof." (lines 6235-6263).
- "47 active members" is written into every House description (line 12111).

The core claim of the release, "a score you can't fake" (line 1405), currently sits on top of numbers that are faked. A PR/FAQ review would stop at this FAQ.

**2. Which customer need here won't change in 10 years?**
Two needs will last. People want to become who they say they'll be, and they follow through more when someone they respect is watching. Accountability groups are far older than software, and Tomo's claim of 10,000+ paying customers in about 3.5 months for an AI accountability coach suggests people pay for follow-through today (FACTS §1, company claim). The archetype reveal also lasts, but it's the commodity layer: 16Personalities shows 1.58B+ tests, free (FACTS §1). The durable, paid-for need sits under Brotherhood, which is the one world that isn't built.

**3. Is the pitch obsessed with customers or with competitors?**
With competitors, by its own text. The pitch defines the problem as three tools failing: a quiz, a habit tracker and a group chat (PITCH.md "Problem"). No customer pain is quoted, and the ground-truth instrument the app built for customer feedback ("Did we get you right?", line 5260) has 0 submits. The 2016 letter's warning about proxies applies directly. The OS north star is Instagram reach and the compass target is "10M beta users" (FACTS §5). Neither measures the customer outcome the release sells, which is whether a user followed through on the plan. Nothing in the repo measures that.

**4. What's the flywheel? Which loop gets stronger with every customer?**
On paper the flywheel is plausible: more members make Houses denser, denser Houses mean better-matched witnesses, better witnesses mean more follow-through, follow-through produces receipts worth sharing, and receipts bring in more members. None of it turns today, because there's no multi-user backend (FACTS §6). The "Astra re-reads" loop (`index.html` lines 1339-1341) improves one user's read and does nothing for the next user. The Origin Card lowers acquisition cost but doesn't make the product better for the next customer. Its referral landing, "Your friend is The Sovereign. Which one are you?" (`landing-c-sovereign.png`), sends the friend into a solo quiz rather than into the sharer's Inner Circle. That misses the smallest flywheel available, friends holding friends, which needs no House density at all. And the Inner Circle invite field (line 6209) has no server route to connect two users.

**5. Is starting this a two-way door?**
The 14 days are a two-way door. The card is built and has ANVIL's WEB SHIP, and shipping it takes a fast-forward and a Manual Deploy (FACTS §6). Accelerator applications are also mostly reversible. Per the 2015 letter, that lowers the bar to try. But the ask is wider than 14 days. It also keeps Alt. Ego's compass seat as the biggest bet, which has been held since at least June through a formal halt, slipped ship dates and 0 reels posted (FACTS §5). The 2016 letter also says to decide fast at about 70% of the information you'd want. On the benefit the release sells, the information is close to 0%, and the 14-day plan doesn't collect any (see deciding reason).

## The deciding reason

I can't write the customer quote into the press release, because there's no customer evidence behind it: 0 feedback notes, 0 fit-check submits, and 6 completes that include test sessions. The benefit the release would sell, being held to your plan by people who know you, is the one part that isn't built, and fake member counts and a fake feed stand in for it. The proposed 14 days ship the quiz-and-card. That tests whether people share an archetype, which 16Personalities has already answered at 1.58B tests. It doesn't test whether anyone wants the accountability. A two-way door lowers the bar, but it doesn't make a benefit nobody has tested into a tested one. The next step should test the release itself.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "A free web app for ambitious 18-24-year-olds that reads their personality archetype, turns it into a personal plan, and promises peer Houses that hold them to it; the next 14 days ship a shareable Origin Card plus accelerator applications.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "FACTS.md §5: 7-day funnel 42 landing views -> 6 completes, test sessions included; 0 fit-check submits, 0 feedback notes, 0 waitlist",
    "FACTS.md §6: server/routes has no House, feed or multi-user route; Brotherhood state is client-side, synced only to the user's own profile",
    "prototype: alt-ego-app.html line 5324 shows every user 'House of Iron · Day 6 of 14 · House standing: 3rd of 12' (static); lines 6235-6263 static '211 / 235' and 'Marcus completed his 30-day strength block'; line 12111 '47 active members' for every House",
    "PITCH.md Problem: defined as three competitor failures (quiz, habit tracker, group chat); no customer quoted anywhere",
    "prototype: index.html line 1187 'A quiz reveals you, then it's done with you', while the 14-day plan ships the quiz-and-card loop",
    "prototype: landing-c-sovereign.png sends the referred friend to a solo quiz ('Which one are you?'), not into the sharer's Inner Circle",
    "FACTS.md §1: 16Personalities 1.58B+ tests free; Tomo 10,000+ paying customers in ~3.5 months for accountability (company claim): the paid need is follow-through, not the reveal",
    "FACTS.md §5: OS north star is Instagram reach and the compass target is 10M beta users, both proxies; nothing measures follow-through"
  ],
  "falsifier": "Customer voice on the accountability benefit: 4 or more of 10 target 18-24-year-olds, shown a one-page PR/FAQ for the witnessed-plan benefit or placed in a concierge accountability group, say unprompted that they'd pay or switch and name what they'd stop using; or 2+ real 3-person groups of non-test users sustaining daily proof for 10 of 14 days.",
  "kill_condition": "By 2026-11-06: fewer than 2 real accountability groups (3+ people each, not Kenneth or test sessions, in-app or concierge) have logged proof on 10 of 14 consecutive days, and no user has paid or pre-paid. The witnessed-plan benefit is then unproven and Alt. Ego should lose the biggest-bet seat.",
  "test": "Concierge Brotherhood, no code, 14 days: recruit 10 target users (18-24, from reveal completes and campus), split them into two 5-person groups in an existing group chat. Each person locks one 14-day commitment and posts daily proof, and Kenneth runs a Sunday Council. On day 1 show the same 10 a one-page PR/FAQ. Pass: 6 or more of 10 log proof on at least 10 of 14 days AND 4 or more say unprompted they'd pay (and name a price) or switch, and name what they'd stop using. Kill: 3 or fewer reach day 10.",
  "changed": false,
  "new_evidence": ""
}
```
