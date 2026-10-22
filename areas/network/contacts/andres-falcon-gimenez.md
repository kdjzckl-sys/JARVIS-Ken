---
name: Andres Falcon Gimenez
network: s-and-t
tier: associate
entry: sourced
role: Associate Analyst, Credit Research — Belle Haven Investments
firm: Belle Haven Investments, L.P. (Rye Brook, NY)
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-09-02
first_touch: ""
planned_first_touch: ""
last_touch: ""
next_touch: ""   # blocked 2026-10-22 by kevin-beneventine.md (one door per house)
priority: high
pirate_overlap: false
email: ""
email_pattern: "gimeneza@bellehaven.com"
email_pattern_basis: "belle haven investments published format (low confidence), constructed 2026-09-28 by bin/network/email_patterns.py. HYPOTHESIS — never observed."
linkedin: "https://www.linkedin.com/in/andres-falcon-gimenez-a7abb41b8/"
phone: ""
inbox: service@bellehaven.com
channel: linkedin
channel_source: "https://www.linkedin.com/in/andres-falcon-gimenez-a7abb41b8/"
channel_verified: verified
channel_checked: 2026-09-10
email_source: ""
email_verified: ""
source_urls:
  - https://bellehaven.com/team
  - https://www.bellehaven.com/contact
headline_retired: "Intern to ops to credit research at Belle Haven"
queued_at: "2026-09-28"
gmail_draft_at: "2026-09-28"
crm: st
blocked_by: kevin-beneventine.md
---

# Andres Falcon Gimenez

## Gate fields — all five PASS

| Field | Value |
|---|---|
| Full name | Andres Falcon Gimenez |
| Current firm | Belle Haven Investments, L.P. — 800 Westchester Ave Suite N607, Rye Brook, NY 10573 (contact page, retrieved 2026-09-02) |
| Current seat | **"Associate Analyst, Credit Research"** — verbatim from the firm's own team page, retrieved 2026-09-02 |
| Why-them | The one path in this CRM that starts where Kenneth is standing: **intern at Belle Haven → Trading Operations → Credit Research associate, joined 2023.** Three years in, junior enough to remember how each step happened, on a fixed-income buy-side desk 40 minutes from campus. Fills the category gap `will-gildea.md` named — the 2–5-year band that actually replies. |
| Source URL | `bellehaven.com/team` (retrieved 2026-09-02; bio printed inline on the page — names do not link to separate bio URLs) |

## Why this person matters

The s-and-t lane is 75 deep and almost all of it is senior. This file is the
opposite end: a credit-research associate whose own bio reads *"joined Belle Haven
in 2023 and is currently an Associate Analyst on the Credit Research team. Prior
to transitioning into his current role, Andres served on the Trading Operations
team and previously interned at Belle Haven, supporting both the sales and
investment teams."* Belle Haven is a municipal and taxable fixed-income SMA
manager — the asset-management half of Kenneth's target, and the credit thread
that `chris-droussiotis.md` opens on campus.

The trade: Kenneth asks one question a three-years-in associate can answer in a
sentence and probably enjoys answering; nobody at that level gets asked. He gives
specific attention to a path few people notice. No meeting, no referral, no resume.

## Cadence

`s-and-t` — 4–8 weeks, never faster. One follow-up maximum. If he replies,
convert to coffee — Rye Brook is reachable.

## Channel

**LinkedIn connection note.** No email is published on the team page and **none
may be constructed** — do not build a `@bellehaven.com` pattern. Firm switchboard,
first-party: (914) 816-4633. Destination test: "Andres Falcon Gimenez" + Belle
Haven resolves from name + firm on LinkedIn search; confirm the firm on the
profile before sending.

## Draft (retired 2026-10-15, superseded by the call-ask draft below) — first touch (LinkedIn connection note, send 2026-09-04)

**255 characters** (limit 300) — derived with `len()` against the literal string
below on 2026-09-02, before this number was written.

**Hook expiry: NONE.** Derived from the string: no month, no week, no dated event,
no counting number that decays. "Three years" is computed from a 2023 join date
printed on the page and stays true through 2026.

**Prerequisites to send: NONE.** Channel resolved, nothing to look up.

**Evidence:**

- role — "Associate Analyst, Credit Research" on the firm's team page — https://bellehaven.com/team (retrieved 2026-09-02)
- work — Joined 2023; previously Trading Operations; previously an intern supporting the sales and investment teams — https://bellehaven.com/team (retrieved 2026-09-02)
- firm — Office at 800 Westchester Ave Suite N607, Rye Brook, NY 10573 — https://www.bellehaven.com/contact (retrieved 2026-09-02)

> Andres — cold note, no mutual. Stillman '29, Math Finance, NJ, aiming at a fixed income seat. Belle Haven's page has you intern → trading ops → credit research in three years. One question: what did the ops seat teach you that research now uses every day?

**Why 2026-09-04:** the week of term start, clear of the two s-and-t sends staged
for 09-03 (`michael-chizmar`, `vina-reddy`) and the one on 09-05
(`michael-gormally`). No other cold s-and-t touch shares the day.

**Trade check:** one question, answerable in a line, about his own path rather
than about Kenneth's. No ask for time. Fair, and cheap for him.

**Honesty check:** claims no mutual, no event, no prior contact, no title beyond
what the page prints. "Fixed income seat" is Kenneth's stated aim, not a claim
about Belle Haven hiring.

## Draft - call ask, LinkedIn connection note, 2026-10-15 (send 2026-10-26)

