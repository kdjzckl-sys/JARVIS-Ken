# NOC First Review deck: build scripts (2026-11-04)

These scripts edit the team's deck rather than regenerating it. The input is the current `NOC_First_Review.pptx`, downloaded from SHU OneDrive.
Numbers come from `facts.json`, which `../../../modeling/noc-2026-10/pipeline/verify_pitch.py` writes.

1. `py -I build_deck_slide.py <in.pptx> <step1.pptx>` adds the Catalysts and Risks slide (it clones the slide 5 frame).
2. `py -I build_val_slide.py <step1.pptx> <step2.pptx> <facts.json>` adds the Valuation Summary slide (football field and recommendation).
3. `py -I redesign_deck.py <step2.pptx> <out.pptx> <facts.json> noc_logo.png` does the redesign:
   - adds the cover with logos and key stats, and the Executive Summary
   - rebuilds the two off-template slides in house style
   - adds the valuation appendix
   - sets pitch order and renumbers
   - makes every font Arial
4. `py -I update_deck.py <out.pptx> <current.pptx>` brings the team slides up to Q3 2026 and the Nov 4, 2026 price.
   Every edit is asserted, and the script fails if any known stale string ("Q2 2026 Margin", "[•]", the old price) remains.
5. `py -I add_changes_slide.py <current.pptx> <final.pptx>` inserts "What Changed Since Our First Review" (Oct 1 to Nov 4, 2026) after slide 6 and renumbers.
   It takes Oct 1 baselines from Yahoo (price $482.00) and FRED (10-yr 5.24%, BBB 6.19%). The rate effect (+$33/share) comes from `pipeline/rate_effect.py`.
6. `render_all.ps1 -Path <out.pptx> -OutDir <dir>` writes one PNG per slide for review. It quits PowerPoint only if it started it.

Design rules are in `../../learning/pitchbook/RULES.md`. The logo is Wikimedia Commons "Northrop Grumman logo blue-on-clear 2020": a public-domain text logo, but trademarked, so use it for identification only.
The photos are reused from the deck and are public domain (USAF, USN, NASA).

Writing back to SHU OneDrive: the M365 connector is read-only. See the memory note `project_shu_m365_connector_readonly`.
