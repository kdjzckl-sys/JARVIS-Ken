# Resume generator

Seven one-page resume variants, generated from one content file. **Edit `content.py` and
regenerate — never hand-edit a `.docx`**, or the seven variants fork silently.

```bash
C:/Users/lionelke/AppData/Local/Python/bin/python.exe bin/resume/bullet_check.py   # gate, no Word
C:/Users/lionelke/AppData/Local/Python/bin/python.exe bin/resume/fit.py            # fit + build + PDF
```

**One page only:** `py -3 bin/resume/fit_one.py <name>` fits, builds and exports a single page,
either a standing variant or a tailored one-off in `make_all.TAILORED` (first one: `buyside_pe`,
2026-10-29, BUYSIDE-SELLSIDE re-ordered for a small PE/VC/SMB-advisory seat; same approved text).
It opens Word for one page instead of seven, so use it when memory is tight.

`bullet_check.py` enforces the two-bullet minimum (below). It builds every variant in
memory — no Word, no COM, no PDF — so it costs nothing and should run before the fitter;
`--sets` also gates every bullet list in `content.py`, which is what you want when adding
a new key rather than a new page.

`fit.py` is the entry point: it sizes each variant, builds the `.docx`, exports the PDF via
Word COM, and reports the bottom slack. `make_all.py` alone still works but builds every
variant at the `FIT_DEFAULT` fallback size, which is not what any of them should ship at.