**Channel:** LinkedIn connection note to the verified profile in frontmatter. Kenneth sends it by hand.

```
Hey Andres, Belle Haven's page has you going intern to trading ops to credit research. I'm in my second year of Math Finance at Seton Hall, from NJ, aiming at fixed income. Would a 10-minute call Thu 10/29 or Wed 11/4 work, to hear what the ops seat taught you that research uses daily?
```

*Length (len(), 2026-10-15):* 286 characters, 52 words (body, greeting and sign-off excluded).

*Gate (score.py --level associate, 2026-10-15):* MASS 32 / SIGNAL 84 / boilerplate 0% scored alone, 15% across this pass's 27-draft batch / SEND. The COST note is the 10-minute call ask itself, which is the point of this rewrite.

Call days are tied to send date 2026-10-26. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.

**Before sending:** kevin-beneventine stays blocked_by this file. No Belle Haven address may be constructed.

**Follow-up:** The send-relative trigger already in this file stands (it counts from the actual send).

After sending: `py -3 bin/network/mark_sent.py andres-falcon-gimenez`. A reply or booked call: `py -3 bin/network/mark_reply.py andres-falcon-gimenez [--booked]`.

## Follow-up trigger

**If the connection is accepted and no reply 14 days after the note goes out**,
one DM (≤100 words), then stop:

> Andres — following up once, then I'll leave it. Narrower, so it's answerable in
> a line: when you moved from ops to research, was there one thing you had already
> done that made the case, or did the seat just open? Either answer is useful.

**If not accepted 6 weeks after the note goes out** — do not re-request. Park.
Re-open only on a real trigger (a Belle Haven hire announcement, a published
piece with his name on it).

**If he replies:** 24-hour rule — thank-you inside a day referencing one specific
thing he said; then a six-week update on what Kenneth did with it. Coffee in Rye
Brook is the conversion, not another question.

## Touchpoints
- 2026-10-22 - BLOCKED (OUTCRY small-firm-2027-fi batch 2): Belle Haven door moved to kevin-beneventine.md (Seton Hall alum, alumni opener). blocked_by kevin-beneventine.md, next_touch cleared, headline retired. The 10-15 call-ask note names Thu 10/29 / Wed 11/4, which break the MWF rule; rewrite it before any later use. Stale personal-Gmail draft (gmail_draft_at 2026-09-28, gimeneza@ pattern) should be deleted. Nothing sent. Reverse by swapping blocked_by lines.
- 2026-09-30 — Currency check (daily pass): STILL-CURRENT. bellehaven.com/team: 'Associate Analyst, Credit Research'; FINRA BrokerCheck public API CRD 7805247 Active at Belle Haven. Draft sends as written.

- 2026-09-02 — Sourced by extro from Belle Haven's own team page (bio inline; seat verbatim) and contact page (address). All five gate fields pass. LinkedIn note written, 255 characters by `len()`, staged 2026-09-04, `Prerequisites: NONE`, `Hook expiry: NONE`. No contact made.
- 2026-10-05 — First-party email retrieval pass (OUTCRY brief): NOTHING FOUND for this person; email: stays empty, email_pattern unchanged and still unverified. Team page confirms seat, no email. NO named-person bellehaven.com address exists on any first-party page (only service@/preclear@/compliance@); the lastname+initial schema traces to broker snippets and is inadmissible, so gimeneza@ is a guess, not a pattern.
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch): first touch now ends in a 10-minute call ask (Thu 10/29 or Wed 11/4). Old draft retired, not deleted. Send 2026-09-04 -> 2026-10-26. Gate: SEND. Nothing sent.

## Notes

- ⛔ **One door per house — Belle Haven Investments.** `kevin-beneventine.md` (Assistant Portfolio Manager, joined 2021) was sourced from the same page and is **`blocked_by` this file** until this thread resolves. Do not open both. Others on the roster, recorded not entered: Anthony Nogueira (Portfolio Analyst, 2023; MBA Montclair State), Gage Benoit (Portfolio Manager, 2026; intern 2017), Michael Altobelli / Ian Spencer / Reed Thompson / Chris Chafizadeh (Associate, Trading Operations, all 2025).
- The team page prints bios inline; there are no per-person URLs, so the single page is the source for every field. Re-verify against the same page.
- Do not describe Belle Haven's AUM or strategy performance — nothing was retrieved first-party.
- Nothing from any aggregator was used; ZoomInfo/fintrx surfaced in search and were discarded.

## Draft (retired 2026-10-15, superseded by the call-ask draft below) - first touch (volume batch, 2026-09-28)

**Subject:** Intern to ops to credit research at Belle Haven

**Personal hook:** His own Belle Haven bio: intern, then Trading Operations, then Associate Analyst on Credit Research, joined 2023.

**Hook source:** https://bellehaven.com/team (retrieved 2026-09-02)

**VERIFY:** Address is a pattern guess (gimeneza@bellehaven.com, LOW confidence, never observed); the file originally said no Belle Haven address should be constructed, so bounce risk is real. One-door hold: kevin-beneventine.md is blocked_by this file, so only this one goes out at Belle Haven. A LinkedIn note (255 ch) for the same person is already staged in this file: send one channel, not both.

```
Andres -

Belle Haven's team page has you going from intern to Trading Operations to the Credit Research team in about three years. That path is rarer than it should be, and it's roughly the one I'd like to run.

I'm studying Mathematical Finance at Seton Hall and cover a sector on our student-managed fund.

What did the ops seat teach you that you now use every day in credit research?

Kenneth
```
