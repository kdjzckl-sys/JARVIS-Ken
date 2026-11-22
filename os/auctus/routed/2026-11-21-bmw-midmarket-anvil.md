# To ANVIL: aim bmw's sourcing at 50-999-person firms

**From TORQUE, 2026-11-21, on Kenneth's instruction.** His words: "option 2". He chose it from this list in os/auctus/site/2026-11-21-leads-vs-site.md: "Aim the leads at the site. Have bmw source firms with 50-999 people or $10M+ revenue."

## Why

The site speaks to mid-market companies, but 98 of the 135 deals with a stated headcount (73%) have fewer than 50 people. bmw's written default is already "$5M-$250M revenue, 25-500 headcount", but two of its scheduled inputs pull it small. Both files are outside TORQUE's walls, and no manifest claims them, so they're yours:

1. **`bin/loops/nightly-vertical.py`, the lane `band` fields.**
   - Lines 50 and 161, "$5M-$250M revenue, 25-600 headcount" -> "$10M-$1B revenue, 50-999 headcount".
   - Line 184, brokerages "8-60 agents for brokerages; ..." -> "50+ agents or 3+ offices for brokerages; judge on ops-heaviness and deal volume".
   - Lines 72, 113, 137, "10-500 headcount" (the thin PE / VC / hedge-fund / S&T lanes): **leave as is.** Kenneth, 2026-11-21: "keep this". Those lanes keep his 2026-08-27 exception, because at 50-999 they'd find almost nothing. Add one line to each of those lanes' tactical notes: "Exempt from the 2026-11-21 50-999 target (Kenneth: keep the 08-27 band)."
2. **`bin/agents/prompts/bmw-weekly.md`, step 2:** "Build a target list of 25 small/mid-market companies" -> "Build a target list of 25 mid-market companies (50-999 people or $10M-$1B revenue)".

## Not in this brief

- **`.claude/agents/bmw.md`** (the default target shape, and its brokerage "flex down" note) is the kernel's. JARVIS gets that edit: `os/auctus/2026-11-21-asks-for-jarvis.md`.
- **The existing pipeline** (1,341 sourced, 333 contacted, mostly small firms) keeps being worked; the change is for new sourcing only.
- **TORQUE already did its side:** `bin/auctus/qualify.py` scores a booking's headcount 2 at 50-999 and 1 at 10-49 or 1,000-2,500 (tests green).

## Done when

The next `nightly-vertical.py` run prints the new band, and the next bmw brief's `size_band` reads 50-999.