Output → `C:\Users\lionelke\Downloads\resume-2026-08\` (seven `.docx` plus the matching PDFs,
both written by `fit.py`).

| Variant | Leads with | Use for |
|---|---|---|
| **MASTER** | Everything, chronological (High Finance Club came off 2026-09-21 — see the two-bullet note) | General applications, the file you keep current |
| **S&T** | Professional Experience (Acquisition Network, Auctus, Alt. Ego), then "Extracurricular Activities & Projects": Hall Street Fund (Merck thesis, sector views), High Finance Club, the FOMC engine, Trading Floor, Point72 | Sales & trading, markets, the Fed banks, quant / prop insight programs |
| **IB** | Acquisition Network's deal seat, then Auctus in full; ExxonMobil/Pioneer runs full under Extracurriculars | Investment banking, M&A, advisory, financial due diligence |
| **BUYSIDE-SELLSIDE** | "Investment Experience": the Merck thesis, then Li Auto, then ExxonMobil/Pioneer and Stillman | Hedge funds **and** asset management / equity research |
| **FINANCE** | Standard banking-format sections, Acquisition Network first | The general finance page: corp-dev, pe-vc, finance-titled fit-other |
| **SALES** | Primerica activity, WOW Brand outbound, Auctus sold as a business, Acquisition Network as origination | SDR / BD / AE-track roles, general sales |
| **AI FOUNDER** | Auctus + Alt. Ego under "Founded Companies" (Accounts Payable and Point72 came off 2026-09-21) | VC fellowships, startups, anything with a builder gate |

### 2026-09-21 — two bullets minimum, on every entry, on every page

Kenneth: *"make sure everything I did has 2 bullet points minimum: this goes for all my
resumes not just S&T."* Enforced by `bullet_check.py`, which fails the build on a
one-bullet entry.

**Before:** 34 entry instances across the seven pages rendered with a single bullet, from
13 one-bullet lists in `content.py` plus the one-line `PROJ` project stub. **After:** zero.

**How the bullets were written matters more than the count.** Every one of the 14 rewritten
lists is an already-approved sentence *split at its own hinge* — the semicolon or em-dash that
was already joining two claims. No new claim, no new number, nothing sourced from outside
`content.py`. A `short` list was never shorter *content*, it was the `full` list's two bullets
jammed into one sentence to save a wrapped line, so splitting them back apart is a reversal,
not an addition. Two lists needed slightly more care and are commented in place: `HSF_B["short"]`
took `full[1]` verbatim (the Merck evidence), and `STILLMAN_B` — the thinnest entry on any
page — was split into exactly its two stated facts with an explicit note *not* to pad it with a
publication description, a readership, or an article count, none of which are sourced anywhere.

**`PROJ` is deleted.** The one-line lead-bullet project stub is one line per project by
construction, so it cannot satisfy the rule. Every variant now uses the full `P72` / `CROWE`
entry shape. This also permanently kills the two-shapes drift risk `content.py` used to warn
about, since there is only one shape left. `bullet_check.py` flags any attempt to reintroduce it.

**THE RULE COSTS ENTRIES, NOT BULLETS — that is the thing to understand.** Adding a bullet to
a page that is already at the 8.75pt floor does not shrink type, it overflows the page, and the
only currency left is a whole entry. It charged two pages immediately:

| Page | Before | After | What it cost |
|---|---|---|---|
| MASTER | 9.25pt / 0.44" | **8.75pt / 0.44"** | High Finance Club |
| FINANCE | 9.25pt / 0.47" | 9.00pt / 0.40" | — |
| S&T | 9.75pt / 0.54" | 9.75pt / 0.40" | — |
| IB | 9.75pt / 0.36" | 9.25pt / 0.47" | — |
| BUYSIDE-SELLSIDE | 9.25pt / 0.46" | 9.00pt / 0.38" | — |
| SALES | 9.25pt / 0.36" | **8.75pt / 0.50"** | — |
| AI FOUNDER | 8.75pt / 0.40" | 8.75pt / 0.54" | Accounts Payable **and** Point72 |

MASTER's cut, measured through Word: as-is overflows; drop Projects → 9.25pt but 0.75" (right
on the thin line) and it costs Point72 *and* Crowe; drop CYC → 8.75pt / 0.44"; drop High Finance
Club → 8.75pt / 0.44"; drop both → 9.25pt / 0.49". CYC and HFC **measure identically**, so the
choice was on the merits: HFC still ships on four other pages, CYC would have been down to SALES
alone. Taking the two-entry cut for two size steps was rejected on the standing precedent that
MASTER's job is completeness, so it is back at the floor.

AI FOUNDER took the worst of it — four one-bullet entries plus both `PROJ` stubs meant six new
bullets at once, and it needed **two** cuts. Every pair measured identically (8.75pt / 0.54"),
so again the fitter was silent and the merits decided: Accounts Payable is the least
builder-shaped line on a page read behind a builder gate, and a Li Auto equity pitch is
investment work, not building. Crowe stayed — a business model, a go-to-market and a budget is
founder-shaped. Trimming the 4-bullet Auctus `tech` list instead was measured and does **not**
work: `auctus full` overflows with or without a second cut. The tech list *is* the page.

`founder()` gained a `drop` tuple today; it had no cut lever before, which is why the first
measurement round could only find one combination that fit.

Verified on the rendered PDFs, not the source: all seven are one page, and the bullet count in
each PDF's text layer matches exactly what the builder emitted (21/21/18/20/21/19/19). All seven
pass `ats_check.py` hard checks.

### 2026-09-21 — S&T restructured to the standard two-section shape

Kenneth's call, direct instruction, not a fit trade: the S&T page now runs **Professional
Experience** then **Extracurricular Activities & Projects**, and **Stillman Exchange is off it**.

The old layout led with one "Markets & Investment Experience" heading over Hall Street Fund,
Stillman, the FOMC engine, Trading Floor, Point72 and High Finance Club — none of which are
employers. That grouping existed for a reason and the reason was not wrong: on a page read by a
trading desk, the fund research *is* the pitch, and leading with it put the Merck thesis in the
top third. **That is what the restructure costs.** The research now sits under the second
heading, below the employer block. Hall Street Fund still leads its own section, so it is the
first thing under that heading rather than buried inside it. There is deliberately no Leadership
section — the Co-VP seat ships inside the HSF title line, and a third heading over one entry is a
stub.

Stillman Exchange came off on instruction. Worth naming the cost, because the page's own
docstring had argued the opposite: weekly published equity and macro research on rate decisions,
earnings, and policy was the closest thing on the page to the actual job. It still ships on
FINANCE and BUYSIDE-SELLSIDE.

The fitter priced the freed block at **two size steps**: S&T went 9.25pt / 0.46" → **9.75pt /
0.54"**, still inside the 0.35–0.75" full-page band. The size tables in the `markets()` docstring
predate the cut — read them as a floor, not a ceiling. No other variant moved.

### The 2026-09-18 split — and why it is not a reversal of 2026-09-01

MARKETS S&T and IB M&A were merged into FINANCE on 2026-09-01 on the argument that the
buy-side/sell-side split sits below the level a sophomore gets read at, and that two forks
meant every content change had to land twice. The second half of that is still true and is
why `content.py` remains the single source; the first half was a guess, and `learn.py` now
measures it. Across the 110 roles on the career board:

| niche | roles | what it is |
|---|---|---|
| quant | 18 | Optiver, SIG, Flow, Jane Street, HRT, Tower, Virtu, Five Rings |
| st | 17 | Citi Markets S&T, Evercore Equities, three Fed banks, GS, JPM, MS, DB |
| am | 10 | T. Rowe, PGIM, Churchill, Houlihan portfolio valuation, Tulane IMO |
| ib | 9 | Evercore M&A, PwC Deals, Santander CIB, Truist, Stifel, Nomura |
| hf | 7 | Point72, Verition, Bridgewater, Garda, Two Sigma, Citadel |

FINANCE was attached to 44 of those 61. One page cannot lead with a trading floor, a deal
process and a stock pitch at once — it carries their intersection.

**No hedge-fund page**, because the term data says a separate one would differ from BUYSIDE-SELLSIDE
only in words Kenneth cannot honestly write: the hedge-fund postings' distinctive vocabulary
is `credit`, `rates`, `capital`, `partners`; asset management's is `equity`, `portfolio`,
`asset`, `fund`, `healthcare`. He has equity evidence and zero credit or rates evidence.
It becomes two pages the day there is credit or rates work behind it.

**No quant page**, despite quant being the largest niche — but the first version of this
paragraph got the reason wrong and the correction is the more useful half. It said every
quant miss was an EVIDENCE gap and therefore the work did not exist. Kenneth pointed at the
FOMC engine, which did exist, had been extracted to its own repo *that same day for
recruiting*, and had simply never been written into `content.py`. It is now on S&T, BUYSIDE-SELLSIDE
and AI FOUNDER.

What is still true is narrower and worth stating precisely: **the quant niche screens on the
degree, not on the page.** Its distinctive posting vocabulary is `mathematics`, `degree`,
`major`, `related`, `master`, `track` — coursework language a project cannot answer. There
is still no probability or stochastic-calculus record and no competition result. So the
project does not get him past a quant *screen*; it is the strongest thing he owns for the
*conversation*, which is what `os/career`'s north star actually measures. Those roles route
to S&T, and 12 of the 18 are insight programs that read a profile rather than a page.

**The Trading Floor simulator went on S&T the same day, found the same way, and that is
the part worth remembering.** `learn.py` reported `trading` as an EVIDENCE gap on the st
and quant niches — the word appeared **zero times** anywhere in `content.py`, on a page
whose entire audience is a trading floor. The work existed: a two-sided limit order book
at `Downloads/trading-floor`, shipped 2026-09-05, 17 commits, calibrated against 1.2
million messages of real NASDAQ data, 59/60 stylized-fact checks in its own generated
report. Twice in one day, on the same page, the EVIDENCE channel meant *not yet written
down* rather than *does not exist*. **That is now its default reading.** It cost one size
step (9.75 → 9.25pt) and the High Finance Club mentee bullet, and it moved `trading` out of
EVIDENCE into PACKAGING, which is what a correct finding looks like after it is answered.

**`portfolio` and `asset` went on BUYSIDE-SELLSIDE on 2026-09-18 at Kenneth's call, and they cost
nothing.** The two words that NAME the asset-management audience appeared in no shipped
bullet on any variant — they survived only in `content.py` comments after "Portfolio
Manager" came off the Hall Street Fund title line on 09-01. The rule they went on under:
**a keyword goes on the page only where it is the accurate word for work already claimed.**
HSF is a student-managed investment *fund* and a 200-share Merck allocation is a position
in its portfolio, so naming the portfolio adds no claim. `asset` went on a buy-side-only
technical line as "equity and rates asset classes" — two, counted honestly, equity from
HSF/Stillman/Li Auto and rates from the FOMC engine. Not claimed: portfolio management,
position sizing, portfolio construction, multi-asset. The line is its own constant
(`SKILLS_BUYSIDE`) because editing the shared `SKILLS_TECHNICAL` costs a size step on four
variants and overflows FINANCE. BUYSIDE-SELLSIDE held 9.25pt / 0.46" — zero size cost — and its
read-order score on its own niche went **37 → 46**, against FINANCE's 25.

**A hyphenated compound answered nothing, and that was a false EVIDENCE finding.** The
tokenizer keeps `healthcare-sector` whole, so the asset-management niche asking for
`healthcare` read it as "nowhere in content.py" — while the HSF bullet had said
"healthcare-sector equity research" since August. `_expand()` now also indexes the parts,
**resume-side only**: expanding the posting side too would turn `four-year` into `four` and
`year`, manufacturing matches for the eligibility boilerplate described above. Parts under
three characters are dropped so `pre-LOI` yields `loi`, not `pre`. This is the one leak in
this layer that had a structural fix rather than a lexicon.

**The no-hedge-fund-page argument is now half stale.** It reads "he has equity evidence and
zero credit or rates evidence" — written the same day the FOMC reaction-function engine went
on the pages. The rates half is no longer true; `rates` moved out of the hf EVIDENCE list the
moment the buy-side skills line shipped. **Credit is still genuinely absent**, so one page
still holds, but re-read the reason before the next split rather than quoting it.

**The niche classifier must not read an employer name as a desk.** `federal reserve` sat in
the broad `st` phrase list and classified the Richmond Fed's generalist Business internship
— supervision, research and operations, by the role file's own reading — as sales & trading,
which is the board's only standing `cv_route` REVIEW. It bought nothing: NY Fed Markets
Group matches `markets group` on its own, and the other two Fed roles fall back to the lane
hunter set. Removed 2026-09-18; the board is now 42 OK / 0 REVIEW / 0 MISSING. The Fed has
twelve reserve banks and most have no trading floor — a name is a desk signal only when the
employer has one desk.

**Two of the five per-niche verdicts rest on term sets a resume cannot answer, and that is a
stated limit, not a bug to keep chasing.** On `am` and `quant` the distinctive terms are work
words (`portfolio`, `asset`, `healthcare`; `quantitative`, `programming`, `mathematical`) and
the verdicts are readable. On `st`, `ib` and `hf` roughly four of every fourteen terms are
answerable — the rest are eligibility, scheduling and portal furniture (`november`, `est`,
`four-year`, `virtual`, `auth`, `gated`, `linkedin`), which is why SALES "wins" the S&T niche.
**A fourth purification pass will not fix it, and this was measured rather than assumed:** in
the employer-voice corpus `verbatim` appears across 4 employers, `retrieved` 3, `link` 5,
`undergraduate` 29, `september` 12 — while genuine finance terms `rates` and `asset` appear
across 1 and 2. There is no frequency threshold that separates them, because eligibility
language is the most common thing in a posting and hunter's audit vocabulary rides inside
quoted spans. The separator would have to be *can a bullet answer this*, which is a lexicon,
and the README above already records two hand-filters that over-reached. Read `st`, `ib` and
`hf` verdicts as unscored.

The 2026-09-01 superseded files stay in `resume-2026-08/archive/`; they are NOT the new S&T
and IB pages and must never be attached.

## The learning layer — `learn.py`

```
python bin/resume/learn.py              # niche census + coverage + gaps
python bin/resume/learn.py --niche am   # one audience, term by term
python bin/resume/learn.py --json
```

Class C: no model, no keys, no network. It reads every role file on the career board,
computes a NICHE per role from employer + title, and reports which audiences exist, which
page covers each, and what the best page still misses. It is the reason the variant set is
what it is, and it is what to re-run after any content change.

`ats_check.py` answers "does this PDF cover this one posting," which is a per-application
question asked *after* the variant is chosen. This answers the level above it: how many
distinct audiences the board actually contains, and whether a page exists for each.

Three things it is careful about, each learned by getting it wrong first:

- **A role file is not a posting.** Everything from `## Packet` down quotes Kenneth's own
  bullets back at him, so scoring the resume against it measures the resume against itself.
  Frontmatter machinery is worse: it made `source urls`, `date confidence` and `https` the
  top "shared terms" in all five niches, identically.
