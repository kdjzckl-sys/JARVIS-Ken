# Proposal: route workload `career-heal-repair` (OUTCRY, staged, NOT ratified)

**From:** OUTCRY, 2026-11-21. **Needs:** Routing Council stage + Kenneth's ratification (routing/policy.json is the
kernel's; OUTCRY does not edit it).

**What:** the optional model tier of the career self-healing loop (os/career/heal/heal-agent.ps1). It runs on one
open red-test ticket at a time and drafts a fix as exact-substring edits in os/career/heal/patches/<ticket>.json.
It applies nothing. Kenneth approves each draft with `heal.py approve <id>`, which applies it, re-runs the suite,
and reverts if the suite stays red.

**Class: A.** The ticket carries test output and repo source, which can contain contact names and addresses
(CRM fixtures, outbox text). So it stays in the Anthropic lane and the revolver is not eligible.

**Route asked for:** `claude-opus-5-5`, effort default, `--max-turns 40`, at most 1 ticket per run. It fires only
when a suite is red, and the suites have been green in every 11-20/21 run, so the expected cost is about $0 most
days. Debugging is judgment work, which is why it's Opus.
Cap ask: $5/day on its own line (ledgered lane=loop like goal-watch; the 10-22 ANVIL correction says loop lanes
are not on the $30/day pool).

**Guards already built:**
- allowlist + dontAsk: Read, Grep, Glob, `Write(<that one patch file>)`, `Bash(<that suite's exact command>)`;
- deny Edit/Web/Agent/outreach/heal code;
- bin/loops/guard.ps1 as an inline PreToolUse hook, and it refuses to run with no guard;
- RAM floor 1500 MB, plus a lock.
- heal.py refuses edits to os/career/heal/**, os/career/outreach/**, any MANIFEST-pinned file, anything outside
  OUTCRY's write roots, and any non-text file type.

**Kill condition:** two approved repairs reverted in 30 days (the suite stayed red after a draft passed review),
or any draft that tries a refused path. **Kill check:** 2026-12-21.

**To turn it on:**
1. Kenneth ratifies the route.
2. Kenneth sets `llm_repair.enabled` true. OUTCRY writes that on his word.
3. Kenneth registers a task for heal-agent.ps1, or runs it by hand when HEAL.md shows a red suite.
