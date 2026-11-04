# Marc Andreessen lens — round 1

**Restatement:** FRIDAY is a Windows desktop overlay, hidden from screen share. It transcribes both sides of a live call, answers on a hotkey (about 1.5 s on the warm lane, 22–67 s on the connector lane) and writes a transcript plus a decisions recap when the call ends. It is pitched at "people who run back-to-back calls across several roles", and the paying segment is not named.

## Through this lens

The lens is the market-first rule from *"The Only Thing That Matters"* (pmarchive, 2007). Of team, product and market, market matters most. A great market pulls a merely adequate product out of a startup, and when product/market fit is happening, customers buy as fast as you can ship. Question 5 uses *"Why Software Is Eating the World"* (WSJ, 2011).

**1. How many real potential customers, and what do they spend today?**

The category spend is real and sourced:
- Otter: $100M+ ARR on 35M+ users.
- Fireflies: 20M+ users and a $1B+ valuation.
- Granola: a $1.5B valuation (FACTS.md §1).

The slice FRIDAY would actually sell into is small and thin:
- **The live, hidden-overlay answer slice.** Its only disclosed revenue is Cluely's $5.2M ARR, and that is after $20.3M raised (FACTS.md §1–2). One secondary source I couldn't verify splits that into about $2.5M enterprise (largely one contract) and about $2.7M consumer ([yespress](https://yespress.io/chungin-lee)).
- **FRIDAY's own segment.** The count is `UNSOURCED` and no price has been named (FACTS.md §2; PITCH.md L15).
- **The $3.47B figure.** It is a top-down analyst number whose method nobody reviewed (FACTS.md §2). That matches this seat's instant-PASS pattern.

**2. Growing, flat or shrinking?**

Users are growing, but the price a standalone seat can charge is falling toward zero:
- Analysts project a 25.8% CAGR, and Granola's valuation went from $250M to $1.5B in 10 months (FACTS.md §1–2). That is money chasing a growing market.
- Zoom bundles in-meeting AI into paid licenses at no extra cost (FACTS.md §1, row 5).
- Google folded Gemini, including Meet's "take notes for me", into Workspace in 2025. It dropped the old $20+/user/mo add-on and raised the base plan by about $2 ([9to5Google](https://9to5google.com/2025/01/15/google-workspace-gemini-price-increase/); [ITPro](https://itpro.com/software/workspace/google-workspace-is-getting-a-gemini-makeover-but-prices-are-going-to-increase)).
- Otter's own numbers come to about $2.86 per user per year (FACTS.md §2).

The hidden-overlay slice has specific headwinds:
- Google and McKinsey brought back in-person interview rounds.
- A consent class action was filed against Otter.
- The category leader retreated from "cheat" positioning to a standard notetaker (FACTS.md §3–4).

**3. Would the market pull it, or must it be pushed?**

The market is pulling, but toward the platforms and the funded leaders. Free MIT/GPL clones (Pluely, Glass, Natively) already serve the hidden-overlay demand at $0 (FACTS.md §1, row 8). Nothing pulls on FRIDAY itself: no users, no waitlist, no price, and no real-meeting session on record. The one documented pull is Kenneth's own request for call context on Auctus follow-ups (FACTS.md §5, 2026-10-21 brief), and a bundled notetaker already does that job. Andreessen's essay says you can feel it when PMF isn't happening. Two months of building, 239 green checks and zero meetings is that feeling.

**4. What would PMF look like here, concretely?**

For a prosumer copilot, PMF would mean two things:
- At a stated price of at least $20/mo, at least 3 of 20 named target buyers commit to a paid pilot.
- At least 40% of pilots still use it weekly in week 4.

Neither has been measured, and no price exists to measure against. As built, the product also needs:
- Windows 10 2004 or later
- a loopback audio device (Stereo Mix or VB-Cable)
- each user's own logged-in `claude` CLI subscription (FACTS.md §6)

Whether Anthropic's terms allow that last arrangement wasn't checked (FACTS.md §7). So the market the current build can reach is a small fraction of the category's users, and that fraction is unknown.

**5. Is this software eating a non-software industry?**

No. Meetings already run on software. This is a feature fight inside software, and the platform owners (Zoom, Google, and Microsoft per FACTS.md row 6, which is `UNSOURCED`) are winning it by bundling the feature into licenses buyers already pay for. FRIDAY's stated edge is reaching the connector fleet. Granola now ships the same idea as a product, with an MCP server and APIs (Mar 2026, FACTS.md §4).

## The deciding reason

Meeting AI is a great market by this lens's test: large, sourced and growing. That is exactly why it fails FRIDAY. Buyers' budget line for the problem is already spent on Zoom, Workspace and Copilot licenses, and those bundles push the standalone price toward $0. The one sliver where FRIDAY's design differs, the hidden live-answer overlay, has disclosed only $5.2M of revenue across its funded leader, and free clones exist. The pitch names no segment, no count and no price. There is no buyer pool to price, and the repo shows no sign of pull, not even from the founder's own calls.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "FRIDAY is a Windows desktop overlay, hidden from screen share, that transcribes both sides of a live call, answers on a hotkey (~1.5 s warm lane, 22-67 s connector lane) and writes a transcript plus a decisions recap at the end, pitched at people who run back-to-back calls across several roles, with no paying segment named.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §2: Bottom-up count of FRIDAY's segment is UNSOURCED and no price is named (PITCH.md L15). The only market size is the top-down $3.47B analyst figure, with its methods not reviewed.",
    "FACTS.md §1-2: The only disclosed revenue in the hidden-overlay slice is Cluely's $5.2M ARR, on $20.3M raised. Free MIT/GPL clones (Pluely, Glass, Natively) serve the same pattern at $0.",
    "FACTS.md §1 row 5: Zoom bundles in-meeting AI at no extra cost. Otter monetizes at about $2.86/user/yr.",
    "https://9to5google.com/2025/01/15/google-workspace-gemini-price-increase/ : Google folded Gemini (including Meet note-taking) into Workspace and dropped the $20+/user add-on.",
    "FACTS.md §5: No real-meeting session is on record, and Ultron's P0 at inbox.md L207 still says not to run it in a real meeting. The only pull is Kenneth's own unexercised 2026-10-21 request.",
    "prototype: jarvis-friday/README.md L164-168 and L221-237 plus config.yaml L4-5. It requires Windows, a loopback audio device and the user's own logged-in claude CLI, which narrows the reachable market far below the category's user counts."
  ],
  "falsifier": "A named buyer segment with a sourced count and current spend on a live in-call answer tool that bundled Zoom/Workspace/Copilot AI does not serve. Or a priced offer in which at least 3 of 20 named target buyers commit to pay at least $20/mo.",
  "kill_condition": "If by 2026-11-18 no named segment has produced at least 3 of 20 commitments to a paid pilot at a stated price of at least $20/mo, FRIDAY-as-a-product is dead and stays a personal tool.",
  "test": "In 14 days: a one-page offer with a single price ($24/mo, Windows, live answers plus decisions recap wired to your own calendar and notes), put to 20 named multi-role operators who run back-to-back calls (e.g. small-business owners and brokers), asking each for a paid pilot. Pass: at least 3 of 20 commit to pay at that price. Kill: 1 or fewer.",
  "changed": false,
  "new_evidence": ""
}
```