- **Lift against the whole board, not against the next niche.** Pairwise margins sent S&T to
  zero distinctive terms, because `trading` and `markets` also appear in hedge-fund and quant
  postings. Background subtraction keeps a term two related niches share and both need.
- **Two scores, and only one can see a split.** BAG is order-blind coverage; since every
  variant draws from the same `content.py`, it rates all seven pages nearly equal and reports
  that a split changed nothing. TOP discounts each term by how far down the page it sits,
  which is the thing a split actually moves. Judge a variant on TOP.

A miss is sorted into **PACKAGING** (the claim is in `content.py`, just not on that page —
free to fix in `make_all.py`) or **EVIDENCE** (it is nowhere in `content.py`, so adding it
would be fabrication under `areas/career/ROLE-SPEC.md`). That line is the whole point: one is
a composition call, the other is real work Kenneth has to go do.

**EVIDENCE means "not in `content.py`", not "not in the world"** — and that distinction has
already cost once. On 2026-09-18 the layer reported every quant miss as an EVIDENCE gap and
the conclusion drawn was that the work did not exist. It did: the FOMC reaction-function
engine, extracted to its own repo the same day *for recruiting*. It had just never been
written onto a page. **Treat an EVIDENCE gap as a question for Kenneth before it is a
verdict.**

