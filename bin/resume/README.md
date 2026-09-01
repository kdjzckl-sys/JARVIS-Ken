# Resume generator

Four one-page resume variants, generated from one content file. **Edit `content.py` and
regenerate — never hand-edit a `.docx`**, or the four variants fork silently.

```bash
C:/Users/lionelke/AppData/Local/Python/bin/python.exe bin/resume/fit.py
```

`fit.py` is the entry point: it sizes each variant, builds the `.docx`, exports the PDF via
Word COM, and reports the bottom slack. `make_all.py` alone still works but builds every
variant at the `FIT_DEFAULT` fallback size, which is not what any of them should ship at.

Output → `C:\Users\lionelke\Downloads\resume-2026-08\` (four `.docx` plus the matching PDFs,
both written by `fit.py`).

| Variant | Leads with | Use for |
|---|---|---|
| **MASTER** | Everything, chronological | General applications, the file you keep current |
| **MARKETS S&T** | Hall Street Fund, Stillman Exchange, Point72 case | S&T, asset management, equity research |
| **IB M&A** | Acquisition Network (3 bullets, deepest) | Banking, PE/VC ops, corp dev |
| **AI FOUNDER** | Auctus + Alt. Ego under "Founded Companies" | VC fellowships, startups, anything with a builder gate |

## Rules

- **No fabrication** (`areas/career/ROLE-SPEC.md`). Every number traces to a repo file:
  - `areas/auctus/lambo/deals.json` → 942 bmw-lane verified / 203 past `sourced` / 1 won
    (1,009 rows total, but 67 carry the `enterprise:` source prefix and are a
    separate pipeline — do not roll them into the outbound number)
  - `areas/internships/wow-brand/leads.csv` → 1,073 leads, 1,073 outreach packets
  - **These drift.** Re-count them before every regeneration; as of 2026-08-31 the
    shipped resumes said 860/169/960+, which were the 2026-08-27 figures.
  - Acquisition Network 150+/70+ carried verbatim from Kenneth's own prior resume
- **Do not** source WOW bullets from `areas/internships/lambo/log.csv` — that D2D funnel log is
  empty, so any doors/conversations/closes number would be invented.
- Python here is `C:\Users\lionelke\AppData\Local\Python\bin\python.exe`. The bare `python` on
  PATH is the Hermes venv and has no pip. Needs `python-docx` (and `pypdfium2` to preview).

## Type size is fitted, not chosen

Every variant used to be hardcoded to 9.5pt, because MASTER — the densest one — needed 9.5pt
to hold a page. The other three inherited that squeeze and then left 1.2"–1.7" of dead white
at the bottom: small type *and* a half-empty page. `fit.py` scans down from 11pt and takes the
largest size that still holds one page, per variant.

| Variant | Size | Bottom slack |
|---|---|---|
| MASTER | 9.25pt | 0.35" |
| MARKETS S&T | 9.75pt | 0.53" |
| IB M&A | 9.25pt | 0.50" |
| AI FOUNDER | 9.75pt | 0.44" |

Two things the fitter taught us, both worth not re-deriving:

- **Margins between 0.30" and 0.40" are free.** MASTER caps at 9.25pt across that whole range —
  its limit is an indivisible page-break block, not continuous vertical space. So the page takes
  the generous end (0.35" top/bottom, up from 0.2", which ran text to the physical page edge).
- **Slack is a content signal, not a size one, at any fitted size.** IB M&A shipped at 0.92"
  of dead white: capped at 9.25pt by an indivisible page-break block, so the leftover inch was
  unusable rather than available. The fix was another bullet, not a bigger font — it now carries
  the full three-bullet Auctus block (the outbound-engine bullet with the 940+/200+ figures,
  which is the quantified line a banking reader actually credits) and sits at 0.50".
  `fit.py` prints a NOTE above `SLACK_MAX` (0.75"). That check used to *also* require the
  variant be at the 11pt ceiling — which no variant ever reaches — so it never fired on IB M&A
  at all. Slack below the ceiling is exactly the case worth flagging.

Page count comes from Word COM; the fill number comes from *rasterizing the PDF and measuring
where the ink stops*, because a text-level check cannot tell you a page looks half empty.

**Then actually look at it** — rasterize with `pypdfium2` and read the image. Three render
defects have now gotten past text-level checks: a Symbol-font bullet that displayed as a hollow
box, Projects bullets that visually nested under the preceding Leadership entry, and a page
that passed every check while sitting 1.7" short of the bottom margin.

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
