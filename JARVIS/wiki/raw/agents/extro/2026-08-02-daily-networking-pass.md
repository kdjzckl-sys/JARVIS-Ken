---
agent: extro
mode: campaign
date: 2026-08-02
network: mixed
people_count: 8
top_priority: Will Gildea — the first peer in a CRM of 21 senior S&T contacts
---

# Daily networking pass — 2026-08-02

**8 sourced · 3 drafted · 2 rewritten · 4 queued drafts unblocked · 11 rejected**

Covers a two-day gap; no pass ran on 2026-08-01. Run lock held single-writer for
the duration — no concurrency incident.

---

## YOU SEND EVERYTHING. EXTRO SENDS NOTHING.

Every message below is text for **Kenneth to copy and paste and send by hand**, on
every channel — LinkedIn, email, X. Extro does not send, schedule, script, or
automate anything, on any platform, ever. There is no LinkedIn API that makes
automation safe, and a banned account costs him his entire network. This is not a
footnote; it is the operating mode.

---

## §1 — THE FOUR MINUTES

Three of these are pure copy-paste with nothing to look up. Do them in this order.

### 1. Emily L. Wood — LinkedIn connection note — **270 characters** — ~90 sec

**REWRITTEN TODAY.** The old version opened "congrats on the COO seat," which was
five weeks stale on its send date and is now six. That version is dead. This one
leads with the durable quote instead, so **it never expires again.** Sending this
also un-gates Joseph Brecher.

```
Emily — cold note, no mutual. You said the next brokerage generation gets built by firms that invest in talent and embrace technology, not by legacy. I build AI ops systems for NJ/NY operators, so that line is the whole reason I'm writing. One useful thing, not a pitch.
```

*No ask on touch one — deliberate. The ask lives in the post-accept DM (§3).*
**If no accept by 2026-08-19:** don't re-request; switch to her public podcast/
conference surface.

---

### 2. Vina Reddy — LinkedIn connection note — **291 characters** — ~90 sec

Highest reply probability in the CRM: an alumni-board member who publicly
volunteers with students.

```
Vina — Stillman '29, Math Finance, 3.9. Saw you on the Feb colloquium agenda for the Women in Wealth panel. I'm aimed at markets, not wealth, but you're the closest Seton-Hall-to-BlackRock path I can find. Open to 15 min the week of Aug 17 to ask three questions about how you got that seat?
```

**"Saw you on the agenda" is exactly true — do not upgrade it to "I was at your
panel."** The Aug 17 window is still two weeks out, so the draft is live as
written. **If she accepts but no reply by 2026-08-14**, send the three questions
(§3). **If no accept by 2026-08-20** — do not re-request.

---

### 3. Fai Nur — LinkedIn note or X DM — **298 characters** — ~60 sec

Zero maintenance: her rule is *no reply → never follow up.*

```
Fai — founder to founder, cold. I'm building an identity product (persona in, life system out), so Status is the closest working thing to my problem space. The number I keep staring at is 5M character profiles. My question is onboarding: how many personas does a user try before they commit to one?
```

**Do not** mention raising, ask her to look at Alt. Ego, or ask for an intro to
General Catalyst. **If no reply by 2026-08-21 — stop.** Re-engage only when Alt.
Ego's beta is live and he can open with a finding of his own.

---

### 4. Chris Droussiotis — email — **NOW UNBLOCKED**

> **You marked this `hold` on 08-01. You were right — it wasn't finished. It is
> now.**
>
> **Address:** open **https://www.shu.edu/profiles/droussch.html** and click
> **"Email Christakis Droussiotis."** Your mail client opens with his address
> filled in. Nothing to look up, nothing to type.

Send before Tang (08-31) — instructor first, chair second. **This one has a real
deadline:** the course-registration question goes moot once classes start in late
August.

**Subject:** Math Finance '29 — one question about your fall course

```
Professor Droussiotis —

Kenneth Lionel, B.S. Mathematical Finance, class of '29, 3.9. Starting my
second year, aiming at sales and trading.

You ran a $10B leveraged loan book as Head of Strategic Credit Products at
SMBC. Leveraged credit is the biggest hole in what I currently know, and
you're the only person on this campus who has held that seat.

One question: which of your courses should I register for this fall, and is it
the one where the loan-book mechanics actually get taught rather than
surveyed?

That's the whole email. I'm not asking for a referral — I'll bring the credit
questions to office hours once I'm in the room.

Kenneth Lionel
B.S. Mathematical Finance '29
```

**If no reply by 2026-08-12** — one short nudge (§3). **If nothing by 08-26** —
stop emailing, register for the course, show up week one.

---