Routing is applied by `bin/career/cv_route.py`, which imports the niche function rather than
copying it — one router, one classifier. Its `prose` verb catches packet text still naming
the old PDF.

## Rules

- **No fabrication** (`areas/career/ROLE-SPEC.md`). Every number traces to a repo file:
  - `areas/auctus/lambo/deals.json` → 972 bmw-lane verified / 214 past `sourced`
    (1,039 rows total, but 67 carry the `enterprise:` source prefix and are a
    separate pipeline — do not roll them into the outbound number). Counted 2026-09-02;
    the page shows floors: 970+ / 210+.
  - `areas/internships/wow-brand/leads.csv` → 1,109 leads, 1,109 outreach packets (page: 1,100+)
  - **These drift.** Re-count them before every regeneration; as of 2026-08-31 the
    shipped resumes said 860/169/960+, which were the 2026-08-27 figures, and on
    2026-09-02 they said 940+/200+/1,070+ against 972/214/1,109.
  - **Single-record claims get a per-record assertion.** A claim that rests on one record (a won deal, a title, a named allocation) is asserted against that record before every regeneration — aggregate recounts don't catch one row flipping state, which is exactly how the Stanton line below went stale.
  - **No client has ever been signed.** Stanton Company REALTORS flipped `won` → `lost` on
    2026-09-01 and Kenneth confirmed on 09-02: "I didn't sign my first client yet." The
    "closed the first paying client" line is off every variant. What replaced it is the
    shipped-software portfolio — **8 systems** with a deployed surface or real commit
    history (Alt. Ego, PropSignal, Wall Street OS, the Auctus client portal, Rev Engine, the WOW
    cockpit, JARVIS, the Auctus site; keel and the un-committed OpalEnergy folder do not count).
    "Hybrid keyword and embedding retrieval" is claimed once, on AI FOUNDER, because it exists
    in exactly one place (`jarvis-voice/jarvis_voice/hybrid_retriever.py`); never write "vector
    database." Industries named on the page are the ones with software or research behind
    them; "electric" was in Kenneth's list and stays off. Discovery calls are named, never
    counted (three deals reached proposal or meeting). SALES says "carried self-sourced leads
    through to proposal" — that is the true ceiling of the funnel today.
  - **Python is on the skills lines** (2026-09-02): 140 commits touching `.py` authored by
    Kenneth in this repo — the evidence gate, the intent layer, this generator. Traces to
    `git log --author=Kenneth -- '*.py'`, so it is a repo fact, not a keyword chase.
  - Acquisition Network 300+ screened / 100+ to pre-LOI — stated by Kenneth 2026-09-02 (replacing
    the 150+/70+ carried from his prior resume; same provenance, his statement)
