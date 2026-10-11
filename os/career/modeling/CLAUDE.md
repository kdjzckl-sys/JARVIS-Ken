# Modeling lane (career OS)

Financial models get built, audited and stress-tested here. The agent is **gordon**
(`.claude/agents/gordon.md`). Owner: career / OUTCRY. Kenny explains the math and runs the
markets tape; gordon produces the file and proves it ties.

Before touching a model, read `STANDARDS.md` (how a model is built here) and `TRAPS.md`
(where the research usually goes wrong). `PROMPTS.md` has the request templates.

## Layout

- `<slug>/`: one folder per model. `<SLUG>_<Method>_v1.xlsx`, scenario copies `_BULL` / `_BEAR`,
  a blank `_Template` next to a filled `_ANSWER_KEY` when it is a teaching build. Never overwrite
  a base case, an answer key, or a file Kenneth has edited.
- `bin/`: the tools below. Run Python with **`py`**. It is 3.14 with openpyxl and pymupdf. The bare
  `python` on this box is 3.11 and has neither.
- `.cache/`: EDGAR downloads, gitignored.

Existing builds stay where they are (hybrid migration). `os/career/strl-valuation/` is the
reference build: its `Answer Key Notes` tab is where TRAPS.md came from.

## Tools (all Class C: no model call)

| Tool | What it does |
|---|---|
| `py bin/edgar.py TICKER` | SEC XBRL history + LTM. Periods classified by dates, original filing kept, restatements listed. Needs `$env:SEC_USER_AGENT = "First Last you@domain.com"`. `--json FILE` works offline. |
| `py bin/pdf2md.py FILE --find "term"` | Lists the pages that mention a term. Then `--pages 12-14` converts only those, tables included. Local; nothing uploaded. |
| `py bin/audit_xlsx.py FILE` | Mechanical audit: cached errors, failed check rows, external links (ERROR); typed constants in formulas, row-pattern breaks, plugs, unsourced inputs (WARN). Exit 1 on any ERROR; `--strict` adds WARN. |
| `powershell -NoProfile -File bin/recalc.ps1 -Path FILE` | Excel recalc and save, so openpyxl-built formulas carry values. Refuses a file that is open in Excel. |

## Hard rules

1. **Never tune inputs to reach a price or a conclusion.** Run the breakeven, label each input
   defensible / stretch / indefensible, and keep the method that disagrees in the summary with its reason.
2. Every typed input has a source in the Notes column, or is labelled ESTIMATE with the reason.
3. No number goes to Kenneth until the workbook is recalculated, `audit_xlsx.py` shows 0 errors,
   and the headline is recomputed independently from the inputs.
4. Graded coursework: teach, check, quiz. Never build the submission (career hard rule).
5. Auctus client and Alt. Ego financials are Class A. They stay on this box: no third-party
   converters, no Drive/Docs round-trips.