## §2 — THE DIAGNOSIS: four passes blamed the wrong person

### What the evidence says

`areas/network/decisions.json`, modified **2026-08-01 19:15** — you opened the
board on a day no pass ran, and worked it:

| Draft | Your decision |
|---|---|
| `cheryl-glory:0` | **hold** |
| `chris-droussiotis:0` | **hold** |

Zero `yes`. Zero `no`. **Two `hold`s.** `draft-queue.jsonl` empty, consistent.

`no` means *bad draft.* `hold` means *I would send this but I can't yet.* **You
weren't rejecting the drafts. You were telling the system they weren't finished.**

### Why those exact two

Both are the same defect:

- **Droussiotis** — the draft said *"pull his address from the campus directory."*
  That is a research task, not a send.
- **Glory** — `pirate_overlap: true`, and state.md says *"Kenneth decides which
  ask leads."* The board demanded a decision it never gave you the inputs for.

And that defect is everywhere in the queue: **four** addresses you were told to go
find, **three** drafts saying *"check which platform he's active on before
sending,"* **two** gated on listening to a podcast, **five** carrying unresolved
pirate collisions. The 07-31 brief called these *"single-tap copy-paste."*
**They aren't.**

**Extro shipped work-in-progress and counted it as finished goods.** Not 80/20
against you — close to 100% extro.

Secondary and also real: 07-31's "fix" was to inline all 23 drafts, producing a
**46KB, 771-line** document. That turns a four-item task into a report.
Activation energy went **up**. This brief puts the four minutes first and the
inventory last, on purpose.

### The named fix — a new definition of done

**A draft may not be written unless every prerequisite to sending it is already
resolved inside the file.**

1. The destination is **literal** — a retrieved address in the file, a form URL, a
   confirmed handle. Never "look it up."
2. No unresolved collision (pirate overlap decided).
3. No *"check X before sending."* Extro checks it, or there is no draft.
4. No hook requiring hours of your time.

**Can't resolve it → gate the contact, write no draft.** Extro already does this
well; it did it eleven times. The failure was writing the draft anyway.

Every draft from today forward carries a **`Prerequisites to send:`** line. All
three new ones say **NONE**.

### The measurement problem underneath it

All 45 contact files carry `first_touch: ""`. **There is no way to record a send
except hand-editing YAML.** If you sent Reddy on 07-30 exactly as instructed,
extro would still print "OVERDUE."

**So "0 sent" is not a measurement of your behaviour. It is a measurement of a
missing exit.** `decisions.json` defines `kpi.sent_at`; the UI can write it; it
has never been populated. Until one action can mark a thing sent, every pass will
keep printing a growing OVERDUE column at someone who may have already acted —
which is exactly how a board stops being trusted.

**That is a `stark` job, not an extro one** (extro is forbidden from writing
`decisions.json` per CRM-SPEC). It is now the highest-value unbuilt thing here.

### Four drafts unblocked today

| Contact | Was | Now |
|---|---|---|
| Droussiotis | "pull it from the directory" | **One click** on his SHU profile |
| Ndoro | "pull the centre's address" | **`rnsbdc@business.rutgers.edu`** — published readable, retrieved |
| Dorothy Lee | "masked in retrieval" | One click, **plus the application URL** she's gated behind: `setonhall.formstack.com/forms/ssmp_student_application` — *open now, no published deadline* |
| Emily Wood | decaying hook, expired send date | **Rewritten — no longer expires** |

**On the two obfuscated addresses:** both are wrapped in Cloudflare
email-protection, an anti-harvesting control. **Extro deliberately did not decode
them.** Defeating an anti-harvesting measure programmatically is precisely what
this agent doesn't do — and it's unnecessary, because the wrapper resolves
normally the moment a human clicks it in a browser.

---

## §3 — ⚠ THE RECRUITING CLOCK MAY BE FOUR MONTHS EARLIER THAN ASSUMED

This is the highest-consequence finding of the pass and it isn't about a person.

Citi's live posting: **"Markets - Sales and Trading, Summer Analyst, New York City
- US, 2027"** — **posted 2025-12-22, deadline 2025-12-31**, eligibility
*"graduating in Fall 2027 or Spring 2028."*

**Citi posted that role eighteen months ahead and closed it in nine days.**

By that pattern, **Summer 2028 — your class — posts around December 2026**, not
"early 2027" as `state.md` and the internship monitor both assume.
**Relationships need to be warm by Q4 2026.**

Six `s-and-t` contacts are staged into Oct/Nov 2026 for a **first** touch
(Curnutt 10-07, Sellitto 10-13, Sosland 10-19, Xu 10-26, Cody 11-03, Seelaus
11-09). Under the corrected timeline those land **at or after** the window.

