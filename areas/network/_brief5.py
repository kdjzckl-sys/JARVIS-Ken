import io

P = 'C:/Users/lionelke/Downloads/JARVIS/JARVIS/wiki/raw/agents/extro/2026-09-18-the-warm-doors-were-never-counted-as-doors.md'
t = io.open(P, encoding='utf-8').read()

t = t.replace('people_count: 9', 'people_count: 10', 1)

old = """| Net-new people sourced | *see §5* |
| `md` added | *see §5* |
| Sent | **0** |"""
new = """| Net-new people sourced | **4** — `analyst` 2 · `vp` 1 · `associate` 1 |
| `md` added | **0** — cap unspent, third consecutive pass |
| Junior-band share of what was sourced | **100%**, against a 50% floor |
| Sent | **0** |"""
assert old in t
t = t.replace(old, new, 1)

old5 = """## 5. Sourcing — net-new people

*Populated below from this pass's sourcing runs.*"""

new5 = """## 5. Sourcing — 4 entered, all junior, zero MDs

**Tier split of what was sourced: `analyst` 2 · `vp` 1 · `associate` 1 · `md` 0.** 100% in the
junior-or-VP band against a 50% floor. **The one-`md`-per-pass cap went unspent for a third
consecutive pass.** Lane `md` share **47.4% → 46.2%**, purely from denominator growth — no file was
re-tiered to move the number.

Every title below was **read verbatim off a fetched page, and the parent re-fetched all three Lazard
bios independently before entry.** All three matched the subagent's report exactly, field for field.

| file | tier | firm | title, as read | source class |
|---|---|---|---|---|
| `jack-ortner.md` | `analyst` | Lazard Asset Management | "Portfolio Analyst" | **firm-owned bio** |
| `sean-maguire.md` | `vp` | Lazard Asset Management | "Vice President and Portfolio Analyst" | **firm-owned bio** |
| `michael-porcaro.md` | `associate` | Lazard Asset Management | "Portfolio Analyst" | **firm-owned bio** |
| `julia-grugan.md` | `analyst` | Santander US Capital Markets, 437 Madison | "CMBS Trading Analyst" | ⚠ **aggregator** |

**All four entered `blocked_by`.** None has a retrievable channel; none got a draft. **That is the
correct outcome, not a shortfall** — 48 contacts are already overdue, unblocked and drafted.

### The strongest name, and why it is dated last

**`jack-ortner.md`** is the best cold open sourced this pass: before Lazard he was a **Global Markets
Analyst at BMO Capital Markets in equity derivatives and cross-asset solutions** — *Anthony Rizzo's
exact subject matter, from the junior side* — with a **BS in Mathematics and Computer Science from
Tufts**, four years out.

**`julia-grugan.md`** is arguably better still on paper: a **first-year CMBS trading analyst at 437
Madison Avenue**, ex-J.P. Morgan after four months, SIE passed 6/2024, four more exams inside 2025 —
**eighteen months ahead of Kenneth, not eighteen years**, in the building where he already has three
warm contacts.

**She is dated LAST, 2026-11-20, and the reason is the whole point of §2:**

> **A ninth note into one building is not a sourcing win, it is a pattern.** Three of 437 Madison's
> eight doors are warm and dormant 161–255 days. **If any replies, the right move is to ask that
> person to introduce Kenneth to the junior desk — not to cold-open her separately.** A warm intro to
> a first-year analyst from an MD in her own building beats any cold note this CRM can write, and
> sending the cold note first destroys that option. **Revisit 2026-10-19 with the Kramer condition.**

### ⚠ Grugan's title is reported, not read — and the file is blocked on it

`"CMBS Trading Analyst"` comes from **theorg.com, a third-party aggregator**, not a Santander page.
The dates cross-validate against FINRA **to the day** (theorg "since June 2025" / BrokerCheck
registered **2025-06-30**) — **and that corroborates the wrong thing.** Two sources agreeing on *when
she joined* says nothing about her rank, because **FINRA has no title field at all.**

**This is exactly the handling `molly-kramer.md` carried for months** — "reported, not read" — until
an EDGAR signature block printed her title first-party. Same standard, same block.

**She enters anyway because the tier survives the weak field:** nineteen months of industry tenure
puts her in `analyst` on the FINRA record alone. What does *not* survive is naming her desk —
**until the title is read first-party, no message may say "CMBS" or "securitized products" to her.**

*(One subagent refused theorg outright as broker data; another used it with cross-validation. The
inconsistency is resolved here in favour of the CRM's own precedent: an aggregator title is admitted
as **reported**, labelled as such, and blocked until a filed or firm-owned surface confirms it.)*

### The closest miss, and it does not enter

**Micaela Emily Aaronson** (CRD 6345841) — Santander 437 Madison since 2017-08-01 through the Amherst
Pierpont merger, ex-Citi, and **a BofA Merrill Global Markets Summer Analyst in 2014**, meaning she
has personally run the exact path Kenneth is recruiting for. Her published seat reads **"Structured
Products Sales" — with no rank word.**

A VP-band read was *derived* from eleven years' tenure plus the absence of a Series 24. **The
subagent flagged that derivation as its own inference rather than a read title, and that is a gate
failure on field 3.** `README`: *a title that doesn't map cleanly to a tier means the title isn't
verified enough to enter.* **She does not enter.** Recorded in `chris-bracco.md` with eight other
near-misses so no later pass re-derives them as finds.

### Sourcing down a desk: one success, two structural impossibilities

- **Lazard AM — worked.** `sitemap.xml` exposes **47 bios against the 36 the directory page
  renders**; four of the eleven hidden ones are junior seats. **Reusable on other asset managers.**
- **J.P. Morgan (Rizzo's desk) — ZERO, and the surface does not exist.** Every JPM name that appears
  publicly *with an exact title* is an MD or Global Head. A Risk.net team photo names four plausible
  juniors — Blair Davis, Saad Chamich, Shmuel Sorkin, Justin Sumner — and **prints no titles**, so
  all four fail. **Conclusion recorded in `anthony-rizzo.md`: on this desk the warm contact IS the
  sourcing channel.** One question to Rizzo beats forty public fetches — **but not attached to the
  09-23 note**, which opens by owning a cancelled call. Attaching a sourcing ask to an apology
  converts the apology into a transaction.
- **Savastano's own desk — impossible, and now settled rather than open.** Lazard's 47-person public
  roster contains **neither Savastano nor anyone else on financials/banks research.** The only route
  is asking him.
- **Bracco's own desk (institutional FX/rates) — ZERO.** No public surface prints a junior FX or
  rates title at Santander.

### 🏴 A sourced Stillman tie inside Santander — `pirate`'s, not extro's

> **Jason Lane — Chief Compliance Officer, Santander US Capital Markets. JD Seton Hall Law. MBA in
> Finance, Seton Hall Stillman.** Read **verbatim from the firm's own CFTC 1.55(k) disclosure** — a
> filed document, not an aggregator.

**He does not enter this CRM.** A CCO maps to no enumerated `tier:` and is not a path to a sophomore
S&T seat. **But he is the only *sourced* Stillman tie at this firm** — Bracco's and Rizzo's are both
Kenneth's own unverified claims — so the **Hall Street Fund** ask is legitimate where the recruiting
ask is not. ⚠ **`pirate` must not approach before 2026-10-23:** three warm extro notes enter 437
Madison between 09-18 and 09-25, and the two asks must not land at one house inside four weeks.

⚠ **One correction rides with this.** A search snippet attributed that same Seton Hall biography to
**CFO Michael Santangelo.** It is wrong — the bio is Lane's, and reading the filed document is what
caught it. **A snippet that attaches a real credential to the wrong person is the most dangerous
near-miss class in this CRM: every field looks verified and only the subject is wrong.**

### Surfaces — banked so the next pass doesn't re-spend

**Productive.** FINRA BrokerCheck's undocumented **firm-filter** (`&firm=<CRD>`) returned **684
active Santander reps** with branch, registration date and industry-entry date; the individual
endpoint adds **exam categories, which segment desks** — **Series 57 = trader, Series 3 =
futures/FX/macro, Series 79 = banking/levfin** — yielding a **148-person New York junior band**.
**That roster is built and reusable; the bottleneck is purely the title layer.** Point the next pass
at rank-printing surfaces (conference *agendas* — the ABS East `/speakers` page prints no ranks but
the agenda does — and EDGAR deal signature blocks), not at re-deriving the roster. Lazard's
`sitemap.xml` was the other unlock.

**Dead — do not retry.** **LinkedIn does not merely block `curl` with HTTP 999: a logged-out render
masks every job title with asterisks (`**** *********`).** There is no non-logged-in way to read a
title there, so there is no version of this worth attempting. Also dead: `portfolio-strategy.apsec.com`
(MD-tier only, no ranks in RSS); the CFTC 1.55(k) disclosure (beautiful name/title/bio blocks, but
**only C-suite "principals"**); EDGAR filer-side for CIK 1465857 (X-17A-5 financials only);
`santandercib.com` (no roster); NY Fed FX Committee and TMPG rosters (**Santander is not a member**);
ZoomInfo/TheOrg as a *sole* source; the arXiv API from this box; `blogs.shu.edu` (403 to WebFetch);
Seton Hall's own alumni and colloquium pages (**zero Santander**)."""

assert old5 in t
t = t.replace(old5, new5, 1)

old7 = """- **No `personal` or `work` contact was surfaced**, because none exists to surface."""
new7 = """- **No `personal` or `work` contact was surfaced**, because none exists to surface.
- **`areas/network/state.md` had no parseable frontmatter and now does.** `grep '^---$'` returned
  line 1 and line 4798 only, and 4798 is a horizontal rule inside a prose section — so the opening
  delimiter had **no terminator** and the "frontmatter" was 4,797 lines of prose to any YAML reader.
  **Every count in that block has been read by agents as prose and by no parser at all**, which is
  the structural reason a wrong `sends_ever` could sit there across seven passes without a single
  check failing. Terminated this pass at line 28. **Nothing else in the file was moved.**
- **Both new headline fields close their own arithmetic**, which the old block did not:
  `dated_touches 173 + undated 88 = 261 = contacts_total`. The 09-17 block reported `170 + 77 = 247`
  against its own `contacts_total: 257`."""
assert old7 in t
t = t.replace(old7, new7, 1)

io.open(P, 'w', encoding='utf-8', newline='\n').write(t)
print('brief updated')
