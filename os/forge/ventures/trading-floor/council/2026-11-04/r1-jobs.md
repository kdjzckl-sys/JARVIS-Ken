# Steve Jobs lens — round 1

**Restatement:** A browser paper-trading simulator on one synthetic limit order book, where S&T candidates take the market-making or execution seat and get a debrief that attributes their P&L and tests it against luck. The pitch asks whether it should become a product for people other than Kenneth.

Lens sources used: the 1997 WWDC closing Q&A (start from the customer experience and work back to the technology; focus means saying no to good ideas), Isaacson's *Steve Jobs* ch. 25 (the 1997 cut to four products on a 2x2), the 1998 BusinessWeek interview (the product has to lead, because customers can't specify it), and Isaacson on end-to-end control and simplicity. All of it is paraphrased. I read the prototype as source code (screens, copy, flow), not as a running app.

## Through this lens

**1. The one moment, and whether it delights.** The moment is the debrief verdict. Before any number appears, the screen tells you where your money came from, for example "You finished green, but not from market making… That does not repeat" (components/Debrief.tsx `verdictFor`). Below |t| = 2 it adds the luck gate, "Not distinguishable from luck." That is opinionated and honest, which is more than functional. But reaching it takes a lot. You go lobby, then "Start", then the briefing, then "Open the session". Then you have to quote on a three-column terminal with a keyboard rail and sit through at least a 3-minute session ("Show up" is SPY, `sessionSeconds: 180`, scenarios.ts line 382) before the debrief appears. That's about 4 minutes, and only on a screen at least 1024 px wide (app/page.tsx lines 401-410). The closest thing to a 30-second moment is the 45-second drill ("Watch the tape. Was this flow informed, or was it noise?", then "You said X · it was Y", DrillMode.tsx), and the lobby demotes it to a secondary card.

**2. One sentence a non-expert understands.** The app's own line is "Both sides of the desk, one order book, paper money" (app/page.tsx line 1221). It's tight, but a non-expert can't decode it. The product paragraph in PITCH.md can't be followed without "spread capture net of adverse selection" and "implementation shortfall against arrival mid." A sentence like "a desk simulator that tells you when you got picked off and whether it was luck" would do the job, but it appears nowhere in the pitch. The pitch partly trips the "needs a paragraph before it makes sense" pattern.

**3. What Kenneth cut.** At the design level the cuts are real and show taste:
- the book is not built on a live feed (projects/trading-floor.md line 29)
- nothing is scored on P&L and there is no P&L trend line (Campaign.tsx header; project file line 104)
- no headlines are invented on a real tape
- FX and futures were dropped, with evidence (FACTS.md §6)

At the product level he did the opposite of the 1997 cut. Since v1 he has added:
- a second product, `/desks`: four derivatives desks (rates, exotics, convertibles, XVA) with named dealers and clients, 127 of the README's 310 tests
- a 9-scenario campaign, ranks and XP, instrument unlocks
- three price modes, a closing auction, the counterfactual and the retrade

PITCH.md lists only additions ("Since then: rates, exotics, convertibles and XVA desks; a campaign…"). It names nothing v1 refuses to do.

**4. Experience first, or technology first?** It started from an experience: "Getting picked off does" teach it (PITCH.md). That's the right origin. Since then the work has been judged against a tape (59/60 vs LOBSTER, the Hull and Haug reference values), not against a stranger's first minute. The only user the experience was designed around is the builder, and even his session count is UNKNOWN (FACTS.md §5).

**5. Would someone show it to a friend unprompted?** Unknown, and the product can't measure it. It has been public since 10-20 with no analytics and sessions kept in localStorage only. No feedback email is on record, and the LinkedIn ask has no record of being posted (FACTS.md §5). Kenneth shows it as an interview talking point (prep pack line 309). That's showing the build, not the experience.

**What I'd ask Kenneth directly:** what are the three things v1 will not do? I can find one candidate cut in the code. Make the drill and the debrief the product, keep the market-making seat as the one long-form mode, and drop `/desks`, ranks/unlocks and the live feed. The pitch doesn't make that cut, or any other.

## The deciding reason

The ask is to turn this into something other people use. That needs one moment a stranger reaches fast, and a product that has been cut down to that moment. What exists is an excellent personal instrument. Its best moment, the attributed debrief with the luck gate, sits about 4 minutes and a pro terminal deep, on desktop only. Meanwhile the product line has grown into two products (an equities microstructure sim and four derivatives desks), and the pitch names no cuts at all. No one but the builder is on record reaching the moment, so the craft is proven and the focus isn't. The burden of proof is on the pitch, and it hasn't met it.

```vote
{
  "seat": "jobs",
  "round": 1,
  "restatement": "A browser paper-trading simulator on one synthetic limit order book, where S&T candidates take the market-making or execution seat and get a debrief that attributes their P&L and tests it against luck, proposed as a product for people other than Kenneth.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "prototype: lobby primary card 'Show up' -> briefing -> 'Open the session' -> 3-minute SPY session (lib/engine/scenarios.ts line 382, sessionSeconds: 180) -> debrief; the core moment arrives about 4 minutes in, not under 30 seconds",
    "prototype: app/page.tsx lines 401-410 replace the desk with a NarrowScreen notice below 1024 px; desktop only",
    "prototype: components/Debrief.tsx verdictFor() and LuckGate open on an attribution sentence and a |t|<2 'Not distinguishable from luck' gate; a strong, honest core moment",
    "prototype: README.md 'Derivatives desks': /desks is a second mode with four desks (rates, exotics, convertibles, XVA) and named dealers and clients; 127 of 310 tests",
    "PITCH.md: 'Since then: rates, exotics, convertibles and XVA desks; a campaign of scenarios...; a pre-open briefing; a debrief'; additions only, no cut list",
    "FACTS.md §5: 'no outside users on record'; no analytics, localStorage only; LinkedIn feedback ask 'DRAFT, READY', no record of posting; Kenneth's session count UNKNOWN",
    "projects/trading-floor.md lines 29 and 104: design-level refusals (no live-feed book, no P&L trend line), counted in the pitch's favour"
  ],
  "falsifier": "Kenneth names a cut v1 (for example drill plus debrief as the front door, the market-making seat as the one long mode, /desks, ranks and the live feed removed), and 4 of 5 unguided S&T candidates who are not Kenneth reach a debrief and can say in their own words why they made or lost money.",
  "kill_condition": "By 2026-11-18, fewer than 3 of 5 unguided target users reach a debrief without help, or 0 of 5 ask to show it to someone. Then the product-for-others idea is dead and Trading Floor stays Kenneth's personal prep tool.",
  "test": "In 14 days (by 2026-11-18), watch 5 S&T candidates who are not Kenneth (for example from HSF or Stillman Exchange) use the live URL unguided on a laptop, starting at the lobby. Pass: at least 4 of 5 reach a debrief in under 10 minutes without help, and at least 2 ask to send it to someone.",
  "changed": false,
  "new_evidence": ""
}
```
