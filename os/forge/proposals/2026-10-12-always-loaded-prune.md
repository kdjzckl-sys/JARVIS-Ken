# STAGED: prune the always-loaded context (CLAUDE.md x2 + MEMORY.md index)

**From:** ANVIL, 2026-10-12, on JARVIS's routed brief (inbox/routed/2026-10-12-ig-saves-anvil.md item 1, Kenneth: "yes route everything").
**Status:** PROPOSAL ONLY. Every file below is outside ANVIL's walls (kernel or user-global). Nothing gets cut until Kenneth approves, section by section. Rule held throughout: **compress instructions, never constraints.** Every hard rule survives verbatim.

## What loads every session, measured 2026-10-12

| File | Bytes | ~Tokens (bytes/4) | Loaded by |
|---|---|---|---|
| `CLAUDE.md` (repo root) | 23,087 | ~5,800 | every JARVIS-repo session, OS seat and headless `claude -p` run |
| `~/.claude/CLAUDE.md` (RTK cheat sheet) | 5,080 | ~1,300 | every Claude Code session in every project |
| auto-memory `MEMORY.md` index | 17,065 | ~4,300 | every JARVIS-repo session |
| **Total** | 45,232 | **~11,400** | |

Against the measured fixed overhead of a headless run (~70-92k cache-write tokens, ANVIL MEMORY 2026-10-09), this block is **12-16% of every run's floor**. Cost is mostly cache reads after the first call, so the money is modest. The stronger reasons are attention (stale facts get acted on) and the ignored-instruction tax below.

The Instagram premise (Cherny: "delete old instructions"; "Anthropic cut 80% of Claude Code's prompt") is **unverified**. This proposal stands on the measurement, not the quote.

## Proposed cuts (~4,700 tokens, ~41%)

### A. Root CLAUDE.md (~5,800 -> ~3,750; saves ~2,050)

Per-section today: §1 519, §1a 1,411, §2 49, §3 466, §4 88, §4a 293, §5 66, §6 463, §7 658, §8 1,048, §9 562.

**§1 Who I am: fix STALE FACTS (net ~0 tokens, highest value).** Kenneth confirms each line:
- "college freshman ... Currently on semester break, so no coursework load." This is wrong in October. Auto-memory has class of 2029, so he's a sophomore, and the semester is live (STRL pitch 10/16, ethics exam). Proposed: "Sophomore at Seton Hall (BS Mathematical Finance, class of 2029), NJ/NY. Semester in session."
- "Beta launch target: summer or fall 2026." Proposed: "Friends beta live at www.alt-ego.org since 2026-10-05; native iOS/Android held."
- "Summer 2026 intern role: TBD." The summer is over: delete it, or Kenneth states the current role.
- "Training: 4-5x/week through the summer ..." Drop "through the summer"; Kenneth confirms the current split.

**§1a OS layer (1,411 -> ~650).** KEEP VERBATIM: kernel never delegated (the list); exactly one owner; on drift, routing wins; never edit routing/policy.json to silence a check; new work lands in os/<id>/; don't invent a sixth OS; acting is not filled (one line); "Routing changes no permission, sends nothing external ... a seat that's walled out of a file routes the work, never routes around the wall." CUT TO A POINTER: the 4-step routing procedure with exit codes 2/3/4 and the peer-naming detail. Make sure `bin/agents/route.py` documents its exit codes in its docstring first, so the procedure isn't lost, then say: "Brief on disk first, then `python bin/agents/route.py <os> <brief>` (see its docstring for exit codes); tell Kenneth where it went; delivered is not acted on." The migration-history sentence and the OS table's prose duplicates of os/README.md also go.

**§4a Wiki (293 -> ~150).** Keep the division of labour and "the wiki never edits compass/memory/decisions". The routing bullets point to JARVIS/wiki/CLAUDE.md, which already has them.

**§6 Capability routing (463 -> ~400).** Delete "(Exa + Firecrawl MCP, *planned, not yet wired*; use WebSearch/WebFetch until then)" and write "(WebSearch/WebFetch)". KEEP every hard rule.

