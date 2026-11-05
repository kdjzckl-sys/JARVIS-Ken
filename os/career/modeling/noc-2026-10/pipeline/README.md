# NOC valuation pipeline (2026-11-04)

Run every step with `py -I`. SCR is a working directory that contains `out/`.

1. `fix_noc_street.py SCR` builds the street-sourced model from `../NOC_DCF_Template_v1.xlsx`.
2. `build_pitch.py SCR` builds the presentation workbook (Summary, Scenarios, Sources, Notes).
3. Run `../../bin/recalc.ps1 -Path SCR/out/NOC_Valuation_Pitch_2026-11-04.xlsx`, then `../../bin/audit_xlsx.py` on the same file. The audit must show 0 errors.
4. `verify_pitch.py SCR` recomputes everything independently and writes `out/facts.json`. It must report 0 mismatches.
5. `build_qa.py SCR` builds the Q&A prep PDF from `facts.json`. Since Nov 5 it follows the 5-year DCF deck, with the 11-year scenarios as a backup section.
   Its 5-year engine (`qa_engine.py`) is asserted equal to the Pitch DCF tab before anything prints. `check_qa_claims.py PDF PRICE` then checks every Hold/Buy claim against the rating rule.
   The Q&A follows the 10-slide deck slide by slide: 108 questions, with a slide map at the top. `coverage_check.py DECK PDF` lists any number on a slide that the Q&A never mentions.
   It must list none (the "2026B" it flags on slide 3 is "Feb 2026 B-21" read as one token).

The Pitch DCF tab (added Nov 5) is the 5-year DCF the deck shows. It uses the beta-0.75 WACC, and its terminal value is the end-FY30 value of the FY31-36 scenarios
(DCF tab bridge, step 4): 12.5x FY30 EBITDA, or 3.05% perpetual growth. It equals the Summary value by construction, and five check rows prove it.
That terminal value is the 11-year result in 5-year form, not a free choice. The method that disagrees is plain 2.5% growth after FY30 at the same WACC: $527, a Hold.
The Q&A states it, and the deck's growth grid shows it.

`noc_model.py` is the shared DCF engine. The `angle*.py` scripts are the beta and duration scenario studies behind the Buy call.
Inputs: ERP 4.41% is Damodaran's 1 Nov 2026 "ERP (T12m with sustainable payout)". The 5% working-capital assumption is reasoned from FY19-25 balance sheets (Street tab rows 44-47).
