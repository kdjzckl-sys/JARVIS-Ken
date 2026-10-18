# The Operator's Stack: curriculum

There are 8 modules and 22 lessons. Most lessons are 6 to 12 minutes, about 3.5 hours recorded in total. Every lesson ends with a file in the viewer's folder and a number they wrote down.

**Metric key:**
- **T** = hours a week saved
- **C** = dollars a month cut
- **R** = revenue moved (response minutes, follow-ups sent, quotes out)

All baselines are the viewer's own and measured before the build.

## Module 1. Set up once

| # | Lesson | Goal | Build | Metric | Length |
|---|---|---|---|---|---|
| 01 | Three questions before any AI | Pick work by what it moves, not by what's cool | A list of 10 recurring tasks, each tagged T, C or R | none yet (baseline list) | 7 min |
| 02 | Install all three tools | One working CLI, ideally all three | `claude`, `codex` and `gemini`/`agy` each answer "hello" in the course folder | none | 10 min |
| 03 | One folder for your operations | Agents work in a folder, not a chat window | The starter repo cloned, with `data/`, `drafts/`, `reports/` and `prompts/` in place | none | 6 min |

## Module 2. The handbook

| # | Lesson | Goal | Build | Metric | Length |
|---|---|---|---|---|---|
| 04 | Write your day as steps | If you can list it, software can run it | One "Tuesday" written as timed steps | T: minutes per step | 9 min |
| 05 | AGENTS.md: one handbook for three tools | Write the rules once | `AGENTS.md` filled in by having the agent interview you | none | 10 min |
| 06 | Prove each tool read it | Never assume the instructions loaded | Each tool repeats back three rules from the handbook | pass/fail | 6 min |

## Module 3. First workflow: lead triage, drafts only

| # | Lesson | Goal | Build | Metric | Length |
|---|---|---|---|---|---|
| 07 | Pick the first workflow | Frequent, boring, low-risk, measurable | A one-line scorecard for the 10 tasks from 01; the winner chosen | T or R baseline | 7 min |
| 08 | Triage leads into drafts | Sort, prioritize and draft replies, never send | `drafts/leads-YYYY-MM-DD.md` from `data/sample-leads.csv` | R: minutes from export to reviewed drafts | 12 min |
| 09 | Run it again without chatting | One command, same result, any day | `claude -p` / `codex exec` / `gemini -p` running the saved prompt | T: minutes per run, before vs after | 9 min |

## Module 4. Connect your data

| # | Lesson | Goal | Build | Metric | Length |
|---|---|---|---|---|---|
| 10 | Exports before integrations | A CSV beats a fragile connector in week one | Three real exports dropped into `data/private/` (gitignored) | none | 6 min |
| 11 | MCP in plain English | Let the agent use one tool safely | One MCP server added to each tool, read-only | pass/fail | 11 min |
| 12 | Keys stay out of the chat | Handle secrets like a grown-up | `.env` set up, a key loaded from it, rotated after the demo | none (risk) | 8 min |

## Module 5. Revenue workflows

| # | Lesson | Goal | Build | Metric | Length |
|---|---|---|---|---|---|
| 13 | Measure response time | You can't speed up what you don't time | `reports/response-time.md`: median minutes to first touch, by person and hour | R: median minutes | 11 min |
| 14 | Quote follow-ups that get sent | Quiet quotes are lost revenue | Follow-up drafts for every quote silent 3+ days | R: follow-ups out per week | 10 min |
| 15 | From call notes to a quote draft | Same-day quotes | `drafts/quote-<client>.md` from rough notes and the price list | R: hours from call to quote | 10 min |

## Module 6. Weekly numbers

| # | Lesson | Goal | Build | Metric | Length |
|---|---|---|---|---|---|
| 16 | The Friday page | One page, the same five numbers, every week | `reports/week-YYYY-WW.md` from exports, with each number traced to its row | T: minutes to assemble | 10 min |
| 17 | Spend audit | Find the money leaving quietly | A subscription and vendor table with idle and duplicate rows flagged | C: dollars a month flagged | 10 min |

## Module 7. Ship one small internal tool

| # | Lesson | Goal | Build | Metric | Length |
|---|---|---|---|---|---|
| 18 | Build or buy | Replace a tool only when it's a thin form over a spreadsheet | A build-vs-buy verdict on 3 subscriptions | C | 8 min |
| 19 | A one-page internal tool | A local page your team actually opens | `tools/board.html`: a pipeline or job board over your CSV, runs offline | T | 12 min |

## Module 8. Guardrails and running it for real

| # | Lesson | Goal | Build | Metric | Length |
|---|---|---|---|---|---|
| 20 | Drafts, not sends | The human presses send | A send checklist plus the handbook rule that blocks auto-send | none (risk) | 7 min |
| 21 | Check the numbers it gives you | Models invent figures under pressure | A verify step: every number traced to a file and row, or deleted | errors caught | 9 min |
| 22 | Cost per run, and what's next | Keep it cheap and keep it running | Cost of one run measured; a weekly schedule written down | dollars per run | 9 min |
