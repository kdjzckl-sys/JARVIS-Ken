# Resume generator

Four one-page resume variants, generated from one content file. **Edit `content.py` and
regenerate — never hand-edit a `.docx`**, or the four variants fork silently.

```bash
C:/Users/lionelke/AppData/Local/Python/bin/python.exe bin/resume/make_all.py
```

Output → `C:\Users\lionelke\Downloads\resume-2026-08\` (four `.docx`; PDFs are a separate
Word-COM export step, below).

| Variant | Leads with | Use for |
|---|---|---|
| **MASTER** | Everything, chronological | General applications, the file you keep current |
| **MARKETS S&T** | Hall Street Fund, Stillman Exchange, Point72 case | S&T, asset management, equity research |
| **IB M&A** | Acquisition Network (3 bullets, deepest) | Banking, PE/VC ops, corp dev |
| **AI FOUNDER** | Auctus + Alt. Ego under "Founded Companies" | VC fellowships, startups, anything with a builder gate |

## Rules

- **No fabrication** (`areas/career/ROLE-SPEC.md`). Every number traces to a repo file:
  - `areas/auctus/lambo/deals.json` → 860 sourced / 169 contacted / 1 won
  - `areas/internships/wow-brand/` → 964 leads, 963 outreach packets
  - Acquisition Network 150+/70+ carried verbatim from Kenneth's own prior resume
- **Do not** source WOW bullets from `areas/internships/lambo/log.csv` — that D2D funnel log is
  empty, so any doors/conversations/closes number would be invented.
- Python here is `C:\Users\lionelke\AppData\Local\Python\bin\python.exe`. The bare `python` on
  PATH is the Hermes venv and has no pip. Needs `python-docx` (and `pypdfium2` to preview).

## Verify before shipping

Page count and PDF export, via Word COM:

```powershell
$w = New-Object -ComObject Word.Application; $w.Visible = $false
foreach ($f in Get-ChildItem "C:\Users\lionelke\Downloads\resume-2026-08\*.docx") {
  $d = $w.Documents.Open($f.FullName, $false, $true)
  Write-Output ("{0} | pages={1}" -f $f.Name, $d.ComputeStatistics(2))
  $d.SaveAs([ref]($f.FullName -replace '\.docx$','.pdf'), [ref]17); $d.Close(0)
}
$w.Quit()
```

**Then actually look at it** — rasterize with `pypdfium2` and read the image. Two render defects
got past text-level checks: a Symbol-font bullet that displayed as a hollow box, and Projects
bullets that visually nested under the preceding Leadership entry as if they were its work.

## ATS text-layer check — `ats_check.py`

Page count and a rasterized eyeball tell you the PDF *renders*. They tell you nothing about
what a parser reads back out of it, which is what an applicant-tracking system actually sees.

```bash
C:/Users/lionelke/AppData/Local/Python/bin/python.exe bin/resume/ats_check.py \
  --cv "C:/Users/lionelke/Downloads/resume-2026-08/Lionel, Kenneth Resume - MASTER.pdf" \
  --posting path/to/posting.txt          # optional; enables keyword + cut-order output
  --json                                 # machine-readable
```

**Hard checks (exit 1 on failure — this is a gate):** a real text layer exists, and the name,
email, phone and LinkedIn all survive extraction. It also compares the extracted email and
LinkedIn against `content.py`, which catches a shipped PDF that has drifted from the generator.

**Soft checks:** contact block reads first, name is the first extracted line, and section
headers survive as an intact ordered structure. Headers are *detected* (standalone all-caps
lines), never matched against a hardcoded list — two earlier versions of this check were wrong
because they weren't. Substring matching read "Business and Service Leadership Scholarship" as
the LEADERSHIP section, and a fixed expected order flagged Leadership-before-Projects as a
defect when that is just how the resume is laid out.

**Keyword coverage** scores the top-N salient terms of the posting against the CV, with a light
plural fold so "founder" in the CV covers "founders" in the posting (without the fold, coverage
under-reported by ~13 points). It is a **report, not an instruction** — a missing term is a
fact about the posting, and adding one Kenneth hasn't earned is fabrication under
`areas/career/ROLE-SPEC.md`. Company-name bigrams ("dorm room", "room fund") always read as
missing; ignore them.

**Cut order** ranks content lines by posting relevance, lowest first. When a tailored version
overflows one page, cut from the top of that list rather than by position.

`--posting` must be the **actual posting text**, not a `areas/career/roles/*.md` file — feeding
it a role file scores hunter's own prose and returns nonsense.

Wired into hunter: `.claude/agents/hunter.md` runs this as a gate in `[packet mode]`
(draft → ATS gate → reviewer pass → revise once → queue).
