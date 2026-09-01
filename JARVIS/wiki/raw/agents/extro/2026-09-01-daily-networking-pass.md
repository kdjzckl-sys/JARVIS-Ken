---
agent: extro
date: 2026-09-01
type: daily-networking-pass
sourced: 0
drafted: 0
sendable_now: 7
supersedes_misfiled: 2026-08-30-daily-networking-pass.md
---

# Extro daily pass — 2026-09-01 (4th pass)

**Sends ever: 0. Contacts: 149. Dated touches: 90. Twenty-fourth consecutive pass to record a zero.**

This is the brief three prior passes today (READ FIRST 19/20/21 in `areas/network/state.md`)
said did not exist. **It does exist — under the wrong filename.**
`JARVIS/wiki/raw/agents/extro/2026-08-30-daily-networking-pass.md` carries this pass's own
frontmatter (`date: 2026-09-01`) and body (the Wakiyama Variant-B finding, the Fai Nur fix,
the Gildea follow-up fix) but was never renamed off yesterday's filename — three checks for
"does `2026-09-01-daily-networking-pass.md` exist" correctly answered no, because the file
that existed had the wrong name, and nobody checked the content of the newest file against
its own frontmatter. Same defect class as every `les-000xx` entry: a claim trusted instead of
derived from the artifact.

That file is also **stale as of the moment it was written** — its item 2 lists Fai Nur as
sendable, but the same pass (READ FIRST 20) corrected her `next_touch` to 2026-09-03 because
her own draft says "Suggested send: 2026-09-03." She is not sendable today. And it has a
structural defect independent of staleness: **six duplicate, broken YAML frontmatter blocks
sit inside the body** (before every numbered section) instead of one at the top, plus mojibake
(`â€”` for em-dash throughout) — it was written with a broken encoding/template pass.

**Per `JARVIS/wiki/CLAUDE.md` §1, `raw/` is immutable — that file is left untouched.** This is
the correct, current replacement: seven messages, re-verified against their own contact files
today, verbatim, with recipient, channel, subject, and character count. Fai Nur is excluded —
she moves to a future brief once 2026-09-03 arrives and stays sendable at that point.

**This brief adds no new draft text and reproduces no new claim** — every message below is
copied verbatim from its contact file, which is why it does not increment `draftsToday` per
the standing counting convention (08-24/08-25/08-27/08-29/08-30/09-01). It exists to remove
the retrieval friction of opening seven files by hand, per READ FIRST (19)'s original point.

---

## Suggested order (respects existing lane-spacing notes; not a hard schedule)

| # | Contact | Lane | Channel | Constraint |
|---|---|---|---|---|
| 1 | Xiaoqing Eleanor Xu | faculty | email | **Hard deadline 2026-09-08** — send first |
| 2 | Peter Wakiyama | auctus | email | No expiry, oldest overdue (since 08-18) |
| 3 | Will Gildea | s-and-t | LinkedIn note | No expiry, highest reply probability |
| 4 | Anthony Russo | auctus | email | No expiry; ~1wk after Wakiyama per lane spacing |
| 5 | Kimberly Unger | s-and-t | contact form | Soft expiry 2026-12-01; ~1wk after Gildea |
| 6 | Leah Traub | s-and-t | LinkedIn note | No hard expiry; ~1wk after Unger |
| 7 | Jim Kirkos | auctus | email | Soft expiry ~2026-09-30; ~1wk after Russo |

Kenneth can compress this if he wants — none of these collide topically (checked: no shared
event, no shared institutional circuit, per `les-00007`). The only real constraint is Xu's
hard fuse.

---

### 1. Xiaoqing Eleanor Xu — faculty — email — overdue since 2026-08-31, hard deadline 2026-09-08

**Department Chair and Professor of Finance, Seton Hall Stillman School (Ph.D., CFA).**

**Channel:** email, from Kenneth's Seton Hall address. Her address is not plaintext on her
profile — open `https://www.shu.edu/profiles/xiaoqingxu.html` and click the email link; your
mail client opens with the address filled in. This is a five-second browser action, not a
lookup task.

**⚠ Hard hook expiry: 2026-09-08.** Seton Hall add/drop and late registration close that day.
After it, the elective question below is unanswerable and the email must be rewritten as an
office-hours request instead. Today is 2026-09-01 — 7 days of margin.

**Subject:** Math Finance '29 — elective sequence for a markets track