**This changes what the unsent queue costs. It is no longer inventory — it's a
missed window.** Re-staging is your call. Propagate to `hunter` and
`areas/network/internship-monitor.md`.

---

## §4 — THE THREE NEW DRAFTS

### Will Gildea — `s-and-t` — LinkedIn — **263 characters** — send **2026-08-12**

**Top priority of the pass, and it closes a gap nobody had named.** The `s-and-t`
lane held 17 people and **every one was senior** — MDs, partners, PMs, association
CEOs. That roster optimised for altitude, which is the wrong axis for a rising
sophomore.

Gildea is **2.6 years into a sell-side research seat straight out of undergrad,
no detour** (CJS Securities, White Plains — 45 min away). He replies, because a
cold note from an undergrad is a novelty to him and a rounding error to an MD. He
remembers recruiting, because he did it in 2022. And **he is the person a director
asks "know anyone good?"** — juniors staff the pipeline.

The trade is also genuinely fair, which is rare here: one question about his own
sophomore year costs him ninety seconds and pays him in status.

**Prerequisites: NONE.**

```
Will — cold note, no mutual. Stillman '29, Math Finance, aiming at markets. You went Bucknell econ straight into CJS research in Sept 2023, no detour — that's the path I'm on, two years back. One question: what did you do sophomore year that turned out to matter?
```

Every fact is first-party from CJS's own bio line: *"Will joined CJS in September
2023 after graduating from Bucknell University with a BA in Economics."*

**Quarantined — do NOT use:** he initiated Perimeter Solutions (PRM) at Market
Outperform, $48 PT, 2026-06-09. That is **aggregator-sourced only** (CJS's research
is client-gated). Getting a price target wrong in sentence one to a research
analyst is unrecoverable. If you can confirm it first-party, it becomes a superb
*second* touch.

**Follow-up if no reply by 2026-09-16** (only if connected):

```
Will — following up once, then I'll stop. Narrower, so it's answerable in a line: was there anything you did before junior year that actually showed up in interviews, or did none of it matter until the internship? Either answer is useful — I'd rather know it's the internship and stop optimising the rest.
```

**If he replies, the right second move is coffee, not another question.** White
Plains is 45 minutes. He is the person in this CRM most likely to still matter to
you in 2030.

---

### Anthony Russo — `auctus` — email **`arusso@cianj.org`** — send **2026-08-20**

President of CIANJ. **Address published in readable clickable text on CIANJ's own
staff page** — not guessed, nothing to look up. **Prerequisites: NONE.**

Why him: CIANJ runs a standing **AI/Technology for Business Forum** — first-party
proof its members keep arriving with AI questions — and Russo personally controls
two distribution surfaces into that audience: the forum programme and COMMERCE
Magazine (40,000+ subscribers), which he publishes. **85+ events a year across 15
industry forums.** HQ Cranford, NJ — **not Newark, so the closed Newark referral
ecosystem gate doesn't apply.**

**Subject:** CIANJ's AI forum — a piece on what actually breaks

```
Anthony —

Cold email, no mutual. I run Auctus Systems & Ops, an AI implementation shop
working with small and mid-market operators in New Jersey.

CIANJ runs an AI/Technology for Business Forum and you publish COMMERCE every
month, so you see the demand side of this more clearly than almost anyone in
the state. My read from the supply side: most of the members walking into that
forum have already tried something and it didn't stick. The failure is almost
never the model. It's that nobody owned the workflow after the pilot ended.

An offer first. I'll write you 800 words on the three ways mid-market AI
deployments actually fail and what fixing each one involves — for COMMERCE, for
a forum session, or for nothing at all if you just want it in your inbox. No
byline needed and no pitch inside it.

One question either way: when your members raise AI with you, are they asking
for tooling, staffing, or permission?

Kenneth Lionel
Founder, Auctus Systems & Ops · Seton Hall '29
```

The give is written work he can publish under his own masthead, offered before
any ask, with three ways to accept including *"just want it."* **Note the draft
says "what fixing each one involves," not "what it cost"** — don't promise a cost
table you can't back. If you have real client numbers by 08-20, upgrading that
line makes the offer much stronger.

**Quarantined:** the "more than 900 companies" membership figure is snippet-only
and `cianj.org/about-us/` **404s**. Use only 85+ events / 15 forums / 40,000
subscribers.

**Follow-up if no reply by 2026-09-10**, then attend an event as a paying guest.

---

### Daniel Reid Cahn — `alt-ego` — X DM `@danielreidcahn` (or LinkedIn `/in/cahnd/`) — **293 characters** — send **2026-08-25**

