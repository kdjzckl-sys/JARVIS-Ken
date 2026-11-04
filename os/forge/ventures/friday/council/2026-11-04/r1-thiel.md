# Thiel lens — round 1

**Restatement:** FRIDAY is a Windows desktop overlay, hidden from screen share, that listens to both sides of a call, answers on a keypress (and can reach your calendar and notes through connectors), then writes a transcript and recap. The pitch proposes selling it to people who run back-to-back calls across several roles.

## Through this lens

Sources: *Zero to One* ch. 13 for the seven questions, ch. 3–5 for the four sources of monopoly and last-mover advantage, and "Competition Is for Losers" (WSJ, 2014) on why a crowded category drives profit to zero.

**1. What is the secret?** None that a smart person would dispute. The README's own framing is "Same idea as Cluely". The edge it claims is that FRIDAY sits inside an existing connector fleet instead of being a silo (README L4-6, PITCH.md L17). That edge is already consensus:
- Zoom sells a Custom AI Companion add-on that connects your own knowledge sources, at $12/user/mo (FACTS.md §1 row 5).
- Granola shipped an MCP server and APIs in March 2026 (FACTS.md §4).
- Third-party reviews list calendar, CRM and knowledge-base integrations for Cluely. The reviews disagree on details, and I found no official Cluely docs ([fritz.ai](https://fritz.ai/?p=18978)).

The problem line ("the other seven contexts keep running in his head") describes a pain. It is not a belief about the market that the incumbents get wrong.

**2. Smallest market it can dominate first, and who is in it?** None is named. "People who run back-to-back calls across several roles" (PITCH.md L7) covers most knowledge workers. The count is UNSOURCED, no price is set (FACTS.md §2), and no 20 to 50 people are identified. The nearest real niche is the stealth live-answer overlay, and it is already occupied:
- Cluely: $20.3M raised, $5.2M ARR.
- Final Round: $6.88M seed.
- LockedIn: paid product.
- Three free open-source clones: Pluely (MIT), Glass (GPL-3.0), Natively (FACTS.md §1 rows 1, 7, 8).

**3. Which of the four monopoly sources does it build?** None.
- **Proprietary tech:** no. Every part is a commodity: the capture-hiding API has been documented since 2020 (FACTS.md §4), plus `faster-whisper base.en` and Haiku through `claude -p` (README L60, L166).
- **Network effects:** no. It is a single-player tool.
- **Scale:** the economies of scale belong to incumbents. Otter reports 1B+ meetings processed (FACTS.md §1 row 2).
- **Brand:** none. FRIDAY has zero outside users and isn't deployed (PITCH.md L3, L23).
- **The fleet edge:** it is Kenneth's own `.mcp.json`. An outside user doesn't have that fleet, and whether the edge survives outside his setup is UNKNOWN (PITCH.md L17).

**4. 10x better at something that matters, or 20% better at many things?** Neither, on this evidence. The one strong number is warm-lane latency of 1.3 to 1.6 s, against Cluely's reported 5 to 90 s at launch (README L60; FACTS.md §3). But that number came from synthetic questions, never a real meeting (README L64-66; FACTS.md §5), and the Cluely figure dates from April 2025. On features FRIDAY is behind:
- no screen OCR and no speaker diarization (README L295-301)
- Windows only
- needs Stereo Mix or VB-Cable plus a logged-in `claude` CLI to hear the other side
- no installer, auth or billing (FACTS.md §6)

**5. Will the position hold in 2036, and what erodes it?** It doesn't hold now. Three things erode it:
- **Bundling:** in-meeting AI is free with paid Zoom, and Teams and Meet ship their own (FACTS.md §1 rows 5-6).
- **Free clones:** the overlay pattern is MIT and GPL code (row 8).
- **Shrinking use cases:** in-person interview rounds are back, and there is consent litigation against recording tools (FACTS.md §4).

Last-mover advantage needs the final great development in a specific market. FRIDAY arrives roughly 18 months after the category leader and builds on that leader's design.

**The seven questions, scored plainly:**

| Question | Score | Why |
|---|---|---|
| Engineering | weak | Careful work, commodity parts |
| Timing | weak | "Why now" is UNKNOWN (PITCH.md L13). The category window opened April 2025 and is now bundled |
| Monopoly | weak | No small market named |
| People | weak | No real-meeting use on record. An open P0 says not to run it in a real meeting (FACTS.md §5, inbox.md L207) |
| Distribution | weak | No channel to outside users (FACTS.md §5) |
| Durability | weak | See question 5 |
| Secret | absent | See question 1 |

That is zero strong answers out of seven. Two instant-PASS patterns apply: a crowded category where the product would compete on features and price, and no secret, since anyone who read the Cluely launch news would build the same thing.

## The deciding reason
There is no secret. The README calls this "the same idea as Cluely". The only claimed difference, a copilot that reaches your own connectors, is already sold by Zoom, shipped by Granola, and reportedly offered by Cluely. Without a secret there is no small market to own and no monopoly mechanism to compound. What's left is a well-engineered entry into a crowded, bundling category, against $20M+ funded leaders and free open-source clones. That is the competition this framework says to escape. This PASS is only on turning FRIDAY into a product for other people. Whether it is worth finishing as Kenneth's own tool for Auctus follow-ups is a different question, and this seat doesn't vote on it.

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "FRIDAY is a Windows desktop overlay, hidden from screen share, that listens to both sides of a call, answers on a keypress (and can reach your calendar and notes through connectors), then writes a transcript and recap. The pitch proposes selling it to people who run back-to-back calls across several roles.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md L9 / jarvis-friday/README.md L4-6: 'Same idea as Cluely'; the only claimed edge is reaching Kenneth's own connector fleet, and whether that survives outside his setup is UNKNOWN (PITCH.md L17)",
    "FACTS.md §1 row 1: Cluely raised $20.3M and reports $5.2M ARR; Pro tier is $19.99/mo",
    "FACTS.md §1 row 8: free open-source clones of the same overlay: Pluely (MIT), Glass (GPL-3.0), Natively",
    "FACTS.md §1 row 5: Zoom AI Companion is bundled free with paid licenses; the Custom AI Companion add-on connects your own knowledge sources for $12/user/mo",
    "FACTS.md §4: Granola shipped an MCP server and APIs in Mar 2026; WDA_EXCLUDEFROMCAPTURE has been documented since Windows 10 2004 (2020)",
    "FACTS.md §2: buyer count for the stated segment UNSOURCED; no price named",
    "prototype: Windows-only Python HUD that needs Stereo Mix/VB-Cable and a logged-in claude CLI; no installer, auth, billing, macOS, screen OCR or diarization (README L164-168, L295-301)",
    "FACTS.md §5: no repo evidence of a real-meeting session; inbox.md L207 P0 'Do NOT run FRIDAY in a real meeting until fixed'",
    "https://fritz.ai/?p=18978 (third-party review listing Cluely calendar, CRM and knowledge-base integrations; reported, not official)"
  ],
  "falsifier": "A named starting segment of 20 to 50 people who share a premise the incumbents get wrong, in their own words. An example would be Windows professionals who already run their own MCP/Claude connector setup and say that Cluely, Granola and Zoom AI fail them because live answers can't reach their own local records without a cloud bot. Evidence that no incumbent or free clone already serves that segment would also be needed.",
  "kill_condition": "If by 2026-11-18 Kenneth can't name 20 specific people in a starting segment, or fewer than 3 of 20 say in a call that existing meeting copilots fail them for the reason FRIDAY addresses, FRIDAY is dead as a product. It may remain a personal tool.",
  "test": "In 14 days, list 20 named people who take at least 10 external calls a week and already run a personal AI connector setup (Claude Code/MCP or similar). Hold 15-minute problem calls with them. Don't show FRIDAY and don't pitch Cluely. Pass: at least 5 of 20 say unprompted that their current tool (Cluely, Granola, Otter, Zoom/Teams AI or nothing) fails because live answers can't reach their own records, and at least 3 of those 5 say they'd pay $20/mo or more. Kill: fewer than 3 of 20, or 20 names can't be found.",
  "changed": false,
  "new_evidence": ""
}
```
