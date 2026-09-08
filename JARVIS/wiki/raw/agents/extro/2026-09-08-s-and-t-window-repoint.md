---
agent: extro
mode: campaign
date: 2026-09-08
network: s-and-t
people_count: 7
top_priority: Michael Gormally — draft has been sendable and re-verified five times; the only block is the send
---

# The 70-day repoint — s-and-t lane against the Summer 2028 window

**Mode: campaign.** Trigger: the career board's 2026-09-06 finding that the flagship
Summer 2028 cycle is open **now**, not in 2027. Evercore's 2028 Summer Analyst
application opens **2026-09-08** and closes **2026-11-15**. Deutsche Bank is recruiting
class-of-2029 sophomores for Summer 2028 in October 2026. The runway is **68 days**,
not eighteen months.

Nothing was sent, queued, scheduled or automated. No LinkedIn action was taken.

---

## The finding that outranks everything else in this brief

I ran the career board's employer list against every contact file. **Ten of 78 board
employers have a door in the CRM. Sixty-eight have none.**

The sixty-eight include **every firm Kenneth is actually applying to this window**:

> Evercore · Evercore ISI · Deutsche Bank · Goldman Sachs · JPMorganChase · Jane Street ·
> Blackstone · Moelis · Houlihan Lokey · Point72 · D. E. Shaw · Optiver · Barclays ·
> Virtu · Tower Research · Verition · Garda · Five Rings · Hudson River Trading ·
> Flow Traders · Stifel · Truist · Bridgewater · Santander · Standard Chartered

The ten that *do* have a door are Citadel, Citi, the NY Fed, Morgan Stanley, Nomura,
SIG, T. Rowe Price, Two Sigma — plus one false positive (a single-word "Microsoft"
key matching an `auctus` contact at the NJ AI Hub; CRM-SPEC hard constraint 10 warns
about exactly this, and it is not a real join).

**This is the actual defect.** The lane's 88 contacts are a market-structure and
boutique-buy-side collection — Nasdaq, Cboe, IEX, SIFMA, Coalition Greenwich,
Rosenblatt, Themis. Those are excellent people and completely orthogonal to a Summer
2028 application. The lane was sourced by *who has a retrievable bio page*, not by
*who sits where Kenneth is applying*, and after 88 contacts the two sets barely
intersect.

I closed three of those gaps this pass: **Goldman Sachs, JPMorgan Chase, and the NY Fed
Markets Group.** The rest are open, and the section on Evercore below explains why one
of them cannot be closed by this method at all.

---

## The date re-plan — and the case against the obvious version

You asked me to re-plan `planned_first_touch` / `next_touch` for the compressed
window. I re-derived every date from disk rather than trusting the board. Current
state of the 88-contact `s-and-t` lane:

| Bucket | Count | What I did |
|---|---|---|
| Overdue (before today) | 8 | **Left overdue. Deliberately.** |
| In-window (09-08 → 11-15) | 38 | Left alone |
| Post-window (after 11-15) | 6 | Left alone |
| No date at all | 37 | Dated 4; the other 33 are **already blocked on purpose** |

**Why I did not roll the eight overdue dates forward, which is what the brief was
implicitly asking for.**

I opened all eight. Every one is sendable today: hooks unexpired, prerequisites none,
seats re-verified. Michael Gormally's file has been re-verified **five consecutive
times** and its own log reads:

> *"Still unsent — the block is Kenneth clicking send, not verification."*

His date has already rolled 08-17 → 08-24 → 09-05. Michael Chizmar's rolled 08-18 →
09-03. **Rolling an unsent draft's date forward is the mechanism that produced 145
contacts, 100 drafts and zero sends.** It converts a missed send into a clean-looking
board. `kimberly-unger.md` and `leah-traub.md` already record the counter-practice —
dates deliberately left in the past so the person stays visible as overdue instead of
disappearing into next month.

So the eight stay overdue. They are the send-now batch, and they are eight of my top
ten below.

