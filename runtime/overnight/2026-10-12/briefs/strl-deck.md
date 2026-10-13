# Worker: strl-deck (STRL pitch: slides 1-2 refresh + slides 9-12 built, as a draft deck)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\strl-deck.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first).
You start only after strl-model finished. Deadline: 07:30 ET 10-13. The pitch is Friday 10-16.

## Inputs (read first)

- `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\strl-model.md` (what the model worker shipped, its notes).
- `C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\2026-10-13-deck-numbers-v7.md` (every number, with cell refs). Use ONLY these numbers.
- `C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\2026-10-13-slides-9-12-v7.md` (slide content).
- Memory: `C:\Users\lionelke\.claude\projects\C--Users-lionelke-Downloads-JARVIS\memory\project_strl_bam_pitch.md`.
- The deck: teammate Nicholas Karpenko's OneDrive, `Everything School/SMIF/BAM Pitch Comp/Sterling Infrastructure Pitchdeck.pptx`.
  Kenneth owns slides 9 (Comps with EMCOR), 10 (2027 estimates vs Bloomberg BEst), 11 (Valuation),
  12 (Probability-Weighted Return). Slides 9-12 are EMPTY placeholders with a title and a brief. Slides 1-2 carry stale
  numbers ($630 / 22.8% / "$513 on Oct 7"; the 10/7 close was $534.13).

## Kenneth's decisions (10-12, 21:41 ET, verbatim)

"1. use bloomberg as of 10/7 2. pull real bloomberg data 3. put it v6 target price 4. slide 12 keep it, go."
Every Street figure on a slide carries the footnote "Source: Bloomberg BEst, as of 10/7/26". Slide 12 is kept.
The target on slides 1, 2 and 11 is the model's target from the numbers file. If the numbers file says v7 differs
from v6 ($635), use the v7 figure everywhere so the deck ties, and lead your notes with "v7 $X vs v6 $635" so
Kenneth can flip it in one line.

## Do

1. Get the deck READ-ONLY. First search local folders (`C:\Users\lionelke\Downloads`, `C:\Users\lionelke\OneDrive*`, the
   SharePoint/OneDrive sync roots) for `Sterling Infrastructure Pitchdeck*.pptx`. If not local, use the Microsoft 365
   connector (load its tools with ToolSearch; `sharepoint_search` / `read_resource`) to fetch the file bytes. Save the copy
   under `C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\deck\`.
2. Load the pptx skill (Skill tool: `anthropic-skills:pptx`) and the `document-layout-extras` skill before editing.
3. Build `...\strl-valuation\deck\2026-10-13-Sterling-Pitchdeck-v7-DRAFT.pptx`: a copy of the deck with
   - slides 1-2: the stale numbers replaced (target, upside vs $534.13, price date 10/7/26), wording otherwise untouched;
   - slides 9-12 built in the deck's own layouts, fonts and colors: tables first, one chart only where it beats a table,
     every number from the numbers file, every Street number footnoted;
   - no other slide changed. Diff the text of every other slide against the original to prove it.
4. Render every changed slide to PNG (LibreOffice headless if present; otherwise PowerPoint COM, closing PowerPoint
   when done because it locks the file) and LOOK at each image: no overflow, no clipped text, nothing off-slide,
   tables legible. Fix and re-render until clean. Save the PNGs next to the deck.
5. If the deck can't be obtained at all: build slides 1, 2, 9, 10, 11, 12 as a standalone pptx in a clean dark-navy style
   matching what you could read of the deck, and say so in the notes.
6. Optional, only if the steps above are done: upload copies of the DRAFT deck and `STRL_PE_Comps_DCF_v7.xlsx` to
   Kenneth's OWN OneDrive root as NEW files with "JARVIS-DRAFT" in the name, so he can open them from his phone.
   Never overwrite or edit any existing file, and never write into Nicholas's folders.

## Don't

- Don't edit, upload over, or comment on the team's deck or the team's `(1)` model file.
- Don't email, message, or share anything with teammates.
- Don't invent a number, a source, or a scenario probability; if the numbers file lacks something, leave a visible [TBD] and note it.

## Notes for Kenneth

First line: v7 target vs $635. Then: where the draft is, which slides changed, the scenario probabilities as a team call,
and the 3 things a judge is most likely to attack on slides 9-12, with the answer to each.
