---
type: agent-brief
agent: pirate
date: 2026-08-10
slug: draft-research-contract-compliance
mode: draft
sourced: 0
drafted: 14
gate_verified: 14/14
---

# pirate — bringing the Hall Street Fund lane into the draft-research contract

**Mode: draft.** No sourcing this run. Nine alumni researched from primary sources fetched today,
fourteen drafts rewritten against `areas/network/CRM-SPEC.md` § *Draft quality — the research
contract*, and every one verified against the real gate functions rather than self-assessed.

## Result

**14 of 14 drafts clear the gate. 0 left blocked.** Nine primaries and five follow-ups.

| Draft | Supersedes | Ask | Chars | Evidence |
|---|---|---|---|---|
| Joseph A. Belfatto | AK | Nov 4 panel, 1st chair | 291 | 4/4 · work ×2, tie, role |
| Belfatto follow-up | AK2 | judge fallback | 284 | 2/2 · work ×2 |
| Kevin Grier | W | Nov 4 panel, 2nd chair | 281 | 3/3 · event, work, tie |
| Grier follow-up | W2 | judge fallback | 277 | 2/2 · event, work |
| Alison Kruse '15 | Q | Nov 4 panel, 3rd chair | 282 | 3/3 · event, tie, role |
| Kruse follow-up | — | virtual-only fallback | 232 | 2/2 · event, tie |
| Aidan Kelly '24 | X | Nov 4 panel, 4th chair | 297 | 3/3 · event, tie, role |
| Kelly follow-up | X2 | judge fallback | 221 | 2/2 · event, role |
| Pravina Raghavan M.B.A. '01 | AI | judge, 30-min Zoom | 295 | 3/3 · event, work, move |
| Raghavan follow-up | — | allocator-side talk | 272 | 2/2 · event, work |
| Gabino Roche Jr. '98 | AF | judge, 30-min Zoom | 297 | 3/3 · work ×2, tie |
| Justin Ihnken | AG | 30-min Zoom, morning ET | 275 | 3/3 · work, tie, event |
| Kaylyn Sanbower '15 | AL | 30-min Zoom | 294 | 3/3 · tie, work, interest |
| Matthew W. Wright, CFA | M | 30-min Zoom | 294 | 3/3 · work, move, interest |

All fourteen are LinkedIn connection notes or same-thread follow-ups, all under the 300-character
cap, all with a stated channel, one unambiguous blockquote, and no `SLOP_PATTERNS` phrase.

## How compliance was verified — and why the cockpit could not do it

The task pointed at `curl http://127.0.0.1:3001/api/network` for each draft's `quality` object. That
endpoint returns **nothing for this lane**, and the reason is structural, not a bug:

- `parseAlumniPipeline()` reads only the markdown **table** under `## Pipeline`. It never looks at
  draft sections.
- `parseDrafts()` — the function that builds `quality` — runs only inside `parseContact()`, i.e.
  over `contacts/*.md`, which is **extro's** lane and explicitly out of scope for me.

So `/api/network` reports 42 alumni rows, 0 pirate drafts, 0 quality objects. Verifying by that
snapshot would have been verifying nothing.

Instead I imported the exported gate functions read-only — `parseSections`, `parseDrafts`,
`researchRefusal` from `jarvis-ui/apps/web/lib/network-parse.mjs` — and ran them over the real
`pipeline.md` text. Same functions the API refuses with, same verdicts, no edit to anything under
`jarvis-ui/`. First run: **11/14, three blocked.** After fixes: **14/14.**

## Two findings worth keeping

**1. `\bemail\b` anywhere in a `**Channel:**` paragraph reclassifies the draft as an email draft.**
`classifyChannel()` regexes the whole channel paragraph. This CRM's standing house sentence —
*"No email address has been recorded or constructed"* — is the correct anti-fabrication discipline
and it silently turned **six LinkedIn notes into `channel: "email"`**. A queued draft routes on that
field, so a LinkedIn note would have been handed to the CDP Gmail flow with no mailbox. Rephrased to
*"no mailbox recorded, none constructed"*, which says the same thing without lying to the router.
Recorded in `pipeline.md` as a standing handling note.

**2. My own character counts were wrong by 5–20% until a machine counted them.** The first cut ran
313–359 characters against a 300-character LinkedIn cap. Every draft in this file has carried a
hand-stated count for eleven passes; the counts in the table above are parsed-body counts.

The third fix was substantive rather than mechanical: three follow-up drafts failed
*"names nothing specific to this person."* They were written as generic fallbacks — "if the panel is
too much, judge a pitch round" — which reads identically for all fourteen people. Each now carries the
specific hook: Merrill equity sales for Belfatto, CMBS for Grier, XIG diligence for Kelly. **The gate
caught real generic writing, not a formatting slip.**

## Anti-fabrication — what was and was not asserted

Every URL below was fetched in this run. Nothing is cited from a prior pass's notes.

- `simonquickadvisors.com/team/joseph-a-belfatto/` — Merrill 1984, seventeen years, Global Head of
  Convertible Bond / Equity / Fixed Income Sales; HSBC 2002 Head of Sales Americas, 2005 Global Head
  of Equities, 2007 Global Markets Americas.
