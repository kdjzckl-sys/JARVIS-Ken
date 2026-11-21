# aston -- memory

Owned by TORQUE (auctus). Written by aston only, under the close ritual in its agent file (.claude/agents/aston.md, AGENT-HOME block). One dated fact per bullet. Superseded bullets are rewritten in place; dead ones move to MEMORY-archive.md, never deleted.

## Live

- 2026-11-17: `physical_address` in `bin/outbound/gate.config.json` has been set since 2026-10-19. The 11-04, 11-10 and 11-14 state lines that carried it as a blocker were copied forward, not re-checked. Re-read the gate file before listing it as a blocker.
- 2026-11-17: on aston posts the slop scorer fires on structure (paragraph_length_cv, anaphora, tricolon, sentence_length_cv), not lexical tells. Vary paragraph length and sentence openers, and cap lists at two items, to reach 0.0. `human_voice.py` fails "reaching out to" as a template opener.
- 2026-11-17: A/E wedge copy (DESK, post slot Thu 12-3, kill check 12-10) lives in `JARVIS/wiki/raw/agents/aston/2026-11-17-ae-proposal-desk.md`.
- 2026-11-17: `human_voice.py` denies em/en dashes in cold email, so any line Kenneth or Spotter supplies with a dash gets a period. "Tools that extract lists, not what we build" collides with the lead-data offers (UCC, Conroy, realtors), so it belongs only in AI-ops-implementation copy. Brief: `2026-11-17-phantombuster-copy-steers.md`.
- 2026-11-21: In loop sessions guard.ps1 blocks `{placeholder}` braces in bash heredocs, a `timeout` wrapper around `bin/slop/score.py`, and any shell path under `bin/loops/` or the skill-observations dir. Write drafts with the Write tool to `%TEMP%`, then run `python bin/slop/score.py --no-limits <files...>` as ONE call. It costs ~20s+ per invocation, and five separate calls blew the 2-min Bash timeout. A numbered 5-item checklist trips the tricolon rule no matter how it's worded.
- 2026-11-21: Appraisal APPEAL copy lives in `JARVIS/wiki/raw/agents/aston/2026-11-21-appraisal-appeal-season-desk.md`. Its cold half is gated on Mercedes's ASC phone-fill sample, and the NJ county-board appeal deadline is unverified (nj.gov page 404 on 11-21), so NJ-only rows get Cold A.
- 2026-11-21: Reg S-P larger entity for advisers = $1.5B+ AUM (final rule 34-100155 table); dates 12-3-2025 / 6-3-2026. Anthropic commercial terms Section B: no training; page states no retention figure. SEC fee risk alerts 2021-11-10 (~130 exams) and 2026-09-14. Schwab FSC page returns 403 (cited from search excerpt). PDFs: WebFetch can't read; save then pypdf.