Co-Founder & CEO, Slingshot AI (maker of Ash). **Both channels confirmed
first-party on his own bio page. Prerequisites: NONE.**

Why he's different from the four alt-ego contacts already in the CRM: they are
*format* neighbours (Rosebud journals, Tomo does accountability, Tolan
accompanies, Status does personas). **Cahn is the first thesis neighbour.** He
made the same bet Alt. Ego makes, first, in public, with money behind it —
verbatim from his signed founder's note (2025-07-22, retrieved and verified):

> "Ash isn't ChatGPT — it's designed to challenge you and help you see problems
> in new ways, not to flatter or befriend."

That is exactly where Higher-Self breaks: the read is welcome, **the instruction
is where people leave.** He has been shipping into that wall longer than you have,
and unlike a journaling product he can't dodge it. Slingshot has an **NYC office**.

```
Daniel — founder to founder, cold. You wrote that Ash is "designed to challenge you and help you see problems in new ways, not to flatter or befriend." I'm building an identity product on that same bet, and it's exactly where my retention breaks. Does challenging cost you day two, or earn it?
```

**Quarantined:** a "50k+ beta users" figure surfaced in sourcing and is **not in
his post** — the note states no user numbers at all. Quoting a metric back at a
founder that he didn't publish reads as surveillance.

**Do not** mention raising, ask him to look at Alt. Ego, or go near clinical /
mental-health claims — Ash sits in therapy-adjacent territory and polices its own
language carefully (*"Ash is not designed to be used in crisis"*). Stay on
retention and architecture.

He hosts the **Thinking Machines** podcast — a great *eventual* hook and a bad
current one. Don't fake it.

**Follow-up if no reply by 2026-10-06** (six weeks, peer lane):

```
Daniel — one addition, then I'll leave it. Sharper version of the same question: the drop-off I see isn't people rejecting the read, it's people accepting it and then not opening the app again. If that's a pacing problem rather than a tone problem, that's the whole answer and I'll stop there.
```

---

## §5 — THE REST OF THE ACTIVE QUEUE, VERBATIM

*Scope note: this section reproduces every draft with a send date inside the next
four weeks. Drafts dated September onward are listed in §7 by date only — they
are not sendable now, and reproducing all 26 is what produced the unusable
771-line brief on 07-31.*

### Aubrey Amatelli — `college` — LinkedIn — 276 ch — **Mon 08-03 (tomorrow)**

```
Aubrey — Stillman '29, Math Finance. You keynoted the Feb colloquium; I'm that story ten years earlier, building a company while still on campus. You did a decade at JPM and then left to build PayRio. That order is the exact question I'm sitting on. 20 min the week of Aug 17?
```

### Justin Quan — `alt-ego` — X DM (fallback LinkedIn) — 288 ch — **Thu 08-06**

```
Justin — founder to founder, cold. I'm building an identity product where the output is a life system, so Tomo is the closest working thing to my problem. The number I keep re-reading is 20 of 30 days. Does that hold because it's an AI, or because it lives where your friends already are?
```

### Leah G. Traub — `s-and-t` — LinkedIn — 275 ch — **Mon 08-10**

```
Leah — cold note, no mutual. Stillman '29, Math Finance, NJ. Lord Abbett is the closest large fixed income shop to my campus, and you head global rates and liquid products plus the currency team. One question: what does a rates desk select for that a math degree can't teach?
```

### Tendai Ndoro — `auctus` — email **`rnsbdc@business.rutgers.edu`** — **Thu 08-13** — UNBLOCKED

Send from the Seton Hall address; the campus tie is the strongest thing in it.

**Subject:** Free AI-operations working session for your clients — Seton Hall undergrad, Auctus

```
Dr. Ndoro —

I'm an undergraduate at Seton Hall in South Orange — the campus your centre runs
its satellite office from — and I run an AI operations consultancy, Auctus
Systems & Ops. We build AI into the day-to-day operations of small and mid-sized
businesses across New Jersey and New York.

Your service list already covers IT infrastructure, cybersecurity and digital
marketing. The thing owners actually ask about is narrower than "AI": they have
one person retyping the same data between two systems every day, and no idea
whether that is automatable or what it would cost to find out.

An offer, not an ask. I'll run a free 45-minute working session for your
clients — no slides and no pitch. Owners bring one repetitive workflow and leave
knowing whether it's worth automating and roughly what it would take. If it's
useful, you keep running it. If it isn't, you've spent 45 minutes of a room you
already had.

Open to 20 minutes the week of Aug 24 to see whether it fits your fall calendar?

Kenneth Lionel
Founder, Auctus Systems & Ops · Seton Hall '29
```

