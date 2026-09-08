---
agent: extro
mode: campaign
date: 2026-09-08
network: s-and-t
people_count: 5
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

### Session limit reached

The session exhausted its **200-call WebSearch budget**. PGIM, Deutsche Bank, PwC and
the Big Four were still being swept when it ran out, so their coverage in this pass is
incomplete — not empty because nothing exists, but incomplete because I ran out of
searches. PGIM in particular has a working first-party bio-URL pattern
(`pgim.com/us/en/individual/about-us/biographies/investments/<name>`, proven by
`michael-gormally.md`) but no enumerable index, so names must come from search. **That
is the first thing to resume next session.**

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