- **The no-activity rule is about the SOURCE, not the word.** For WOW and Auctus, SALES may
  claim pipeline built and a client closed but never activity: `areas/internships/lambo/log.csv`
  (the D2D funnel) is empty and the speed-dial console has one logged call in its life, so dials,
  doors, meetings booked, and conversion rates are not facts that exist **for those seats**.
  Primerica's 10–15 appointments and 100+ outbound contacts per week are a different class of
  fact — stated by Kenneth 2026-09-01, the same provenance as the Acquisition Network 150+/70+
  figures — so they ship, and they are the only real activity evidence on the page. The Sales
  skills line still names process, not volume, and no CRM vendor — the pipeline system is
  self-built, so "Salesforce" or "HubSpot" would both be untrue.
- **Primerica's title is load-bearing, not modest.** He is *pre-licensed* — studying for the
  state life insurance license, not holding it. "Financial Advisor"/"Financial Analyst" is not
  Primerica's term for a pre-licensed rep, and using it is a misrepresentation with a regulator
  attached rather than a resume stretch. Do not upgrade it until the license is issued.
  Recruits (2–3) are omitted **on purpose**: override income on recruits' production is the exact
  feature that makes a recruiter read the firm as MLM-adjacent, and the appointment and outbound
  numbers are the strong, non-loaded half of the same work.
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
| MASTER | 9.25pt | 0.44" |
| FINANCE | 9.25pt | 0.47" |
| SALES | 9.25pt | 0.36" |
| AI FOUNDER | 9.75pt | 0.44" |

