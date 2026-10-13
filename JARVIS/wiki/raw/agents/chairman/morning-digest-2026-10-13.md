---
agent: chairman
mode: morning-aggregator
date: 2026-10-13
partial: false
sources_read: 11
sources_skipped: 7
skipped_reason: kenny (midday/preclose superseded by close read), kenny uber-nba-strategy and desk-products (below north-star threshold), extro rooms-list-sendable and rooms-list (internal rosters, no new delta), extro-daily-10-11 (superseded by 10-12)
---

# Morning digest — 2026-10-13

## Auctus

**Mercedes (10-12) — AI Answer Check is a ready-to-dial opener for Fri/Sat calls.** llms.txt is dead as a product (97% of files get 0 requests; 0 of 6 local NJ/NY sites with one were named in their own county). The actual play: 3 of 18 named mortgage shops in the test cell appear in their county's AI answer, all via third-party directories. Call sheet is built — 9 NJ shops Fri 10-16 starting with Bond Street and Prime, 9 NY shops Sat 10-17. Kill check 2026-10-24: fewer than 1 meeting from 10+ live conversations kills the opener.

**Aston (10-12) — Title vertical page, LinkedIn post, and three cold emails are ship-ready.** stark builds `title.html` + `/insights/closing-leak` calculator today (Tue 10-13); ultron gates Wed 10-14; Kenneth promotes to prod. LinkedIn post (Angle 2: NY payoff rule, hand-post Thu 10-15 08:00 ET). Email batch (20 sends, A/B split) loads Mon 10-19; auto-send remains blocked on `physical_address` — Kenneth unblocks before Tue 10-20. Kill check 2026-11-07.

**Ultron (10-13) — /book page audit: 0 P0/P1/P2. Page clears for deploy.** Three P3 findings: Calendly widget.js forwards raw `utm_content`/`utm_term` from `window.location` bypassing the page allow-list (raise to P2 if Calendly fields are ever auto-ingested); no CSP on the first page with a third-party script; SRI accepted risk (take it — vendor URL rotates; close the coupling instead via the portal `__Host-` cookie fix already on the ledger).

## Alt. Ego

**Ferrari (10-12) — Speedrun has two video steps; record the pitch before submitting.** The SR008 application takes a demo link. Then a separate "[ACTION REQUIRED] a16z speedrun video request" email arrives 1 hour to 4 days later (5 Reddit self-reports, SR006/SR007). Record the 60s founder pitch in the same session as Concept 1 capture and keep it in Drive. As of 10-13 05:00 UTC the GTM build (`integ/gtm-2026-10-08`, 3225d8d) is NOT live on prod — `origin-card` string count = 0, birth-first flow still active. **Required order: settle leave-of-absence question → deploy GTM → capture on prod account → record pitch → submit.** 19 days remain. @altdotego has no TikTok, YouTube, or X account (all verified 10-13); brand cut is IG-only.

## Personal + Markets

**Gordon (10-13) — STRL v7 model ties clean; target $645 (+20.8%).** Bloomberg 10/7/26 inputs loaded; 29/29 checks, $0.00 recompute delta. Bridge from v6 (+$12.18): peer closes on 10/7 were higher than 10/9 (MTZ +5.0%, IESC +3.8%, FIX +1.5%), lifting peer-mean P/E 2027E from 22.11x to 22.52x. EV/EBITDA premium vs v6 was an artifact — on BEst EBITDA STRL is +6.5% on our NCI-at-value EV. Slide 12: bear $400 / base $645 / bull $700, expected $597.50 (+11.9%). VERIFY before pitch: Street-high 2027E EPS $28.09 (Yahoo 10/9, not in Bloomberg export) behind bull case.

**Kenny (10-12 close) — Sep CPI Wednesday Oct 14 8:30 ET is the silicon basket on/off switch.** Hot case (core +0.3%+ or headline +0.7%+): 10Y retests 5.33–5.36%; silicon basket −3% to −8%; Brent holds $104–108. Soft case: silicon +2–4% on duration relief. Dec 9 hike at 87.4% session / 81.7% fallback overnight — the 5.7pp gap is the live tell: a hot print drives it to 90–92%, soft tests 75–78%. Bank earnings open Tuesday pre-market (JPM, GS, C, WFC); a NII guide miss lands in the 24h window before CPI.

**Hunter (10-12) — NEA Fellowship and Bracebridge Sophomore Winternship both close Oct 16 (Thursday, 3–4 days).** Citi Early ID Markets (queue #4, score 88, full packet reviewed) closes Oct 23. 32 applications pending, 0 submitted.

**Berkshire (10-12) — ETA / search funds: watch, kill check 2028.** CEO-searcher role is mutually exclusive with the S&T decade; 42% of concluded traditional searches never acquire. Not actionable before ~2031. No action this week.

**Vision (10-13) — OpenSign replay gap and Twilio SMS P2 surface before those channels go live.** OpenSign verifier is cryptographically correct but prunes dedupe rows at 90 days while replay window is infinite (no timestamp). Fix: reject events whose `occurredAt` is older than 90 days + rank-order status transitions. Twilio SMS channel has P2: zero replay protection (no seen-MessageSid store); gate all five fixes before `sms.enabled: true`. auctus-portal Stripe verifier is clean and stricter than stripe-node.

---

## What needs Kenneth today

1. **Hunter deadlines Thursday.** NEA Fellowship closes Oct 16 11:59pm PT; Bracebridge closes Oct 16 12PM ET. Submit or consciously pass — both are in queue with packets.
2. **Sep CPI Wednesday 8:30 ET.** Watch Dec 9 hike rate (87.4% / 81.7% gap) as the live tell; silicon basket sensitivity is −2.6% at +9bp, −3.4% at +12bp.
3. **SR008 leave-of-absence question.** Full-time in SF late Jan–Apr 2027 = whole spring semester. A yes on the application is worthless if the answer is no. Settle it before deploying the GTM build or recording the pitch.
