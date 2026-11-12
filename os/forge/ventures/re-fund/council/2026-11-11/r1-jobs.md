# Steve Jobs lens — round 1

**Restatement:** A real estate fund that Kenneth and a college-student friend would raise $5–10MM for from accredited angels and institutions, to buy properties in an emerging or fast-growth market that hasn't been chosen yet.

## Through this lens

**What the prototype shows.** The first screen is an LP offer page: "Raising now", "Fund I (working name)", and six fact tiles. Four of them, plus the target market under the strategy toggle, are amber PLACEHOLDERs: track record "not stated", property type "not chosen", fees and carry "not set", target market "not chosen" (index.html:77-80, 97). The one action is to tick the accredited box and press "Soft-circle $100,000" (index.html:113-118). The result screen plays a spring-animated check mark and says "Indication recorded" (index.html:129-131), then lists the four things you'd need before a real commitment. All four are PLACEHOLDER, including "Offering documents: none exist" (index.html:150-155). Screen 1 says "Raising now" (index.html:69) and screen 2 says "no raise has started" (index.html:145).

1. **The one moment, and is it delightful?** The product is built around the soft-circle, and that moment works against itself. The page celebrates a commitment, then lists everything the LP would be committing to, and every item is blank. Stark built it honestly. The honesty shows the moment has nothing inside it. A fund's product is its thesis plus the managers' judgment, and the page is only the wrapper. This wrapper is functional at best because the thing it wraps doesn't exist yet (PITCH.md:6, 12, 24).

2. **One sentence a non-expert understands?** "Two college students run a real estate fund" (index.html:72) is easy to understand, but it names a category, not a product. Nobody can finish the sentence "it buys ___ in ___ and wins because ___", because property type, market and strategy are all UNKNOWN (PITCH.md:12). The only stated edge is "because we are college students" (PITCH.md:18). That's a fact about the managers, not a reason for an LP to pick this fund.

3. **What did Kenneth cut?** Nothing. Apple's 1997 rescue was a 2x2 grid: it kept four cells and killed everything else (Isaacson, *Steve Jobs*, ch. 25). This pitch has one axis, emerging vs. established, and keeps both sides: "wherever there is any emerging market … or an established market where we can grow fast" (PITCH.md:12). The prototype ships that indecision as a toggle (index.html:83-99). PITCH.md:12 lists four property types and four strategies, so 2 × 4 × 4 = 32 possible funds, and none is chosen (computed). The closest working analog made the cuts this pitch hasn't. Sample Gates co-invests in $10–20M projects instead of buying property directly, runs a 5-year life with an 8% pref, and has an investment committee of experienced executives (FACTS.md:15). The question for Kenneth: what are the three things Fund I will not do?

4. **Experience first, or technology first?** It started with the vehicle. Kenneth's verbatim pitch names the structure, "a fund that we fundraise for" (PITCH.md:3), and nothing the LP wants. The Problem line is UNKNOWN (PITCH.md:6) and Why now is UNKNOWN (PITCH.md:21). The 1997 WWDC Q&A argues for starting from the customer's experience and working back to the technology. Here a legal wrapper (GP/LP under Reg D) came first and is looking for a thesis. That's this seat's "technology looking for a problem" pattern, in finance form.

5. **Would someone show it to a friend unprompted?** For an LP, showing a friend means forwarding the page to another investor. This is my inference, untested: someone who forwards a page that reads "track record: not stated" and "fees: not set" takes on reputational cost and gets nothing for it. So the prototype gives no reason to share it. No user has seen it (FACTS.md:113), so the actual answer is unknown.

**Against the INVEST bar.** The bar is a core moment that's clear in 30 seconds, a one-sentence explanation, and visible focus: a short list of what v1 does and a longer list of what it refuses to do. The first two are partly met. The mechanics of the soft-circle are clear in seconds. The focus list is empty on both sides. The pitch also trips two instant-PASS patterns: the vehicle came before the problem, and even after 300 words the reader can't say what the fund buys. On focus across the portfolio, the fund doesn't appear in compass.md, and it is one of 32 venture entries in the registry (FACTS.md:57, 60). Nothing in the pitch shows it was chosen over something else.

## The deciding reason

This seat judges whether the experience is the product and what was said no to. On both counts the pitch has nothing to judge yet. The product's whole content is either placeholder or "any market", and the prototype's one moment asks an accredited investor to commit to an empty set. Then it shows them the empty set. Focus is the work here. Until Kenneth picks one property type, one market and one strategy, and writes down what Fund I won't do, there's no product to make simple, so this is a PASS with high confidence.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "A real estate fund that Kenneth and a college-student friend would raise $5-10MM for from accredited angels and institutions, to buy properties in an emerging or fast-growth market that hasn't been chosen yet.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md:12: property type, strategy and target market are all UNKNOWN; the market is 'wherever there is any emerging market in re that isnt tapped or an established market where we can grow fast', so both options are kept and nothing is cut",
    "prototype: four of the six fact tiles plus Target market are PLACEHOLDER (index.html:77-80, 97); the strategy toggle ships the undecided choice as a UI control (index.html:83-99)",
    "prototype: the result screen celebrates 'Indication recorded' with a spring-animated check (index.html:129-131), then lists four prerequisites for a real commitment, all PLACEHOLDER, including 'Offering documents: none exist' (index.html:150-155)",
    "prototype: screen 1 'Raising now' (index.html:69) contradicts screen 2 'no raise has started' (index.html:145)",
    "PITCH.md:3, 6, 21: the verbatim pitch names the vehicle ('a fund that we fundraise for'); Problem and Why now are UNKNOWN; the only stated edge is 'because we are college students' (PITCH.md:18)",
    "FACTS.md:15: the closest working analog, Sample Gates, made the cuts (co-invests in $10-20M projects rather than buying direct, 5-year life, 8% pref, experienced investment committee) and closed $7.83M from 73 investors",
    "FACTS.md:57, 60: the fund is absent from compass.md and is one of 32 venture entries in the registry"
  ],
  "falsifier": "A revised PITCH.md and prototype that name one property type, one market and one strategy, give a fee/carry line, list at least three things Fund I will not do, and build the soft-circle moment around one specific (illustrative) target deal instead of placeholders; plus at least 2 of 5 accredited viewers asking for the next conversation without prompting.",
  "kill_condition": "Dead if by 2026-11-25 Kenneth cannot write a one-sentence thesis naming one property type, one market and one strategy, with three explicit things Fund I will not do; or if fewer than 2 of 5 accredited people shown the focused page ask for a follow-up.",
  "test": "By 2026-11-25: Kenneth writes the cut (one sentence: one property type, one market, one strategy, the fee/carry line, three things Fund I won't do) and rebuilds the offer page around one illustrative target deal with zero placeholders. He then shows it unguided to 5 accredited people he already knows, framed as a feedback conversation: not an offer, no amounts taken. Pass: at least 4 of 5 restate the thesis back in one sentence without help, and at least 2 ask for a follow-up or offer to introduce another investor.",
  "changed": false,
  "new_evidence": ""
}
```
