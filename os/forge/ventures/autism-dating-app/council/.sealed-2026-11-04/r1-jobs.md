# Steve Jobs lens — round 1

**Restatement:** A dating app for autistic adults. It matches on profile answers and location, shows each match's answers beside yours, lets you message or request a call, and charges tokens to search outside your home area.

## Through this lens

1. **The one moment.** The prototype's moment is "Show reasons": a ledger that puts your answer and theirs side by side on each topic, marked = same, ≈ close or ≠ different. Differences are shown on purpose (render/02; "How matching works" in index.html). For this audience that's more than functional. It takes the guessing out, and details like "Sam is not told" and the rows for written plans and reply speed show real care. But PITCH.md never mentions the ledger, and the first screen isn't built around it. That screen's only decision is a price gate: "Near me — Included" or "Another city or state — 1 token". The pitch's one monetization line has become the headline control.

2. **One sentence.** "A dating app for autistic adults" passes the non-expert test. It also describes Hiki, Wable, Atypikoo and Mattr just as well (FACTS §1). The sentence that would make the product legible as *this* product is "it shows you, answer by answer, why you match," and that is the prototype's lede, not anything in Kenneth's pitch.

3. **What did Kenneth cut?** Nothing. The pitch lists every part it has: AI matching, location, messaging, calls and tokens. It has no v1 exclusion list, and Problem, What they do today, Why now and Why him are all UNKNOWN (PITCH.md). The 1997 WWDC Q&A treats focus as saying no to good ideas, and this pitch has said no to none. Kenneth's portfolio points the same way: the venture isn't in `compass.md`, and it would sit beside five other ventures that have live kill checks (FACTS §5). That is the opposite of the 1997 cut to a four-product grid (Isaacson, *Steve Jobs*, ch. 25).

4. **Experience first, or technology first?** Technology first. The pitch leads with "AI matchmaking". In the same week Kenneth sketched Students-as-stocks with "the same mechanics (AI matching plus virtual tokens)" (FACTS §5), so the mechanics came before the audience. The prototype shows the result. Its best moment works with "No AI runs here" (BUILD-NOTE.md): structured answers compared word for word carry the whole experience. The AI the pitch leads with isn't what makes it good.

5. **Would someone show it to a friend unprompted?** Unknown, because no target user has seen it. The ledger is the one part plausibly worth sharing. Isaacson's account of end-to-end control is that you own the whole experience, and this one stops short of the moments where trust is decided. There is no onboarding and there are no profile questions, though those questions *are* the matching. There is no verification, reporting or blocking either: "Not for me" only hides a card (FACTS §6). That gap matters for a population whose most-endorsed drawback of online dating is safety (FACTS §1: Roth & Gillis; Aspect).

## The deciding reason

The best thing on the table, the answer-by-answer ledger, isn't Kenneth's choice. stark built it in one pass from a one-liner, and it works without the AI the pitch leads with. What Kenneth actually brought is a feature list (AI matching, messaging, calls, tokens) whose mechanics he applied to a different concept the same week. It has no stated problem and no "will not do" list. In the prototype that list turns into a paid place-picker on the first screen, where the person should be. This lens rewards a founder who started from the experience and cut until only that remained. A pitch that cut nothing and started from mechanics hasn't earned his time, however good a prototype a builder can wrap around it.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "A dating app for autistic adults. It matches on profile answers and location, shows each match's answers beside yours, lets you message or request a call, and charges tokens to search outside your home area.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'Problem. UNKNOWN in Kenneth's words.' 'Why now. UNKNOWN.' 'Why him. UNKNOWN.' The product line is a feature list ('AI matchmaking on profile and location, messaging and calls, tokens to match outside your city or state') with no v1 exclusions.",
    "FACTS.md §5: 'A sibling concept from the same week with the same mechanics (AI matching plus virtual tokens): Students-as-stocks', so the mechanics came before the audience.",
    "FACTS.md §5: 'This venture does not appear in compass.md'. Five other ventures carry live kill checks.",
    "prototype: the first screen's only decision is 'Where to look', either 'Near me — Included' or 'Another city or state — 1 token'. The paid gate is the headline control above the one button.",
    "prototype: the core moment is the 'Show reasons' ledger (You wrote / [Name] wrote, marked = / ≈ / ≠). The page states 'No AI runs here', so the moment works without the AI the pitch leads with.",
    "BUILD-NOTE.md and the PITCH.md chair's note: stark wrote the match reasons and the ledger concept by hand. They are not specified anywhere in PITCH.md.",
    "FACTS.md §6: no onboarding or profile creation, and no verification, reporting or blocking. 'Not for me' only hides a card.",
    "FACTS.md §1: Hiki Premium already lets users 'view profiles in other cities', the same unlock the token sells."
  ],
  "falsifier": "Kenneth writes, in his own words, the problem he has seen in autistic adults' dating and three things v1 will not do, and the product is built around the answer-by-answer ledger rather than around AI or tokens. Then, unguided, at least 4 of 5 autistic adults reach and use the ledger without help, and at least 2 of 5 ask to show it to someone.",
  "kill_condition": "By 2026-11-19 the idea is dead if either (a) Kenneth hasn't written a one-paragraph problem statement and a 3-item v1 'will not do' list, or (b) fewer than 3 of 5 autistic adults using the prototype unguided reach and explain a ledger row without help, or none ask to share it.",
  "test": "Days 1-2: Kenneth writes the problem in his own words and the three things v1 won't do. Days 3-14: watch 5 autistic adults use the existing prototype unguided on their own phones, with no explanation first. Per BusinessWeek 1998, show them, don't survey them. Pass: at least 4 of 5 open 'Show reasons' and can say what an = or ≠ row means without help, and at least 2 of 5 ask to show it to someone or ask when it will be real.",
  "changed": false,
  "new_evidence": ""
}
```
