---
name: Reid Malley
network: s-and-t
tier: vp
entry: sourced
role: Vice President — Regions Bank (commercial lending / loan agency; title read first-party from two independent SEC-filed 2026 signature blocks, three weeks apart)
firm: Regions Bank (a Regions Financial Corporation subsidiary)
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-09-19
first_touch: ""
planned_first_touch: 2026-12-21
last_touch: ""
next_touch: 2026-12-21
priority: medium
pirate_overlap: false
email: ""
email_pattern: "reid-malley@ubs.com"
email_pattern_basis: "ubs published format (medium confidence), constructed 2026-09-28 by bin/network/email_patterns.py. HYPOTHESIS — never observed."
linkedin: ""
phone: ""
channel: unspecified
channel_verified: none
channel_source: ""
email_source: ""
email_verified: ""
inbox: ""
channel_checked: 2026-09-19
blocked_by: "Channel only. No personal LinkedIn profile URL retrieved by search. A third-party aggregator (ZoomInfo) lists a masked address (r***@regions.com) and a conflicting title ('Credit Products Analyst', undated) — the masked address is not usable and les-00019 bars constructing one from a pattern; the conflicting title is not treated as authoritative against two independent, dated, first-party SEC signature blocks. Every gate field is cleared and the why-them is dated and checkable. Release on channel (a 60-second logged-in LinkedIn identification Kenneth does at the keyboard, not a research task)."
source_urls:
  - https://www.sec.gov/Archives/edgar/data/1295810/000119312526342819/d371597dex101.htm
  - https://www.sec.gov/Archives/edgar/data/1728951/000172895126000066/ex101-8thamendcreditagreem.htm
headline: "Essential Properties and Sunstone, lender side"
queued_at: "2026-09-28"
---

# Reid Malley

## Gate fields — all five PASS

| Field | Value | Source |
|---|---|---|
| Full name | **Reid Malley** | Two independent SEC-filed signature blocks, name matches verbatim both times |
| Current firm | **Regions Bank**, a Regions Financial Corporation subsidiary | Both signature blocks read "REGIONS BANK, as a Lender" |
| Current title | **Vice President** | Read verbatim off both signature pages, three weeks apart — not a single-source claim |
| Why-them | He personally signed as Regions Bank's authorized representative on two separate corporate credit-facility amendments in the last six weeks — Sunstone Hotel Partnership's First Amendment (filed 2026-08-11) and Essential Properties Realty Trust's Eighth Amendment (filed 2026-09-16, three days before this pass) — both NYSE-listed REITs | SEC EDGAR, both exhibits fetched and read in full |
| Source URL | Two SEC EDGAR exhibits, both fetched and read in full 2026-09-19 | above |

**Title read verbatim, fetched on this box 2026-09-19, TWICE, three weeks apart:**

> `REGIONS BANK, as a Lender`
> `By: /s/ Reid Malley / Name: Reid Malley / Title: Vice President`
> — *Sunstone Hotel Partnership, LLC, First Amendment to Third Amended and Restated Credit Agreement, filed 2026-08-11*

> `REGIONS BANK, as a Lender`
> `By: /s/ Reid Malley / Name: Reid Malley / Title: Vice President`
> — *Essential Properties Realty Trust, Inc., Eighth Amendment to Amended and Restated Credit Agreement, filed 2026-09-16*

**Why two filings, not one:** ZoomInfo's aggregator page names him "Credit Products Analyst" with
no date and a masked email. Rather than pick a side, this file went back to EDGAR full-text search
for every filing mentioning "Reid Malley" and found a second, more recent signature independently
confirming "Vice President" — the same title, three weeks apart, both 2026, both first-party legal
documents he personally signed. Two dated first-party sources beat one undated aggregator page;
the aggregator claim is recorded above (in `blocked_by`) rather than silently dropped.

## Honest desk-fit note — say this, don't paper over it

This is Regions Bank's **commercial lending / loan agency** seat — same category as
`james-cochran.md` (HSBC), `joseph-vehec.md` (PNC) and `anika-kirs.md` (Truist): a bank-entity
officer signing credit agreements, not a sales & trading desk. Never described as S&T in a message.

## Tier — `vp`

"Vice President" is the base `vp` band per `contacts/README.md`. Not `md` — no Managing
Director / Head-of / Chief component in the title, and neither filing gives him signing authority
as Administrative Agent (only "as a Lender"), which is a smaller mandate than the agency role
`anika-kirs.md` and `joseph-vehec.md` hold at their banks.

**Seton Hall tie: none.** Do not imply one.

## House note — first Regions Bank contact in this CRM

Checked the firm-field sweep before sourcing (`grep -h "^firm:" areas/network/contacts/*.md`) —
zero prior Regions entries. Opens a new house rather than sourcing down an existing one.

## Draft — NOT WRITTEN. Blocked on channel.

No personal LinkedIn profile URL was retrieved by search. ZoomInfo surfaced a masked corporate
address (`r***@regions.com`) — not a usable channel, and no Regions email pattern has ever been
observed by this CRM, so none is constructed (`les-00019`). **Prerequisite to send: a logged-in
LinkedIn identification by Kenneth**, not further research — the same class of block as
`james-cochran.md` and `anika-kirs.md`.

## Touchpoints

_(none — never contacted)_

## Send date — why 2026-12-21

Swept `next_touch` across every `s-and-t` file with quotes stripped first (`les-00013`'s parser
bug — the CRM quotes the field inconsistently). The latest currently-scheduled `s-and-t` send is
2026-12-18 (`anika-kirs.md`); 2026-12-18 is a Friday, so 2026-12-21 (Monday) is the next open
weekday. No `s-and-t` collision on that date; two `auctus`-lane files (`christiana-foglio.md`,
`douglas-tomson.md`) reference 2026-12-21 but sit in a different lane with no shared recipient
circuit (`les-00007` governs same-lane collisions). Since this opens a new house, no
house-spacing constraint applies either. Same standing caveat as every recent addition: this date
is arithmetically correct and not a proxy for progress on the actual bottleneck, which is
send-side — see `goals/network-outreach.md` §Kenneth's hands.

## Draft - first touch (volume batch, 2026-09-28)

**Subject:** Essential Properties and Sunstone, lender side

**Personal hook:** Signed as Regions Bank, as a Lender, Vice President, on Sunstone Hotel Partnership's First Amendment (filed 2026-08-11) and Essential Properties Realty Trust's Eighth Amendment (filed 2026-09-16).

**Hook source:** https://www.sec.gov/Archives/edgar/data/1295810/000119312526342819/d371597dex101.htm + https://www.sec.gov/Archives/edgar/data/1728951/000172895126000066/ex101-8thamendcreditagreem.htm

**VERIFY:** ADDRESS IS WRONG FIRM: email_pattern reads reid-malley@ubs.com (UBS, medium confidence) but he is at Regions Bank. Do NOT send to it. ZoomInfo shows a masked r***@regions.com and a conflicting undated title (Credit Products Analyst); two SEC signature blocks say Vice President. Channel still blocked; commercial lending seat, never describe as S&T.

```
Reid -

Your signature is on Regions Bank's lender page for both the Sunstone Hotel Partnership credit agreement amendment in August and Essential Properties Realty Trust's eighth amendment in September. I'm a Math Finance sophomore at Seton Hall and intern in M&A deal sourcing, so I usually see companies before they borrow, not after.

On a REIT revolver amendment, what is the lender actually pushing hardest on right now?

Kenneth
```