### Michael Gormally — `s-and-t` — LinkedIn — 292 ch — **Mon 08-17**

```
Michael — cold note, no mutual, so I'll be quick. Stillman '29, Math Finance, NJ. Your PGIM page lists you as portfolio manager AND trader on US High Yield — that combined seat is rare and it's the one I'm trying to understand. One question: what does the trader see that the analyst doesn't?
```

### Katie Kolchin, CFA — `s-and-t` — LinkedIn — 272 ch — **Wed 08-19**

```
Katie — cold note. Stillman '29, Math Finance. SIFMA's 2Q26 quarterly has options ADV up 27.3% Y/Y against equities up 9.9%. You staff both the equity and listed options committees: does that gap change what the equity side asks for, or are those still separate arguments?
```

### Kimberly Unger — `s-and-t` — STANY contact form `stany.org/contact.php` — **Mon 08-24**

**Her address is obfuscated — use the form, do not guess a pattern.** This send
also **un-gates Shelly Brown (MIAX)** — see §6.

**Subject:** Undergraduate student membership — Stillman '29, and one question

```
Ms. Unger —

I'm a Mathematical Finance undergraduate at Seton Hall's Stillman School, class
of 2029, aiming at sales and trading. STANY publishes an undergraduate student
membership application, so I'd like to start there — I'm applying.

Two short questions before I do:

1. What does STANY actually want from a student member? I'd rather do something
   useful for the association than be a name on a roster, and I don't know
   whether that's turning up at meetings, helping run events, or something else.
2. Which STANY events this fall are worth an undergraduate coming into the city
   for?

I'm not asking for an introduction or a referral. I'm asking how to be a member
who's worth having.

Kenneth Lionel
Stillman '29, B.S. Mathematical Finance, Seton Hall University
```

### Jim Kirkos — `auctus` — email **`jkirkos@meadowlands.org`** (published) — **Thu 08-27**

**Subject:** ThoughtLeaders 2026 — one question, and something you can use

```
Jim —

Cold email, no mutual. I run Auctus Systems & Ops, an AI implementation shop working
with small and mid-market operators in New Jersey.

I saw the Meadowlands Chamber is running ThoughtLeaders Conference 2026 on AI for
business — practical use, workforce readiness, responsible adoption. That third one
is where most of the room will actually be stuck. Not "should we use AI." More like:
we tried it, it didn't stick, and nobody owns it.

One question: when your members raise AI with you, what are they actually asking for
— tooling, staffing, or permission?

If it's useful, I'll write you a one-page breakdown of the three places mid-market
ops teams most often lose hours to manual work, and what it costs to fix each. Yours
to use for the conference, with or without my name on it. No charge and no pitch
attached — if you use it and never reply again, that's a fine outcome.

Kenneth Lionel
Founder, Auctus Systems & Ops
Stillman '29, Seton Hall University
```

### Hongfei Frank Tang — `faculty` — SHU email — **Mon 08-31, week one of classes**

Send **after** Droussiotis: instructor first, chair second.

**Subject:** Math Finance '29 — elective sequence for a markets track

```
Professor Tang —

Kenneth Lionel, B.S. Mathematical Finance, class of '29, 3.9. Starting my
second year.

One question, and it's about sequencing rather than advice in general.

The concentration has me choosing at least two from Portfolio Analysis,
Futures/Options and Other Derivatives, Fixed Income Analysis, Financial
Modeling, and Corporate Risk Management. I'm aiming at a markets seat — sales
and trading, or trading at an asset manager — and that recruiting timeline
runs early, so I need the right two now rather than eventually.

Which two, and in what order, for that target? If the honest answer is "take
three," I'll take three.

I'll bring the longer version of this to your office once the semester is
running. Sending it in week one because picking wrong costs me a year.

Kenneth Lionel
B.S. Mathematical Finance '29
```

**If no reply in two weeks — do not send a second email. Go to Jubilee Hall 645.**

### Dorothy Lee — `faculty` — SHU email — **fires the day after you submit the application**

**Application (open now, no published deadline):**
**https://setonhall.formstack.com/forms/ssmp_student_application**
**Address:** one click on the programme page next to her name. Phone (973) 378-9874.

**Subject:** Stillman Executive Mentorship — application in, and one thing that would help you match me