**The 33 undated contacts are not neglected either** — they are `blocked_by`
one-door-per-house, an unresolved channel, or a prior pass's own
`queue-over-capacity-2026` verdict. A previous pass had already concluded the queue was
oversubscribed. It was right.

**Four were genuinely free, drafted, and undated. Those I dated inside the window:**

| Contact | Firm | New date |
|---|---|---|
| `mehmet-kinak.md` | T. Rowe Price (board employer) | 2026-10-02 |
| `corey-hoffstein.md` | Newfound Research | 2026-10-09 |
| `hitesh-mittal.md` | BestEx Research | 2026-10-15 |
| `tyler-gellasch.md` | Healthy Markets Association | 2026-10-29 |

**And the six post-window contacts stay in November and December.** Pulling a Coalition
Greenwich market-structure researcher from 12-15 into October does not help anyone get
an Evercore interview; it just adds volume to a queue that has never fired. None of the
six sit at a board employer, so none of them are window-dependent. Compressing them
would be motion, not progress.

**The honest summary of the schedule: it is not the constraint.** There were already 38
sends staged inside the window before I touched anything, plus 8 overdue, and the send
count is zero. Four of them are staged for **today**. Re-dating is not the fix; the
ranked list below is.

---

## New contacts — five entered, all five-field verified

Every source URL below was **fetched by me directly and read verbatim**, not taken from
a search snippet and not accepted on a subagent's summary. That distinction earned its
keep twice this pass, noted below.

### 1. `aidan-kelly.md` — Analyst, Goldman Sachs Asset Management XIG · **Seton Hall '24**

The best-matched contact this CRM has held: **Seton Hall, junior, and at a board firm,
all three at once.** Two years ahead of Kenneth. Returned to campus voluntarily for the
Buccino Leadership Institute alumni panel on 2025-04-04, where students asked him,
verbatim, *"What advice would you give to current students who are struggling to get
their foot in the door of competitive industries?"* The draft asks him that question
again, two years on. **This is the CRM's only Goldman Sachs door.** Staged 2026-09-25.

### 2. `sarah-hart.md` — Global Finance & Business Management Analyst, JPMorgan Chase · **Seton Hall '26**

Ran the **Student Managed Investment Fund as senior portfolio manager** and presented
the portfolio to the Board of Regents — the exact student seat Kenneth should be
chasing — then converted it into JPMorgan. Three years ahead, four months into her
first seat, no gate to guard. **The CRM's only JPMorgan door.** `pirate_overlap: true`
(she is a Hall Street Fund alumna; the split is by ask). Staged 2026-10-16.

### 3. `jeff-garofano.md` — **Capital markets trading associate, NY Fed Markets Group**

Every other junior person this gate can reach is a *research* analyst. Garofano is a
**trading** associate — the closest analogue to an S&T seat that exists on a
first-party-verifiable surface. Staged 2026-09-16.

### 4. `henry-dyer.md` — former NY Fed Research Analyst → **MIT Sloan MFin**

Highest reply probability in the lane. He is a graduate student, not a professional:
no hiring authority, no status at risk, and the question — why he left the RA seat for
the MFin — costs him nothing and is mildly flattering. He is also on Kenneth's exact
path, three steps ahead. Staged 2026-09-22.

> **Verification caught a real error here.** The relayed summary of his paper carried
> only the "25-basis-point" figure. Reading the source myself showed the authors' own
> conclusion is that the effects are *"not very large in economic magnitude and are
> statistically insignificant"* — the paper reports a **null**. The draft now
> compliments him for publishing a null plainly, which is a far better and rarer hook
> than the number would have been.

### 5. `julian-gonzalez-murphy.md` — Country risk associate, NY Fed Markets Group

**Entered blocked, no draft, no date** — `blocked_by: jeff-garofano.md`. Same group as
Garofano, and one-door-per-house binds within a group. He is the designated second
attempt if the Garofano thread dies. Recording him now costs nothing and preserves the
option without re-doing the retrieval.

### 6. `matthew-raskin.md` — **US Head of Rates Research, Deutsche Bank**

