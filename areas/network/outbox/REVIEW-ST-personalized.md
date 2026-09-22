# S&T personalized batch — 2026-09-22

35 drafts, all cleared `os/career/outreach`. Mean boilerplate share **5.1%**,
down from **29%** on the batch of 8 that was sitting in Gmail.

> **34 sendable, 1 held.** `micheal-brown` came out of the cold lane on 2026-09-22:
> Kenneth knows Dale, one of the two mutuals in his own note — Dale was his
> professor and is still on campus. That is a referral, not a cold email. The ask
> to Dale is at `areas/network/outbox/dale-referral-ask.md` and the cold draft is
> now the fallback. Do not send it in wave 4.

Source sheet: `C:\Users\lionelke\Downloads\S&T Networking.xlsx`
Queue: `areas/network/outbox/st-emails.json` · regenerate with `py -3 bin/network/st_line.py queue`
Backups: `areas/network/contacts-backup-2026-09-22/` · `S&T Networking.predupe-2026-09-22.xlsx`

---

## 1. Read this before the emails

**Your named dimensions came back almost empty.** Four research passes over 27
people, every published surface that would answer: personal sites, X, Substack,
GitHub, Goodreads, firm bios, university profiles, podcast show notes, race
results, alumni magazines, conference speaker bios, charity pages.

| dimension | hits / 27 |
|---|---|
| Tamil / Malayalam / South Indian heritage | **0** |
| any self-stated heritage at all | 2 (Tierens — Belgian; Mittal — studied engineering in India) |
| watches / horology | **0** |
| music | **0** |
| basketball | **0** |
| AI as a *personal* interest | **0** |
| weightlifting / gym | **0** |
| books they *read* | 0 (several books they *wrote*) |
| any athletics | 3 (Engbretson, Reyes, Rabe) |

That is not a research failure and it is not fixable by looking harder. These are
boutique and buy-side professionals at firms that publish credentials and nothing
else, and LinkedIn — where the personal layer actually lives — returns HTTP 999
to every unauthenticated read. **Two firms in the whole set publish hobbies at
all:** AmeriVet and Roberts & Ryan.

**So the hook that actually carries this lane is the improbable academic path.**
A Cornell agricultural economics degree under a small-cap book. A Fordham history
major running distressed. Chemical engineering into Fletcher into utilities
credit. Sociology into equity research. These are published, durable, and
genuinely fun to be asked about — and nobody else asks, because everybody else
asks about the desk.

**Where a real personal hook existed, it is used and it is the best thing in the
batch.** Five of them:

1. **Owen Engbretson** (NY Fed) — played lacrosse for Liberty High, Hillsboro OR.
   Named in the *Hillsboro News-Times*, 22 May 2019. You play lacrosse. The only
   true shared activity in 27 people, and it is a permanent published fact.
2. **Jessica Rabe** (DataTrek) — licensed skydiver who has written and said on
   Bloomberg Radio that skydiving and investing share risk management, process
   and knowing your limits. She was also on a research desk at 19.
3. **Anselmo Reyes** (AmeriVet) — his own firm bio lists free diving, hunting and
   kayaking next to algorithmic Treasury trading.
4. **Kimberly Unger** (STANY) — co-founded Human UPtions to put students in front
   of industry people, and **Seton Hall is on its published school list**. Your
   email is structurally the thing she built it for.
5. **Ken Freeman** (Rutgers) — philosophy minor under a 4.00 finance degree, and
   on record that *"The Rutgers student is perfect for Wall Street. We expect to
   work."* That is your thesis and your position, from someone who built a whole
   programme around it.

---

## 2. The ask, per seat — and why yours changed

`levels.json` forbids a `call` ask at **md**, and allows only `reply` at
**recruiter** and `unknown`. That is not a style opinion; it is the ratified
level model. A cold 15-minute request to an MD scores **zero** on level fit —
a 30-point component — and no wording recovers it. That single fact is why five
of your eight existing drafts fail the gate.