**§7 Plugins & skills (658 -> ~300).** Keep the "Not installed, deliberately" constraints as three one-line bullets WITH their reasons (OmniRoute/Headroom: base-URL proxies route Class A off-box and break fleet auth; claude-mem: competes with the curated memory). The 10-12 Instagram gate check relied on exactly this text. Compress the task-observer activation paragraph to 3 lines. Evidence it needs a hook rather than prose: this ANVIL session ran a multi-step, tool-heavy job without invoking it. The skill's own description says description-level matching "is not enforceable" and recommends a session-start hook.

**§8 Routing (1,048 -> ~550).** KEEP VERBATIM: the sensitivity gate paragraph (Class A never leaves Anthropic; Class A is the default; Class B needs a named reason; Class C first); "the council stages; Kenneth ratifies"; revolver "routes none of the 13 loops"; modellab "never touches the Anthropic lane" plus the two hard gates (fabricated -> barred from research/extract, hung -> barred everywhere); "a model pin is perishable", pin-check weekly; the routing law line; "Pin full model ids, never bare aliases"; "Compress instructions, never constraints". CUT TO POINTERS (routing/README.md, routing/REVOLVER.md, bin/modellab/README.md): the probe/bench/rank/apply walkthrough, the 08-26 NVIDIA EOL anecdote and the descriptive prose.

**§9 Decision Board (562 -> ~300).** KEEP: jurisdiction floor; the board stages and Kenneth ratifies; decisions/ append-only; protected dissent; Class A keeps every seat on Claude; the `**Kill condition:**` / `**Kill check:**` format plus ledger.ps1 in /weekly. CUT TO POINTER (board/BOARD.md): the seat roster and the six-step procedure.

§2, §3, §4 and §5 stay as written. (§3 numbering skips 9, which is cosmetic.)

### B. Global ~/.claude/CLAUDE.md RTK block (~1,300 -> ~80; saves ~1,200)

Evidence: this ANVIL session ran dozens of shell commands across two routed briefs, and **none** used `rtk`. Auto-memory already says RTK is "advisory in Claude Code; enforced for agents via Hermes plugin". A 130-line cheat sheet that interactive sessions don't follow is pure tax on every project. Proposed replacement:

```
# RTK
Prefix shell commands with `rtk` (e.g. `rtk git status`, `rtk pytest`); unknown commands pass through unchanged. `rtk --help` lists the filters. Enforced for Hermes agents by the plugin; advisory here.
```

If Kenneth wants it enforced interactively, the answer is a PreToolUse hook that rewrites the command, not more prose. Check `rtk init --help` for a hook mode; ANVIL has not verified one exists.

### C. MEMORY.md index (151 lines, ~4,300 -> ~2,850; saves ~1,450)

The index belongs to JARVIS's auto-memory (kernel). ANVIL proposes these groupings; JARVIS executes them if Kenneth approves.
- **C1, conservative merges (~-25 lines, ~-700 tokens):** one "Resolved traps" pointer for entries marked fixed (Research agents timing out; Auctus draft loop unblocked; [GT] seam never fired; Vercel MCP logins; Runner retry + agent mutex). One "Cost and routing evidence" pointer for Token optimization + Usage control + tokenlab + RTK. One "Model routing" pointer for Routing Council + LLM revolver + modellab + Agent roster providers. One "Connectors" pointer for Gmail + connectors + Headless claude connectors + Instagram connector + Stripe/Calendly MCP.
- **C2, structural (~-30 more lines, ~-750 tokens):** move OS-specific entries to that OS's own MEMORY.md, which only its seat loads: about 15 Auctus pipeline/outbound entries to os/auctus, about 8 Alt. Ego entries to os/altego, and about 10 career/recruiting entries to os/career. The kernel index keeps cross-OS traps (encoding, hook cwd, repo-restore wipe, day clock, disk/pagefile and the like). Trade-off: a JARVIS kernel session no longer sees those hooks at start and has to read os/<id>/MEMORY.md on demand. That's the right trade if JARVIS mostly routes, and the wrong one if JARVIS still does domain work itself.

## How to apply (after approval)

One section at a time, on a branch, with the before and after byte counts recorded. After each section, re-run a normal `/morning` and one headless dispatch and confirm nothing that leaned on the cut text regressed. Constraints are never paraphrased: they're copied character for character.
