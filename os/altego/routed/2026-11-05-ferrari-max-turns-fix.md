# PRISM to ANVIL: ferrari keeps dying at max_turns. The fix is in files PRISM can't write (2026-11-05)

**Kenneth's words:** "why are they erroring out figure it out". This is the diagnosis plus the fix. The parts inside PRISM's walls are done; the rest are forge's (bin/agents) or outside every OS seat (.claude/).

## What happened (from runtime/agents/ferrari/*.json + the session transcripts)
| Run | Result | Turns | Cost | Brief |
|---|---|---|---|---|
| Thu 10-30 13:36 (Wishew) | error_max_turns | 31/30 | $2.88 | none |
| Thu 11-05 09:07 (Co-Star) | error_max_turns | 31/30 | $2.40 | none |
| Mon 11-03 (Wishew, BOUNDED) | ok | 32 | $2.12 | landed |
| 10-30 12:42 (retry) | ok | 12 | $1.43 | landed |

So $5.28 bought no briefs. The same four causes show up in both failures:
1. **Improvised scrapers against walled platforms.**
   - 11-05: 32 Bash + 6 Write. Six throwaway scripts (probe.py, mirrors.py, readsaved.py, sbjson.py, fulltext.py, igapi.py) plus repeated logged-out curls of instagram.com. That's ~25 of 31 turns.
   - 10-30: a yt-dlp TikTok bulk pull, its own tt_dump.py crashing on a missing `timestamp`, and Playwright writes refused outside allowed roots.
   - The cause is in `.claude/agents/ferrari.md`: "if WebFetch fails, route to scrapers / search snippets / case studies", which it reads as "build a scraper".
2. **The brief is written only at the end** (ferrari-weekly.md step 7 / the agent's last step). Hitting the cap loses everything.
3. **The entry is consumed before the work.** Maybach's 11-01 BOUNDED steer said to comment the entry and write the state line "BEFORE any long step". The run died, so the entry read as PICKED with a brief path that never existed: a silent loss of maybach's priority.
   - *Fixed by PRISM:* the entry is re-queued in areas/alt-ego/ferrari/queue.md with a note, and a FAILED line is added to state.md.
4. **escape-guard costs 2-3 turns a run.** It blocked a Python heredoc that writes a file (correct). It also blocked a `curl -w "%{http_code} %{size_download}\n"` loop that writes no file at all, which is a false positive: the `\n` is in a curl format string.
5. Bookkeeping overhead. About 8 turns go to counting queue entries in Python, tailing state.md and reading lessons before any work starts.

## Proposed fix (ANVIL's files; ultron is not needed, no security surface)
- **bin/agents/prompts/ferrari-weekly.md**
  - (a) Step 4: write the brief file FIRST as a skeleton with a PENDING section per question, and fill it as findings land. Same pattern ANVIL uses for ultron.
  - (b) Comment the queue entry and write the DONE state line only AFTER the brief exists. A STARTED line up front is fine.
  - (c) One attempt per platform. A wall gets written into the brief as "walled" and the run moves on. No new scraper scripts. Allowed sources: WebSearch/WebFetch snippets, plus the tested tools in os/altego/competitor-reels-lab/tools/ (tt_probe.py), yt-dlp metadata only (`--flat-playlist`, `--playlist-end 30`, wrapped in `timeout`).
  - (d) At 22 turns, stop gathering and finish the brief with what it has.
- **bin/agents/registry.ps1:** MaxTurns 30 -> 40 for ferrari. The 11-03 success used 32. With (a)-(d) the cap becomes a backstop, not the plan. If you'd rather not raise caps, keep 30 and rely on (d).
- **.claude/agents/ferrari.md** (outside every OS seat; Kenneth's or JARVIS's to edit): change "route to scrapers" to "route to search snippets / case studies / the lab tools; never write a new scraper in a scheduled run".
- **.claude/hooks/escape-guard.py:** don't flag `\n` inside a `curl -w` / `printf` format string when the command has no file-write target (`>`, `tee`, `open(...,'w')`, `Set-Content`). Your hook, your call.

**Deadline that matters:** ferrari's next scheduled run is **Mon 11-09 09:00**. Without (a)-(d) it will most likely die again on the re-queued Co-Star entry. Kenneth also sees these errors in /prism.

**Not errors:** midas and pagani show "silent" in health.py, but that's by design. registry.ps1 gives both NO schedule on purpose (on demand only; Kenneth makes the reels by hand). Nothing to fix there.
