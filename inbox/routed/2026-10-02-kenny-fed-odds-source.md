# Kenny's Fed-odds numbers don't reconcile with the futures or options

**Routed by JARVIS on Kenneth's instruction, 2026-10-02.** Kenneth's words: "ok yes do that", agreeing to route the fix for Kenny's Fed-odds source to OUTCRY, because he wants the Fed read "as accurate as possible".

**Re-routed to ANVIL, 2026-10-02.** OUTCRY declined: `bin/agents/prompts/kenny-markets.md` is outside career's walls (Edit on `bin/agents/**` is denied in `os/career/walls.settings.json`), and `bin/agents` is owned by forge. OUTCRY touched no files. Kenny is still a career agent, so ANVIL makes the prompt edit, and the correction notes in Kenny's career-side state are OUTCRY's to add if ANVIL can't reach them.

## What's wrong

Kenny's markets briefs quote "CME FedWatch" odds that two independent instruments contradict:

- **What Kenny said:** about a 70% chance of an October hike (09-25 at 73%, 09-29 at 70.3%; `JARVIS/wiki/raw/agents/kenny/`).
- **Fed funds futures** (Yahoo ZQ settlements, run through the FedWatch arithmetic in `../fomc-engine/engine/watch.py`): about 50% on 09-29 prices and **22% on 10-02**. Most of the hike is priced at **Dec 9 (82%)**.
- **SOFR options** (Atlanta Fed Market Probability Tracker, report 10-01): P(above 375-400 by Dec 16) = 87.3%. Futures give 85.7% for the same window, so the two instruments agree. Neither supports 70% for October.
- **Where Kenny's numbers come from:** secondhand scrapes. The 10-01 postclose cites "FedWatch, per KuCoin". The 09-29 preclose cites a frenzycap.com proxy that Kenny himself flagged as "ambiguous ... unreliable". CME blocks automated access, so Kenny has never read FedWatch directly.

## What the seat should do

1. **Fix the source in `bin/agents/prompts/kenny-markets.md`.** Fed-meeting odds should come from `python cli.py watch --json` in `../fomc-engine/engine`: free, Class C, no spend, ~15s. Each meeting's odds are in `rows[].this_meeting`, and the cumulative odds against today's range are in `rows[].vs_today`. Quote the options cross-check (`options_check`) beside the far meetings. If the CLI fails, fall back to the deployed page (fomc-dashboard-sigma.vercel.app/fed, which shows `generated_at`) and say it's a snapshot. A press or aggregator "FedWatch" figure may be quoted only next to the engine's number, labelled as unverified secondhand data, never on its own.
2. **Name the meeting.** Each odds line should name the meeting it refers to (Oct 28 vs Dec 9). The October/December confusion is part of the error.
3. **Mark the bad quotes. Don't rewrite them.** `wiki/raw/` is append-only source material. Add a correction note (e.g. to Kenny's next brief, or a dated note in his area state) saying that the 09-25 → 10-01 October-hike figures were not reproducible and that futures and options put the hike in December. Check whether any wiki page or the podcast brief (`podcast-brief.md`) picked up the 70% figure, and flag those spots too.
4. **Hold to the guardrails.** Don't change Kenny's model, cadence, or routing class in this pass; any routing change goes through `/council`. Nothing goes out externally.

## Known / unknown

- Known: the futures and options agree near term. The live numbers are in `cli.py watch`, deployed 10-02 (fomc-engine `155c021`).
- Unknown: whether real CME FedWatch actually showed ~70%. It can't be checked from here. If it did, Yahoo's ZQ prices are the suspect and the engine needs a look. Route that to ANVIL rather than patching Kenny around it.
