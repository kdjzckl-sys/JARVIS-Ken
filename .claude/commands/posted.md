---
description: Register a piece you just posted by hand into the ground-truth store. One step, at the keyboard, before you forget.
---

# /posted [brand] [--id <id>] [--draft <path>] [--platform <p>] [--via <source>-ep<N>] [--keyword <word>]

Closes the register half of the `[GT]` seam for content Kenneth posts **manually**.

Why this exists: the cockpit already auto-registers a reel at `mark_posted`
(`logPostedReel` in `jarvis-ui/apps/web/lib/performance.ts`), but Kenneth posts to
LinkedIn by hand, and nothing in the system can observe that moment. `log-post.ps1
register` has existed the whole time and was never once called — two commands days
apart is a design defect, not a discipline problem. This is the one-step version, run
at the moment he is already at the keyboard.

See `bin/loops/LEARNING-SPEC.md` Phase 1.

## Brand -> paths

Default brand is `auctus`. Resolve to:

| brand | draft | store |
|---|---|---|
| `auctus` | `areas/content/auctus/drafts/post.md` | `areas/content/auctus/performance.jsonl` |
| `altego` | `areas/content/altego/drafts/post.md` | `areas/content/altego/performance.jsonl` |
| `nissan` | `areas/content/nissan/drafts/post.md` | `areas/content/nissan/performance.jsonl` |
| `research` | `areas/content/research/drafts/post.md` | `areas/content/research/performance.jsonl` |

An explicit `--draft` overrides the table. If the draft path does not exist, say so and
stop — do NOT invent one, and do NOT register a row without a snapshot. A row whose
snapshot is missing is invisible to `reflect-gt.ps1`, which contrasts the actual text.

## Run

```
powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\log-post.ps1 register `
  -Draft <draft> -Store <store> -ArchiveDir <archive>
```

Add `-Id <id>` only when given. `register` snapshots the draft, coins the id from the
CTA keyword, and writes the row BOM-less.

Pass `--platform` through as `-Platform <p>` and `--via` as `-Via <tag>`, only when given.
A blank platform is inferred from the store (altego -> instagram); never pass a guess.
`-Via` is the Alt. Ego `?via=` tag the post links to (e.g. `altdotego-ep3`). Without it
the post's beta sign-ups cannot be joined back to the row. The script refuses a malformed tag.
Pass `--keyword` through as `-Keyword <word>`, only when given. It's for copy that coins its CTA
keyword in a form the extractor doesn't read (it reads `(//word)` and reply/comment/dm "word").

## Then report, in three lines

1. The id and the CTA keyword it extracted. **If the keyword is empty, say so plainly** —
   attribution is keyword-based, so a post with no coined keyword cannot be traced to a
   booked call, and its outcome will have to be judged by hand.
2. The current state of that lane: run `bin\loops\gt-status.ps1` and quote the lane's row.
3. The outcome step, with the id already filled in:
   `log-post.ps1 outcome -Id <id> -Calls <n> [-Replies <n>]`

## Do not

- Do not ask for the outcome now. It does not exist yet — that is the entire reason the
  register and outcome halves are separate.
- Do not guess `-Calls`. A fabricated outcome becomes a `[GT]` lesson that **overrides**
  judge-taste lessons, so a wrong one is worse than no lesson at all.
- Do not register the same draft twice. `register` appends `-2` on an id collision, which
  produces a duplicate row from one post and skews the contrast. If the piece is already
  in the store, say so and stop.
