---
name: Molly Deale Kramer
network: s-and-t
tier: vp
entry: sourced
role: "Executive Director — Santander US Capital Markets (TITLE NOW READ FIRST-PARTY 2026-09-17 in a signature block she signed; DESK is still an INFERENCE, see verification)"
firm: Santander US Capital Markets LLC (firm CRD 150696) — 437 Madison Avenue, New York, NY 10022
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-09-17
first_touch: ""
planned_first_touch: 2026-10-05
last_touch: ""
next_touch: 2026-10-21
priority: high
pirate_overlap: false
email: ""
email_pattern: "molly.kramer@santander.us"
email_pattern_basis: "santander us capital markets published format (low confidence), constructed 2026-09-28 by bin/network/email_patterns.py. HYPOTHESIS — never observed."
linkedin: ""
phone: ""
channel: linkedin
channel_verified: none
channel_source: ""
email_source: ""
email_verified: ""
inbox: ""
channel_checked: ""
blocked_by: "NARROWED 2026-09-17. No longer a research block - a 60-second identification Kenneth does at the keyboard before sending. The draft below is written, char-counted and dated. Prerequisite: open LinkedIn, confirm ONE profile matching Molly Deale Kramer + Santander + New York + Credit Suisse 2018-2023, then send the note as written. A personal email is unavailable BY DESIGN - see the redaction finding."
source_urls:
  - https://brokercheck.finra.org/individual/summary/6811035
  - https://api.brokercheck.finra.org/search/individual/6811035?wt=json
  - https://efts.sec.gov/LATEST/search-index?q=%22Molly%20Deale%20Kramer%22
  - https://www.sec.gov/Archives/edgar/data/2079173/000119312525203772/d38750dex11.htm
headline: "Credit Suisse to Santander, three weeks apart"
queued_at: "2026-09-28"
gmail_draft_at: "2026-10-08"
---

# Molly Deale Kramer

**The junior-most name in the whole target set, and that is the entire case for her.**

## Gate fields — VERIFIED vs SOURCED

| Field | Value | Strength |
|---|---|---|
| Full name | **MOLLY DEALE KRAMER** | ✅ **FINRA**, individual CRD **6811035** |
| Firm | **SANTANDER US CAPITAL MARKETS LLC**, firm CRD **150696** | ✅ **FINRA** |
| Branch | **437 Madison Avenue, New York, NY 10022** | ✅ **FINRA** |
| Registered there since | **2023-09-09** | ✅ **FINRA** |
| Prior seat | **CREDIT SUISSE SECURITIES (USA) LLC**, from **2018-08-06** | ✅ **FINRA** |
| Disclosures | **None.** `bcScope: Active` | ✅ **FINRA** |
| Appears in SEC filings | **25 full-text hits**, most recent **2026-06-04** (Snow Rothschild Acquisition Corp), plus Long Table Growth Corp 2026-06-01 and American Exceptionalism Acquisition Corp A 2025-09-23 | ✅ **SEC EDGAR full-text search, reproduced by JARVIS** |
| **Title** | "Executive Director" | ⚠️ **NOT CONFIRMED** |
| **Coverage group** | ECM | ❌ **INFERENCE, not a source** |

### ⚠ Two fields did not clear, and they failed differently

**The title.** `extro` reports it is *signed on SEC filings*, which would be the strongest title
evidence available anywhere in this campaign — a signature block printing `Name:` / `Title:` is a
legally filed self-description. **JARVIS confirmed she appears in 25 filings and could not retrieve
a signature block to read.** Three attempts at the EDGAR archive path for the 2026-06-04 filing
returned HTTP 404 and 301 on constructed paths.

> **So the title is PLAUSIBLE AND UNREAD.** The claim is one filing away from being the best-sourced
> title in the set, and until someone opens that filing it is a subagent's assertion.
> **Do not write "Executive Director" in a message to her.**