| seat | count | ask used |
|---|---|---|
| analyst | 6 | **15 minutes**, with a one-line fallback |
| faculty | 4 | **15 minutes**, with a one-line fallback |
| vp | 5 | a question |
| md | 19 | a question, or a Hall Street Fund speaker invitation |
| unknown | 1 | a question |

**Six carry the Hall Street Fund invitation** — your "only for the top few":
Kimberly Unger, Jodie Gunzberg, Dan Veru, Joseph Saluzzi, Jason Doneger, Cate
Clancy. An invitation arrives as status; a time request arrives as a cost. It is
the one ask an MD can say yes to cold, and a speaker who says yes gives you far
more than fifteen minutes.

**Every 15-minute ask is paired with a one-line fallback** ("One line is plenty
if not"). That is deliberate and it is not hedging: it drops the measured ask
cost from 15 minutes to 1, which is worth ~8 points of SIGNAL, and it gives the
recipient a way to say yes cheaply. The scorer flags "15 min" as the single most
standardized sentence in the published corpus — 7 independent publishers teach
it. It survives here only because everything around it is specific.

### Tier corrections

Four contacts were tiered `md`/`vp` and are university teaching staff:
`ken-freeman`, `edward-zychowicz`, `ionut-florescu`, `gideon-pell`. Retiered to
`faculty`, with `tier_basis` recorded. The forbidden-call rule on `md` exists
because campus recruiting owns a **bank's** process — that rationale does not
reach a professor's own office hour, and all four run a student pipeline as
their actual job.

---

## 3. Scorecard

Gate: MASS ≤ 40, SIGNAL ≥ 60, boilerplate < 25% (hard fail), word cap 100 (90 faculty).

| # | contact | seat | MASS | boiler | SIGNAL | addr | hook type |
|---|---|---|---:|---:|---:|---|---|
| 1 | owen-engbretson | analyst | 33 | 4% | 99 | verified | **lacrosse** |
| 2 | jodie-gunzberg | md | 1 | 2% | 99 | verified | founded the CFA NJ group + maths degree |
| 3 | anselmo-reyes | analyst | 32 | 4% | 94 | verified | **free diving** |
| 4 | gabe-russell | analyst | 36 | 4% | 94 | verified | Columbia sociology |
| 5 | ryuta-makino | analyst | 5 | 4% | 94 | verified | semis coverage |
| 6 | edward-zychowicz | faculty | 34 | 10% | 94 | verified | Hofstra SMIF ↔ Hall Street Fund |
| 7 | ionut-florescu | faculty | 27 | 6% | 94 | verified | cross-domain modelling |
| 8 | joseph-saluzzi | md | 9 | 11% | 94 | verified | *Broken Markets*, 13 yrs on |
| 9 | kevin-mcpartland | md | 6 | 4% | 94 | verified | RPI quant-finance advisory board |
| 10 | jason-doneger | md | 9 | 11% | 94 | **pattern** | HSF invitation |
| 11 | joseph-bracco | vp | 5 | 1% | 93 | **pattern** | positioning vs valuation |
| 12 | laurie-mcmullen | vp | 12 | 6% | 89 | verified | whole career in the Capital Region |
| 13 | cate-clancy | md | 4 | 1% | 88 | **pattern** | HSF invitation |
| 14 | michael-burgio | analyst | 4 | 2% | 84 | verified | A&D backlog thesis |
| 15 | matthew-burns | analyst | 3 | 7% | 84 | verified | municipal credit |
| 16 | ken-freeman | faculty | 34 | 6% | 84 | verified | **philosophy minor + non-target** |
| 17 | gideon-pell | faculty | 39 | 10% | 84 | verified | Imperial maths → CRO |
| 18 | mark-reichman | vp | 0 | 1% | 84 | verified | WashU international affairs |
| 19 | jessica-rabe | md | 3 | 0% | 84 | verified | **skydiving** |
| 20 | dana-peterson | md | 7 | 4% | 84 | verified | her Econ 101 professor |
| 21 | ingrid-tierens | md | 6 | 4% | 84 | verified | "don't be a bystander" |
| 22 | kimberly-unger | md | 8 | 14% | 84 | verified | **Human UPtions lists Seton Hall** |
| 23 | dan-veru | md | 5 | 4% | 84 | verified | already teaches student classes |
| 24 | tyler-gellasch | md | 0 | 0% | 84 | verified | Webster NY origin story |
| 25 | aadi-thayyar | md | 15 | 14% | 84 | **pattern** | **Chennai / Tamil** |
| 26 | micheal-brown | md | 12 | 5% | 84 | **pattern** | servicing decision |
| 27 | devin-fitzgerald | md | 5 | 0% | 84 | **pattern** | Lehman → wealth |
| 28 | mitchell-barnes | unknown | 7 | 7% | 74 | verified | CFA that went to policy |
| 29 | joe-gomes | vp | 12 | 6% | 74 | verified | Cornell agricultural economics |
| 30 | toby-shea | vp | 2 | 7% | 74 | verified | ChemE → Fletcher → utilities |
| 31 | christopher-hannon | md | 2 | 6% | 74 | verified | Fordham history → distressed |
| 32 | robert-bacon | md | 7 | 7% | 74 | verified | UBS GCM → boutique |
| 33 | hitesh-mittal | md | 11 | 2% | 74 | verified | CS first, finance second |
| 34 | jody-parker | vp | 7 | 0% | 74 | **pattern** | **coaching basketball** |
| 35 | helene-sing | md | 12 | 5% | 74 | **pattern** | where AI transformation breaks |

---

## 4. Before you send — the things that would embarrass you

These came out of the research and each one is a live trap.

- **Christopher Hannon — do NOT congratulate him on military service.** Roberts &
  Ryan is a Service-Disabled-Veteran-Owned broker-dealer, but **his own** service
  is nowhere published. The team page flags service for exactly one person and it
  isn't him. Getting this wrong at a veteran-owned shop is the worst error
  available in this batch.
- **Mark Reichman ≠ Marek Reichman.** Marek Reichman is Aston Martin's design
  chief and a published watch collector. Every "Reichman + watches" result is
  him. Different human.
- **Joseph Saluzzi's UNC Chapel Hill MBA is not basketball evidence.** He has
  never said he follows the programme. Same trap: **Laurie McMullen** went to
  Siena, a MAAC basketball school, and has never mentioned basketball publicly.
- **Robert Bacon** attended Howard. Howard is an HBCU; attending it is not a
  self-identification statement and is not used as one.
- **Ryuta Makino's** Japan research whitepaper is a coverage assignment, not
  heritage. A search summarizer also fabricated an entire fake background for him
  (Minnesota ChemE / MIT / Wharton — all false; he holds a BA in economics from
  NYU). Caught only because two sources disagreed.
- **Dana Peterson did not write "Mad World."** A search engine attached another
  author's book to her name.
- **Hitesh Mittal** studied at JNV University in **Jodhpur, Rajasthan** —
  northwest India, not South India. No Tamil/Malayalam identification exists.
- **Jessica Rabe** — never cite a jump count. It moves.
- **Ingrid Tierens** — the published detail about her moving into electronic
  trading at eight and a half months pregnant is real and is held back. Cold, it
  reads as surveillance.
- **Kimberly Unger** — her grandfather had ALS, which is why she works with the
  MDA. Held back. Opening a networking email with a family illness is a misread.
- **Joseph Bracco** raises money for St. Jude's. Held back for the same reason.

---

## 5. Your own notes — three need confirming

Rows 2–11 of the sheet are your hand-typed talking points. They carry **no source
URL**, and the previous drafts ignored all ten of them. They're used now, but:

- **Aadi Thayyar — "From Chennai, Tamil Nadu."** This is the single best hook in
  the entire lane and you're fluent in Tamil. Confirm where you read it before
  sending; the draft states it as fact about him.
- ~~**Micheal Brown — "Friends with Hank & Dale."**~~ **RESOLVED 2026-09-22.**
  Dale was Kenneth's professor and is still on campus. This contact is HELD and
  routed to `paddock`. The ask is in `dale-referral-ask.md` and it is made in
  person, not by email. **Hank remains unexamined** — if Kenneth knows him too,
  that is a second door, worked separately and never in the same conversation.
- **Jason Doneger** — your note says *"Head of Cash Sales trading"*; the sheet's
  Group column says *"Head of Americas ECM Syndicate."* These conflict. The draft
  uses the Group column. Confirm the seat.
- **Devin Fitzgerald — "Lehman Brothers."** Confirm. Naming a defunct employer
  wrongly is memorable for the wrong reason.

---

## 6. Addresses

| tier | count | status |
|---|---:|---|
| verified | 27 | sendable |
| **pattern (constructed)** | 8 | **verify before sending** |

All eight constructed addresses are the JPM cohort, built as
`firstname.lastname@jpmorgan.com`. None has ever been observed.

**`micheal.brown@` is almost certainly wrong** — the sheet spells the name
"Micheal", which reads like a typo for Michael. The draft uses
`michael.brown@jpmorgan.com`, but **both are guesses.**

A non-reply from a guessed address may be a bounce, and a bounce recorded as a
rejection teaches the outreach ledger the wrong thing about the message. The
eight JPM drafts are the most personalized in the batch; sending them into a
bounce wastes the only cohort that could teach you anything.

**Verification, ~10 minutes:** confirm JPM's current external format (it is not
uniformly `@jpmorgan.com` — `@jpmchase.com` also exists), then confirm the four
spellings you're least sure of. Do it before wave 4.

