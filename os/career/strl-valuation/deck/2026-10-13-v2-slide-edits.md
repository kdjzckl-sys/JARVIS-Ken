# Deck v2: slide 9-12 edits (2026-10-13, ~17:10)

Applied to a LOCAL copy of Nicholas's v2 (pulled 16:55, matched the server text):
`deck/2026-10-13-Pitchdeck-v2-Ken-edits.pptx` (copy in Downloads as `Sterling Pitchdeck v2 - Ken edits (10-13).pptx`).
The shared v2 on SharePoint is NOT changed. The write was blocked as a shared-resource edit; Kenneth pushes it or says so.

## Why
1. Teammate review of slide 12: the "53%" break-even held the bull at 25%, so only the base gave up weight. With base and bull
   kept at 2:1, it is 50.3%. The model now has both: v7 Scenarios D30 (2:1, 50.3%, the headline) and D29 (bull held, 52.9%,
   Q&A backup). Change Log v7 row 171. Expected value $602.50 and target $645 are unchanged.
2. AI flag: the "X, not Y" construction appears five times across slides 9-12 and their notes; it is the pattern readers
   most associate with AI writing. Each is rewritten with the same numbers and meaning.

## Slide text (before -> after)
| Slide | Before | After |
|---|---|---|
| 9 | EBITDA margin of 20.2% vs. 11.7% for peers: the premium buys margin the group doesn't have | EBITDA margin of 20.2% vs. 11.7% for peers explains the premium |
| 9 | The multiple is fair, not stretched: STRL's forward P/E premium to Bloomberg's broad comps is 12.3%, below its 2-year average of 14.4% | STRL's forward P/E premium to Bloomberg's broad comps is 12.3%, below its 2-year average of 14.4% |
| 10 | 2027E revenue 5.3% above BEst: the core of our variant view | 2027E revenue 5.3% above BEst is the core of our variant view |
| 10 | At or below BEst (25.89%): our edge is volume, not margin | At or below BEst (25.89%), so the beat comes from volume |
| 11 | Our EPS only, no consensus inside the target: $645 sits 22% below the Street's $822 | $645 uses our EPS only and sits 22% below the Street's $822 |
| 11 | ...moves $45/share per point of WACC: the conservative floor, not the target. | ...moves $45/share per point of WACC, so we treat it as the floor. |
| 12 | Same build as slide 11: no consensus input in the target | Same build as slide 11, with no consensus input |
| 12 | Stays positive unless the bear weight tops 53% | Stays positive below a 50% bear weight (base:bull kept 2:1) |

## Speaker notes
| Slide | Before | After |
|---|---|---|
| 9 | Upside comes from earnings, not re-rating: STRL's premium... | The target assumes no re-rating. STRL's premium... |
| 10 | Message: our edge is volume from signed backlog, not margin. | Message: the edge is volume from signed backlog; margins sit at or below the Street. |
| 11 | ...understate it relative to P/E. We show it rather than hide it. | ...understate it relative to P/E. |
| 12 | ...stays positive unless the bear weight exceeds 53%. | ...exceeds 50%, with base and bull keeping their 2:1 ratio (model Scenarios D30). If the bull stays at 25% and only the base gives up weight, the break-even is 53% (D29). |

Checks: each find string matched exactly once; no text box on 9-12 overflows; slides 9, 11 and 12 rendered and read.
`build_numbers.py` (reads D30 + D29) and `build_slides.py` (same wording) are updated, so a rebuild keeps these edits.

## Not changed: other findings on the AI flag (team's call)
- **File metadata names Claude.** The slide layouts' picture alt text reads `/home/claude/shu/c_blue.png`, `c_light.png`,
  `c_navy.png`, `card_tint.png` (layouts 2, 3, 7, 9), and File > Info > Subject reads "PptxGenJS Presentation". Both come from
  how the template was generated, not from slides 9-12.
- **Highest-scoring prose is on teammates' slides** (bin/slop, $0): slide 3 (94), slide 4 (100), slide 7 (90, em dashes),
  slide 3 notes (100: em dashes at 28 per 1k words, anaphora, tricolons), slide 7/8/14 notes (85-86). Slides 9 and 11 score
  "heavy" only from ticker lists and table data, which is a false positive on data slides.