**Bullet count is not the unit — wrapped lines are.** Adding the Hall Street Fund officer bullet
(2026-09-01) kept every variant's bullet *count* flat, and still cost MASTER and FINANCE a step
each, because the officer line wraps to three lines where the line it replaced wrapped to two.
There are two officer lines in `content.py` for exactly this reason; MASTER runs the shorter one.

Two entries came off in that pass, both forced rather than chosen:

- **Stillman Exchange, off MASTER.** With the officer bullet in, MASTER holds Stillman *or* that
  bullet and never both — measured three ways (long officer line, short officer line, two-bullet
  HSF), all overflow. Dropping it alone left 0.72" of white at the floor, so the space went back
  into HSF's third bullet. Stillman still ships on FINANCE, where markets writing is what reads.
- **The whole Leadership section (Consult Your Community), off FINANCE.** With the officer bullet
  in, FINANCE sat at 8.75pt *and* 0.75" of white — the pushed-block signature. Cutting that one
  block took it to **9.75pt**, four steps, the largest single move the fitter has ever produced
  here. FINANCE's leadership signal is now carried by the Co-VP title inside the finance block,
  which is a stronger placement than a separate section anyway.

Adding Primerica (2026-09-01) cost MASTER two steps (9.25 → 8.75, the floor) and SALES two
(9.75 → 9.25), and made FINANCE overflow the page outright at the floor. **MASTER now has no
headroom** — it holds one page and fills it, but the next entry added there forces a real cut.
The two measured for that day: dropping Stillman Exchange from Leadership buys 9.00pt, dropping
the Projects block buys 9.25pt. Both were rejected because MASTER's job is being the complete
page. FINANCE got back to 9.00pt by dropping WOW Brand — one entry, no heading, two size steps.


