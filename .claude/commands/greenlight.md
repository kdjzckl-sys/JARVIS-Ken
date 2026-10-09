---
description: Pitch a startup idea to the Pitch Council. Prototype it, build one fact pack, have seven founder lenses (Graham, Thiel, Bezos, Jobs, Andreessen, Hoffman, Musk) vote in isolation, and count by code. 4 of 7 INVEST = GREENLIGHT and a dated 14-day test. Anything less = KILL, park it. Stages a verdict; never contacts anyone.
---

# /greenlight [venture-id | new | "the idea in a sentence"] [--quick | --full] [--no-proto]

The Pitch Council. Owned by **forge** (ANVIL). Read `os/forge/ventures/council/COUNCIL.md` first. It is the constitution and it binds this run.

$ARGUMENTS

---

## Before anything

1. Read `COUNCIL.md` §1. Then say it once, in one line, before the vote: **a GREENLIGHT earns a 14-day test, not conviction.** Say it once and don't hedge every line after.
2. Read `os/forge/ventures/council/council.json` (roster, vote rule) and `os/forge/ventures/registry.json`.
3. Resolve the argument:
   - **A registry id:** that venture. Read its entry and its `home`.
   - **`new` or empty:** ask Kenneth for the idea in his own words, one message.
   - **A sentence:** that is the idea.

   For a new idea, pick a kebab-case id, add a registry entry (`stage: idea`, `owner: forge`, `status` dated today with source `Kenneth, /greenlight`, `kill_check: null`, `council: null`) and create `os/forge/ventures/<id>/`.
4. **Re-pitch check.** If the venture's last council verdict is KILL, the new pitch must name what changed: a new customer fact, or a changed product. If nothing changed, refuse and say why (COUNCIL.md §7.6).
5. **Jurisdiction.** For a live or ratified venture (`alt-ego`, `auctus`, `warrant`, or anything with a kill check in `decisions/`), tell Kenneth up front that the verdict is advisory and that acting on it is `/board`'s call.

## Steps

Create the run dir `os/forge/ventures/<id>/council/YYYY-MM-DD/` (today, ET), adding `-2` on a same-day rerun.

1. **Pitch.** Write `PITCH.md` (under 300 words): problem · who has it · the product · why now · how it makes money · the ask. Use Kenneth's words. Ask at most three questions if the pitch has holes (who's the user, what they do today, why him). Mark anything still missing `UNKNOWN`. Don't invent it.
2. **Prototype** (skip on `--quick` / `--no-proto`, or when `home` already holds a working product). Dispatch **stark**: build one self-contained `os/forge/ventures/<id>/prototype/index.html` showing the core user moment (the first screen, the one action, the result). Dark, React/TS/Tailwind/Framer feel, no backend, no real data, no PII, no network calls besides CDN scripts. One pass. Give stark `PITCH.md` and these constraints verbatim. When it's done, open the file and check it shows what the pitch says. If it doesn't, say so in the verdict rather than rebuilding twice.
3. **Fact pack.** Dispatch one **pitch-seat** with: `MODE: CLERK`, `RUN DIR: <path>`, `ROUND: 1`, plus the prototype path. Wait for `FACTS.md`.
4. **Round 1.** Dispatch **seven pitch-seat** instances **in one message, in parallel**, one per seat in `council.json`, each with `MODE: SEAT <id>`, `RUN DIR: <path>`, `ROUND: 1`. Nothing else goes in the dispatch. No summary of the pitch, no hint about the other seats. The files are the context.
5. **Restate check.** Read each `r1-<seat>.md` restatement. If they describe different products, stop: fix `PITCH.md` with Kenneth and rerun round 1.
6. **Count.** `py -3 os/forge/ventures/council/tally.py <run-dir>` (add `--quick` on a quick run).
   - Exit **3** (round 2 required): write `CROSSREAD.md` with all seven positions anonymized and shuffled into A–G. Include each seat's deciding reason, vote, confidence and evidence, but no seat names and no lens names. Redispatch all seven with `ROUND: 2`, in parallel, then run tally again.
   - Exit **4** (VOID, below quorum): redispatch only the void seats with a note on what made them void. Never read a VOID as a KILL.
   - Exit **0**: a verdict.
7. **Verdict.** Write `VERDICT.md` in the run dir in COUNCIL.md §4.8 order: **Unresolved** first, then the call with its tally and how close it was, the 14-day test (GREENLIGHT: the one experiment the INVEST seats converged on, with a pass number, a kill number and a date), one line per seat, **protected dissent verbatim** from the vote files, your non-voting opportunity-cost read against `compass.md`, then:
   ```
   **Kill condition:** <one line, checkable against a file or a number>
   **Kill check:** YYYY-MM-DD
   ```
8. **Apply.** `py -3 os/forge/ventures/council/tally.py <run-dir> --apply`. It writes the verdict to the registry, parks an idea-stage KILL, and moves an idea-stage GREENLIGHT to `validating`. For a GREENLIGHT, also set the venture's `kill_check` to the verdict's kill check, with the verdict path as source.

## Report to Kenneth

Short, in this order:
1. **GREENLIGHT** or **KILL** with the tally, e.g. "KILL, 2-5". Flag a 4-3 either way as close.
2. The one thing the council couldn't resolve.
3. GREENLIGHT: the 14-day test, the pass number and the date. KILL: the strongest dissent if any seat voted INVEST, in one line, and that it's parked.
4. Paths to `VERDICT.md` and the prototype.

## Rules

- **The count is code.** Never recount, reinterpret or override `tally.py`. A 4-3 GREENLIGHT is a GREENLIGHT, and a close one. Say both.
- **The chair doesn't vote** and doesn't lobby. Dispatches carry no opinion.
- **Isolation in round 1.** No seat sees another's file before the cross-read.
- **Nothing external.** No outreach, no deploys, no sign-ups. The prototype stays local.
- **Never edit `decisions/`, `compass.md` or another OS's state.** If a verdict on a live venture should change a ratified call, write a one-paragraph brief to `os/forge/routed/` and tell Kenneth to take it to `/board`.
- **No fabrication.** An `UNSOURCED` market number stays `UNSOURCED` in the verdict.
