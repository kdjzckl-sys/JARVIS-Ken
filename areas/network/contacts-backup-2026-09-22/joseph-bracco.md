---
name: Joseph Bracco
network: s-and-t
tier: vp
entry: directed
role: ED
firm: JPMC
group: Institutional Sales & Trading
how_kenneth_knows: ""
how_met: cold
status: cold
source: kenneth-sheet
sourced: 2026-09-15
first_touch: ""
planned_first_touch: "2026-09-17"
last_touch: ""
next_touch: "2026-09-17"
priority: high
pirate_overlap: false
email: ""
email_pattern: "joseph.bracco@jpmorgan.com"
email_pattern_basis: "jpmorgan published format (medium confidence), constructed 2026-09-15 by bin/network/email_patterns.py. HYPOTHESIS — never observed."
linkedin: ""
channel: ""
channel_verified: pattern
email_source: ""
email_verified: ""
phone: ""
inbox: ""
channel_source: ""
channel_checked: ""
headline: "Positioning rather than valuation — is that the institutional seat?"
template: vp-t1
queued_at: "2026-09-15"
gmail_draft_at: "2026-09-15"
---

# Joseph Bracco

**Firm:** JPMC
**Seat:** ED
**Group/desk:** Institutional Sales & Trading
**Tier:** UNMAPPED — title did not map cleanly; do not guess one

## Why them

Learn about what he does & who is he as person

## Talking point (Kenneth's own note, verbatim from the sheet)

He does fundraising for St. Jude's

> Entered from `S&T Networking.xlsx` on 2026-09-15 via `bin/network/sheet_sync.py`.
> `entry: directed` — Kenneth named this target himself, so there is no
> fabrication risk, but he has not met them: the relationship is cold and
> `how_kenneth_knows` stays empty. The talking point above is his research,
> not a retrieved first-party claim. **Anything in it that would go into an
> outgoing email must be verified against a public source first** — a detail
> that is wrong in a cold email to an MD is unrecoverable.

## Channel

No address retrieved yet. Run:

    py -3 bin/network/sheet_sync.py --status
    python bin/network/email_patterns.py "Joseph Bracco" "JPMC"

A constructed address goes in `email_pattern:`, never in `email:`.

## Superseded draft — as written 2026-09-15

**Channel:** email (constructed address — see `email_pattern:`). **Template:** `vp-t2` from `docs/ib-outreach-templates.md`.
**Subject (43 chars):** Institutional S&T - Seton Hall '29 question
**Body: 113 words.** Target for this template: 90–110.
**Send:** 2026-09-17, after 4:30pm ET. Never during market hours.

> **VERIFY BEFORE SENDING:** No verification blocker. The St. Jude's fundraising note in your sheet is deliberately NOT in this email — it's call material, not cold-email material.

> The observation in the opening sentence is written in Kenneth's voice but was
> drafted, not formed by him. It is the sentence he will be asked to defend if
> this person replies. Read it and either own it or change it — do not send a
> view you cannot hold for ten minutes on a call.

```
Mr. Bracco —

I'm a Math Finance sophomore at Seton Hall (Stillman), class of '29, targeting a Markets seat for Summer 2028.

I'm writing to you specifically because institutional sales and trading is the seat I keep being told a Math Finance background prepares you for, and I want to know what it actually prepares you for versus what you only learn on the desk.

Background: sector coverage on Seton Hall's Hall Street Fund, an M&A deal-sourcing internship at Acquisition Network, and two companies I built and still run.

I'm not asking for a referral — I'd like 20 minutes to hear how you'd tell a sophomore to spend the next 18 months.
```

_Signature is appended by the transport (`signature` in st-emails.json) — it is
deliberately NOT part of the body, or it would be sent twice._


---

## 2026-09-17 — SCORED THROUGH THE OUTREACH GATE. THIS IS THE SEND COPY.

Run through `os/career/outreach` (`/pitch`), level `vp`, template `vp-t1`.

**The 2026-09-15 copy failed on three counts at once**, and only one of them was wording:

1. **Boilerplate share 39%.** A 39% overlap of 5-grams with the other seven messages in
   the same batch — the identical opening sentence, the identical `Background:` line,
   the identical closing ask. The measurement is on Kenneth's own tape: it is exactly
   what these recipients would see if they compared notes.
2. **Length** — over the 100-word cap for this level, against the one measured prior
   there is (reply rate falls monotonically with length, n=6337).
3. **The subject** — *"... - Seton Hall '29"* is the corpus's dominant subject pattern,
   school plus cohort plus intent. It sorts the email into a pile before it opens.

**What was kept.** This one needed a claim, not a trim. The original's second paragraph was about KENNETH -- *"the seat I keep being told a Math Finance background prepares you for"* -- so there was nothing in it for the recipient to agree or disagree with.

**What was cut.** the same generic 20-minute career ask, and the self-description that opened it

**Send copy, scored 2026-09-17: MASS 5.0 · SIGNAL 93.2 · 89 words · boilerplate 0% ·
zero cliche hits · verdict SEND.**

**Subject:** Positioning rather than valuation — is that the institutional seat?

## Draft — send copy

```
Mr. Bracco —

In Institutional Sales & Trading the client can usually price the thing himself. So my guess is that what he's really buying is your read on who else is in the trade — positioning, not valuation.

If that's right, the skill is inventory and flow rather than analysis, which is close to the opposite of what a quantitative degree trains for.

I'd expect to have the split wrong. Sophomore, Mathematical Finance, class of 2029; two companies I built and still run.

Which half of it is actually the job?
```

**One honest limit on this one.** The only retrieved first-party fact on file about Bracco is his desk. The talking point in this file (St. Jude fundraising) is Kenneth's own research, not a retrieved claim, so it is NOT asserted in the email -- the file's own rule. That makes the anchor here his seat rather than his work, which is a weaker anchor than Parker's by construction. **The fix is not better wording. It is retrieving one first-party fact about him, or accepting that this is the weaker of the two sends.**

### The blocker this send still has, and it is not the copy

`email_status: pattern`. The address was CONSTRUCTED by
`bin/network/email_patterns.py` and is labelled in this file's own frontmatter as a
**HYPOTHESIS — never observed.** A perfect email to a guessed address teaches nothing:
a non-reply may be a bounce. `learn.py` will not draw a copy conclusion from it, and
neither should Kenneth.

### Touchpoint

- 2026-09-17 — Rewritten against `vp-t1` and scored. Boilerplate 39% → 0%,
  MASS → 5.0, subject rewritten. **Still unsent; address still unverified.**


## 2026-09-17 — `group` SPELLING CORRECTED: "Insitutional" → "Institutional"

Transcribed from `S&T Networking.xlsx` on 2026-09-15 with the typo intact (2
occurrence(s)). Corrected here because the field is supposed to record his desk,
and a misspelling is not data.

**It was also silently breaking the outreach gate.** `os/career/outreach` tests
whether a draft names a retrieved fact about the recipient, matched against the
contact file's own fields. The email spelled the desk correctly, the CRM did not,
so the match failed and the message read as having no anchor at all — a data-entry
typo presenting as a copy problem. **If a re-import from the spreadsheet ever
reintroduces it, fix the spreadsheet, not this file.**
