---
name: Joseph Vehec
network: s-and-t
tier: vp
entry: sourced
role: Senior Vice President, Corporate Banking — PNC Bank, National Association (title read first-party from an SEC-filed signature block; corroborated independently on his public LinkedIn listing)
firm: PNC Bank, National Association
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-09-19
first_touch: ""
planned_first_touch: 2026-12-17
last_touch: ""
next_touch: 2026-12-17
priority: medium
pirate_overlap: false
email: ""
email_pattern: "joseph.vehec@pnc.com"
email_pattern_basis: "pnc bank published format (high confidence), constructed 2026-09-28 by bin/network/email_patterns.py. HYPOTHESIS — never observed."
linkedin: https://www.linkedin.com/in/joseph-vehec-48164529/
phone: ""
channel: linkedin
channel_verified: verified
channel_source: "https://www.linkedin.com/in/joseph-vehec-48164529/ (public search-indexed listing — title 'Senior Vice President at PNC' cross-checked against the SEC signature block, not fetched while logged in)"
email_source: ""
email_verified: ""
inbox: ""
channel_checked: 2026-09-19
source_urls:
  - https://www.sec.gov/Archives/edgar/data/785786/000078578626000038/exhibit101-2026secondarcre.htm
  - https://www.linkedin.com/in/joseph-vehec-48164529/
headline: "PNC's bookrunner seat on the Plexus revolver"
queued_at: "2026-09-28"
gmail_draft_at: "2026-10-08"
---

# Joseph Vehec

## Gate fields — all five PASS

| Field | Value | Source |
|---|---|---|
| Full name | **Joseph Vehec** | SEC-filed signature block + public LinkedIn listing (name matches on both) |
| Current firm | **PNC Bank, National Association** | same |
| Current title | **Senior Vice President** | read verbatim off the signature page; LinkedIn's public search snippet independently reads "Senior Vice President at PNC" |
| Why-them | **He signed for PNC as Co-Syndication Agent and Joint Lead Arranger/Bookrunner** on Plexus Corp's Second Amended and Restated Credit Agreement, dated June 5, 2026 — PNC ran syndication on that facility, not just participated as one of nine lenders | same |
| Source URL | SEC EDGAR exhibit, fetched and read in full 2026-09-19; LinkedIn public listing, read from search results only (no login, no scrape) | above |

**Title read verbatim, fetched on this box 2026-09-19:**

> `PNC BANK, NATIONAL ASSOCIATION, individually as a Lender, as an LC Issuer and as a Co-Syndication Agent`
> `By: /s/ Joseph Vehec / Name: Joseph Vehec / Title: Senior Vice President`
> — *Plexus Corp. Second Amended and Restated Credit Agreement, dated as of June 5, 2026*

## Why-them — the agent role, not the participant role

PNC is one of three named agent banks on this facility (alongside JPMorgan as Administrative
Agent and U.S. Bank as co-Syndication Agent) and one of three Joint Lead Arrangers/Joint Book
Runners on the cover page. That is a running role, not a one-time check-writing participation —
PNC is doing ongoing syndication and agency work on Plexus's revolver. Vehec's signature is on
the entity that carries that role, which is the hook: what does an agent bank's desk actually do
between signing and drawdown, distinct from what a plain participant lender does.

## Honest desk-fit note — say this, don't paper over it

This is PNC's **corporate banking / loan syndication** seat — same category as
`james-cochran.md` (HSBC loan capital markets/agency). It is **not** sales & trading and should
never be described as such in a message. It is closer to Kenneth's actual target than a pure
commercial lender because syndication and bookrunning sit adjacent to DCM.

## Tier — `vp`

"Senior Vice President" maps to the `vp` tier per `contacts/README.md` (same mapping already
used for `paul-duffy.md`, Senior VP at JonesTrading). Not `md` — PNC's Managing Director titles
on comparable deals sit a level above this.

**Seton Hall tie: none.** Do not imply one. Penn State, based in Milwaukee per his public
LinkedIn listing — do not open on geography, it isn't a hook here.

## House note — first PNC contact in this CRM

No existing PNC contact to source down from; this opens the house. If a future pass finds a PNC
MD, this is the desk to source down from, not the reverse.

## Draft — first touch (LinkedIn connection note, planned send 2026-12-17)

**286 characters** (limit 300) — derived with `len()` against the literal string below on
2026-09-19, before this number was written.

**Hook expiry: NONE.** Derived from the string: "Plexus Corp's June 2026 credit facility" is a
dated, signed, filed fact and stays true indefinitely — it recedes in relevance over time but
never becomes false. Re-check only if this is still unsent past mid-2028.

**Prerequisites to send: NONE.** Channel is live (LinkedIn), unlike Cochran (blocked, no profile
found) — Kenneth can send this one without an intermediate identification step, subject to his
own 60-second glance to confirm the profile matches (common name check not required here — low
collision risk on "Joseph Vehec").

**Note text:**

> Hi Joseph — Stillman sophomore (Math Finance), tracking S&T recruiting. Saw PNC signed as
> Co-Syndication Agent and Joint Bookrunner on Plexus Corp's June 2026 credit facility — curious
> what an agent bank actually does once a deal like that closes. Open to five minutes if you have
> them.

## Touchpoints

_(none — never contacted)_

## Send date — why 2026-12-17

Swept `next_touch` across all `s-and-t` files with quotes stripped first (the parser bug logged
in `james-cochran.md`: 32% of the CRM quotes the field, and a naive regex skips them). The latest
currently-scheduled `s-and-t` send is 2026-12-16 (`alexis-bancroft.md`); 2026-12-17 is the next
open weekday with no same-day collision and no PNC house to collide with. Same caveat as every
recent addition to this lane: the `s-and-t` calendar is booked solid from early October through
mid-December on sends that have not yet gone out — dating this correctly is arithmetic, not
progress on the actual bottleneck, which is send-side (see `goals/network-outreach.md` §Kenneth's
hands).

## Draft - first touch (volume batch, 2026-09-28)

**Subject:** PNC's bookrunner seat on the Plexus revolver

**Personal hook:** He signed for PNC Bank (Senior Vice President) on Plexus Corp's Second Amended and Restated Credit Agreement, 2026-06-05, where PNC was co-syndication agent and a joint lead arranger/bookrunner.

**Hook source:** https://www.sec.gov/Archives/edgar/data/785786/000078578626000038/exhibit101-2026secondarcre.htm

**VERIFY:** Address is a high-confidence pattern (joseph.vehec@pnc.com) but never observed. Seat is corporate banking/syndication, not S&T: never describe it as trading. Originally staged 2026-12-17.

```
Joseph -

PNC signed Plexus Corp's amended credit agreement in June as co-syndication agent and one of three joint lead arrangers, and your name is on that signature page.

How much of a bookrunner's work on a facility like that is pricing it, versus knowing which lenders will actually take an allocation?

I'm a Math Finance sophomore at Seton Hall. My internship is M&A deal sourcing, so loan syndication is a part of the deal I've never seen from inside. One line would teach me something.

Kenneth
```
