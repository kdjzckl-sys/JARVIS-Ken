---
agent: extro
mode: campaign
date: 2026-10-05
network: mixed
people_count: 12
top_priority: Henry Steck (Stillman '20, ran Stillman's SMIF, now Morgan Stanley; never messaged despite being 1st-degree)
---

# Extro daily pass (PM), 2026-10-05

[draft mode] Connect queue first, then sourcing, then part B. **Nothing sent; no LinkedIn action of any kind.** Every message is in `areas/network/connect/drafts/2026-10-05.md`, each with its own gate score (`py -3 os/career/outreach/cli.py score --stdin --level <tier>`, gate MASS ≤ 40 / SIGNAL ≥ 60).

## What it could not resolve

1. **Matthew Johnson's report-back can't be written.** What was said on 10-04 isn't on file, and the 09-06 export predates the conversation. Kenneth adds two lines to `matthew-a-johnson.md` (what he said, and what Kenneth did with it), and the draft follows. It's also unknown whether a 24-hour thank-you went out.
2. **Engbretson's lacrosse hook is unproven.** The 2019 Hillsboro News-Times article is real ("junior Owen Engbretson", Liberty HS), but nothing public ties that player to the NY Fed analyst. Kenneth checks Owen's own profile for Liberty or Hillsboro. Until then the message runs on the SR1189 result.
3. **Savastano is the bottleneck for two intro asks** (Peña, queued 10-01; Posner, held today). Both wait on the report-back Al has been owed since March.

## Send order (dates are suggestions; Kenneth sends by hand)

| Date | Who | Channel | Move | Gate |
|---|---|---|---|---|
| Wed 10-07 | Grayson Stier (JPM Emerging Talent intern) | LinkedIn thread | reset + seat question | analyst 3/69 SEND |
| Fri 10-09 | Aadi Thayyar | email, in-thread | followup-t1 (re-issue) | md 10/69 SEND |
| Tue 10-13 | Owen Engbretson (NY Fed R&S) | email (SR1189-printed) | kenneth-t1 rewrite | analyst 0/69 SEND |
| Wed 10-14 | Michael Carswell (MS treasury, SHU '26) | LinkedIn thread | note (re-issue) | analyst 5/69 SEND |
| Thu 10-15 | Kristopher Vasquez (TRB, muni underwriting) | LinkedIn request, 289 ch | cold first touch | vp 0/68 SEND |
| Tue 10-20 | Julius Rees (Oppenheimer PF) | LinkedIn request, 279 ch | cold first touch | vp 3/69 SEND |
| Thu 10-22 | Peter Chang (Citi corporate actions) | LinkedIn message | seat question | analyst 3/69 SEND |
| Mon 10-26+ | Aadi Thayyar | email, in-thread | followup-t2 release, if silent | followup 10/60 SEND |
| Tue 10-27 | Henry Steck (MS, SHU '20) | LinkedIn message | shared-fund first touch | associate 3/69 SEND |
| Tue 11-17 | Adam Howard (UBS stock plans) | LinkedIn message | seat question | associate 0/64 SEND |
| Tue 12-01 | Michael Waldron (JPM, SHU '26) | LinkedIn message | Stillman Exchange feature ask | alumni 3/74 SEND |

Held, no draft: Matthew Johnson (see above) and Scott Posner (`blocked_by: albert-savastano.md`).

## Sourcing (A): 3 net-new

| Person | Firm / seat | Tier | Why-them | Source |
|---|---|---|---|---|
| Henry Steck | Morgan Stanley, Associate, Transportation & Infrastructure | associate | Stillman '20, held leadership roles in Stillman's SMIF (the Hall Street Fund, where Kenneth is co-VP); joined MS as an Institutional Securities Rotational Analyst | shu.edu class-of-2020 feature (re-read today); seat from Kenneth's export; BrokerCheck 7123481 |
| Kristopher Vasquez | TRB Capital Markets, SVP Competitive & Negotiated Underwriting (Dallas) | vp | Prices muni deals and built the team's risk and pricing models; more than $350M in competitive bids this year | trb.bank member page; Bond Buyer 2026 Rising Stars |
| Julius Rees | Oppenheimer & Co., Director, Public Finance Banking (NY) | n/a (lane `college`, IB side) | At 27, trains Oppenheimer's NY first- and second-year analysts and associates | Bond Buyer 2026 Rising Stars; BrokerCheck 7559105 |

Plus 4 contact files created from Kenneth's export for queue moves: Grayson Stier, Scott Posner, Peter Chang, Adam Howard.

**Seniority mix (s-and-t sourced): associate 1 / vp 1 / md 0.** 100% junior-or-VP; md cap unspent. Lane md share 34.6% to 32.7%.

**Rejected or dead-ended, recorded so nobody re-runs them:**
- Mark Walier '24: Citi Global Markets, Active per BrokerCheck, but no title published anywhere, so he fails field 3.
- Henry Steck's MarketScreener "Market Strategist" title: undated aggregator that contradicts SHU and the export. Rejected.
- Leiya Istambouli '24: Lord Abbett is already open via `leah-traub.md`.
- 2024 CFA Research Challenge MBAs (Khosla, Parra, Barnoski): no FINRA record, not in the export.
- Stillman Exchange blog: returns 403.
- WisdomTree outlook authors: all senior.

## Corrections made in place

- **Engbretson:** the 09-22 draft was off-format ("Owen - / Cold note / 15 minutes"). Rewritten to kenneth-t1. The file's old "NO email exists" section is superseded: the address is printed in SR1189 itself. **The 09-28 Gmail draft must be deleted before sending.**
- **Waldron:** the 10-04 seat question is superseded by the feature ask. It needs the Exchange editor's OK first.
- **Chang:** the Acquisition Network line is in past tense, per `profile.json` ("NOT current").
- **Grayson Stier:** the queue's `report_back` didn't fit, because his one thread ended on an unanswered Primerica ask. The draft owns that in its first line.
