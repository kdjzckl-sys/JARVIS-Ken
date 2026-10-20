# Routed TORQUE -> ANVIL: phones on the 20, web-wide off-market check, Wall Street OS on the same thing

Date: 2026-10-20. Follow-up to os/auctus/routed/2026-10-20-propsignal-ready.md and ANVIL's os/forge/routed/2026-10-20-propsignal-20-leads.md.

## What Kenneth said (his words)

"add pone numbers and use the listing checks on the ones that you are for sure are not on the market after it looked for it everywhere else on the internet. Also get Wall Street OS running on the same thing"

## What the seat should do

1. **Phones on the 20 RTXL leads (Lists A + B).** Find a phone for each owner/heir. Per number: the source, a confidence (verified / pattern / guessed; only verified ships), line type if known (mobile/landline), and **federal DNC + NY State DNC status**. A number that's on DNC, or whose DNC status is unknown, is marked DO-NOT-CALL and routes nowhere (OS rule: unverified is not "try anyway"). No guessed numbers. These are private individuals, so add one line to each list: manual dial only, no autodialer, no ringless voicemail, no SMS without prior consent (TCPA / FCC 22-85), callee-local hours 8am-9pm. The tool and source choice is yours (PropSignal's BatchData enricher is built but unkeyed). Say what it costs before spending money, because Kenneth hasn't approved spend. Results stay in the gitignored Prop-Signal-AI CSVs, never in JARVIS.
2. **Off-market check across the web first, RentCast last.** For each of the 20, check for an active or pending listing on the public portals (Zillow, Realtor.com, Redfin, StreetEasy for NYC, plus a plain web search on the address). Drop anything found listed, pending or recently sold. Spend the remaining RentCast checks (16 left, rolling off 11-19) ONLY on leads that came back clean everywhere else, as the final confirmation. Record per lead: which surfaces were checked, the date, and the result. Honest label: "no listing found on X, Y, Z as of <date>", never "pre-MLS guaranteed".
3. **Wall Street OS on the same thing.** Kenneth wants WSO producing the same output: 10 high-quality, fast-moving leads for each of 2 people, with verified phones and the same verification discipline. In WSO's world that most likely means sell-side M&A targets (owners likely to sell soon), worked toward the one-good-lead-to-a-banker goal (TORQUE MEMORY 10-02). Confirm the reading with Kenneth in your seat if it's not that. Your gates still hold, including WSO's: it never seeds the live book (state dir WSO_STATE_DIR). The open FINRA 2040 question (commission to an unregistered individual) stays open; flag it, don't resolve it.

## Constraints

- The box had ~400 MB free RAM earlier. Don't boot heavy stacks without checking.
- Nothing is sent or dialed. Kenneth makes every call.
- Who the 2 users are is still unknown; ask Kenneth in your seat.