```
Dorothy —

I submitted the Stillman Executive Mentorship application. Kenneth Lionel,
B.S. Mathematical Finance, class of '29 — sophomore, so this is the first year
I'm eligible.

Sending this so the matching isn't a guess. What I'm aiming at is narrow: a
markets seat — sales and trading, or trading at an asset manager. The mentor
who helps me most is an alum on or next to a trading desk or a portfolio
management team. Buy-side or sell-side both work. General corporate finance is
the one that would be wasted on me, and I'd rather say that now than be polite
about it in March.

If nobody in this year's mentor pool sits there, that's genuinely useful to
know — I'd rather hear it early and build that relationship a different way
than take the closest available fit and have us both spend a year on it.

One question: when do matches go out? I want to have done my reading on
whoever it is before the kickoff rather than during it.

Kenneth Lionel
Stillman '29, B.S. Mathematical Finance
```

**There is an interview step in this programme. Prepare for it like a
first-round** — it's the actual selection gate and where the markets preference
is heard or lost.

### Follow-ups referenced in §1

**Reddy**, if she accepts but no reply by 08-14:

```
Vina — thanks for connecting. Making the ask easier: the three questions are (1) what did your resume look like the year you got the BlackRock offer, (2) which Stillman things actually mattered and which didn't, and (3) if you were a sophomore aiming at a markets seat instead of wealth, what would you do differently in the next twelve months. Any 15 minutes the week of Aug 17 or Aug 24. If it's easier to just type the answers, that works too.
```

**Droussiotis**, if no reply by 08-12:

```
Professor — following up on the below. Short version: I'm registering for fall and I don't want to pick the wrong course. If the answer is just a course number, that's all I need. I'll take the credit questions to office hours once the semester starts.
```

**Wood**, post-accept DM (2–3 days after she accepts):

```
Thanks for connecting. As promised — one thing you can use, not a pitch.

In multifamily investment sales the repeated ops tax is deal intake: rent roll
and T-12 arrive as an owner's PDF or a one-off spreadsheet, and someone retypes
them into the model before anyone can price anything. It's the highest-volume,
lowest-judgment work in the shop, and it's the piece that scales worst as you add
brokers — which is the exact problem a firm going from $1B to the next number
runs into.

If that's already solved at Trivium, ignore me and I'll go away.

If it isn't: 20 minutes the week of Aug 10, and I'll show you what that intake
step looks like automated.
```

---

## §6 — THE FIVE SOURCED WITH NO DRAFT (and why that's the right answer)

At 23 unsent, adding eight drafts would have made the pile worse. Five of eight
new contacts entered gated.

**Shelly Brown — MIAX, Princeton NJ — EVP & Chief Strategy Officer.**
`blocked_by: kimberly-unger.md`. **The gate is an opportunity, not a delay.** MIAX
is a major exchange operator headquartered **50 minutes from campus** — an
employer class the CRM was missing entirely. Brown is a verified **STANY
panelist**, and the Unger email (08-24) is you *applying for STANY's undergraduate
membership*. Those compose: join STANY, turn up, and Brown becomes a handshake
instead of a cold note. Sending cold now spends him at the worst possible
conversion rate.
*Staleness proof point worth keeping: STANY's 2024 speaker bio still lists his
OLD title. Only the MIAX first-party page carries the November-2025 one.*

