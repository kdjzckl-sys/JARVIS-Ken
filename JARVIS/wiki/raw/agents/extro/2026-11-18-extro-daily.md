---
agent: extro
run: extro-daily
date: 2026-11-18
sourced: 4
drafted: 4
---

# Extro daily pass: 2026-11-18

**Bottom line:** 4 net-new people sourced and verified, and 4 first-touch LinkedIn notes drafted for manual send between Thu 11-19 and Mon 11-23. In the s-and-t lane the split is 1 analyst / 1 associate / 1 vp / 0 md, so the quota is met. The fourth person (Barclays DCM) is filed in the college lane (IB/M&A side), not s-and-t. Nothing was sent or automated.

## Connect queue (part 0)
The queue on disk is the 11-17 18:05 build. This pass ran at 09:08, before today's 09:30 build. All 8 extro moves were worked last night and nothing has changed since, so none got a second text:
- **Pointers to existing staged text:** anders-opitz (#17), shegufta-tasneem (#22) and grayson-stier (#16) in `outbox/2026-11-14-li-followups/FOLLOWUPS.md`.
- **henry-steck:** still dated Tue 12-01.
- **Held:**
  - scott-posner: waiting on Al Savastano's report-back being logged.
  - phyllis-hansell: no published hours on file.
  - hasan-choudhry and jennifer-lecowitch: no hook, which Kenneth's 2-minute profile check would fix.
- **Followups:** all 23 were already staged.

File: `areas/network/connect/drafts/2026-11-18.md`.

## Sourced (part A)
The source is the Markets Media 2026 U.S. Women in Finance finalists list (https://www.marketsmedia.com/2026-u-s-women-in-finance-awards-the-finalists/, 2026-09-28). It prints a current title for each person, which is what failed yesterday: Josephine Chang had no printed rank. The winners page is https://www.marketsmedia.com/2026-us-women-in-finance-awards-the-winners/ (2026-11-16). Every firm was re-checked on FINRA BrokerCheck on 2026-11-18.

| Person | Seat | Tier | Lane | BrokerCheck | Hook |
|---|---|---|---|---|---|
| Elizabeth Lamie | Associate, Deutsche Bank | associate | s-and-t | CRD 7623650, DBSI, industry since 2022-11 | Won Rising Star on 11-16 |
| Imane Seghrouchni | US Rates Trader, J.P. Morgan | analyst (floor; no rank printed, registered 2024-02) | s-and-t | CRD 7858106, JPMS since 2024-02-17 | 2026 finalist, rates desk |
| Ellyse Keller | VP, U.S. Credit, Trumid | vp | s-and-t | CRD 6797433, Trumid since 2023-06; Citi 2018-23 | 2026 finalist; Citi to platform move |
| Lindsey Bertone | Associate, Debt Capital Markets, Barclays | associate | college (IB/M&A) | CRD 7279205, Barclays since 2021-08 | 2026 finalist |

**Considered and dropped:**
- Already in the CRM: Emma McClymont (Instinet), Pollyana Camargo (Barclays).
- Sarah Kouch (BofA Global FICC) is already referenced in pete-desantis.md and jon-rather.md spacing, so she was left alone.
- Chelsea Jiang (Mizuho, 2025 Rising Star): no title retrievable, and her profile page didn't resolve.
- Jackie Mendez (AllianceBernstein, AVP equity trader): the source is from 2024-12 and she has no BrokerCheck hit, so her seat isn't confirmed current.

No Seton Hall alum was found in a junior markets seat this pass.

## Still open
The firms with zero CRM files are unchanged except that this pass added no file at any of them: Mizuho, Natixis, KeyBanc, Raymond James, Neuberger Berman, AllianceBernstein and Franklin Templeton. The finalists list also names junior or mid seats not taken today: Hannah Akdemir (VP, BlackRock, Rising Star winner), Caroline Rose (Director, Sales, Barclays), Allison Uhl (Director, Liquid Financing, Barclays) and Sandra Seppalainen (Director, Global FICC, BofA). They are candidates for a later pass, after a house check.

## Kenneth's moves
1. Send the four notes on their dates (Lamie first, Thu 11-19). Then run `mark_sent.py <slug>`.
2. Send Al Savastano's report-back. That unblocks the Scott Posner intro.
3. Take two minutes on the Choudhry and Lecowitch profiles: note the desk.
