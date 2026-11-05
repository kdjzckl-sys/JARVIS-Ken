# NOC valuation pipeline (2026-11-04)

Run every step with `py -I`. SCR is a working directory that contains `out/`.

1. `fix_noc_street.py SCR` builds the street-sourced model from `../NOC_DCF_Template_v1.xlsx`.
2. `build_pitch.py SCR` builds the presentation workbook (Summary, Scenarios, Sources, Notes).
3. Run `../../bin/recalc.ps1 -Path SCR/out/NOC_Valuation_Pitch_2026-11-04.xlsx`, then `../../bin/audit_xlsx.py` on the same file. The audit must show 0 errors.
4. `verify_pitch.py SCR` recomputes everything independently and writes `out/facts.json`. It must report 0 mismatches.
5. `build_qa.py SCR` builds the Q&A prep PDF from `facts.json`.

`noc_model.py` is the shared DCF engine. The `angle*.py` scripts are the beta and duration scenario studies behind the Buy call.
Inputs: ERP 4.41% is Damodaran's 1 Nov 2026 "ERP (T12m with sustainable payout)". The 5% working-capital assumption is reasoned from FY19-25 balance sheets (Street tab rows 44-47).