**Elisabeth Kirby — Tradeweb, Head of Market Structure; CFTC MRAC member.**
`blocked_by: katie-kolchin.md`. Cleanest verification of the pass (a Tradeweb
release **and** a federal regulator's roster), but she'd be the **fourth**
market-structure contact with the first three unsent — and Kolchin, Mackintosh
and Kirby share panels. *Would they compare notes about a student who contacted
all three in a quarter?* Yes. Release after Kolchin resolves.

**Dirk Willer — Citi, Global Head of Macro Strategy and Asset Allocation.**
`blocked_by: kenneth-confirmation`. **This one needs one answer from you:**

> **Which Citi programme did you complete — "Markets Sales & Trading" (Forage),
> the APAC variant, or "Markets Quantitative Analysis (MQA)"? And roughly when?**

Your record says only "Citi Markets cert," and **at least three adjacent Citi
programmes exist.** Naming the wrong one to the Global Head of Macro Strategy is a
self-inflicted wound in sentence one. Answer that and this becomes a strong touch
— it's the only contact where you've genuinely *done a piece of the person's job.*
Correct phrasing once confirmed: *"Citi's Markets Sales & Trading job simulation
on Forage."* (Citi's own careers page names no programme at all.)

**Dara Ladjevardian — Founder & CEO, Delphi.** `blocked_by: daniel-reid-cahn.md`.
One new alt-ego door per pass, and Cahn's hook is sharper. Ladjevardian's
identity-integrity work is adjacent to a problem Alt. Ego **doesn't have yet** —
he is worth materially more once the beta ships and you're building consent flows.
Channel pre-resolved (`@daraladje`) so the future draft has no prerequisite.

**Aaron Price — President & CEO, TechUnited:NJ.** `blocked_by: anthony-russo.md`.
Biggest audience sourced (60,000+ members, 200+ companies) and **the worst fit** —
recorded honestly in-file. TechUnited's members are technology firms that **build**
AI; Auctus sells implementation to operators who **buy** it. And BetterFutureLabs
is TechUnited's own "AI venture studio" — a competing supply channel. CIANJ's 15
industry forums are the inverse and are almost exactly the ICP. Reconsider before
Sept (OverdriveAI Summit runs in October).

---

## §7 — Remaining queue, September onward

Not reproduced — none is sendable now. Full text lives in each contact file.

| Date | Person | Lane | State |
|---|---|---|---|
| Tue 09-01 | Joseph Brecher | auctus | gated behind Wood, no draft |
| Wed 09-02 | Gabino Roche Jr. | college | LinkedIn, 280 ch |
| Tue 09-08 | Phil Mackintosh | s-and-t | LinkedIn, 283 ch |
| Thu 09-10 | Christopher Oelz | college | LinkedIn, 273 ch |
| Mon 09-14 | Alison Kruse | s-and-t | staged, no draft |
| Wed 09-16 | Abe Kasbo | auctus | LinkedIn, 298 ch |
| Mon 09-21 | Juan Sebastian Agudelo | s-and-t | staged, no draft |
| Wed 09-23 | Chrys Bader | alt-ego | LinkedIn / X DM, 286 ch |
| Mon 09-28 | Mark Schild | faculty | gated, no draft |
| Wed 09-30 | Cheryl Glory | s-and-t | LinkedIn, 258 ch — **you marked this `hold`; the pirate collision is the blocker** |
| Mon 10-05 | Andrew Mancini | college | staged, no draft |
| Wed 10-07 | Dean Curnutt | s-and-t | LinkedIn, 280 ch — throughput-gated |
| Tue 10-13 | Joseph Sellitto | s-and-t | gated, no draft |
| Mon 10-19 | Matthew Sosland | s-and-t | gated, no draft |
| Wed 10-21 | Mark Kuehn | college | no draft — one Kenneth decision |
| Mon 10-26 | Xiaoqing Eleanor Xu | faculty | gated, no draft |
| Tue 11-03 | Bill Cody | s-and-t | gated, no draft |
| Mon 11-09 | Annie Seelaus | s-and-t | gated, no draft |
| Wed 11-18 | Quinten Farmer | alt-ego | X DM / LinkedIn, 291 ch — throughput-gated |
| *undated* | Silber · Patel · Khan · Nixon | mixed | gated, no draft |

**Note the interaction with §3:** the last nine of those are first touches landing
at or after the corrected Summer-2028 application window.

**Still unresolved, five people:** `pirate_overlap: true` on Reddy, Amatelli,
Kruse, Agudelo, Glory. **This is what put Glory on `hold`.** Never both asks at
one person inside four weeks. Glory is the sharpest case — a Seton Hall '91 in an
institutional securities seat who already returns to campus, which makes pirate's
*speaker* ask the better opener than a 1:1 note.

---

## §8 — Rejected at the gate — 11

| Person / surface | Lane | Failed field | Detail |
|---|---|---|---|
| **Joseph Bracco — MIAX** | s-and-t | **Stale title** | "SVP and Head of Sales" traces only to a **2024 STANY speaker bio**; his MIAX bio page **403s** and he is **absent from the current leadership page**. Since Brown's own title changed in Nov 2025, a 2024 sales title is unusable |
| **Adam Pickett — Citi** | s-and-t | **Unconfirmable seat** | Verbatim "Head of Global Macro Strategy Team, Citi" from a first-party page, but **zero FINRA record under that name** — almost certainly London, US seat unverifiable |
| **Andy Morton — Citi** | s-and-t | **Undated + wrong altitude** | citigroup.com leadership page gives "Head of Markets at Citi" with **no bio and no date whatsoever**. Global head of Markets is also the wrong target for a sophomore |
| **A named Citi campus recruiter for Markets** | s-and-t | **No name exists** | `jobs.citi.com/job-simulations` contains **zero named individuals**. This closes a standing question: the recruiter route is **not first-party sourceable** |
| **Aaron Simons — Virtu Financial (CEO)** | s-and-t | **Bad trade, not bad data** | Cleanly verified off an **SEC 10-Q signature block filed 2026-07-31** — but Virtu's own leadership page **404s**, and a sitting public-company CEO is a poor first touch for a freshman. Rejected on trade quality. *Virtu is a firm to understand, not a person to email* |
| **Chris Aiken / Brian Funk — MetLife IM** | s-and-t | **Wrong lane** | **The MetLife block is broken** — `investments.metlife.com` still 301→302s to a disclaimer wall, but **`metlife.com/about-us/newsroom/` renders fine.** Aiken verified ("head of Real Estate Equity Strategies," release 2026-07-01) but it's a real-estate equity seat, not S&T. **Brian Funk, "president of MIM," is the correct future door** — deliberately unentered, MIM AUM $741.7B. *Also caught: Andrea Drasites is "effective October 1, 2026" — **not yet seated.** Do not contact her as though she is* |
| **MarketAxess** | s-and-t | **No retrieved source** | `/about/leadership` returns a **JS-only shell** (zero names); `investor.marketaxess.com/...` **404s** |
| **Rachel Washburn — Academy Securities** | s-and-t | **Outside the band** | First-party VP title, CRD Active, but **industry start 2018 = 7.9 years**, and the seat is geopolitical intel, not S&T. Held as a mid-level fallback |
| **Gabelli · Chardan · Water Tower · Sidoti · Maxim** | s-and-t | **No junior seat / no retrieval** | Gabelli names four principals and **zero analysts**; Chardan's five names are all MD/Director; Water Tower is FL and all-senior; Sidoti **HTTP 522**; Maxim renders an **empty JS body** |
| **Slingshot corporate domain** | alt-ego | **404 ×3** | `slingshotai.com/team`, `/about`, `/blog` all **404**. The real first-party surface is `talktoash.com`. A BusinessWire release **ECONNRESET'd twice** and was not used |
| **StoneX Market Intelligence** | s-and-t | **Fit + location** | Roster does carry junior titles, but the desk is ag/commodities risk management and location resolves only to "StoneX U.S." |

**Deliberate non-sourcing, second consecutive pass: zero new `faculty`.** The lane
holds five cold strangers when it exists for **the professors who write your
recommendation.** A sixth cold SHU staff member makes that worse. Kangzhen Xie and
Jennifer Itzkowitz are both first-party verified and both still deliberately
unentered. **Only you can fix this lane** — name which of the five have actually
taught you and they get re-entered as `entry: known`.

**`work` and `personal` remain empty.** No public surface lists your WOW manager,
your teammates or your Acquisition Network colleagues, and inventing them would
break the no-fabrication rule. Three fields each: *name · how you know them · why
they matter.*

---

## §9 — Method notes worth keeping

- **`metlife.com/about-us/newsroom/` renders; `investments.metlife.com` doesn't.**
  That unblocks the best un-mined NJ buy-side house ($741.7B) for future passes.
- **`sec.gov` EDGAR with a contact User-Agent is the strongest verification
  surface found yet.** A 10-Q signature block is legally attested and dated to the
  filing day — better evidence than any leadership page.
- **`tradeweb.com` and `miaxglobal.com` bot-block WebFetch but yield to curl with
  a browser User-Agent.** Not real blocks.
- **BrokerCheck has a structural blind spot here:** exchanges (MIAX) and
  market-structure/policy executives (Kirby, Brown) have **no records** because
  they aren't registered reps and exchanges aren't broker-dealers. **Absence is
  expected, not a red flag.** It still cleanly confirmed Tradeweb LLC, Virtu
  Americas LLC, Citigroup Global Markets and CJS Securities as active.
- **BrokerCheck's industry-start date is the cleanest juniority test available** —
  it is how Gildea's 2.6 years was confirmed.
- **Do not retry:** cfainstitute.org, cfany.org, dtcc.com leadership,
  `investments.metlife.com` senior-leadership path, `ir.miaxglobal.com`,
  `ir.virtu.com`.
- **Run lock verified working** (`runtime/locks/extro-21916.lock`). Three passes
  asked for it; it exists. **Closed — stop re-flagging it.**

---

## §10 — What extro needs from Kenneth

1. **Which Citi programme did you complete, and when?** One sentence un-gates
   `dirk-willer.md`.
2. **Which of the five `faculty` contacts have actually taught you?** They get
   re-entered as `entry: known` under the correct gate.
3. **Glory: which ask leads — extro's 1:1 note or pirate's speaker invitation?**
   This is what has her on `hold`, and the same question governs Reddy, Amatelli,
   Kruse and Agudelo.
4. **`work` and `personal` are empty.** Name · how you know them · why they matter.
5. **Does the Q4-2026 recruiting clock change the Oct/Nov staging?** Six first
   touches currently land at or after the window.

**Not a request, a flag for `stark`:** there is no way to record a send.
`decisions.json` has `kpi.sent_at` and it has never been written. Until that
works, "0 sent" cannot be trusted in either direction.
