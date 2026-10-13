# Worker: strl-model (Sterling Infrastructure / STRL pitch model, v7 on Bloomberg data)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\strl-model.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first).
Deadline: done by 06:30 ET 10-13. The pitch is Friday 10-16. A second worker (strl-deck) starts the
moment your progress file says `STATUS: DONE` and builds the slides from your outputs, so your numbers
file is its only input.

## Context (read these first, in full)

- Memory: `C:\Users\lionelke\.claude\projects\C--Users-lionelke-Downloads-JARVIS\memory\project_strl_bam_pitch.md`
  (the whole model history v1 to v6, the format convention, the open issues) and
  `...\memory\project_gordon_modeling_lane.md` (your lane, tools, the anti-backsolve rule).
- Your lane tools: `C:\Users\lionelke\Downloads\JARVIS\os\career\modeling\` (use `py`, not `python`).
- The current model is v6: `C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\STRL_PE_Comps_DCF_v6.xlsx`.
  It is cell-identical to the team's OneDrive working file after the 10-12 evening format pass.
  Target $635 = our 2027E adj. EPS $25.85 x peer-mean P/E 2027E x (1 + 10.8% Ke). DCF $361 (PGM) / $534 (exit).
- The slide draft from v6: `C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\2026-10-12-slides-9-12-draft.md`.
- Bloomberg exports Kenneth pulled (as of 10/7/26), in `C:\Users\lionelke\Downloads\`:
  - `STRL Bloomberg Data.xlsx`: sheets Random Stats, Ownership, Adjusted EPS, EBITDA, Gross Margin %,
    Adjusted Net Income, ERN EPS, ERN Revenue, ERN Gross Margin %, Comps. The Comps sheet holds embedded
    screenshots of Bloomberg screens; a previous session extracted them to
    `C:\Users\lionelke\AppData\Local\Temp\claude\C--Users-lionelke-Downloads-JARVIS\478d6560-7916-4dd8-b591-33461dab063f\scratchpad\bbg_media\image1.png` .. `image13.png`
    (read them with the Read tool; re-extract from the xlsx zip if the folder is gone).
  - `STRL Bloomberg Financial Statements Annuals.PDF`, `... Quarters.PDF`, `STRL Bloomberg Segments Annual.PDF`, `... Quarterly.PDF`.
  - Already read by the previous session: price $534.13 (10/7 close), consensus 12-month target $822
    (9 Buy / 0 Hold / 0 Sell), STRL P/E 26.5x FY26 and 20.7x FY27. Verify these yourself.

## Kenneth's decisions (10-12, 21:41 ET, verbatim)

"1. use bloomberg as of 10/7 2. pull real bloomberg data 3. put it v6 target price 4. slide 12 keep it, go."

What they mean for you:
1. Every Street number (price, peer multiples, consensus revenue/EBITDA/EPS, consensus target) comes from
   Bloomberg as of 10/7/26, cited "Bloomberg BEst, as of 10/7/26". The old Yahoo 10/9 inputs ($513 price)
   go away. The deck's rule already required Bloomberg; the model was the inconsistency.
2. Use the five Bloomberg files as the source. Replace the "Street EBITDA" proxy (Comps T23:U23 = consensus
   revenue x LTM margin; never call it Bloomberg) with the real BEst EBITDA. Reconcile the model's historicals
   and the FY25 segment margins (DCF rows 142-147: 23.6% / 12.1% / 10.2%) against the Bloomberg statements
   and segment PDFs. Change a historical only on evidence, and log every change with old value, new value, source page.
3. "Put it v6 target price": slides 1-2 currently say $630 / 22.8% upside / "$513 on Oct 7". They must show the
   current model's target with upside against $534.13. Recompute the target with the SAME method on the new inputs.
   NEVER move any input toward $635. If the Bloomberg multiples move the target, report v7 next to v6 ($635) with a
   bridge (which input moved it and by how much). JARVIS will put the choice to Kenneth in one line.
4. Slide 12 (probability-weighted return) stays. The model has no scenarios yet, so build them (below).

## Do

A. **Source pack.** `C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\bloomberg-2026-10-07\`: one CSV per table you
   use (peer multiples, STRL consensus by year, financial statements, segments) plus `SOURCES.md` mapping every number
   to file + sheet/page/screenshot. Checkpoint after each table.
B. **v7 model.** Copy v6 to `...\strl-valuation\STRL_PE_Comps_DCF_v7.xlsx`. Swap the Street inputs to Bloomberg 10/7.
   Keep every formula live. Follow the format convention: blue/yellow = input, gray = formula, gray 9pt = source note.
   Add a `Change Log v7` sheet: cell, old, new, source.
C. **Target.** Recalculate. Engine: LibreOffice headless if installed, else Excel COM (see the PS traps memory
   `project_ps1_traps.md`). Read values back after recalculation; never trust cached values in a file you edited.
D. **Scenarios sheet (for slide 12).** Bear / Base / Bull, each built only from named model methods and cells, never
   a made-up price. Sensible default: Bear = DCF perpetuity-growth value (or the low end of the P/E grid);
   Base = the P/E target; Bull = Street-high 2027E EPS x peer-mean P/E, or the DCF exit value, whichever is better
   sourced. Probabilities are a TEAM ASSUMPTION: propose 25 / 50 / 25, label them that way in the cell note, and make
   them editable inputs. Show the expected price, the expected return vs $534.13, and a small table of expected return
   under alternative probability sets.
E. **Independent recompute.** A separate `py` script reads the recalculated values (not formulas) and recomputes the
   target, upside, peer means, and the scenario expected value from raw inputs. Everything must tie to the cent;
   fix the model if it doesn't.
F. **Numbers file for the deck.** `...\strl-valuation\2026-10-13-deck-numbers-v7.md`: every number slides 1, 2 and 9-12 need
   (target, upside, price and date, the comps table incl. EMCOR, our 2027E vs Bloomberg BEst, the valuation build,
   the sensitivity grid, the scenario table), each with its v7 cell and source. Then write
   `...\strl-valuation\2026-10-13-slides-9-12-v7.md` (update the v6 draft; slide 12 is kept now).
G. Copy v7 to `C:\Users\lionelke\Downloads\STRL_PE_Comps_DCF_v7.xlsx` as well.

## Don't

- Don't touch the team's OneDrive `(1)` file or the pitch deck. You have no M365 tools; that's deliberate.
- Don't change the method (P/E-led target, DCF as cross-check) or Nicholas's 6% G&A. Method changes are the team's call.
- Don't email or message anyone.

## Notes for Kenneth (put these in your progress file)

v7 target vs $635 with the bridge; upside vs $534.13; any historical that Bloomberg contradicts; the scenario
probabilities as a decision for the team; anything in Bloomberg you could not read.
