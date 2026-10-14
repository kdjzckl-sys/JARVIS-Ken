---
agent: hunter
date: 2026-10-14
mode: packet
slug: st-insight-packets
links: ["[[Hunter]]", "[[Citi]]", "[[TD Securities]]", "[[Susquehanna International Group]]", "[[Five Rings]]", "[[PGIM]]"]
---

# Hunter packet pass, 2026-10-14: the five S&T insight items on the sticky pad

**The answer:** four programs are live first-party and have complete packets. Three need nothing from Kenneth except
creating a portal account and clicking submit (Citi, TD, SIG). Five Rings needs his transcript PDF. PGIM is already
applied (09-21). Whether the HireVue was completed is **unknown**, and the inbox suggests it was not: there is no
completion email, and the 7-day window closed about 10-07.

## Submit order

| # | Program | Closes (first-party) | Packet | Est. min | Apply |
|---|---|---|---|---|---|
| 1 | Citi Early ID, Markets (S&T) | 10-23 11:59 PM ET | READY | ~20 | Workday req 261000166 |
| 2 | TD Securities 2027 Invest in Success | 10-28 11:59 PM ET (safe 10-27) | READY, essay PDF built | ~12 | Workday R_1515362 |
| 3 | SIG Discovery, Capital Markets (+ optional QT 11148) | 11259 none stated; 11148 11-16 | READY | ~15 (+5) | iCIMS 11259 / 11148 |
| 4 | Five Rings LINK 2027 | none stated; sessions start Jan 4 | NEEDS transcript | ~12 | Greenhouse 5394515008 |
| 5 | PGIM Credit Sophomore Externship | applied 09-21; HireVue window ~10-07 | n/a, check HireVue | 5 | HireVue status page |

## What changed

- **Citi: the sticky's "NOT POSTED yet" is stale.** Req 261000166 has been live since 10-09. Workday CXS returned
  HTTP 200 with `canApply: true`, and the body reads "Applications close on October 23rd at 11:59 PM ET". The
  reviewer found no wrong number. It flagged the team answer as a duty list with an unsupported "every conversation…"
  line, and that answer was rebuilt on the four-person Point72 Li Auto case.
- **TD: the essay was rewritten and rendered to PDF**
  (`Downloads/applications-2026-10/Lionel, Kenneth - TD Invest in Success Essay.pdf`). It is 287 words (294 by a raw
  count) against a 300-word cap, and the slop scorer gave it 0.0 (clean). The reviewer caught a timing error: the
  essay said the program came "a year before the 2028 cycle", but the program is the start of that cycle, because it
  ends in a guaranteed on-site interview. The new essay names that interview and ties it to TD's own Global Markets
  list. **Pay is now stated: $30-45/hr**, so TD counts as paid under the 10-13 rule.
- **SIG: this was the first fresh-context review the packet has had, and it blocked two claims.** One answer
  attributed the Almgren-Chriss scoring to the market-making seat; the resume says it was the execution seat. Another
  called building a target list "selling commercially". Both are fixed. The 11150 Equity + Macro suggestion was
  withdrawn under the S&T-only rule. **QT 11148 was added as an optional second track:** it closes 11-16, is
  invitation-only, and its posting says "we will be in touch in October".
- **Five Rings:** live, with no close date. The form has no free-text questions. The LINK[0] clash advice was
  withdrawn because Bracebridge was killed on 10-12.
- **PGIM:** the full HireVue thread is the 09-30 invite plus reminders on 10-02 and 10-05. No completion email exists.
  The sticky's "10/12" has no source in the inbox. Kenneth can check the status page (code Pt4897p-brxct2). If it has
  lapsed, the ask goes to campus.recruiting@prudential.com, and extro drafts it.

## Defects in how hunter drafts, so they stop recurring

1. **A resume finding attached to the wrong part of a project.** On SIG, Almgren-Chriss was credited to the
   market-making seat instead of the execution seat.
2. **Program timing described relative to a recruiting cycle without checking what the program itself confers.** On
   TD, the essay said "a year before" when the program is the start of the cycle.
3. **Prospecting described as selling.** On SIG, "commercially" was used about a target list, and on Citi, "every
   conversation" implied call volume. No client has signed and no call activity is recorded.

## Open, outside this pass

- `queue_query.py --check` reports 3 roles with overdue revisit dates: contrary-venture-partner,
  lazard-am-quantitative-research, and tulane-imo.
- `cv_route.py claims` reports that `citi-markets-sales-trading-summer-analyst-2027` cites Stillman Exchange, which the
  S&T page does not carry.
- **Sales evidence is absent from the S&T page.** Citi lists Sales first and asks for comfort with clients, and the ATS
  flags `sales` as missing on all four postings. The WOW and field-sales facts are not on disk in a form hunter can
  cite. Whether to add them is Kenneth's call, through `content.py`.