**This one breaks the lane's junior-first preference on purpose, and the file says so.**
Deutsche Bank publishes **no named junior person on any first-party surface** — I had
its careers tree, its student site (the "Unofficial Guide to Banking", written *"with
the help of Deutsche Bank graduates"*) and its 231KB events feed retrieved and scanned:
**zero named analysts, associates or campus recruiters.** DB names its recruiters only
collectively, as *"our Early Careers Recruitment Team."*

So the choice was a verified senior door or no door at a firm that is **actively
recruiting Kenneth's exact class right now**. Rates research sits inside FIC, the same
division as the Summer 2028 S&T program. The hook is his own podcast — the 2026-08-31
*Macro MATTers* episode, *"A conversation with Loretta Mester on the Fed's inflation
frameworks"* — and the ask is one rates question answerable in a sentence. The file
carries a hard instruction **not to mention the FIC program in the note**: that would
convert an intellectual question into a routed job application a research head cannot
help with. Staged 2026-10-23.

### 7. `jordan-rosenhouse.md` — Associate, Securitized Products / **Junior PM, CLO Tranche Investing, PGIM Fixed Income**

**The most junior named person at PGIM, on the exact internal path Kenneth would take,
from a New Jersey school.** His own bio: he *"supported Portfolio Managers on the
Emerging Markets team before transitioning to the Securitized Products team in PGIM's
Portfolio Analysis Group"*, joined in 2018, Rutgers BS Finance. **PAG is the program a
Seton Hall student actually applies into**, and he is proof of where it leads.

**Entered BLOCKED behind `michael-gormally.md`, with the draft written and ready.**
PGIM is treated as **one house** in this CRM — a precedent set by an earlier pass, which
blocked `rory-cummings.md` behind Gormally on the same reasoning. I followed it rather
than quietly loosening it, even though I opened a second *NY Fed* door this same pass on
a group-level distinction. **If the PGIM rule is ever relaxed, this file should be the
second door, not Cummings** — an Associate on the PAG path beats a Managing Director.

> **The block has a failure mode worth naming out loud.** It clears "when the Gormally
> thread resolves," and that thread has never been sent. **If Gormally never sends, PGIM
> stays permanently at one unfired draft and this contact never happens.** That is an
> argument for sending Gormally, not for overriding the rule — and it is the second
> reason he is ranked #1.

**Deliberately NOT entered:** eight further NY Fed Research and Statistics analysts who
all cleared the gate (Parthasarathy, Sinha, Elbarmi, Michael Pham, Engbretson, Guerin,
Narayanan, Thu Pham). `will-aarons.md` already holds that door and blocks five others
behind it. Ten cold notes from one sophomore into one Research Group — people who sit
together and co-author together — is not ten opportunities, it is one campaign, and
campaigns get discussed internally.

---

## Contact points — what was actually verified

**Every individual contact point in this pass came back the same way: nothing
published.** No email and no phone was retrieved for any of the five new people. Not
one address was constructed, and no file contains a pattern-matched address, because I
did not produce a single one — a guessed address is not a weaker fact, it is a
different kind of thing, and the CRM's rule is that it does not enter.

**Verified institutional inboxes (first-party, printed on the page):**

| Address | Source | Status |
|---|---|---|
| `research.recruiting@ny.frb.org` | `newyorkfed.org/research/careers/research_analysts/index.html` | **Verified — printed** |
| `NY.RA.Recruiting@ny.frb.org` | same page | **Verified — printed** |
| `ny.earlycareers@ny.frb.org` | `newyorkfed.org/careers/student-programs-and-internships` | **Verified — printed** |

These are recruiting addresses. They belong to the NY Fed **application**, not to any
person, and they are recorded on `jeff-garofano.md` explicitly labelled as not a
channel to him.

**Verified phone numbers** — Seton Hall's Stillman Executive Mentorship Program
coordinators: **Dorothy Lee, Director of Volunteer and Strategic Engagement, (973)
378-9874** and **Olivia Gilbert, Assistant Director of Reunion & Affinity Engagement,
(973) 275-4148**. Their emails are obfuscated on the page and were not recovered.

**Channel for all five new contacts: LinkedIn connection note.** Two of them —
Aidan Kelly and Sarah Hart — carry a **binding two-signal prerequisite** written into
the file: the profile must show *both* Seton Hall *and* the employer before Kenneth
sends, because both names are common and one signal is not identification.

---

## Two structural findings you should know before asking for more sourcing

### Evercore cannot be sourced this way, and more passes will not change that

I fetched Evercore's own team directory. It publishes **Senior Managing Directors,
Managing Directors and Senior Advisors — roughly 700 people — and no one below that
band.** No analysts. No associates. No Evercore ISI research staff at all.

This is not the roster-link failure the ledger already knows about (`les-00001`, where
bios exist but do not hyperlink). The links work fine. **The roster simply excludes the
entire population you asked me to prioritise.** Every Evercore contact this gate can
ever produce is an MD — exactly the group your brief says a verified analyst beats five
of.

**So the way into Evercore is not a CRM contact.** It is the application that opened
today and closes 2026-11-15, plus the campus events. That is hunter's board, not mine,
and I am flagging it rather than manufacturing a door that does not exist.

### LinkedIn is unfetchable, which caps this whole method

LinkedIn returns **HTTP 999** to every retrieval attempt. A LinkedIn profile surfaced in
a search result gives a name and a title in the *snippet* — and CRM-SPEC is explicit
that a snippet is a claim that a source exists, not a source. **Campus recruiters and
junior bankers live almost exclusively on LinkedIn.** That is why this pass produced
zero campus-recruiting contacts despite them being your second priority: I found names
(Evercore has a Campus Recruiting Coordinator, a Campus Recruiting Analyst and a Head
of US Recruiting) and **could not verify a single one against a retrievable page**, so
none entered.

**The unblock is a decision, not more effort.** Either those people enter under a
loosened rule you explicitly approve, or the campus-recruiting lane stays empty. I am
not going to quietly downgrade the gate to fill it.

### The Big Four have no junior surface either — this is not a search failure

PwC, Deloitte, EY and KPMG were all retrieved. **Across all four, zero named analysts,
associates or campus recruiters below leadership.**

- **PwC** publishes its Corporate Finance leadership — twelve names, Trip Wolfe
  (President) down to Price Sullivan (Vice President), all verbatim. **Every "Email"
  link is a contact form, not a mailto**; both the leadership page and Wolfe's own page
  were grepped for `mailto:` and `tel:` with **0 hits**. Do not construct a
  `firstname.lastname@pwc.com` address.
- **One named campus contact exists in the entire sweep: Julie Peters, "University
  Relations leader, PwC US."** Recorded, not entered — her own contact page returns
  **404**, so she has a name and title and no retrievable profile, and PwC has no role
  file on the career board.
- **Deloitte** renders its "Meet the DCF team" roster client-side; the served HTML
  contains the heading and **zero person names**. The only names on its student surface
  are first-name-only testimonials.
- **KPMG** publishes program names and no people; the sub-pages that would carry
  eligibility all 404.
- **EY** serves JavaScript shells with no named person and no program dates.

### Deutsche Bank: the most actionable thing found this pass, and it isn't a contact

**DB publishes a live, unauthenticated early-careers events feed** —
`https://project-ouroboros-p-pub.s3.amazonaws.com/db/feeds/events.xml`, 231KB, no key,
refreshed by DB, carrying every global early-careers event with datetimes, locations,
signup links and full verbatim class-year language. **This belongs on hunter's board as
a weekly poll.** It is the highest-signal recruiting surface in this sweep.

Three things out of it that change what Kenneth should do:

1. **DB corroborates the Summer 2028 sophomore cycle in its own words**, independent of
   Evercore: *"Sophomores (graduating between December 2028 and July 2029) interested in
   our 2028 FIC Sales, Trading and Structuring summer internship program are welcome to
   submit their resumes for consideration."* Class of 2029 is squarely inside that.
2. ⚠ **Seton Hall is not on DB's campus map.** Its fall 2026 sophomore footprint is
   Penn, Villanova, Cornell, Wisconsin-Madison and Michigan Ross — and DB's own events
   page states *"events connected to a specific university are for students at that
   university only."* **The campus door is closed to him.**
3. **The virtual doors are ungated and are therefore the entire play.** Four **Early
   Careers Recruitment Info Sessions**, all 16:00 virtual: **2026-09-08 (today),
   2026-10-08, 2026-11-10, 2026-12-10.** The October session's registration deadline is
   **11:59pm EST, 2026-10-07.** Plus a Virtual Insight Series (Corporate Cash
   Management, 2026-09-22, registration closes 2026-09-18 8PM EST).

That is hunter's lane to action, not mine. I am surfacing it because it is time-boxed
and because it is the only DB route Kenneth actually has.

### ⭐ The single most valuable thing found this pass is not a contact — it's a PGIM program

**PGIM 2027 Public and Private Credit Sophomore Externship Program** — Newark, NJ,
**January 5–7, 2027.** Verbatim from PGIM's own job posting:

> *"Candidates must be enrolled in an accredited bachelor's degree program **graduating
> between December 2028 and May 2029**"* · *"All majors welcome!"* · *"**Minimum GPA of
> 3.0 required**"* · *"Travel and lodging will be provided for selected participants"*

And the part that matters most — selected participants complete **"first-round
interviews for the 2028 Summer Internship Program."**

`https://jobs.pgim.com/us-en/jobs-details/R-124932/pgim-2027-public-and-private-credit-sophomore-externship-program`

**Kenneth is dead-centre eligible**: class of 2029, 3.9 GPA against a 3.0 floor, Math
Finance, already in New Jersey, and Newark is PGIM Fixed Income's home floor. This
program's entire function is to hand out first-round interviews for the 2028 internship
before the general pool opens.

**This is hunter's item, not mine, and I am not going to track it** — but it outranks
every cold message in this brief, and if only one thing from this pass gets acted on, it
should be this. Related PGIM process facts, verbatim: *"you are only able to apply to 3
positions per recruiting season"* and *"we reserve the right to close applications early
due to volume."* The published campus inbox is `campusrecruiting@prudential.com`, but the
page scopes it to *"technical difficulties with your application"* — **it is a support
desk, not a recruiter relationship. Do not burn it as a networking channel.**

### A reproducible sourcing trap: PGIM's meta tags are stale

PGIM bio pages are AEM-rendered with a huge nav, so ordinary fetch tools truncate before
the body — and **the `<meta name="description">` tag can carry an outdated title.**
Confirmed on this sweep: **Shaun Daley's** meta says *"Senior Investment Associate"*
while his live bio body says **"Vice President."**

Any pass that trusted a search snippet would have written down the wrong seat. **Every
PGIM title must be quoted from the `cmp-bio-description` body**, parsed from raw HTML.
This is recorded on `jordan-rosenhouse.md` so it governs future PGIM retrievals.

### Evercore ISI does not exist as a public surface

Worth stating because it kills a line of inquiry: **`evercoreisi.com` resolves in DNS
but serves nothing** — the HTTPS connection fails. There is no public Evercore ISI
analyst roster; the research product is behind a client wall. Any "Evercore ISI analyst
list" elsewhere is third-party scraping, not first-party.

Of 523 Evercore team pages retrieved, exactly **two** are research seats (Marc Harris,
Director of Research; Mike Martinez, COO of Equities) and both are Senior Managing
Director / C-suite level. The title distribution across all 496 named bios: **209
Managing Director, 194 Senior Managing Director, 17 Partner/PM, 16 Senior Advisor, and
zero Vice Presidents, zero Associates, zero Analysts.** And **zero Seton Hall mentions
across all 523 bios** — there is no alumni angle at Evercore at all.

### One caveat on the Evercore dates

The independent sweep **could not confirm the 2026-09-08 / 2026-11-15 window on any
public Evercore page** — `evercore.com/careers/campus-recruiting/` and `/careers/campus/`
both 404, and the Students & Graduates page carries no dates at all. The career board's
source is Evercore's **candidate portal** (`evercore.tal.net`), which is first-party and
is where the quote came from. So the dates are not contradicted — but they exist on the
ATS only, and the public site would never tell you. **Re-verify from the portal before
anyone plans around them.**

### Session limit reached

The session exhausted its **200-call WebSearch budget**. PGIM, Deutsche Bank, PwC and
the Big Four were all reached before it ran out and are covered above. What was cut
short is the lane most likely to hold the next ten names:

1. **The SEC/FINRA Form ADV Part 2B brochure-supplement sweep.** Those filings print
   `"Seton Hall University, B.S."` in adviser education lines as a matter of course.
   `adviserinfo.sec.gov` was never reached. **This is where the next batch of verified
   Seton Hall alumni lives.**
2. **University career-centre event pages (.edu-hosted)** — the one surface that prints
   *"hosted by [Name], Campus Recruiter, [Bank]"* and is actually fetchable. Target Seton
   Hall / Stillman, Villanova, Fordham, Rutgers and Baruch calendars for Fall 2026. This
   is the only realistic route to the campus-recruiting contacts LinkedIn blocks.

Resume there, with search budget, next session.

---

## The ten to message first, ranked

145 contacts, `last_touch` empty on all of them, zero sends ever. The queue is not
short of names. Here is the order.

| # | Who | Why this one, and why now |
|---|---|---|
| 1 | **Michael Gormally** — PGIM Credit, PM *and* trader, US High Yield | Overdue since 09-05, third rolled date. Draft re-verified **five times**; its own log says the block is the send, not the research. Its hook is a **page-state claim** — the note tells him what his own PGIM page says — so it decays silently and he is the one person guaranteed to notice. **Every week this waits, it gets more likely to be wrong.** Newark buy-side, closest real markets floor to campus. |
| 2 | **Aidan Kelly** — Goldman Sachs AM, **Seton Hall '24** | The only Goldman door in the CRM. Hits all three of your criteria simultaneously — SHU alum, two years ahead, board employer. Came back to campus to answer student questions unprompted, which is the strongest reply signal available. |
| 3 | **Will Gildea** — Equity Research Associate, CJS Securities | Overdue since 08-12. Junior band, seat re-verified first-party 08-25, `Hook expiry: NONE`, prerequisites none. Bucknell econ straight into research with no detour — the path Kenneth is on. Cheapest ready send on the board. |
| 4 | **Vina Reddy** — Associate, BlackRock · **SHU '17, Alumni Board** | Overdue since 09-03 and the oldest dead draft in the CRM. Variant A expired 08-21; **Variant B is the send** and carries `Hook expiry: NONE`. Seton Hall describes her as *"a consistent mentor for students in various programs"* — she has volunteered for this. Coordinate with `pirate` before sending. |
| 5 | **Sarah Hart** — JPMorgan Chase · **SHU '26, ran SMIF** | The only JPMorgan door. Ran the student fund Kenneth should be in, three years ahead, four months into her first seat — maximum reply probability, minimum status risk. |
| 6 | **Jeff Garofano** — NY Fed **Markets Group**, trading associate | The lane's only junior person in an actual *trading* seat rather than a research one. Durable published hook, clean gate, no email needed. |
| 7 | **Henry Dyer** — former NY Fed RA → **MIT Sloan MFin** | Highest reply probability of anyone here: a graduate student with nothing to guard, standing three steps up Kenneth's exact staircase. The fairest trade in the CRM. |
| 8 | **Andres Falcon-Gimenez** — Associate Analyst, Credit Research, Belle Haven | Overdue since 09-04. Junior band, `Hook expiry: NONE`, channel solved. His published path is **intern → trading ops → credit research in three years** — a route Kenneth can copy exactly. |
| 9 | **Michael Chizmar** — VP Convertible Strategies, Palisade Capital | Overdue since 09-03, already rolled once from 08-18. Hook is his own career arc (CooperNeff convert arb → running the book), which is biographical and cannot decay. NJ shop. |
| 10 | **Alison Kruse** — Director, BofA Sustainable Banking · **SHU '15, Alumni Board** | Staged 09-14. Seton Hall summa cum laude, Buccino, Alumni Board — the warmest non-overdue touch in the lane, at a real markets house. |

**Just outside — `matthew-raskin.md` (Deutsche Bank, 10-23) and `jordan-rosenhouse.md`
(PGIM, held).** Raskin is the only DB door that exists but he is senior, so he is a
deliberate compromise rather than a priority; Rosenhouse is arguably a better human
target than half this list and is gated behind Gormally, which is the third argument for
sending #1.

**Honourable mention — Kimberly Unger, CEO of STANY** (overdue 08-24, `Hook expiry:
2026-12-01`). Not a firm door, so she is off the ten, but her ask is a **student
membership and which fall events are worth attending** — and inside a 68-day window,
getting into the room in New York may outperform any single message on this list. Send
her alongside #3.

### One sequencing rule that binds

Four of these people **sit on the Seton Hall Alumni Board together**: Kruse (09-14),
Agudelo (09-21), Mancini (10-05) and Reddy (overdue). They meet. Two near-identical
notes from one sophomore inside a fortnight is one campaign, not two touches. Keep
Reddy at least a week clear of Kruse, and do not compress that group to hit a date.

---

## Corrections made to existing files

- **`cheryl-glory.md`** — ⚠ **Class year is contested and must not appear in any
  message to her.** Seton Hall's own two colloquium PDFs disagree: the 17th Annual
  program says **'87**, the 18th Annual bios say **'91**. Both first-party, both
  retrieved today. Also recorded: a **better hook than the one currently drafted** —
  at the 17th Annual colloquium (2025-02-12, 3:00–3:45 p.m.) she ran a session titled
  *"How to improve your job search"* for Seton Hall students. Worth using before her
  09-30 send. And her file's own rejection of Jennifer Taboada ("no title on any
  first-party source") is **superseded** — Taboada's title is now verified — though she
  stays blocked under the no-fourth-contact rule on that roster.
- **`andrew-mancini.md`** (college lane) — already in the CRM; **not duplicated**, caught
  by the pre-write sweep. His file is missing his strongest material: he joined the
  Alumni Board in 2025 *"with particular focus toward the Stillman School of Business
  undergraduate and graduate students"* and spent *"over 10 years as a senior credit
  originator at NYC based investment firms including UBS, Overlook Capital, and
  Barclays where he closed over $20 billion debt and equity positions."* **A board
  member who has explicitly signed up to help Stillman students is the one contact
  where a 15-minute call is a fair first ask.** Recommend enriching his file next pass.
- **Three character counts were wrong as first written** (254→250, 297→286, 294→272,
  281→276) and were corrected by machine-counting the literal string, per `les-00004`.
  Every count in the new files is derived, not asserted.

## Leads recorded but NOT entered

- **Mark Janiak — AVP, Blackstone**, on Seton Hall's mentorship-program mentor list.
  **Highest-value near-miss on the board** — Blackstone has no CRM door and he has
  volunteered to mentor Stillman students. **No degree line or class year is printed
  for him**, so the Seton Hall tie is inference, not a quote. He does not enter until
  it is verified.
- **Professor Jennifer Itzkowitz** — named as Sarah Hart's undergraduate research
  collaborator. A `faculty`-lane lead, not mine; a professor who supervises
  undergraduate finance research is worth a proper faculty-pass sourcing.
- **Brett Christian-Burgess '21 (Bloomberg)**, **Sean McLain '05 (BlackRock VP,
  blocked behind Reddy)**, **Jennifer Taboada '05 (Invesco)**, **Frank DeVito '14
  (Schwab, built the SHU career-centre partnership himself)** — all verified, none in a
  target seat or all blocked by an existing door.
- **Carter McIntosh '18** — surfaced in a colloquium program. **The mention is a
  memorial.** Flagged here so no future pass ever enters him.

## What I did not do

No message was sent, queued, scheduled or automated on any channel. No LinkedIn action
of any kind. `compass.md`, `memory.md` and `decisions/` untouched. I did not enter any
person whose seat I could not read verbatim off a page I fetched myself, and I did not
construct a single email address.
