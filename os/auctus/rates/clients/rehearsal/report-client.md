> **SYNTHETIC -- this book describes nobody. Generated for rehearsal. No figure below is a real client's debt and none may be shown as one.**

# Rate Exposure Diagnostic — rehearsal

As of **2026-09-17**. Frozen at engagement start: the schedule below is the one you gave us, and it is not re-stated later.

---

## 1. What you actually carry

| | |
|---|---|
| total debt | **$8,080,000** |
| floating | **$3,980,000** (49% of the book) |
| repricing inside 12 months | **$3,980,000** |

**1 row(s) of your schedule could not be read and are excluded from every figure above.** They are not zero, they are unknown. They are listed in the appendix and are the first thing to resolve.

---

## 2. What each outcome costs you

Every outcome is priced. **This is a range you are exposed to, not a prediction of which one happens** — see section 3 for why we do not make that prediction.

| outcome | move | annual cost | probability |
|---|---|---|---|
| cut50+ | -50bp | **-$19,900** | 0.0% |
| cut25 | -25bp | **-$9,950** | 0.1% |
| hold | +0bp | **$0** | 67.3% |
| hike25 | +25bp | **$9,950** | 32.3% |
| hike50+ | +50bp | **$19,900** | 0.3% |

**Range across the ladder: $39,800.**
Probability-weighted: $3,279.

The probabilities are the FOMC engine's, and they are used here for one reason: they are well calibrated. Over 233 meetings, when it said 0–20% a move happened 8% of the time; when it said 80–100% it happened 89%. They are not used to pick an outcome.

---

## 3. What we assumed, because your schedule did not say

Each of these moves the figures above. None of them came from your documents.

| field | what we assumed | affects | facilities |
|---|---|---|---|
| repricing frequency | fully exposed for the next 12 months (share = 1.0) | repricing inside 12mo, and every figure in the ladder | 3 |
| caps and floors | none, i.e. the hike column is unbounded | the hike25 and hike50+ rows | 3 |

- **repricing frequency** — A debt schedule almost never carries a reset date. Assuming full exposure OVERSTATES the number rather than flattering it -- confirm the real reset dates and this falls.
- **caps and floors** — Caps usually live in a rider or an ISDA, not the schedule. Absence of a cap column is NOT evidence of no cap -- if any of these are capped, the worst case falls.

---

## 4. What we do not claim

**We are not selling you a Fed forecast, and here is why.**

No admissible market baseline -- and on the evidence we do have, the curve wins. The engine has never been scored against fed funds futures. The one curve proxy on file calls move direction 91.7% against the engine's 65.3%, so the honest reading is not 'unproven' but 'losing'. We will not sell a Fed call. Exposure and calibrated scenarios only.

| on the 72 meetings where rates moved | direction |
|---|---|
| the freely available 1-year-minus-fed-funds spread | **91.7%** |
| our engine | 65.3% |
| repeating the last decision | 66.7% |

You can compute that spread yourself in a spreadsheet, for free. We tell you this because a diagnostic that hid it would be worth less than one that did not.

This diagnoses exposure and prices scenarios. It does not recommend a hedge, a refinance or a swap.

---

## Appendix — facilities as read

| id | lender | balance | index | spread | floating |
|---|---|---|---|---|---|
| RC-1 | Regional Bank | $2,400,000 | SOFR | +275bp | yes |
| TL-2 | Regional Bank | $1,100,000 | TERM_SOFR | +325bp | yes |
| EQ-3 | Equipment Lessor | $480,000 | WSJ_PRIME | +100bp | yes |
| MTG-4 | Life Co | $3,200,000 | FIXED | +0bp | no |
| SWAP-5 | Regional Bank | $900,000 | FIXED | +0bp | no |

### Rows we could not read

- row 7 — no index or fixed marker
