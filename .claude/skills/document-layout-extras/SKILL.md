---
name: document-layout-extras
description: "Layout rules for fixed-canvas documents built by code (slide decks, one-pagers, sponsor decks, posters, HTML printed to PDF, python-pptx or pptxgenjs builds) that the pptx and canvas-design skills don't carry. Use whenever generating a fixed-size page, rebuilding content into a supplied template or brand PDF, or repairing one: when text clips, wraps unexpectedly or lands on another block, when a page looks underfilled or unfinished, when tuning a crop, offset or alignment, or when normalizing logos or other third-party assets for a layout. Load alongside the pptx skill or canvas-design; it adds to them and replaces neither. Keywords: fixed canvas, slide, deck, one-pager, sponsor deck, poster, pdf, html to pdf, python-pptx, pptxgenjs, template, brand template, trim size, embedded fonts, font substitution, design tokens, overflow, overflow hidden, clipping, text wrap, letter-spacing, tracking, character spacing, charSpacing, spc, text measurement, hardcoded coordinates, literal height, overlap, occlusion, containment assertion, whitespace, page fill, crop, alignment, centering, guides, logo trim, asset normalization."
license: CC BY 4.0. Complete terms in LICENSE.txt
---

# Document layout extras

**Created by Kenneth Lionel**

Rules for generating fixed-canvas documents in code, distilled from builds where every failure produced a well-formed file that looked fine until someone measured it or looked at it. This is an open-source skill.

**Licence:** This skill is released under CC BY 4.0: share and adapt it for any purpose, with credit. Full terms in `LICENSE.txt`.

**Feedback & Support:** No public repository exists yet, so route feedback to the author directly. If feedback stems from the methodology, log it and suggest sharing it; if it stems from the agent not following these rules, acknowledge and correct.

## Scope

The pptx skill owns deck construction, its font-width QA caveats and its visual QA checklist (overflow, overlap, uneven gaps, decoration that no longer fits replaced text). canvas-design owns aesthetic direction. This file adds what those lack: how to measure fit instead of eyeballing it, how to build layout that cannot collide silently, how to read a template, and how to prepare assets. It applies to any fixed-canvas output built by code, whether HTML printed to PDF, generated slides or rendered images.

Every rule below assumes one division of labour between instruments. **The layout engine answers quantities: does it fit, by how much, does A intersect B. The rendered image answers composition: does the page look finished.** Don't ask either one the other's question.

## 1. Reconstruct the template from its artifact before rebuilding

A supplied template, often a flattened PDF, is evidence, not a reference picture. Before writing any markup:

- Extract what the file states literally: page trim size, embedded font names, text, and element geometry per page.
- Render the pages and read them for what the data cannot give you: palette, type roles, and the small repeating devices (rules, tabs, band alternation, numeral-led rows).
- Write these down as named tokens (colors, type roles, spacing, devices) and build from the tokens.
- If an original font is not available to render, choose the substitute deliberately and state which one and why. Its widths change wrapping, so measure with the font you actually render.

Why: imitating the picture drifts on exactly the details that carry recognition, which are trim, typeface, accent hue and devices.

## 2. Judge page fill from the render

All content present and correctly styled is not the same as a composed page. Content sized for reading and poured into a fixed page under-fills it.

- After every render, look at each page as an image and judge fill explicitly.
- A large uniform gap at the foot of a page is a defect. Fix it by moving a section between pages, by adjusting scale, or usually both.
- Deliberate negative space is bounded, centered, or mirrors the source template. Leftover slack sits at the bottom of a flow. Only the first is a design choice.

Why: no markup check, content inventory or overflow number can see under-fill. It exists only in the laid-out page.

## 3. Measure overflow in the engine, not from renders

Clipping (overflow hidden, fixed-size text boxes) fails silently. A render shows that content was cut, never by how much.

- Build the measurement pass before remediating. For each page root, report content extent minus declared page height: for HTML, the furthest descendant bottom against the page box; for generated slides, each text frame's measured height against its box. Run it after every edit.
- The number is the loop's exit condition. Iterate until every page reports zero or less. Each change should move the number by roughly what you predicted; if it moves the wrong way, find out why before the next edit.
- Expect counter-intuitive moves in column and flex layouts. Content in a short column may be absorbing slack for free, and moving it out can increase overflow elsewhere.
- For the mechanics of reading DOM geometry reliably (measure in a later frame, count only rendered elements, never force-unhide a hidden surface), see the measuring section of the `webview-ui` skill where it is installed.