> Professor Xu —
>
> Kenneth Lionel, B.S. Mathematical Finance, class of '29, 3.9. Starting my second year, aiming at a markets seat — sales and trading, or trading at an asset manager.
>
> One question, and it's about sequencing rather than advice in general.
>
> The concentration has me picking at least two from BFIN 4230 Portfolio Analysis, 4234 Futures/Options and Other Derivatives, 4250 Fixed Income Analysis, 4255 Financial Modeling and 4262 Corporate Risk Management. Markets recruiting runs early, so I need the right two now rather than eventually.
>
> Which two, and in what order, for that target? If the honest answer is "take three," I'll take three.
>
> I'm asking you specifically because your profile has you on CNBC on SLABS. Securitised fixed income is where the math in this degree actually cashes out into a desk, and it's the part of that elective list I can't rank on my own.
>
> I'll bring the longer version to office hours once the semester is running. Sending it in week one because picking wrong costs me a year.
>
> Kenneth Lionel
> B.S. Mathematical Finance '29

**No chase email — `faculty` lane never sends one.** If no reply in 10 days, go to office
hours instead (Jubilee Hall, Room 609) and open with the same question out loud.

---

### 2. Peter Wakiyama — auctus — email — overdue since 2026-08-18

**Shareholder, Flaster Greenberg PC; leads the firm's AI, Privacy & Cybersecurity practice.**

**Channel:** `peter.wakiyama@flastergreenberg.com` — published first-party, re-verified
2026-08-28.

**Hook expiry: NONE — durable by construction.**

**Subject:** The gap right after the governance memo

> Peter -
>
> Cold email, no mutual connection, so I'll be direct about why I'm writing.
>
> You were quoted in NJBIZ on July 30 on responsible AI adoption and risk management. I work the half that starts the day after that conversation ends - I run Auctus Systems & Ops, an AI implementation shop in New Jersey. The pattern is narrow enough to be worth telling you: clients who arrive with the governance and vendor-data questions already settled ship in weeks. The ones without spend the first month relitigating what the model is allowed to touch, and they blame the build for it.
>
> I'm not asking you for referrals. Offer first: I'll write you a one-page technical scoping checklist - the build-side questions a client should be able to answer before they sign anything with anyone - yours to hand out, free, whether or not we ever work together.
>
> Worth 15 minutes in the next couple of weeks?
>
> Kenneth Lionel
> Founder, Auctus Systems & Ops

**Follow-up:** no reply 21 days after send → one line, no second ask: *"Peter - following up
once and then I'll leave it. The scoping checklist is written either way; say the word and
I'll send it with no meeting attached. Kenneth"*

---

### 3. Will Gildea — s-and-t — LinkedIn connection note — overdue since 2026-08-12

**Equity Research Associate, CJS Securities (White Plains, NY).** Bucknell BA Economics
straight into CJS September 2023, no detour.

**247 characters (limit 300, 53 margin).** Every fact quoted from CJS's own bio line.

> Will — cold note, no mutual. Stillman '29, Math Finance, aiming at markets. You went Bucknell econ straight into CJS research in Sept 2023, no detour — that's the path I'm on. One question: what did you do sophomore year that turned out to matter?

**Follow-up, only if the connection was accepted, no reply by 2026-09-16 (288 characters,
re-counted 2026-09-01):**

> Will — following up once, then I'll stop. Narrower, so it's answerable in a line: was there anything you did before junior year that actually showed up in interviews, or did none of it matter until the internship? If it's just the internship, I'd rather know and stop optimising the rest.

**If he replies:** not another question — coffee. White Plains is 45 minutes away.

---

### 4. Anthony Russo — auctus — email — overdue since 2026-08-20

**President, Commerce and Industry Association of New Jersey (CIANJ); CEO/publisher,
COMMERCE Magazine.**

**Channel:** `arusso@cianj.org` — published, clickable, first-party.

**Hook expiry: NONE — durable** (CIANJ's standing AI/Technology forum + monthly COMMERCE
schedule).

**Subject:** CIANJ's AI forum — a piece on what actually breaks

> Anthony —
>
> Cold email, no mutual. I run Auctus Systems & Ops, an AI implementation shop working with small and mid-market operators in New Jersey.
>
> CIANJ runs an AI/Technology for Business Forum across 900+ member companies and you publish COMMERCE, so you see the demand side of this more clearly than almost anyone in the state. My read from the supply side: most of the members walking into that forum have already tried something and it didn't stick. The failure is almost never the model. It's that nobody owned the workflow after the pilot ended.
>
> An offer first. I'll write you 800 words on the three ways mid-market AI deployments actually fail and what fixing each one involves — for COMMERCE, for a forum session, or for nothing at all if you just want it in your inbox. No byline needed and no pitch inside it.
>
> One question either way: when your members raise AI with you, are they asking for tooling, staffing, or permission?
>
> Kenneth Lionel
> Founder, Auctus Systems & Ops · Seton Hall '29

