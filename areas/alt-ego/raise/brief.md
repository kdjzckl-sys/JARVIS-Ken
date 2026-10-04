---
agent: bugatti
query: Mass VC outreach lane for Alt. Ego - targets, cold email, sequencing
date: 2026-10-03
mode: default
scope: pre-seed/seed investors, student-founder programs, angels in consumer AI / social / self-improvement / gamified wellness
top_finding: Three program deadlines (speedrun SR008 priority window Oct 12 - Nov 1, YC W27 Nov 2, Techstars NYC Nov 18) land right after the Oct 5 beta. That makes week-1 and week-2 data worth more than any cold email sent before them.
---

# Alt. Ego raise: sequencing brief

VERIFY: (1) the speedrun SR008 priority window (Oct 12 - Nov 1), YC W27 (Nov 2), and Techstars NYC (Nov 18) dates. All three were read from the first-party pages on 2026-10-03; re-check on the day you apply. (2) That the Brotherhood description in the email matches what the beta actually ships.

## Pushback first

"Mass outreach" at 0 users is the wrong move, and the list is built to stop it from happening. A cold email to a fund is a first impression you can't redo. Send 126 of them on a pitch with no data and you use up the inbound slot at every fund that would read you again in eight weeks with numbers. Tomo cleared a tier-1 seed with tens of thousands of paying subscribers and about 20 engagement days a month (09-12 brief). Rosebud, Momo, and Status all raised with product in market. At 0 users, the only doors that make sense open now are the ones designed for founders without traction: student programs and accelerators. Everything else waits for the beta numbers.

## What's in the folder

- `vc-targets.csv`: 126 targets. **21 tier A, 47 tier B, 58 tier C.** **58 have contact paths verified on a first-party page; 68 don't** (warm intro, JS-rendered site, or a third-party source only). No email was guessed. Two addresses come with a caveat, both flagged in the row: Banana's comes from Turner's own written instruction, and Inspired publishes two variants on its site.
- `email-drafts.md`: the master email, three `{{traction}}` variants, 21 tier-A personalization lines, and a two-step follow-up.

## Sequencing

**Wave 0: now through Oct 11, programs that take you at 0 users.**
- **Z Fellows**: rolling, $10K, one week, almost no dilution. Apply this weekend. No traction needed.
- **Dorm Room Fund**: built for current students. Founder Airtable form is live. Apply this week with variant A, then update with week-one numbers.
- **Contrary**: applications portal. Same approach as DRF.
- Start the **YC W27** and **speedrun SR008** applications now. Don't submit them yet (see wave 1).

**Wave 1: Oct 12 - Nov 2, programs with deadlines, using week-1 and week-2 data.**
- **a16z speedrun SR008**: the priority window runs Oct 12 - Nov 1. Submit around Oct 19-26 with D7 and early D14. Momo, their self-care companion bet, is the comp they already own.
- **YC W27**: on-time deadline is Nov 2, 8pm PT. Submit by Oct 30 with D14.
- **PearX W27**: applications are open and the deadline isn't shown. Find it on the form and treat it like YC. Of all the targets, Pear has the most relevant recent bets: Kindroid, Series (Yale students), and Tomo.
- **LAUNCH ($125K)** and **Founders, Inc.** (Joon is their gamified real-life-behavior comp): both have rolling cold forms. Send them with D7.
- **Techstars NYC**: final deadline Nov 18. Send it only if the YC and speedrun answers don't make it moot.

**Wave 2: Oct 19 - Nov 9, tier-A cold email to funds, after D7 exists.**
Order these by fit to the evidence, not by brand: BCV (Tomo lead), Uncork (pitch inbox, Hallow), Notation, Courtside, Torch, Forerunner, Founder Collective, Slow, Banana, Weekend, Inspired, USV, Khosla. That's 13 emails. Send 3-4 a day so replies don't pile up, and log each send outside JARVIS. JARVIS is not the CRM.

**Wave 3: after any yes, B tier through warm intros.**
An accelerator acceptance or a term sheet from wave 1 or 2 is the warm intro. That's how you get to Lightspeed, Greycroft, Bessemer, Collab, Accel, Basis Set, SignalFire, and the Tomo/Rosebud/Status co-investors. Without it, those rows stay dormant. Tier C is filler. Don't send to it unless a specific reason turns up.

## What each tier needs to see

| Tier | Minimum proof | Why |
|---|---|---|
| Programs (Z, DRF, Contrary, YC, speedrun, Pear, LAUNCH, F.inc) | Shipped product, a demo video, founder speed, any real users | They underwrite the founder. YC and speedrun both ask for a short video. |
| Tier-A funds | 7-14 days of cohort data: signups, % who finish Astra, D1/D7, Brotherhood houses formed, invites sent per active user | Their portfolio comps all raised in market. Your D7 is the first thing they'll ask about. |
| Tier-B funds (multi-stage consumer) | D30 at or above ~30% on a non-friends cohort, plus some growth beyond your own network | (inference) The 05-20 brief's consumer bar. Treat it as directional, not a benchmark. |
| Angels | A warm intro plus one clean metric | Speed and signal, not diligence. |