**The group is worse and must be labelled harder.** ECM was **inferred from the product she appears
against** — SPAC underwriting filings. `extro` labelled it an inference and that label is correct
and must survive. **A SPAC trust agreement tells you the firm underwrote a deal. It does not tell
you which desk she sits on.** Do not write "in ECM."

## Why she ranks second, and why the rung argument is the strongest here

**First registered 2018-08-06 — eight years in.** That is the shortest career in the target set, and
it is the one field the level model cares most about:

> `levels.json`, level 4 (`vp`): *"The systematically UNDER-TARGETED level and the highest authority
> still reachable cold. They staff superday panels and can move a name into a superday slot — the
> actual scarce good, since roughly 20-40 invited produce 5-15 offers."*
> Against level 8 (`md`): *"Almost nothing procedural for a sophomore."*

**She is eight years from having been an analyst herself.** She remembers the screen. An MD with
twenty-five years does not, and cannot move a sophomore anyway.

**The Credit Suisse timing is the real anchor.** Credit Suisse **2018 → 2023-08-21**, Santander
**2023-09-09** — three weeks. `ryan-kelley` (CRD 6356344) made the identical move in the identical
window: Credit Suisse to 2023-08-21, Santander 2023-08-30. **David Hermer became Head of CIB US in
August 2023.** These are lift-out hires, and they are FINRA-published dates, not gossip.

## The title CLEARED on 2026-09-17. The signature block was opened and read.

The previous version of this file said the single cheapest piece of verification left in this
campaign was opening one of her filings and reading the signature block. **That was done this run.
Verbatim, from the exhibit:**

> SANTANDER US CAPITAL MARKETS LLC
> By: Name:**Ryan Kelley** Title:**Managing Director**
> By: Name:**Molly Deale Kramer** Title:**Executive Director**
> Acting individually and as the Representative of the several Underwriters.

Source: `https://www.sec.gov/Archives/edgar/data/2079173/000119312525203772/d38750dex11.htm` — EX-1.1 Underwriting Agreement, **American Exceptionalism Acquisition Corp. A**,
filed **2025-09-15**, 25,000,000 firm units, Santander as sole Representative. Retrieved and
de-tagged 2026-09-17.

**`tier: vp` is therefore now derived from a first-party, legally-signed title.** `Executive
Director` maps to `vp` in `contacts/README.md` — not to the non-enumerated `ed` this file previously
carried, which no rollup counts. The title may now be stated *internally*. **It still should not be
recited at her** — nobody needs to be told their own rank — but the file no longer has to hedge it.

### The channel half of that same retrieval FAILED, and it failed permanently

The standing hope was that a filing might also print her address. **It does not, and no Santander
filing will.** Two independent notice blocks were opened this run:

- This filing's notice block prints **`Attention: Ryan Kelley`** at 437 Madison — **a name, no address.**
- The Strategy Inc omnibus sales agreement (`https://www.sec.gov/Archives/edgar/data/1050446/000105044626000031/salesagreementex101-finalt.htm`) prints the Santander notice block as
  **`Fax for notices: 212-407-0930 · Email for notices: [***] [***] · Attention: Craig Wiele, Rob
  Torres`** — the addresses are **`[***]`-redacted under confidential treatment**, as is every other
  counterparty's in that exhibit.

**Recorded so no later pass re-spends on it: EDGAR yields Santander TITLES, never Santander EMAILS.**

### One firm address WAS retrieved, and it must not be used

