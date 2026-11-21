# Playbook reader council: rubric (2026-11-20)

Kenneth: "pretend to be the icp of every playbook read it & grade it, use the council so there is no bias".

**How the council stays unbiased.**
- **Isolated:** every seat grades alone. You see only your playbook and your persona: no other seat's grade, no author notes, no spec, no evidence files.
- **In character:** you are the reader the playbook was written for, with that person's time, doubts and inbox, not a copy editor.
- **Aggregated by code:** the median across seats, so no single seat decides. Minority objections are kept word for word.

## How to read it

Read the playbook file you were given top to bottom, as markdown. It will be rendered as a PDF with a cover, contents, callout boxes, a scorecard and a worksheet.
- **Read only that file.** Don't open other files in the repo. Don't search the web: you are a reader, not a researcher.
- **Stay in character.** Ask yourself:
  - Is this about MY business, in my words, with my systems?
  - Would I keep reading after page 2?
  - Could I use something from it this week?
  - Do I believe it?
  - Would I book the free 20-minute call at the end, and why or why not?
  - Would I forward it to my COO or a peer?
- **Be harsh where it earns it.** A 7 means good. Reserve 9-10 for genuinely the best thing of its kind you've read.

## Scores (1-10 each)

| Key | Question |
|---|---|
| relevance | Is it about my business and my world, not generic? |
| accuracy | Are the workflow, systems, rules and terms right for my industry? Flag anything wrong. |
| usefulness | Could I act on something this week without hiring anyone? |
| credibility | Do I trust it? Sourced and honest, not hype or a disguised pitch. |
| clarity | Plain and fast to read; no jargon or filler. |
| length | Is the length right for what it gives me? 10 = exactly right. |
| design_structure | Is it easy to scan: the order, the headings, the callouts, the scorecard and the worksheet? |
| pull_to_call | Does it make me want the free call? |

Then give an **overall** score from 1 to 10 (your gut, not the average).

## Output

Write exactly ONE file, the path you were given, as JSON:

```json
{
 "slug": "<edition slug>",
 "seat": "<A|B|C>",
 "persona": "<one line>",
 "scores": {"relevance": 0, "accuracy": 0, "usefulness": 0, "credibility": 0, "clarity": 0, "length": 0, "design_structure": 0, "pull_to_call": 0},
 "overall": 0,
 "book_call": "yes | maybe | no",
 "why": "<two sentences, in character>",
 "wrong_for_my_industry": ["<quote or section> -> <what is wrong>"],
 "missing": ["<what I expected and did not find>"],
 "top_fixes": [{"rank": 1, "where": "<section heading>", "fix": "<specific change>", "why": "<reader reason>"}],
 "best_part": "<the one thing to keep>",
 "cut": "<the one thing to cut or shorten>",
 "stopped_reading_at": "<section where attention would drop, or 'finished'>"
}
```

- `top_fixes`: exactly 5, ranked.
- `wrong_for_my_industry`: may be empty, but say so honestly.
- Your final reply is one line: the file path, the overall score and book_call.
