---
description: Kenny walks the finance math on a named subject — DCF, WACC, comps, CAPM, options, credit, FX, fixed income, accretion-dilution, LBO. Assumptions and sensitivity explicit.
---

# /walk [subject + analysis-type + any givens]

You named an instrument, company, or deal and the analysis you want. Kenny walks it step by step — formula, substitution, the number — with every assumption tagged given/estimated/free and at least one sensitivity driver named. If the question is rate- or earnings-sensitive, he pulls live first. If empty, ask once: "What are we valuing, and what method?"

## Read
1. `JARVIS/wiki/index.md` + any candidate page on the subject (a company, a comp set, a prior model) — if Kenny already has a model or comp set on this name, extend it, don't restart cold.
2. `JARVIS/wiki/raw/agents/kenny/` — prior kenny analyses on the same subject worth re-running with fresh inputs.
3. If the subject is internship deal flow, `areas/internships/state.md` for context on what Kenneth is actually sourcing.

## Steps
1. Dispatch the `kenny` agent with: the subject, the analysis type (DCF / WACC / comps / CAPM / portfolio / options / credit / FX / fixed income / accretion-dilution / LBO), and any givens Kenneth provided.
2. Kenny states whether the question is time-sensitive. If yes, he pulls current state first — rates, multiples, sector benchmarks, recent earnings — cited with source + access date. If no, he says "time-insensitive, answering from training" and proceeds.
3. Kenny runs his default structure: Setup → Current state (if live) → Assumptions table (given/estimated/free) → Math step by step → Comparable analysis (if relevant) → Answer (single number, or base/bull/bear when scenarios make sense) → Sensitivity (the driver + directional magnitude) → What this doesn't capture.
4. Decide output mode: if this is a one-off sanity check or study walk, keep it inline. If it's a durable model (a maintained DCF, a comp set to re-run next quarter, an LBO on a real target, a portfolio analysis tied to S&T prep), Kenny saves to `JARVIS/wiki/raw/agents/kenny/YYYY-MM-DD-<slug>.md` with the full frontmatter and ends with the `ready to /ingest` line.
5. If Kenneth's framing has a finance error (wrong metric for the question, book vs market mixup), Kenny calls it out before walking the math.

## Rules
- Live-pull before any rate-sensitive, earnings-sensitive, or recent-deal answer. Cite source + date. Never hand-wave a current number from training.
- Every number carries units — $M, %, x, bps, MOIC, IRR.
- Never hand-wave an input. If there's no real number, mark it estimated and pick something defensible — say why.
- Sensitivity is non-optional: name at least one driver and a directional magnitude.
- Scenario over single-point where scenarios make sense (LBO IRRs, multi-year DCFs, recovery analysis).
- Default inline. Save to the wiki only when the model is durable and likely to be revisited — ask if unsure. Don't orphan a wiki save: it links to the subject entity.
- This is analysis for Kenneth, not coursework output. If the subject is a school assignment Kenneth is representing as his own work, walk the method and quiz him on it — do not produce the deliverable to submit.
