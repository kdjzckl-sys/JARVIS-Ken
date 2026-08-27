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