- `simonquickadvisors.com/…/SIMON-QUICK-ADVISORS-LLC-ADV-PART-2B.pdf` — verbatim: *"Mr. Belfatto
  graduated from Seton Hall University in 1976, with a Bachelor of Arts degree in Economics."*
- `s3.us-east-2.amazonaws.com/…/Leadership_Forum_Brochure_2024.pdf` — Grier's bio and the Oct 22 2024
  Bethany Hall run of show, re-extracted with `pdftotext -layout` today.
- `shu.edu/leadership/news/the-buccino-leadership-institute-connects-students-with-alum.html` — the
  March 13 2026 virtual panel and all seven panelists.
- `advancement.shu.edu/about/alumni-board.html` — Kruse's BofA Sustainable Banking Solutions seat.
- `shu.edu/continuing-education/news/buccino-panel-discussion-hosts-leadership-alumni.html` — Kelly,
  "a 2024 business graduate… Analyst with Goldman Sachs Asset Management XIG," April 4 panel.
- `shu.edu/business/news/pravina-raghavan-named-ceo-of-locus.html` — Scherreik-Hynes on the record:
  *"Pravina frequently mentors students and often serves as a judge in the annual Pirates Pitch
  startup contest"*; Locus CEO effective September 2 2025; CDFI Fund at Treasury.
- `advancement.shu.edu/honoree-profile-gabino-and-stephen-roche.html` — NYSE MD of application
  development, JP Morgan SVP, Clarient $80m budget, Saphyre 105 patents / $18.7M Series A.
- `shu.edu/business/news/two-dynamic-alumni-entrepreneurs-join-cie-board-of-advisors.html` — Ihnken's
  fixed-income and rate-derivatives start and the Mærsk $10 billion debt portfolio; the CIE board's
  judging commitment verbatim.
- `shu.edu/leadership/news/in-focus-with-kaylyn-sanbower.html` — *"B.S. in Economics and Mathematical
  Finance from Seton Hall University in May 2015"*, OCC bank examiner, Emory Ph.D., DOJ Antitrust,
  and her own words: *"Ask questions. I have yet to encounter a role or responsibility where I was
  expected to know everything."*
- `disciplina.com/about` — Vanderbilt CIO 2007–2012, $4.0 billion; Disciplina founded 2013; his
  emerging-managers quote.

**Class years appear only where re-verified today**: Belfatto 1976, Sanbower May 2015, Roche '98,
Raghavan M.B.A. '01, Kelly 2024. **No year is asserted** for Grier (never printed anywhere), Ihnken
(Seton Hall prints '14 on one page and '17 on another — assert nothing) or **Wright**, whose '89 in
the pipeline table comes off a 2015 press release that was **not** re-fetched today. `shu.edu/news/
the-2017-commencement-address-of-matthew-wright.cfm` now **404s**; it is cited nowhere in his draft.

**Nobody was left blocked for insufficient public record this pass** — because I selected nine people
already gate-complete in the pipeline and researched them deeper, rather than drafting to thin rows.
The people who *would* have failed are the ones I deliberately did not draft to: Ed Martinez (desk
unpublished), Elaine Rocha (seat contested), Aimetti, and everyone in `unverified.md`. Their identity
gate and this evidence gate are independent, and both still bind.

## The honest problem with every one of these invites

**They are invitations to an event that does not exist.** `events.md` is empty by design and the
cockpit now says so. Nov 4 is a Wednesday that Stillman has *not* programmed, inferred from the
university's published calendar. No room is held. No headcount exists — `[FILL: N]` is empty for a
twelfth consecutive run.

I did not write around that. `events.md` gained a table of what an invite may honestly claim:

- **Yes** — the fund, the $155,000 live book, the 45-minute moderated-panel format (five documented
  Seton Hall precedents).
- **Yes, but only as a proposal the fund will move** — Wednesday November 4, 6 p.m.
- **Only as an option** — Bethany Hall, because the room is not reserved. Every draft offers Zoom.
- **No** — the headcount. No draft invents one.
- **No** — any implication that another panelist is confirmed. Zero are.

The construction that results is also the better ask: a date the alum can move is a cheaper yes than
a date they must accept. That is not a workaround for the missing date, it is the correct ask until
the date exists. **One Wednesday, one room confirmation and one headcount from Kenneth would harden
all fourteen drafts at once.**

## Long-horizon observation (not a draft, not an ask)

Roche's Saphyre and Ihnken's Enorra are both operating fintechs whose problem space overlaps Auctus's.
**Noted and stopped here, per the separation rule.** Neither goes anywhere near a draft, and neither
is handed to `bmw`.

## Files touched

- `areas/network/alumni/pipeline.md` — new evidence-backed draft block (14 sections), verification
  table, channel-regex handling note; 9 pipeline rows marked SUPERSEDED.
- `areas/network/alumni/events.md` — the "what an invite may honestly promise" table.
- `areas/network/pirate/state.md` — run line, `draft-count: 14`.

Untouched, as scoped: `contacts/*.md`, `decisions.json`, `draft-queue.jsonl`, anything under
`jarvis-ui/`, `unverified.md` (no identity gate changed this pass).

## Binding constraint, thirteenth consecutive run

**The send verb belongs to Kenneth. Nov 4 has four invites written, zero sent, and the Aug 12 send
date is two days out.** The lane's drafts are now researched, evidenced and machine-clean. That
changes the quality of what leaves the outbox. It does not change whether anything leaves it.
