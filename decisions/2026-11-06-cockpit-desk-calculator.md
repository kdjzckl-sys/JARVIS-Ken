# Decision: the Interview Desk and Kenny's /markets keep the fast model, and the arithmetic moves into code

Date: 2026-11-06
**Status:** active
Supersedes: `decisions/2026-11-06-cockpit-desk-kenny-nemotron.md` (ratified the same day, and never served correctly).

## Unresolved
- **Arithmetic outside the calculator's families is still the fast model's.** The calculator covers put-call parity (incl. the arbitrage), duration / DV01 / convexity, and expected value (two-outcome bets, dice sums, die re-rolls). Carry, FX forwards, swap pricing and anything free-form are still computed by `google/diffusiongemma-26b-a4b-it`, which scored 7/10 on finance math.
- **The calculator parses only questions it fully understands.** If any input is missing or ambiguous, it stays silent instead of guessing. On the real bank it parses 4 of 4 numeric parity questions, the workbook's duration-7 question, and the coin and dice EV questions. Conceptual questions (correctly) get nothing.
- **The model can still restate a number wrongly in its prose.** That's why the route prints the computed worked example itself, and appends a deterministic calculator footer to every graded rep and every /markets answer that parses. The footer is the authority.

## The call
Kenneth chose "Fast model + calculator" (asked twice, the second time with ANVIL's measurements). The facts it rests on, all measured 2026-11-06:
- `nvidia/nemotron-3.5-lightning-30b-a3b` (10/10 on the finance bench) is a **thinking model**. Live at the routes' 700–1,100-token caps it returned HTTP 200 with **empty content** (all budget spent on `reasoning_content`), and JARVIS reverted within minutes. With thinking switched off (`enable_thinking: false`) it answered parity **wrong** ($10.51 vs $5.24 / $5.12). ANVIL measured that it needs a ≥1,700-token cap and 10–20 s per lesson.
- `mistralai/mistral-large-4-1t-a52b` (also 10/10) is a thinking model too: starved at 700–1,700 tokens, 35–86 s per answer.
- `google/diffusiongemma-26b-a4b-it`: no thinking, so it never starves and answers in under a second. Its arithmetic slips, e.g. a convexity add-back wrong by 10×.

What shipped (cockpit build 18:27, slot `.next`): `jarvis-ui/apps/web/lib/stCalc.mjs`.
- **Lessons** on the five formula topics open with a route-printed, exact worked example.
- **Practice** on those topics is served from code templates with known answers.
- **grade / check / mock_debrief / Kenny's /markets** put the exact answer in the model's context, and grade / check / /markets append a deterministic calculator footer saying whether HIS numbers hit it.

Tests: 66/66 across four suites; 23/23 mutants caught, including "the 10× convexity slip", "the $105 strike read as the call price", and a parity sign error.

Verified live: the DV01 lesson shows +$50,000 / −$750,000; the parity lesson and /markets both show $5.12 continuous / $5.24 annual.

## Rejected and why
- **A thinking model on the routes** (nemotron at a ≥1,700 cap): correct, but 10–20 s per lesson. Kenneth chose speed + exactness on the formula families.
- **Thinking switched off:** fast and wrong. That's the worst of both.
- **Telling the model "use these numbers"** (first build of this): measured live, it ignored the block and invented its own (wrong) worked example. Replaced by route-printed numbers.

## Kill condition
**Kill condition:** a calculator footer or route-printed worked example is shown to be numerically wrong, or Kenneth flags a desk/markets number in a calculator family that disagrees with the footer
**Kill check:** 2026-12-06
