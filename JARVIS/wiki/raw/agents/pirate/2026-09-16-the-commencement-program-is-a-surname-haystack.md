# pirate — 2026-09-16 — The commencement program is a surname haystack

**Mode:** Source + Draft.
**Result in one line:** **Zero net-new verified for a second consecutive run** — reported, not padded — but the run found
the best class-year instrument this lane has ever had, wrote down its limit before using it, and caught a **firm rename
that was one send away from going out wrong**.

---

## 1. The stop rule, tested before anything event-shaped was written

| Test | Result |
|---|---|
| `grep -c 'status:[ ]se[n]t' pipeline.md` | **0** |
| column form, `awk -F'|' '{print $6}' pipeline.md` | **44 drafted / 33 sourced / 0 sent** (46 / 31 / 0 after this run's two promotions) |

**Judge lane: CLOSED. Panel lane: SUSPENDED. Nothing re-dated.** BB / AE / AU / AP keep Wed 2026-09-09 in the past,
unsent. **No judged-pitch invitation and no speaker-night invitation was written for Oct 7, Oct 14, Nov 4 or Nov 11.**
Both drafts are 30-minute Zooms — the only format with no room dependency.

> **Trap for future runs:** `events.md` contains the *raw* self-matching pattern in three places, left over from the
> 09-10 and 09-11 blocks, so a `grep -c` against **events.md** returns **3**. The canonical test is on **pipeline.md**
> and it returns **0**. Test the right file.

---

## 2. Sourcing — zero verified, and the reason is structural

Five surfaces worked. **Four are now closed and produced nothing.** Every name that surfaced failed the same field: a
**printed class year**.

### Closed this run

| Surface | Result |
|---|---|
| **`stany.org/board`** (the 09-14 open lead) | **CLOSED.** All 23 people enumerated — Officers, Past President, Presidents Emeritus, CEO, Directors, Consultants. **Exactly one Seton Hall tie: Shannon Fitzgerald, already banked.** The 09-14 hope that it was "a live vein, not exhausted" is settled — it produced Fitzgerald and nothing else. Her STANY bio does settle that the SHU tie is the **J.D. alone** (the B.A. is Rutgers College). Still no year. Jeff Mendl also already banked. **Neither was re-derived — both were greped first.** |
| **Murray Leadership Forum article family** | **CLOSED.** Four editions read end to end (2018, 2019, 2021, 2022): **zero markets names.** Panelists are sports, media, healthcare, law, nonprofit. **The 2024 brochure that produced Grier and Richards was the anomaly, not the pattern.** No 2025/2026 brochure exists. |
| **Student-Athlete Networking Night 2024** | **CLOSED as a name source.** *"20 Seton Hall alumni, in areas such as finance…"* — and **not one is named.** Both articles publish counts, never people. |
| **Seton Hall Magazine class notes, as a NAME source** | **CLOSED by sweep, not assumption.** Spring 2020 + Fall 2018 pulled in full, swept against ~25 markets firms and titles. **Total yield: one name, Perry Sutton '10, already banked.** The magazine is a **class-year instrument**, not a name source. |

### Unblocked — the magazine, after three failed runs

The 09-14 instruction (read the magazine's **own WordPress archive index**, not Wayback CDX) **worked.**
`blogs.shu.edu/magazine/archives/` returns **200** with the full browser header set and lists **43 issues, 2006→2026, by
real slug.** The Internet Archive was never touched. **`SHU-Magazine-Spring-2020_FINAL_REV_smal.pdf` downloaded clean.**

**The blocker was never the file — it was that CDX was the only tool being used to learn filenames.**

**New structural limit, more important than the unblock:** issues from **2019 onward are issuu embeds, not PDFs**. Only
Spring 2020 and Fall 2018 still serve a direct `/magazine/files/*.pdf`, and issuu's `reader3.isu.pub` text API returns
**403**. **The magazine's class-year power stops around 2018** — it is an instrument for *older* alumni, which is exactly
the population whose seats are most often already retired.

---

## 3. The find, and its limit, stated together

**`https://www.shu.edu/documents/SHU-2020-Commencement-Program.pdf`** is live and unauthenticated. It lists **every
graduate by full name, with Latin honours, grouped under the exact date the degree was conferred**, plus long-form
student-speaker biographies. It **closed Catudal's row in one read** — degree subject, honours, conferral date and class
year, none of which the file had.

**Then it was tested against every blocked surname in `unverified.md`, produced five hits, and all five were refused.**

| Blocked row | Hit | Verdict |
|---|---|---|
| Megan Gordon / Pemati, UBS | Jonathan Gordon **Thow** | REFUSED — `Gordon` is a middle name |
| Mark Morrison | Tracy Marie Morrison | REFUSED |
| Dan Connell | Anna **Connelly** Peterson, Alexis Anne **O'Connell** | REFUSED — neither surname is even `Connell` |
| Frederick Herrmann CFA CPA | Ellen Dale Herrmann, Micaela Herrmann | REFUSED |
| Shannon Fitzgerald | **Sean** P. Fitzgerald | REFUSED |

**The rule, written into `unverified.md` so no future run re-runs the grep and talks itself into a merge:** a graduating-
class list is a **surname haystack**, valid only on a **full-name match *plus* a plausible cohort**. Catudal cleared both.
None of these five clears either. **A senior markets professional is, almost by definition, not in a 2020 graduating
class — check cohort plausibility *before* the grep, not after.**

Instances **five through nine**, after Kelly, Salzillo, Herrmann/Earnest and Fitzgerald/CAPIS.

**Probed and absent:** `SHU-<year>-Commencement-Program.pdf` across ten years plus three other patterns — all 404.
`/commencement/programs.html` serves only the **current** cycle at unversioned paths. **Do not re-probe.**

---

## 4. Two corrections, and one of them was one send from going out wrong

**Frank Cannone — the firm in the CRM no longer exists under that name.** The row said **Gibbons P.C.** Gibbons has
combined with Frost Brown Todd and now publishes as **FBT Gibbons LLP**. His title had also grown: **Partner, Northeast
Chair of the Business Department, Executive Committee *and* Finance Committee, and a seat on the firm's Board of
Directors.** A published email — **fcannone@fbtgibbons.com** — was copied from the firm's own bio page; **it was not
guessed.** New warmth fact: **2021 inductee into the Stillman CIE Hall of Fame**, which he lists in his own
professional record.

> **The general lesson, logged to `events.md`: a draft ages.** These invitations have been sitting unsent for up to two
> months. Firms merge, titles change, people move. **Any invitation older than ~6 weeks should have its firm name and
> title re-checked in the week it is actually sent.**

**Steven Catudal — the class year was half-right and the degree was missing entirely.** Seton Hall's own program prints
**"Steven Catudal '20"** delivering the **Class of 2020 Salutatorian Address**, and lists **"Steven Nicholas Catudal,
Summa Cum Laude"** under degrees conferred **December 18, 2019**. Reconciled: **conferred Dec 2019, Class of 2020**.
Degree now printed: **B.S.B.A., Stillman, Finance + Information Technology Management.** Seat sharpened from a generic
"Associate" to **Value Creation and Deal-driven Transformation** — PE-adjacent, and **still not a markets seat, which the
draft says out loud.**

---

## 5. Drafts — BN and BO, plus follow-ups. Neither is an event.

| Send | Draft | Who | Ask | Channel | Follow-up | Then |
|---|---|---|---|---|---|---|
| Wed 2026-10-29 | **BN** | Steven Catudal '20, Oliver Wyman | 30-min Zoom, two analysts | LinkedIn, **297/300** (`len()`) | BN2 Wed 11-19 (**235/300**) | quiet Wed 12-10 |
| Wed 2026-11-05 | **BO** | Frank T. Cannone J.D. '91, FBT Gibbons | 30-min Zoom, two analysts | **Email, published address** | BO2 Wed 11-26 | quiet Wed 12-17 |

BN came in at **303**, then **301**, before landing at **297**. Third time in five runs a note has landed within a few
characters of the ceiling — **the count is always run, never eyeballed.**

**Both drafts exist because the next-touch column said so.** Catudal and Cannone both carried `fall first touch` and
neither had ever been drafted. **After this run there are no overdue next-touch cells left in `pipeline.md`** — the first
time that has been true.

### The temptation declined, and it was the strongest one yet

**Cannone is Vice Chair of the Stillman CIE Board of Advisors *and* a 2021 CIE Hall of Fame inductee — the
best-documented volunteer judge of Seton Hall student competitions in the entire CRM.** He is the single strongest
argument this file has ever had for making an exception to the judge-lane closure. **The exception was not made.** BO
asks for thirty minutes on Zoom and nothing else.

### What neither draft does
No AUM figure (conflict unresolved a **sixth** run). No terminal count. No analyst headcount. No bare class year in BN.
No "as a fellow Pirate." No Auctus, no Alt. Ego.

**The queue is now eight consecutive Wednesdays deep, 09-17 → 11-05, one new thread per week.** BN shares 10-29 with
BL2 and BO shares 11-05 with BK2 — **both are a follow-up beside a first touch, which opens no second thread.** Two
first touches must never share a Wednesday.

---

## 6. Two new pieces of institutional material

**Cleared for any invitation** — Seton Hall's own prose: *"a member of the **CFA Institute's University Recognition
Program since 2014**, among the earliest universities so recognized."* **It gives an invite a credential without touching
the $155,000-vs-$630,000 conflict.**

**Refused** — the same page's marketing tile, `14 — NYC Final 4 Wins, CFA Institute Research Challenge`. A bare numeral
in a tile does not say whether 14 means wins, appearances or years. **This file has been burned twice by Seton Hall
tiles** (12-vs-14 terminals, $155k-vs-$630k). Not a third time.

**New internal target, folded into AU rather than opening a sixth door:** the **Stillman Finance Advisory Board** exists,
its **roster is unpublished**, and its **firms are named** — J.P. Morgan, HSBC Securities, Ayco (a Goldman company),
Investors Bank, BNY-Mellon, FINRA. AU's wording sharpens from *"do you keep an advisory roster"* to a named ask.

---

## 7. Exclusion — the eighth instance of the affiliate trap, and the first faculty one

**Scott Rothbort is not a Seton Hall alumnus.** He tops almost any *"Seton Hall" + markets* search: president of LakeView
Asset Management, ex-Morgan Stanley and Merrill Lynch, **photographed in Seton Hall's own Trading Room**. **His education
is printed as Stern and Wharton. He is Seton Hall faculty.**

Seven prior instances were **donors, parents and Regents**. **This is the first faculty instance and it is the easiest of
the eight to fall for**, because a professor of finance genuinely is affiliated with Stillman and genuinely has a markets
career. **Routed as a Riley-type internal ally — never a speaker ask, never cold, never as an alumnus.**

---

## 8. Net-new unverified (4)

- **Megan Elizabeth Pemati**, also registered **MEGAN GORDON** — **UBS, Director, Equity Derivatives Strategist, New
  York.** Seat **regulator-confirmed**: FINRA **CRD 6815666**, Active at UBS Securities LLC NY, 29 SRO + 52 state
  registrations. **The two names are bound by FINRA's own `otherNames` field — this is not a surname merge.** Best
  Tier-1/2 seat added to either file this run. **Blocked on class year AND degree**, and the title is LinkedIn-sourced
  rather than firm-published. **BrokerCheck was deliberately not used to derive a year** — the Nicholson ruling stands.
- **Andrew Youngberg** — Guggenheim Securities, NYC. The Rohe shape; thin.
- **Donna Reino** — MD, Risk Management, JPMorgan Chase, NY. **Tier 5, the under-asked band.**
- **Mark Morrison** — FX/currency. Weaker than the Rohe standard; marked not worth another run.

**The women-in-markets panel now has a second and better seat (Pemati) and stays unoffered** — she is unverified and
cannot be drafted to, and the panel still has no date, no room and no chair. **Two good seats is not a panel.**

---

## 9. Long-horizon observation (goes nowhere near a draft)

None this run. No pirate contact surfaced a genuine Auctus fit, and none is noted.

**Handoff to `extro`:** none. No pirate contact has yet had two real conversations with Kenneth — because **nothing in
this lane has ever been sent.**

---

## 10. The binding constraint, unchanged for six weeks

**53 written drafts. `0 sent`.** Sourcing returned zero for a second run and it does not matter: **the constraint on this
lane has never been sourcing.** The two Kenneth actions that move it:

1. **Send BH** (Wed 2026-09-17, Mushock — tomorrow).
2. **Book Bethany Hall 118**, Wed Nov 4, 6:00–7:00 p.m. That single act revives the panel lane.

---

**Files written:**
`areas/network/alumni/pipeline.md` · `areas/network/alumni/unverified.md` · `areas/network/alumni/events.md` ·
`areas/network/pirate/state.md`

**Zero sends. Zero automation. No LinkedIn action. Stillman Exchange alumni tag untouched per the standing instruction.**