## Gaps before anything sends

1. **Measurement.** As of 09-05, `beta-readiness.md` shows 0 users ever and no analytics layer. If D1/D7 can't be pulled from the database on Oct 12, variant B of the email can't be written and wave 2 slips. Before Monday, confirm that signup timestamps and per-day activity (course/module completions) can be queried by cohort.
2. **Demo video (2 min).** YC, speedrun, and Embed all ask for one, and every email ends by offering one. There's no evidence it exists.
3. **One-pager or short deck.** None found in `areas/alt-ego/`. `/raise` (the narrative spine) has never been run. That leaves no "why now", no market slide, and no use-of-funds answer for `{{round_and_size}}` and `{{use_of_funds}}`. Run `/raise` before wave 2, not before wave 0.
4. **Entity. BLOCKER (updated 2026-10-04 from the OPC learning layer).** Every SAFE (speedrun, YC, Pear, DRF) needs a company to sign it, and no incorporation record turned up in the repo. Unknown whether Kenneth formed one outside it.
   - **Action:** form a **Delaware C-corp**, register it in NJ, and file the **83(b) within 30 days** of the founder stock grant.
   - **Trigger:** the *first* of (a) any program says yes, (b) any money comes in, (c) any paying user. The free, invite-only friends beta trips none of these.
   - **Why the timing matters:** §1202 QSBS for stock issued after 2025-07-04 excludes 50/75/100% of gain at 3/4/5 years, capped at $15M (or 10x basis), with a $75M gross-asset test. The clock starts at issuance, at the lowest valuation the company will ever have. An LLC-first path restarts it later (`os/forge/research/opc-2026-10/learning/passes/T07.md`, T04).
   - **Running cost:** DE franchise tax $175 (authorized-shares method) or $400 (assumed-par minimum), $50 DE annual report, NJ certificate of authority, NJ corporate minimum tax.
   - **Unconfirmed:** NJ's conformity to the new §1202 from 2026-01-01 is trade-sourced only.
   - Questions for the CPA/attorney are in `os/altego/entity/formation-questions.md`. Nothing is filed or bought until Kenneth decides.
5. **The ask.** No round size has been decided. The 05-20 brief comps consumer-AI pre-seed at about $10-11M pre-money (unverified, 2025 data). Accelerator terms (YC's 7%, speedrun's 10%) will set the first price, so decide whether you want that price before you apply to both.

## Named risk: solo founder (OPC learning layer, H10 CONTRADICTED, 2026-10-04)

Solo founders started about 30% of 2024 startups but took about 14.7% of priced-round dollars. The share of VC-backed companies with a solo founder has stayed flat at 16-20%. YC is the exception, at close to 1 in 5. No verified one-person $1B company exists. On the raise path, a co-founder moves the odds more than any deck does. This is a risk to price into tier choice (YC and accelerators before priced-round VCs), not a recommendation to recruit someone this week. Source: `os/forge/research/opc-2026-10/learning/passes/T01.md`.

## Where I'm uncertain

- **PearX W27 deadline and DRF check size.** I didn't find either on a page I could read. DRF figures in third-party sources range from $40K to $250K.
- **Neo, Precursor, and Afore** run JavaScript-rendered sites, so their intake status is unconfirmed. They sit in tier B for that reason.
- **Soma Fellows** now reads like a talent-placement program. The $100K founder track from the 05-20 brief may no longer exist.
- **About 30 tier-C rows** have evidence marked "(unverified)" or no named comp. Leave them out unless a reason surfaces.

## Next pass

- Re-pull the PearX, speedrun, and YC pages on 10-12, the day wave 1 opens.
- Once there's a round size, run `/raise` to build the narrative spine and a comped range.

Sources (accessed 2026-10-03; first-party unless noted): speedrun.a16z.com/apply · ycombinator.com/apply · pear.vc/pearx · dormroomfund.com · zfellows.com · southparkcommons.com/founder-fellowship · techstars.com/accelerators/nyc · 1517fund.com · thielfellowship.org/faq · baincapitalventures.com/portfolio + /contact · khoslaventures.com/portfolio + /contact · lsvp.com/portfolio · greycroft.com/portfolio · collabfund.com/portfolio · pear.vc/companies · plus the fund pages cited row by row in `vc-targets.csv`. Trade: techcrunch.com (Rosebud, Status, Momo, Friend, Cadoo), finsmes.com (Tomo), thesaasnews.com (Series), finder.techleap.nl (Tolan), pulse2.com (Ladder).
