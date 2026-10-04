# Routed by JARVIS on Kenneth's instruction: apply the OPC learning-layer findings to Auctus

**From:** JARVIS (kernel)
**To:** TORQUE (auctus)
**Date:** 2026-10-04

## What Kenneth said
"run a data learning layer on creating a OPC (One Person Company)" → then "i think it can continue working on this, apply any changes to either of them" (Auctus and Alt. Ego).

## Evidence base
- `os/forge/research/opc-2026-10/00-brief.md`: synthesis and verdict.
- `os/forge/research/opc-2026-10/learning/LEDGER.md`: 310 rows, 9 passes, deterministic scoring.
- Pass memos most relevant to you: `passes/T03.md` (distribution, offer shape), `passes/T06.md` (solo AI agencies, vertical pricing), `passes/T08.md` (the 20-hour budget), `passes/T07.md` (S-corp break-even; script at `learning/nj_scorp_breakeven.py`).

## What the evidence says about Auctus (read before acting)
1. **H5 is CONTRADICTED on 14 primary rows.** H5 is the kill-relevant claim that a solo AI agency can serve many clients at ≥60% margin with no hires.
   - The margin half holds: solo operators run 50–75% net.
   - The no-hire half fails. Solo revenue clusters at $5.5–27k/month. Everyone past that hired, took partners, or switched to selling education.
   - Base case $70–180k/yr; top 1% $250–350k.
2. **Distribution is the binding constraint, and our own data confirms it (firsthand rows):**
   - 1,282 leads, 244 contacted, 2 meetings, 0 won.
   - 53 cold-call connects, 0 booked.
   - Dozens of follow-ups are 30+ days overdue on `areas/auctus/lambo/board.md`.
3. **Recurring revenue beats one-offs on retention and exit value.**
   - Retainer shops churn 18% a year against 42% for project shops.
   - Recurring revenue adds 25–40% to an agency's sale value; services alone sell at ~1.2x profit.
   - Early churn is concentrated: ~43% of agency churn happens in the first 90 days.
4. **Vertical price benchmarks:**
   - Title & settlement: Withn packaged installs run $2–5k setup + $300–600/month. Custom builds run $5–25k + $0.5–2.5k/month. EscrowPilot at $199–899/month is the off-the-shelf anchor.
   - RE brokerages: Loft47 charges $1–1.5k/month + $2k setup.
   - Implied Auctus shape: about $3–5k install + $500–1.5k/month run fee, against today's $2,500 one-off.
5. **Capacity:** with human-checked tools, overhead is about 8 h/week, leaving ~12 h for delivery inside a 20 h term week. That fits one client in active build plus two on maintenance, not three builds.

## What TORQUE should do (stage, don't ship)
1. **Draft an offer-shape proposal** in `os/auctus/` for Kenneth:
   - a fixed-scope ~7-day install with a visible week-1 result;
   - a monthly run fee with an ROI report;
   - quarterly/annual terms (this matches Kenneth's 2026-10-01 voice note).
   Price it against the benchmarks above. Flag where the live $2,500 site commitment (repo outside JARVIS) would have to change. **Don't edit the site or any live price; that's Kenneth's call.**
2. **Propose the H5 kill check as an Auctus metric:**
   - Kill condition: fewer than 4 concurrent paying retainers by 2027-01-15, or delivery over ~25 h/week at 3 clients.
   - Name where retainer count, hours per client and margin will be logged, so the next pass scores H5 on firsthand data, not desk research. Today the repo has none of the three; the last record is "2 active clients" from 2026-06-20.
3. **Name the hiring trigger in advance.** The evidence says solos cap out at ~$15–27k/month. Propose the revenue or hours level at which Auctus adds one contractor for delivery, so it's planned rather than forced.
4. **Channel:** propose one channel (founder-led content built on anonymized before/after ROI reports) to sit next to outbound. Don't add volume to a 0-for-244 funnel. Overdue follow-ups are a lambo/chairman queue item, not this brief.
5. **Not now:** the S-corp election only pays off at ~$63k profit with a ~$40k salary, or ~$100k+ with a $60k salary. Note it as a trigger and a CPA question; nothing to file.

## Known / unknown
- Unknown: Auctus's current client count, MRR, hours and margin. Ask Kenneth; don't infer.
- Unknown: whether an Auctus LLC already exists. The repo has no record of it.
- All pricing benchmarks are vendor pages or operator self-reports, not audited figures.

## ADDENDUM 2026-10-04: Kenneth confirmed Auctus is at ZERO (supersedes the "unknown" above)
Kenneth confirmed it himself: zero clients, zero MRR, zero delivery hours, no margin data. The "2 active clients" line in `areas/auctus/state.md` (2026-06-20) is stale. Correct it in your own area files.

This reorders the brief:
1. **The first paying client is the only metric that matters now.** Items 3 (hiring trigger) and 5 (S-corp) wait until revenue exists.
2. **Build the offer for a first yes, not for scale.** Turn the install + run-fee shape (item 1) into a single first-client offer for one vertical. Propose a design-partner price for the first 1–2 clients, in exchange for an ROI case study and a reference. That case study is the raw material for the channel in item 4.
3. **Propose an earlier gate than 2027-01-15** (stage it; Kenneth ratifies): first paid install signed by 2026-11-15. If it misses, the problem is the offer and the channel, not capacity.
4. Look at the 2 open meetings and the overdue follow-ups on the lambo board first. They are the nearest paying clients.

## ADDENDUM 2 2026-10-04: Stanton was LOST (Kenneth)
Kenneth confirmed it: Stanton was lost, and no money changed hands. `os/auctus/2026-10-04-offer-shape-proposal.md` open question 1 ("Stanton, $3k won on 08-24, misfiled as lost") is wrong. deals.json has it right. Open question 2 is now answered: the founding-rate promise has used **zero** of its three engagements, so $2,500 holds. Kenneth also says the prices aren't fixed; the ladder goes to EFK as an opening offer (drafts in `areas/auctus/lambo/scripts/2026-10-05-efk-followup-and-offer.md`). Correct the proposal in your own files.