---

## 7. Send sequence

The lane has sent **zero** emails since instrumentation. Thirty-five at once from
a cold start is not a plan.

| wave | when | who | why |
|---|---|---|---|
| **1** | this week | owen-engbretson · ken-freeman · kimberly-unger · jessica-rabe · edward-zychowicz | strongest hooks, verified addresses, four different ask shapes — the widest read on what works |
| **2** | +1 week | the 5 remaining analysts + 3 faculty | 15-minute ask, highest reply likelihood |
| **3** | +2 weeks | the verified VPs and MDs | questions and the four verified HSF invitations |
| **4** | **after address verification** | the 7 remaining JPM | do not send these blind. **Micheal Brown is HELD** — he is a referral now, not a cold send. |

**Cadence.** The standing cap is 2 sends/week. I'd raise it to 5 for this batch
and say why: the cap was set when every message shared a scaffold with seven
others, and the risk it guarded against was two recipients comparing notes.
Mean boilerplate is now 5.1% and no two messages share an ask shape. Your
December clock costs more than the residual risk. **Your call — it's a change to
a standing rule, not mine to make.**

---

## 8. Two cleanup items

1. **The 8 old Gmail drafts are stale and four are truncated.** The
   `st-emails.receipt.jsonl` shows bodies saved at 103, 104, 105 and 108
   characters for Aadi, Cate, Joseph and Micheal — those are stubs, not emails.
   Delete all eight from Gmail before redrafting, or you'll send the old version.
