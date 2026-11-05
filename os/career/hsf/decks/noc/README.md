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
6. `readable.py` and `respace.py` enlarge fonts and fix spacing (12-slide readable deck, Nov 5).
7. `py -I fix_spy.py <in.pptx> <out.pptx>` corrects the S&P 500 YTD figure on Where We Differ: SPY 681.92 to 766.81 is +12.4%.
8. `py -I add_updated_look.py <in.pptx> <out.pptx>` brings in the team's new online slide "The Defense Industry: Updated Look" (SharePoint version of Nov 5, 2026, 09:13 ET).
   It rebuilds the slide in house style after The Defense Industry, sets the Q3 EPS consensus to $7.16 (Bloomberg) and renumbers to 13 slides.
   Before replacing the online file, re-read it: teammates edit it, and a replace drops anything added after that version.
9. `py -I trim_words.py <in.pptx> <out.pptx>` cuts filler words (about 6% of the deck) and relabels the scenario DCF as 11-yr (FY26-36, matching the model and Q&A).
   Each edit asserts the old text first, and the script reports any number that disappears from a slide. `dump_deck.py <deck> [slides]` prints every run for review.
10. `render_all.ps1 -Path <out.pptx> -OutDir <dir>` writes one PNG per slide for review. It quits PowerPoint only if it started it.
11. `py -I restructure_deck.py <in.pptx> <out.pptx> <facts.json> <pitch.xlsx>` (Nov 5) cuts the deck to 9 slides around the 5-year DCF:
    Cover, Executive Summary, Our Thesis (Early View + Where We Differ), Catalysts and Risks, What Has Changed, Why Northrop and What It Does,
    The Defense Industry, Valuation: 5-Year DCF (no broker targets), and a clean appendix (FCF table, WACC build, WACC x growth grid).
    Every number comes from the workbook's Pitch DCF tab. `check_deck_v2.py <deck> <facts.json> <pitch.xlsx>` then traces each one (111 values).
    The Q&A matching this deck is `../../../modeling/noc-2026-10/pipeline/build_qa.py`, checked by `check_qa_claims.py`.
12. `py -I split_cr.py <in.pptx> <out.pptx>` splits Catalysts and Risks into two full-width slides (10 slides in total).
13. `py graphics_live.py [slide ...]` (Nov 5, "more graphic, not plain") edits `NOC_Pitch_Simple.pptx` live in the running PowerPoint over COM and saves after each slide.
    It adds exhibits in one hue (deck navy plus tints):
    - 3: 12-month price line against the 52-week high, from `noc_prices.json` (Yahoo daily prices), plus backlog bars
    - 4: catalyst timeline
    - 5: charges against the $500M sell line, and model revenue growth against the 5-7% guide
    - 7: segment-mix bar
    - 8: peer revenue as in-table bars, plus a customer-mix bar
    - 9: football field of value against price, target and DCF value
    - 10: heat map of the sensitivity grid
    Each charted number is read from the deck and asserted. Rerunning is safe because added shapes are named `GFX*` and get redrawn.
    The pre-pass copy is `Downloads/NOC_Pitch_Simple_pre-graphics.pptx`.
    When commit charge is near 96%, PowerPoint dies mid-run; it isn't the reaper, it's failed allocations. If that happens, rerun the slides that are missing.

Design rules are in `../../learning/pitchbook/RULES.md`. The logo is Wikimedia Commons "Northrop Grumman logo blue-on-clear 2020": a public-domain text logo, but trademarked, so use it for identification only.
The photos are reused from the deck and are public domain (USAF, USN, NASA).

Writing back to SHU OneDrive: the M365 connector is read-only. See the memory note `project_shu_m365_connector_readonly`.