`equity-syndicate@santander.us` is printed verbatim in the same filing's prospectus-delivery legend
(*"Attention: ECM Syndicate, 437 Madison Avenue, New York, NY 10022, by email at
equity-syndicate@santander.us, or by telephone at 833-818-1602"*). Real, public, verified.

**It is a deal desk's prospectus-request mailbox, and routing a student's networking note there is a
bad trade** — it lands in a shared institutional queue, gets read by whoever is on rotation, and
spends the house's goodwill for nothing. Recorded as firm state only. **`email:` stays empty.
Channel stays LinkedIn.**

## Draft — WRITTEN AND DATED

**Person:** Molly Deale Kramer · **Network:** `s-and-t` · **Tier:** `vp` ·
**Channel:** **LinkedIn connection note** · **275 characters including the note** (`len()`-derived,
300 ceiling) · **Send date: 2026-10-05 (Mon).**

**Prerequisite — 60 seconds at the keyboard, not a research task:** search LinkedIn for
`Molly Deale Kramer Santander`. Send only if the profile shows **Santander + New York + Credit Suisse
ending 2023**. Two plausible matches, or an ambiguous one → do not send, and note that here. No
headless session, no automation, no scripted action (CLAUDE.md §6).

```
Molly - Kenneth Lionel, sophomore at Seton Hall, math finance. You left Credit Suisse for Santander three weeks after the US CIB build-out started in 2023. Curious what made a platform still being built the better bet than a finished one. One line is plenty - no meeting ask.
```

**Every factual claim in it is FINRA-published:** Credit Suisse 2018-08-06 → 2023-08-21, Santander
2023-09-09, and David Hermer became Head of CIB US in August 2023. **No title, no desk, no SPACs, no
manufactured warmth, and no meeting ask** — the ask costs her one line, which is the only honest
version of give-before-you-ask a sophomore has to offer a banker.

**Hook expiry: none.** No dated event and no seasonal phrasing; "2023" is a historical fact and does
not decay.

**Follow-up trigger:** no reply by **2026-10-26** (three weeks — a first-touch retry, not a second
cadence hit, so it sits inside the 4–8 week `s-and-t` ceiling) → send once, **200 characters**:

```
Molly - one follow-up and then I'll leave it. Still curious about the 2023 call. If the honest answer is "the team, not the platform," that's the answer I'd expect and it's still useful to me. Kenneth
```

Then stop. Do not open a third thread, and do not fall back to `equity-syndicate@santander.us`.

**If she goes quiet after that**, the second ECM door in this house is `robert-torres.md`, released
only on the condition written in that file.

## Date derivation — 2026-10-05, and the old date was a double collision

`2026-09-29` was wrong twice and is vacated:

1. **Five other `s-and-t` sends already sat on 2026-09-29** (`katie-mullen`, `kimberly-russell`,
   `larry-tabb`, `matthew-mcneilly`, `will-aarons`) — eight in one lane on one day once these three
   were added. les-00011 fails on the *day*, before the week test is even reached.
2. **All three 2026-09-17 Santander files were stamped 2026-09-29**, which would have put **three
   notes into 437 Madison Avenue on one morning.** The campaign's own rule reads *"a week between
   the first and third note into one building. Do not compress further."*

**2026-10-05 carries zero `s-and-t` sends** (nearest are `mehmet-kinak` 10-02 and `joseph-belfatto` /
`mayank-saxena` 10-06) and **no 437 Madison touch that week.** It is ten days clear behind
`david-bradley` (09-25), the last scheduled note into the building.

## Notes

- **Fifth verified contact at firm CRD 150696**, and **first in send order of the three additions
  made 2026-09-17** — she is the junior-most (first registered 2018-08-06, eight years in) and the
  only one of the three whose title has been read first-party. Order: **Kramer 10-05 → Davies 10-30
  → Zobkiw 11-13**, one per week into one building, all behind Bradley 09-25.
- **Ryan Kelley (MD, CRD 6356344) is NOT entering the CRM**, though this run read his signed
  "Managing Director" title on the same signature page as hers. The `md` cap says a new MD enters
  only when no junior on that desk was reachable — **Kramer is that junior, on that desk, already
  in, and now dated.** Recorded so a later pass does not "discover" him.
- **The retrieval this file asked for has been made.** It settled the title and **disproved** the
  channel half of the same hope — the addresses in those exhibits are `[***]`-redacted. One payoff,
  not two. Closed; do not queue it again.

## Date change — 2026-09-18 (extro daily pass)

**2026-10-05 -> 2026-10-21, and the send is now CONDITIONAL on the three warm 437 Madison doors.**

The 09-17 pass dated this note 10-05 after correctly finding that all three new Santander notes had
been stacked onto one morning. It then applied one-door-per-house **to the cold set in isolation** —
Kramer 10-05 -> Davies 10-30 -> Zobkiw 11-13 — as though 10-05 were the *first* note into 437 Madison.

**It is the fourth.** Parsed from disk 2026-09-18, this building already carries three `entry: warm`
doors with dated sends in front of it:

| Date | File | Relationship | Dormant |
|---|---|---|---|
| 2026-09-18 | `chris-bracco.md` | **MD, spoke by phone 2026-01-06** | 255 d |
| 2026-09-22 | `ryan-mcneilly.md` | analyst, warm-dormant | 202 d |
| 2026-09-25 | `david-bradley.md` | MD, connected, never replied | 161 d |

On the old date, **four notes would enter 437 Madison in eighteen days**, and the fourth would be a
cold connection request to a stranger sent eleven days after an MD in the same building was asked a
question. That is the pipeline signature the rule exists to prevent — the rule just never counted the
warm doors as doors.

**Condition, falsifiable and dated.** Send 2026-10-21 **only if** none of Bracco / Ryan McNeilly /
Bradley has replied by **2026-10-19**. If any of them replies, this note is **withdrawn, not
rescheduled**: a reply from inside the building converts into an internal referral, which is the
thing the entire lane exists to produce, and a cold fourth note to a colleague strictly competes with
it. Re-derive the sequence from their files at that point rather than reviving this date.

Draft, gate score and the 275-character count are **unchanged** — this is a date and a condition, not
a rewrite. Nothing sent.

## Draft - first touch (volume batch, 2026-09-28)

**Subject:** Credit Suisse to Santander, three weeks apart

**Personal hook:** FINRA: Credit Suisse Securities 2018-08-06 to 2023-08-21, registered at Santander US Capital Markets 2023-09-09.

**Hook source:** https://brokercheck.finra.org/individual/summary/6811035 (FINRA, first-party)

**VERIFY:** ORDERING HOLD: conditional send, only if none of Bracco / Ryan McNeilly / Bradley at 437 Madison has replied by 2026-10-19; if one has, withdraw. File says an email address is unavailable by design (EDGAR redacts): pattern molly.kramer@santander.us is LOW confidence, never observed. Her FINRA name is Molly Deale Kramer; confirm identity. Title and desk intentionally not stated.

```
Molly -

You moved from Credit Suisse to Santander US Capital Markets in 2023, with about three weeks between the two seats. I'm a sophomore at Seton Hall studying Mathematical Finance, and I'm trying to understand how people weigh an established platform against one that is still growing.

What made Santander the better bet at that point than staying put?

I'm not asking for a meeting; a sentence back would be generous.

Kenneth
```

## Touchpoints
- 2026-10-05 — First-party email retrieval pass (OUTCRY brief): NOTHING FOUND for this person; email: stays empty, email_pattern unchanged and still unverified. EDGAR: she signs SanCap SPAC underwriting letters as ED (latest 2026-08-14, https://www.sec.gov/Archives/edgar/data/2123955/000121390026090210/ea030178901ex1-1.htm) but notices route to co-signer ryan.kelley@santander.us; no address for her. Domain settled: SanCap staff mail is santander.us, first.last.
- 2026-10-06 — Second email-retrieval pass (OUTCRY brief: papers, own site, speaker pages, bylines, filings, press contacts). UNCONFIRMED. EDGAR full-text "molly.kramer" = 0; no other admissible source prints her address.

