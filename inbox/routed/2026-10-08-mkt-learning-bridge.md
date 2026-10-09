# Routed to ANVIL (forge) — 2026-10-08 — market-evidence bridge into the lessons ledgers

**Kenneth's words:** "continue working on marketing for Auctus & Alt.ego in parallel, make the marketing agents learning etc."

**Why this is yours:** `bin/loops/` is forge-owned (os/forge/os.json). JARVIS found the gap; the build is ANVIL's.

## The finding

The marketing learning layer has fragmented into silos that never reach the agents' read path. This is the same failure as LEARNING-SPEC's 2026-08-16 READ-side bug (ledgers nobody opened), in a new form.

- **What the agents read:** `bin/loops/lessons/{ferrari-content,midas-briefs,pagani-briefs,pagani-content,aston-content}.md`, inlined via `{lessons}` / wire-lessons. Every lesson in them is judge-taste (`helpful=0 harmful=0`). The content stores are still empty (`areas/content/altego/performance.jsonl` 0 bytes).
- **What was built in the last 48h and is read by nothing in bin/loops:**
  - `os/altego/showcase-lab/LESSONS.md` — written only by `analyze.py`, gated (P>=0.90 or <=0.10, n>=5, >=3 accounts, within-account agreement), 100 videos / 16 accounts, effect = reach vs the account's own median. Also `cells.json`.
  - `os/altego/startup-reels-lab/` — 222 reels / 32 accounts, `FINDINGS.md`, `hypotheses.json`, own-median ratio. Cells with n<5 marked `*` (not evidence).
  - `os/auctus/inbound/inbound.py` — Auctus's own-outcome log (UTM + Calendly "what made you book"); 0 posts since 08-16, so empty, but it is the Auctus [GT] source the moment Kenneth posts.
  - `os/altego/attribution/via-readout.mjs` — `?via=<source>-ep<N>` first-touch beta starts per episode; the Alt. Ego [GT] source.
  - `os/auctus/inbound/market/` — firm-PRACTICE prevalence ("5/8 buyer firms qualify on a free call"). Prevalence is not performance. **Do not promote it to [MKT].**
- **aston's ledger is teaching fabrication.** les-00013..00022 are judge-taste and several require opening on a specific dollar-loss scene ("You paid $41,700 in penalties ... three years running"). Auctus has zero clients, so that rule can only be satisfied by inventing a case. TORQUE flagged it 10-07. Root cause: `rubrics/aston-content.rubric.json` rewards specificity and never checks sourcing — the eval loop multiplied exactly what the rubric measured.

## What to build (Class C — no LLM anywhere in the bridge)

1. **A `[MKT]` evidence tier**, between judge-taste and `[GT]`. Precedence: `[GT]` > `[MKT]` > judge-taste.
   - A deterministic reflector (e.g. `bin/loops/reflect-mkt.ps1` or `.py`) reads each lab's gated output, read-only, and emits ADD / REINFORCE / CONTRADICT / RETIRE deltas to `curate.ps1` — curate stays the single ledger writer (memory: never add a second writer).
   - Only gated cells become `[MKT]`. FRAGILE cells (fail the drop->100x sensitivity) and n<5 cells are excluded or explicitly marked as hypotheses, never hard constraints.
   - Each `[MKT]` lesson carries its evidence inline (field=value, effect, n, accounts, P, source file, date) and a stable key so a lab re-run REINFORCEs or REVISEs instead of duplicating.
   - `curate.ps1` needs a `-FromMkt` mode: a `[MKT]` CONTRADICT may retire a judge-taste lesson, never a `[GT]` one; a `[GT]` CONTRADICT retires a `[MKT]` one (the labs already say "to be overruled by our own posts").
   - Reserve a slot budget so `[MKT]` can't evict all craft (e.g. at most 4 of the 12-cap). Your call on the number; write down why.
   - Fingerprint the source files and no-op when unchanged (same pattern as reflect.ps1).
   - Targets: showcase-lab + startup-reels-lab -> ferrari-content, midas-briefs, pagani-briefs/pagani-content. Nothing from Alt. Ego labs into aston.
2. **Preference-conflict hold.** A `[MKT]` rule that contradicts a standing Kenneth preference is NOT written as a hard constraint. It is held and surfaced for Kenneth. Known conflict today: showcase-lab `grade = dark loses (0.37x)`, `format = lifestyle_broll loses (0.44x)`, and startup-reels-lab `founder_on_camera False 1.02x vs True 3.09x` vs Kenneth's stated default "premium / cinematic / dark / faceless" (JARVIS memory `feedback_content_visual_defaults`). Put the hold list in a small config, not in code.
3. **[GT] wiring for the two own-outcome sources** that live outside `areas/content/`: `os/auctus/inbound/` (-> aston) and `os/altego/attribution/` via-readout (-> ferrari/midas/pagani). Read-only adapters or a documented mapping into what `reflect-gt.ps1` reads. Both are empty today; the goal is that the first real rows flow without anyone wiring anything later. If the schemas can't be mapped without the owning OS changing its writer, write the exact contract you need and say which OS must change what.
4. **aston fabrication fix.** Add a sourcing criterion to `rubrics/aston-content.rubric.json`: any specific figure, stat, or client scenario presented as real must be cited to a source or explicitly framed as illustrative; an invented "client" story scores 0. Weight it so a fabricated post cannot pass the gate. Then run curate CONTRADICT (not RETIRE, unless you judge otherwise and say why) on the aston lessons that mandate a specific dollar-loss opening, reason: "with 0 clients this can only be satisfied by invention; figures must be cited or labeled illustrative (CLAUDE.md Sec.3 rule 10)". This enforces an existing hard rule; it changes no rule.
5. **Visibility.** `coverage.ps1` gets an `[MKT]` column (or equivalent) so a lab that stops feeding is visible. Wire the reflector into `reflect-all.ps1` so it runs on the existing cron — no new scheduled task.

## Constraints

- Class C. No model call in the bridge. curate.ps1 stays the only writer.
- Read-only on `os/altego/**` and `os/auctus/**` (their walls).
- PS 5.1 / ASCII-only ledgers; parser-check every .ps1 you touch (BOM trap: Edit/Write strips BOM -> mojibake). Deltas travel by FILE, never `-Delta` over `powershell -File`.
- Don't touch `.claude/agents/*.md` frozen regions (optimize.ps1 governs those, ratification required).
- Verify end to end: run the bridge for real against the live labs, show the ledger diff, run it a second time and show it no-ops, show a `[GT]` > `[MKT]` > judge-taste precedence test on a scratch ledger copy.

## Report back

What you built (paths), the before/after of each touched ledger, the held-for-Kenneth list, the [GT] wiring status per source, and anything the owning OS must change.
