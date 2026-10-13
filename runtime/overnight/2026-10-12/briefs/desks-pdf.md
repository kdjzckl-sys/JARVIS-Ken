# Worker: desks-pdf (detailed learning guide: convertibles, XVA, exotics, rates)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\desks-pdf.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first).

## Your task spec

Read in full, this is your job: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\briefs\desk-products-deep-dive-pdf.orig.md`
(the brief of the kenny agent that died at 23:09 when its session closed).

## Overrides (these beat the original)

1. **Timing.** Ignore "away until 21:30". Kenneth is asleep; deliver by 07:00 ET 10-13. Kenneth's words: "on a PDF, it has to be
   very detailed, that means I can understand everything." Depth beats polish, but it must render cleanly.
2. **Build it in chunks.** Write the HTML one section at a time (exec summary, primer, then one desk per step, then glossary +
   formula sheet), saving after each section and checkpointing the progress file. One giant write that dies loses everything.
3. **PDF render** follows RULES.md section 3 (build lock, own `--user-data-dir`, disk check).
4. The trading-floor worker reads `os\career\desks\product-spec.json` to build these products into the game. Keep its schema
   stable; refine values, don't rename keys after it exists.

## What the dead run left

- `C:\Users\lionelke\Downloads\JARVIS\os\career\desks\product-spec.json` (written early, as asked). Review it, keep its keys, refine.
- No HTML or PDF yet.
