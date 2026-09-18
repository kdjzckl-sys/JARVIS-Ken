import io

p = r"C:\Users\lionelke\Downloads\JARVIS\areas\network\alumni\unverified.md"
s = io.open(p, encoding="utf8").read()
anchor = "## 2026-09-16 — FOUR ROWS ADDED"
assert anchor in s

B = """## 2026-09-18 — ONE ROW ADDED, ONE FALSE POSITIVE REJECTED, AND A RE-DERIVATION CAUGHT BY THE GREP RULE

**Net-new verified into `pipeline.md` this run: ZERO. Third consecutive zero, reported as the result, not padded.**
**Net-new unverified: ONE.** The rest of the run's value is in five closed surfaces and six corrected rows in
`pipeline.md` — see the 2026-09-18 block there.

### THE ONE ADDITION

| Name | Firm | Seat | SHU tie | Blocked field | Source |
|---|---|---|---|---|---|
| **Lacie Smith, J.D.** | **Gramercy** (Gramercy Funds Management, Greenwich CT — emerging-markets credit and capital solutions) | **Partner, Head of Investor Relations.** 19 years' industry experience. Primary contact for current and prospective investors; runs new-investor onboarding and marketing collateral; interfaces with legal counsel and administrators on regulatory compliance. Prior: **Cadwalader, Wickersham & Taft, 2006–2008, senior paralegal on a team handling complex CDO and commercial-paper transactions**; earlier work with a New Jersey Superior Court judge and an NJ law firm | **J.D., Seton Hall University School of Law** — printed twice in her own firm bio. B.A. Political Science & Communications, Muhlenberg College. **Year NOT printed** | **class year** | https://www.gramercy.com/capabilities/client-relations/ |

**Why she is worth holding rather than discarding.** Four of the five gate fields are clean and the seat is
**firm-published**, not LinkedIn-sourced — which is the field that blocks half this page. Buy-side investor relations at
an EM-credit manager is **Tier 3** (asset management, client-facing rather than investing); it is not a desk, and any
future draft must say so. **She is the Fitzgerald shape exactly**: a Seton Hall **Law** J.D., real markets-adjacent seat,
no printed year.

**The year is derivable and was deliberately NOT derived.** Her bio prints "From 2006 to 2008 she was employed at
Cadwalader" and "**Prior to Gramercy**, Ms. Smith completed her Juris Doctor at Seton Hall University School of Law,"
which brackets the J.D. after 2008. **That is inference, not a printed year, and the gate says printed.** The NJ attorney
registry would close it in one lookup — **and that route is barred**: the **Nicholson ruling** (2026-08-19, reaffirmed
2026-09-16 against BrokerCheck) holds that this lane does not derive a class year from a regulator record. **The ruling
applies to bar admission exactly as it applies to FINRA.** She stays here until a year is printed somewhere.

### THE REJECTION — a search engine asserted a Seton Hall tie that does not exist

**Kevin Baumgartner, Jr. Business Development Analyst, Gramercy.** A search result surfaced him as a "Seton Hall"
markets hit, and the seat detail was genuinely attractive: **interned at J.P. Morgan in London on the Product Control
team supporting the Credit Trading Desk** — daily risk assessment, P&L accuracy, regulatory commentary.

**His firm bio prints no Seton Hall tie of any kind: "Kevin earned a Bachelor's in Data & Business Analytics from IE
University in Madrid in 2025."** He works remotely from Germany. **REJECTED — not an alumnus, and not in the geography.**

**Log the mechanism, not just the name.** He appeared because the query named Seton Hall and the engine returned a page
that satisfied the *markets* half of the query while asserting the *school* half in prose the source does not support.
**Nine instances of the affiliate trap are now on record; this is a tenth shape — the search engine itself hallucinating
the tie.** It cost one fetch to kill, and the fetch was worth it: **the same page carried Lacie Smith.** Always read the
primary page rather than the summary.

### THE RE-DERIVATION CAUGHT — Dinnhaupt, row 401 of this file

A bio-phrase query returned **Andrew B. Dinnhaupt, CFA — Portfolio Manager, Franklin Mutual Advisers (Short Hills, NJ),
prior Director & PM in RBC Capital Markets' Global Financial Services Group, M.B.A. Seton Hall.** It reads like the best
find of the run: a buy-side PM seat three miles from campus.

**He is already on this page, from the identical `scranton.edu` executive-in-residence source, with the blocker already
recorded as `SHU class year`. No upgrade existed to make.**

**Two things are now added to that row's story so it does not get re-worked a third time:**

1. **The Scranton page is the FALL 2014 cohort.** A 2014 page cannot establish a **current** seat. **He fails the gate on
   two fields — class year AND current seat — not one.** Do not promote him on the strength of the SHU tie alone.
2. **This is the fourth consecutive run whose strongest-looking find was already in the file.** The standing rule holds
   and it is cheap: **grep `pipeline.md` and `unverified.md` for the surname before spending a single fetch on verifying.**

### ALREADY-HELD NAMES RE-CONFIRMED, NOT RE-DERIVED

The **Seton Hall Alumni Board** roster was re-read end to end this run. Three finance-adjacent names on it —
**Richard Gill '92**, **Al Soricelli '86**, **Sam Stoia '86** — are already on this page, and the four markets names
(Agudelo, Kruse, Mancini, Reddy) are already in `pipeline.md`. **Nothing was re-derived.** The **Entrepreneur Hall of
Fame** roster likewise re-surfaced **Brian Fitzpatrick '75** and **Joseph J. Hughes '71**, both already here. Both
rosters are now marked CLOSED in `pipeline.md`.

"""

s = s.replace(anchor, B + anchor, 1)
io.open(p, "w", encoding="utf8").write(s)
print("unverified.md updated")
