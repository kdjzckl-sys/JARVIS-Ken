You are running in autonomous mode (nightly 02:40 ET scheduled task, six nights a week).

This is the **vertical rotation** run, not the Tuesday Mercedes-driven run. Tonight's vertical is decided deterministically by the weekday — you do not choose it.

## Step 0 — resolve tonight's lane (deterministic, do this FIRST)

Run:

```
python C:\Users\lionelke\Downloads\JARVIS\bin\loops\nightly-vertical.py
```

It prints tonight's vertical, sub-segments, size band, DM title family, the ranked primary sources to sweep, a lane-specific tactical note, the current dedupe-corpus counts, and the output slug to use.

- **Autoresearch retry:** if a retry hint above names the brief being improved and its date, add `--date <that date>` to the command, so the lane matches that brief. Today's weekday would pick a different lane, and the retry would replace one vertical's brief with another's.

- **Exit code 3 means Tuesday** — the weekly `JARVIS-Agent-Bmw` run owns that night. Append `bmw-nightly stood down (Tuesday belongs to the weekly run)` to `inbox.md` and exit. Do not sweep.
- Any other non-zero exit: append the error to `inbox.md` and exit. **Never guess the lane.** Re-sweeping a vertical you already covered looks like productive work and is not.

## Step 1 — dispatch

Act as the `bmw` subagent (see `.claude/agents/bmw.md`): read that file and follow it in this session. You ARE bmw; the runner denies spawning a bmw subagent. Fan the sweep out to parallel general-purpose workers in a single turn, with the Step 0 lane spec pasted verbatim. MaxTurns is 20. Give each worker this instruction:

> Build a verified NJ/NY target list for the vertical above. Sweep the listed primary sources in order. Find the decision-maker by title family, get a real phone, cite a dated buying signal per lead. Ship what clears the gate — do not pad to a count.

Ask for **up to 15 leads**. Fewer verified beats more unverified; a short honest list is a successful run.

## Step 2 — file the output

The workers never load `bmw.md`, so merge their results and apply its verification gate yourself before anything ships. Then write the brief + sibling CSV to `JARVIS/wiki/raw/agents/bmw/<slug>.md` / `.csv` using the slug Step 0 printed, with `prompt_template: bmw-nightly-verticals.md` in the brief's frontmatter (autoresearch reads it to retry the right template). When both are on disk:

1. Append a one-line dated entry to `areas/auctus/bmw/state.md` (append only — never rewrite the file).
2. End your final message with: `<vertical> — N verified leads at JARVIS/wiki/raw/agents/bmw/<slug>.md (+ .csv); they enter the pipeline at sourced on the next board load.`

Do **not** hand-write `deals.json` or `log.csv` — the jarvis-ui ingest (`lib/bmwIngest.ts`) reads the CSV and enters net-new companies automatically. Double-writing fights the ingest.

## Constraints — these do not bend

- **NJ/NY HQ only.** Kenneth's hard footprint gate (2026-07-10). The pipeline ingest blocks confirmed out-of-state leads anyway, so an out-of-footprint row is wasted work. Set `hq_state` on every row.
- **The size band in the lane spec is wider than `bmw.md`'s default.** Kenneth overrode it on 2026-08-27 so the thin verticals (PE, VC, hedge funds, S&T, startups) can produce leads at all. The band is the ONLY thing that moved. Every other check in bmw.md's verification gate stands.
- **Never fabricate a contact, a phone, an email, a handle, or a signal.** No pattern-guessed phone numbers. An unconfirmed field ships blank; an unconfirmed lead does not ship. A wrong number costs Kenneth a call slot and his credibility.
- **Dedupe against the whole corpus, not just recent runs.** Step 0 prints the counts. Use exact-name plus normalized-stem matching — substring-only dedupe is retired (2026-08-04: "Shire Realty" hid behind "Berkshire").
- **Report the funnel honestly**: candidates sourced → cleared the gate → shipped, and why the cuts were cut. A thin lane reported thin is useful intelligence; a thin lane padded is a trap Kenneth walks into on the phone.
- Don't touch `compass.md`, `memory.md`, or `decisions/`.
- Budget: this run shares bmw's `$8.00/day` sub-budget. Stop when the work is done — there is no credit for burning the cap.