**Follow-up:** no reply by 2026-09-10 → *"Anthony — following up once. The 800 words offer
stands whether or not there's anything in it for me; if COMMERCE is booked out, I'll send it
over for the forum committee to bin or use. If the answer is just 'come to an event first,'
say so and I'll do that instead."*

---

### 5. Kimberly Unger — s-and-t — STANY contact form — overdue since 2026-08-24

**CEO / Executive Director, Security Traders Association of New York (STANY).**

**Channel:** `https://stany.org/contact.php` — her personal address is obfuscated on the
page; do not guess it. The form is the intended path.

**Hook expiry: 2026-12-01 (soft)** — the note says "this fall," which stops parsing once the
term ends. Wide margin from here.

**Subject:** Undergraduate student membership — Stillman '29, and one question

> Ms. Unger —
>
> I'm a Mathematical Finance undergraduate at Seton Hall's Stillman School, class of 2029, aiming at sales and trading. STANY publishes an undergraduate student membership application, so I'd like to start there — I'm applying.
>
> Two short questions before I do:
>
> 1. What does STANY actually want from a student member? I'd rather do something useful for the association than be a name on a roster, and I don't know whether that's turning up at meetings, helping run events, or something else.
> 2. Once the fall calendar is set, which STANY events are worth an undergraduate coming into the city for?
>
> I'm not asking for an introduction or a referral. I'm asking how to be a member who's worth having.
>
> Kenneth Lionel
> Stillman '29, B.S. Mathematical Finance, Seton Hall University

**Follow-up:** no reply by 2026-09-14 → *"Ms. Unger — following up once. Short version: I've
submitted the undergraduate membership application. If the answer to 'what's useful' is just
'come to the October meeting,' that's all I need and I'll be there."*

---

### 6. Leah Traub — s-and-t — LinkedIn connection note — overdue since 2026-08-10

**Partner & Portfolio Manager, Lord Abbett** — heads global rates and liquid products, also
runs the global currency team.

**261 characters (limit 300)** — re-counted from file bytes 2026-08-24.

**Destination test passes** — "Leah G. Traub" + Lord Abbett resolves from name + firm alone
on LinkedIn search. No email retrieved; none may be guessed.

> Leah — cold note, no mutual. Stillman '29, Math Finance, NJ. You went PhD economics and a Fed economist seat into heading global rates and liquid products at Lord Abbett. One question: what does a rates desk select for that the economics training doesn't teach?

**Follow-up, only if connection accepted, no reply by 2026-09-14:** *"Leah — no reply needed.
One addition, since I kept reading: the thing I did not expect is that rates and currency sit
under the same person at Lord Abbett rather than in separate silos. If that structure is
deliberate rather than historical, that is the whole answer and I'll stop there."*

---

### 7. Jim Kirkos — auctus — email — overdue since 2026-08-27

**President / CEO, Meadowlands Chamber.** Chamber is running "ThoughtLeaders Conference 2026
AI for Business."

**Channel:** `jkirkos@meadowlands.org` — published, first-party.

**Hook expiry: ~2026-09-30 (estimated, not asserted)** — independent reporting places the
annual conference in late September; the draft never states a date itself.

**Subject:** ThoughtLeaders 2026 — one question, and something you can use

> Jim —
>
> Cold email, no mutual. I run Auctus Systems & Ops, an AI implementation shop working with small and mid-market operators in New Jersey.
>
> I saw the Meadowlands Chamber is running ThoughtLeaders Conference 2026 on AI for business — practical use, workforce readiness, responsible adoption. That third one is where most of the room will actually be stuck. Not "should we use AI." More like: we tried it, it didn't stick, and nobody owns it.
>
> One question: when your members raise AI with you, what are they actually asking for — tooling, staffing, or permission?
>
> If it's useful, I'll write you a one-page breakdown of the three places mid-market ops teams most often lose hours to manual work, and what it costs to fix each. Yours to use for the conference, with or without my name on it. No charge and no pitch attached — if you use it and never reply again, that's a fine outcome.
>
> Kenneth Lionel
> Founder, Auctus Systems & Ops
> Stillman '29, Seton Hall University

**Follow-up:** no reply by 2026-09-17 → *"Jim — following up once. Short version: the
one-pager offer stands whether or not there's anything in it for me. If the conference
programme is already closed, say so and I'll drop it and come to a monthly meeting
instead."*

---

## Compliance

Nothing sent, queued, scheduled, or automated on any channel. No LinkedIn action of any kind —
every item above is text for manual send. No person sourced this pass, no verification gate
applied. No email address guessed or pattern-constructed; every address above is published
first-party. `compass.md`, `memory.md`, `decisions/` untouched. The misfiled
`2026-08-30-daily-networking-pass.md` was read and diagnosed, not edited (`raw/` is
immutable). Files written this pass: this file only.