Why: remediation sized from an image is guessing, and a guess can move height in the wrong direction without anything saying so.

## 4. Measure text with every property the renderer applies

A measurement is valid only for the exact rendering it models. When the measurer ignores a property the renderer applies, the measurer says one line, the renderer draws two, and the block positioned from the measured height lands on top of the overflow.

- The measurer must model everything that changes advance width: family, size and weight, plus letter-spacing or tracking, kerning, small caps and case transforms.
- For tracking, add the per-character spacing times the character count inside the wrap loop, in the measurer's own units. Watch the conversion: OOXML character spacing is stored in hundredths of a point, and CSS letter-spacing is often set in em.
- Make the mismatch impossible to express. Route every tracked run through the tracking-aware measurer, and have the plain measurer refuse text that will be drawn with tracking.

Why: the defect is silent. The build succeeds, furniture checks pass, and only a render shows the stacked text.

## 5. No literal coordinates for content-dependent blocks; assert containment

A literal y or height is an unchecked assumption about content that will change.

- Derive every downstream coordinate from measured content height: each block's top is the previous block's measured bottom plus a gap token.
- Put an assertion next to each coordinate it protects, and make the build fail on it: body bottom above the top of the cards, every child inside its container, nothing across the page furniture.
- Check sibling overlap, not only furniture. Test every element's measured box against every other element's box on the page. An opaque sibling hides the content it covers instead of spilling it, so a check against the footer rule alone passes it clean.

Why: generators often ship measuring helpers that a given page simply never calls, and a paragraph hidden behind an opaque card raises no error anywhere.

## 6. Fix the whole vertical chain, not the reported coordinate

The literal coordinates in one component were all written against the same assumed content, so when that assumption breaks they are all wrong together. Only the first collides visibly. Fixing it pushes the next element into view of its own defect, and the fix looks as though it caused a new bug.

- When you find one literal-coordinate defect, convert the element, everything positioned after it, and the container that has to hold them to measured values, in one pass.
- Add the containment assertions from rule 5 in the same pass.
- Re-render and inspect the whole component, never only the element that was reported.

Why: the reported defect is the first member of a cluster. Repairing one coordinate only relocates the failure one element down.

## 7. Draw the guide you are judging against

Tuning a continuous visual parameter (crop offset, centering, alignment, spacing, optical weight) by eye means estimating two positions and then inferring which way to correct. The inferred direction can invert, and the passes oscillate.

- For tuning passes, render the reference into the output: a center line, quarter guides, a baseline grid, the target box. The offset becomes a readable distance between two visible marks, and its sign is obvious.
- Strip the guides from the final render, and check that they are gone.
- Prefer a drawn guide to building a detector, such as a color-based subject finder. A detector needs its own validation and fails silently on exactly the cases you care about; a guide is a few lines of drawing code.

Why: a drawn reference turns two estimates and a sign inference into one direct reading, so the loop converges.

## 8. Trimming cannot tell content from chrome

"Crop to the bounding box of non-background pixels" assumes every non-background pixel is content. Borders, rules, drop shadows, watermarks and letterbox bars are non-background too. They sit at the edges, pin the bounding box there, and turn the trim into a silent no-op. Small sublines and taglines are ink as well, so they survive and set the aspect ratio that decides the placed size.

- Give batch normalization of third-party assets a per-asset override: an inset applied before trimming, and a crop fraction that drops a region.
- Render a proof of the whole set at final placed size, side by side, and review it before the assets are used. Judge the batch on the proof, not on every file having been produced.

Why: each failure is a well-formed image at the requested size, so nothing downstream complains. Only the set-level proof shows it.

## Before reporting done

Re-read the rules, confirm each one that applied, and say in the report which checks were measured and which were visual only:

1. Template tokens (trim, fonts, palette, devices) were written down before building, and any font substitution is named.
2. The overflow measurement reports zero or less on every page. Quote the numbers.
3. No content-dependent block uses a literal y or height, and the containment and sibling-overlap assertions ran in the build and passed.
4. Every text run drawn with tracking was measured with tracking.
5. Every page was viewed as an image for fill, with no unexplained slack at a page foot.
6. Tuning guides are absent from the final render.
7. Any batch of normalized assets was reviewed as a proof at placed size.