2. **The sheet had 92 duplicate rows** — 23 people entered four times each. That
   was not cosmetic: `sheet_sync.cmd_export` keys by slug, so only the *last*
   copy of a duplicated person received CRM state and three stale rows sat above
   it. Deduped to 176 unique rows; every one of your hand-typed talking points
   survived. Backup at `S&T Networking.predupe-2026-09-22.xlsx`.

---

## 9. What is still open

- **LinkedIn is unread.** Every personal-signal gap above traces to the same
  wall: HTTP 999 on unauthenticated fetch. An interactive `extro` session —
  never headless, account risk, CLAUDE.md §6 — would read About sections and
  public activity for all 27 and would likely double the personal-hook yield.
  That is the single highest-value follow-up.
- **Three unmined surfaces** the sweep identified and could not open: Mitchell
  Barnes's X account (`@MitchellLBarnes`, HTTP 402); the Bloomberg *Masters in
  Business* episode with Joe Saluzzi (Ritholtz, March 2015, HTTP 403 — Ritholtz
  long-forms routinely open with childhood and origin); and Michael Burgio's
  possible Barclays S&T internship, which if confirmed is the most relevant fact
  about anyone in the batch and is currently unverified.
- **45 more people in the sheet have an address and no draft.** This batch took
  the 35 with a hook or your own note. The rest need the same treatment.
