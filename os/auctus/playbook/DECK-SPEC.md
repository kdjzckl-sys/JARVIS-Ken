# Playbook deck spec (2026-11-21)

**Kenneth, 2026-11-21:** "formatting/branding looks too ai and you can put it into slides".

Each playbook gets a 16:9 deck: `decks/<slug>.md`, rendered by `deck.py` to a PDF in `Downloads\Auctus Playbooks\Decks\`. The deck is the playbook made fast to read. The full document stays as the reference behind it.

## What reads as AI, so we don't do it

- Every point inside a tinted box with an uppercase label.
- Bold lead-in on every bullet.
- "Quick win", "Pro tip" and "Key takeaway" labels.
- Three-card rows.
- Icons, emoji, gradients.
- Every slide the same shape.
- Ten bullets of equal weight.
- Hedged, symmetrical sentences.
- Colons in every title.

## What a person's deck looks like

One idea per slide, said plainly:
- titles are the point, written as a sentence;
- big type, lots of empty space;
- a real number when there is one, with its source in small print;
- the reader's own words.

The layouts vary because the content varies.

## Format

Slides are separated by a line containing only `---`. The first line of each slide is a layout tag: `@section`, `@statement`, `@points`, `@number`, `@quote`, `@table`, `@steps`, `@split` or `@note`.

| Layout | Use | Content rules |
|---|---|---|
| `@section` | Chapter opener, e.g. one per leak | Line 1: small kicker ("Leak 1"). Line 2: the title. Optional line 3: one sentence. |
| `@statement` | One idea | One sentence, at most 22 words. Optional second line: one supporting sentence, at most 25 words. |
| `@points` | A short list | `# Title sentence`, then 2-4 bullets of at most 14 words each. No bold lead-ins. |
| `@number` | A figure that matters | Line 1: the number (e.g. `61%`). Line 2: what it means (at most 18 words). Line 3: `source: <short source>`. Only sourced numbers. |
| `@quote` | What customers say | 2-3 lines, each in quotes. Last line: `Composites written to show the pattern, not real reviews.` |
| `@table` | Scorecard, worksheet, system map | `# Title`, then a markdown table, at most 8 rows and 4 columns. A scorecard's last column is `Score (0-2)`, left empty. A worksheet uses `____` for blanks. |
| `@steps` | A fix, a plan | `# Title`, then 3-5 numbered steps of at most 16 words each. |
| `@split` | Two sides, e.g. "what your system does / where it stops" or "AI does / a person decides" | `# Title`, then `left: <label>` with 1-3 lines, then `right: <label>` with 1-3 lines. |
| `@note` | A rule, a warning, the data promise | `# Title`, then 1-3 short sentences. Cite the rule in brackets. |

## Deck order (18-26 slides)

1. **Cover.** Rendered from the frontmatter: `title`, `subtitle`, `audience`.
2. **The answer:** `@statement`, what's going wrong in one sentence.
3. **The four leaks in their words:** `@points` or `@table`.
4. **Each leak, 3-4 slides:**
   - `@section`;
   - one of `@quote` or `@number`;
   - `@points` or `@split` for where it hides and what the system already does;
   - `@steps` for the fix.
   Add a `@note` only when a real rule bites.
5. **Score yourself:** `@table`, the 8 strongest questions from the document's scorecard, and a line pointing to the full scorecard in the playbook.
6. **What it costs:** `@table` worksheet (4-6 inputs), then `@number` or `@statement` with the invented example's result, labelled invented.
7. **The first 30 days:** `@steps`.
8. **Before you automate:** `@points`.
9. **How we handle your data:** `@note`.
10. **The free 20-minute call: what you get:** `@steps` or `@points`.
11. **Back page:** rendered automatically (book the call, link).
12. **Sources:** rendered automatically from the playbook's Sources section.

## Words

- Kenneth's voice: short, plain, specific to the industry.
- No em dashes. No AI stock words.
- Use the document's facts only. Add nothing new, no prices, no clients.
- Every figure keeps its source. Invented examples are labelled invented.

## Frontmatter

```
---
slug: <edition slug>
title: <short deck title>
subtitle: <one line>
audience: <who it is for>
source: os/auctus/playbook/editions/<slug>.md
---
```