**High Finance Club (2026-09-02)** — M&A Analyst, Oil & Gas + mentorship-program mentee; the
ExxonMobil / Pioneer analysis ($59.5B all-stock, $64.5B enterprise value — the public record's
figures, not the recollected "65B"). Ships on MASTER (one line) and FINANCE (one line). MASTER
was at the floor and overflowed with it; measured through Word, dropping CYC held 8.75pt at the
same 0.58" slack, dropping Projects bought 9.00pt, both bought 9.75pt. **CYC came off MASTER** —
one generic bullet, still on SALES and AI FOUNDER — because Projects carries Point72. FINANCE
took the one-line version: two bullets cost a step (9.00pt) for no new fact. Dated Sep 2025 – Present
(Kenneth, 2026-09-02).

**CYC is the Auctus origin story, not a club line (2026-09-02, Kenneth):** "Put CYC as experience
that caused me to start Auctus, keep Projects." On MASTER it now sits under Professional Experience
after Alt. Ego, and its bullet ends "the consulting work that led directly to founding Auctus"
(that bullet ships on SALES and AI FOUNDER too, still under Leadership there). Getting it back onto
MASTER with HFC in and Projects kept needed three lines out; every one- or two-trim combination
overflowed at the floor. The fit is CYC one line + Unity one line (still names Founding Father) +
HSF two bullets — 8.75pt, 0.40". The measured alternative, folding the origin into the Auctus
founding bullet with no CYC entry, fit at 8.75pt / 0.58" with nothing else trimmed; rejected
because Kenneth asked for CYC *as an experience entry*, and a clause is not an entry.

**Primerica is off MASTER (2026-09-02, Kenneth), still on FINANCE and SALES.** The freed block was
measured three ways: approved content as-is → 9.25pt / 0.44"; restore HSF's third bullet → 9.00pt;
restore Unity's second bullet too → back to the 8.75pt floor with 0.72" of white. The room went to
type size. MASTER now has exactly one block of headroom.

Four things the fitter taught us, all worth not re-deriving:

- **Margins between 0.30" and 0.40" are free.** MASTER caps at 9.25pt across that whole range —
  its limit is an indivisible page-break block, not continuous vertical space. So the page takes
  the generous end (0.35" top/bottom, up from 0.2", which ran text to the physical page edge).
- **Slack is a content signal, not a size one, at any fitted size.** IB M&A (now folded into
  FINANCE) once shipped at 0.92" of dead white: capped at 9.25pt by an indivisible page-break
  block, so the leftover inch was unusable rather than available. `fit.py` prints a NOTE above
  `SLACK_MAX` (0.75"). That check used to *also* require the variant be at the 11pt ceiling —
  which no variant ever reaches — so it never fired at all. Slack below the ceiling is exactly
  the case worth flagging.
- **Cut blocks, not bullets.** Fitting FINANCE proved this twice. It first landed at 8.75pt (the
  floor) *and* 0.72" of white — the over-stuffed signature, where an indivisible block is being
  pushed to page 2. Removing a bullet changed the fitted size by exactly nothing. Removing the
  Projects section — one heading plus one entry — moved it 8.75pt to 9.25pt in one step. Space
  here is quantized by block, so trimming a line to buy room is usually wasted effort.
- **Then put the freed space back.** That cut opened 0.76" of new white, which went back into the
  AP and Auctus blocks; FINANCE ships at 9.00pt with the page properly filled. A trade of 0.25pt
  for two more bullets of evidence is worth taking — the size difference is invisible and the
  white space is not.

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
