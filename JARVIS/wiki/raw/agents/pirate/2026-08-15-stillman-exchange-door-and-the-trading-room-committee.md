# The Stillman Exchange door, and the man on the trading room committee

**Agent:** pirate · **Date:** 2026-08-15 · **Mode:** source + draft
**Files touched:** `areas/network/alumni/pipeline.md`, `areas/network/alumni/events.md`,
`areas/network/alumni/unverified.md`, `areas/network/pirate/state.md`

---

## Counts

| Metric | Count |
|---|---|
| **Net-new verified alumni added to `pipeline.md`** | **5** |
| Promoted from `unverified.md` → `pipeline.md` | 1 (Nicole Olaya '99) |
| Net-new rows added to `unverified.md` | 6 |
| Existing pipeline rows corrected | 1 (Ed Martinez '96) |
| Existing unverified rows upgraded | 1 (Alonso Tangarife '05) |
| **Drafts written** | **6** — 3 primaries + 3 follow-ups |

Inside the 5–10 target. Nothing padded; two names were rejected at the gate this run that a
looser reading would have let through.

---

## The add of the run: Raymond D. Potter '89

**Managing Director, Head of Emerging Markets, Americas — KNG Securities.** *"Responsible for all
sales, trading and strategy of emerging markets products."*

This is the first time this CRM has produced a **tier-1 sell-side S&T seat, at the head-of-desk
level, currently held, in New York, with an explicit degree and class year, and a live unpaid Seton
Hall volunteer role.** Previous "best names" have each been missing at least one of those.

**Career:** built the international securities efforts at Prudential Securities and Wachovia; Head of
the London International Equity Division at Prudential 1998–2001; ran the capital-markets side of the
Prudential/Wachovia merger; Americas Credit Trading Division at Standard Bank 2005–08; MD and Head of
International Fixed Income at Hapoalim Securities to 2015; Head of Global Emerging Markets at Stifel
to 2019; founded the EM division at Odeon Capital. Plus a decade on the Investment Advisory Committee
for the **New York State Common Retirement Fund**.

**Sourcing — triple-sided, the cleanest in the file:**

1. **ETP Forum speaker bio** — prints the seat *and* the tie in one sentence: *"Ray received his BS in
   Business Management from the W. Paul Stillman School of Business at Seton Hall University in
   1989."* Degree, school by name, year.
2. **Seton Hall Magazine W/S 2016** — *"Raymond Potter '89 joined Stifel Financial Corp. in the
   institutional group's Fixed Income Capital Markets in the Emerging Markets Group."* Independent
   corroboration of the year from the university itself.
3. **FINRA BrokerCheck** — CRD 1995647, `bc_scope` Active, current employment KNG Securities USA Inc,
   New York NY, industry start 1991-04-11. Currency confirmed.

### The finding inside the finding

He *"serves on the **trading room advisory committee for the W. Paul Stillman School of Business at
Seton Hall University**."*

That is a standing, unpaid, current advisory role attached to **the room the Hall Street Fund works
in**. It is a better "why you" than his job title for a structural reason worth recording: **a
committee seat cannot go stale between drafting and sending, and a job title can** — the failure that
has forced re-check notes onto nine rows in this CRM. Draft AO leads with the committee and never
names the desk.

**It also opens a fourth internal routing door, and the cheapest of the four.** That committee is a
roster, Stillman maintains it, and it is markets-weighted by construction. Asking the Finance
department or the fund's faculty advisor for its membership is a one-email ask with a better-targeted
list on the other end than the mentorship roster, which yielded five names and one markets seat.

---

## The finding that outranks every name: the fund has a track record and did not know it

Seton Hall's own Stillman Exchange, **31 March 2023**:

> "Hall Street Fund club members were treated to an enlightening and informative talk by **Michael
> Hamilton, an associate at the Chicago Board of Options Exchange (CBOE)**" — options pricing, using
> options to manage risk and speculate, electronic trading platforms, new contract types, and reading
> the **VIX** — to an audience "highly engaged throughout, asking insightful questions."

**Every one of the ~30 invites in this CRM was written as though the fund had never hosted anyone.**
This is a published, checkable, Seton-Hall-sourced precedent. It changes the register of the ask from
*"would you speak to our club"* to *"we've had Cboe in this room and the questions ran the hour."*

Two guardrails were applied immediately:

- **Hamilton himself fails the verification gate.** The article prints no degree, no class year, and
  never calls him an alumnus. Under the Matthews rule he is logged in `unverified.md` as a *speaker
  record*, not an alumni lead, and no draft may imply a tie.
- **One talk is one talk.** `events.md` now permits a draft to cite the Cboe talk and explicitly
  forbids describing it as a recurring speaker *series*.

---

## Two mechanical fixes that retire two standing warnings

**1. The seven "damaged" magazine captures were never damaged.** 2026-08-11 recorded seven issues
truncated at exactly 1,048,576 bytes and concluded the Wayback capture itself was corrupt, having
re-fetched with `Accept-Encoding: identity` and received the same 1 MB. **The re-fetch was of the same
capture.** `collapse=urlkey` returns one arbitrary capture per URL. The fix:

```bash
curl "http://web.archive.org/cdx/search/cdx?url=blogs.shu.edu%2Fmagazine%2Ffiles*\
&output=text&fl=original,timestamp,length,statuscode&filter=original:.*\.pdf"
# no collapse; take max(length) per unique file
```

All 43 issues now have a complete capture — Spring 2020 at 6.8 MB rather than 1.0, Fall 2023 at
36 MB. The seven written off included **the two most recent issues**, i.e. the freshest seats in the
whole archive.

**2. `pdftotext -raw`, not `-layout`.** The prior run warned that `-layout` interleaves adjacent
magazine columns and nearly fabricated a career (the Staats/Orsini line), prescribing manual column
reads with `cut -c`. `-raw` follows the content stream and does not interleave: each class note
emerges as one contiguous entry terminated by the magazine's own ` ... ` separator, so splitting on
that separator yields exactly one person per segment. Ten issues swept, zero interleave incidents.

---

## The Stillman Exchange, reported honestly

The last run assigned this as job one and predicted the archive would open it. **It does** — 17,143
captured URLs via the same `id_` mechanic, closing a blocker `events.md` had carried since 2026-08-05
as a Kenneth-only browser task.

**And it is not worth another run.** Every alumni / spotlight / panel / career / guest slug was
filtered and read. 17,143 URLs produced **one** verified markets name. It is a student publication
that writes *about* markets, not an alumni-biography surface. Its two real outputs — the Nov 2021
Women in Business roster (overturning a standing "not recoverable" verdict) and the Hamilton speaker
precedent — are now banked. Recorded as closed.

---

## The rule that separated the adds from the rejects

The magazine gives a **class year plus a seat as of publication**; the seat must be re-established
firm-side. The discriminator is **firm-matched versus name-matched**:

> A name recurring at the **same** employer is a merge.
> A name recurring at a **different** employer is a coincidence until a source says otherwise.

| Name | Seton Hall side | Firm/regulator side | Verdict |
|---|---|---|---|
| Raymond Potter | `'89` + Stifel FICC/EM | Conference bio prints the degree *and* 1989; FINRA Active at KNG | **verified** |
| John Lehner | `'93` + State Street EVP/IMS | FundGuard names the identical distinctive State Street seat — role-matched | **verified** |
| Nicole Olaya | `'99` + Columbia Bank | Seton Hall roster: **same bank**, senior title | **verified (promoted)** |
| Frank McKenna | `'87` + Raymond James, Morristown | FINRA: **same firm**, Florham Park NJ | verified, undrafted |
| Timothy Maher | `M.A. '07` + QCI, Pittsford | FINRA: Wealth Enhancement, **same town**; QCI acquisition published | verified, undrafted |
| Bob Muscillo | `'99` + BNP Paribas | A Robert Muscillo at **Merrill Lynch NJ** — nothing links them | **rejected** |
| Perry Sutton | `'10` + WSFS | A Perry Mathew Sutton at **Truist NJ** — nothing links them | **rejected** |

Both rejections had the right state and the right vintage. Neither had a linking source. That is the
Staats shape and it stays out.

---

## A correction that subtracts

`pipeline.md` carried **Ed Martinez '96** for thirteen runs as *"Morgan Stanley, Executive Director —
division not published anywhere. Do not assert a desk,"* with a standing next action of *"fall first
touch, after the desk is confirmed."*

Seton Hall Magazine, Fall 2017: *"promoted to executive director at **Morgan Stanley's corporate
real-estate management department**."*

**There is no desk.** The row is de-prioritised and the pending action retired. Thirteen runs held a
slot open for a premises manager. A run that removes a false prospect has done as much as one that
adds a real one.

---

## Drafts (6) — nothing sent, Kenneth sends every one

All LinkedIn connection notes; **no public email exists for any of the three recipients and none was
constructed.** All carry `**Evidence:**` blocks per the `CRM-SPEC.md` research contract.

| Draft | Person | Ask | Chars | Send | Follow-up |
|---|---|---|---|---|---|
| **AO** | Raymond Potter '89 | Nov 4 markets panel, **first chair** | 265/300 | Wed Aug 17 | AO2 (253) Aug 31 → quiet Sept 14 |
| **AP** | Gabriela Redhead '16 | Nov 4 panel — **re-engage** | 266/300 | Wed Aug 17 | AP2 (241) Aug 31 → quiet Sept 14 |
| **AQ** | John Lehner '93 | 30-min Zoom | 271/300 | Wed Aug 24 | AQ2 (215) Sept 7 → quiet Sept 21 |

**All 6 verified against the real gate, not self-assessed** — `assessDraftQuality` and
`researchRefusal` imported read-only from `jarvis-ui/apps/web/lib/network-parse.mjs` and run over
`pipeline.md`. **6/6 pass.** Every character count above is the parser's, not mine; all six parse as
`channel=linkedin` with `channelAmbiguous=false`, so the `\bemail\b`-in-the-Channel-paragraph
misroute documented on 2026-08-10 was avoided.

**The gate caught two of my drafts and it was right.** The first cut of **AO2 and AP2 both failed**
on *"the message names nothing specific to this person — swap the name at the top and it reads the
same."* Both were generic "if the panel is too much, judge a round instead" fallbacks. Rewritten:
AO2 now names **the emerging markets desk**, AP2 names **the Women in Business panel she sat on**.
A follow-up that could be sent to anyone is worth less than no follow-up.

**AP is the first re-engage this CRM has written.** Redhead sat on the Seton Hall Alumni Association's
*Stillman Virtual Panel Series: Women in Business* on **November 4, 2021** — unpaid, and she stayed
for one-on-one student breakout rooms. The fund's proposed date is **November 4, 2026**. That
five-years-to-the-day symmetry is true, checkable, and carries the whole opening line — which lets the
note skip her seat entirely. That matters, because her FINRA record (Goldman Sachs, Boston) links to
the Seton Hall record (J.P. Morgan, 2021) by name + industry + timeline and **not** by a source naming
both. **The draft therefore names no firm at all.**

**AQ states its own seat honesty.** Lehner ran asset servicing, not a desk, and the note says so — it
names the servicing business and asks for thirty minutes on Zoom and nothing larger. He is
deliberately not a Nov 4 invite.

---

## Nov 4 — the binding constraint, and what this run did about it

**Nov 4 is 11.4 weeks out, needs 3 panelists, has 0 confirmed and 0 invites sent — and the Aug 12 send
date on the four-name list passed three days ago with nothing sent.** Eighth consecutive run.

**The list was re-ranked, not lengthened. It stays at four.**

| # | Name | Seat tier | Warmth |
|---|---|---|---|
| 1 | **Raymond Potter '89** — MD, Head of EM Americas, KNG | **1 — head of desk** | **Stillman trading room advisory committee** |
| 2 | Joseph Belfatto '76 — ex-Global Head of Equities, HSBC | 1 | none on record; 25 min away |
| 3 | Kevin Grier — securitized product sales | 1 | panelled in Bethany Hall, Oct 2024 |
| 4 | Alison Kruse '15 — BofA CIB | 4 | Buccino virtual panel, Mar 2026 |

Aidan Kelly '24 moves to the judge lane. Five runs have correctly refused to *add* a fifth name and
that refusal stands — **an upgrade is not an addition.** Potter takes first chair from Belfatto
because he is currently running a desk (everything Belfatto describes he ran before 2007), because
his Seton Hall relationship is live and structural rather than historical, and because his tie is the
best-sourced in the file.

**Still unactioned, and neither is `pirate`'s to action:**

1. `[FILL: N]` — the analyst headcount — is empty for the **fourteenth** consecutive run. All three
   new drafts lead with the $155k book instead, because they have to.
2. **Route 1 is un-attempted.** Drafts S, AA and AE are three written internal-routing messages to
   three different offices; not one has been sent. Between them they would convert eighteen sourced
   senior names.

---

## For the next run

- **33 of 43 magazine issues are unswept.** Ten were swept newest-first because seat currency decays.
  **The pre-2011 issues are a year-lookup tool for names already blocked in this file, not a discovery
  vein** — run Riggi, Guevara, Saltaformaggio, Makkar, Connell, Pagano, Crawford and Nguyen against
  them **by name** before sweeping for new ones. Each is a single printed `'YY` from the pipeline.
- **Ask for the trading room advisory committee roster.** Cheapest internal door in the file.
- **Do not re-work the Stillman Exchange.** Closed, with the yield stated.

---

## Coordination and boundaries

- **Christopher Oelz '83 remains reserved to `extro`.** No pirate touch. Unchanged.
- **Nothing was sent.** No email, no LinkedIn action, no calendar invite. No LinkedIn session was
  opened, scripted or scraped; every source above is a public URL fetched anonymously.
- **No Auctus or Alt. Ego content appears in any draft**, and no fund relationship was routed toward
  either. Long-horizon observation, logged and stopped: several firms in this pipeline run the class
  of operational-AI problems Auctus solves. It goes no further than this line.
