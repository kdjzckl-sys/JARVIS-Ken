# Keel — attention layer (productized)

- Status: active
- Started: 2026-08-28
- Owner area: `areas/auctus` (Auctus Systems & Ops)
- Deadline / target: Phase-0/1 kill check **2026-11-28**; Phase-3 gate open

## Why this exists

Auctus sells AI infrastructure implementation as consulting — labor-bound, doesn't scale, and priced per engagement. Keel is the attempt to turn the thing JARVIS actually proved into a repeatable product Auctus installs: an **attention layer** that observes what an operator did, measures it against what they said mattered, and pushes the one thing drifting — with every outward action gated behind approval.

It is a project, not a company. The compass names Alt. Ego the biggest bet and Auctus the cashflow engine; Keel serves the second and must not compete with the first for hands.

Compass tie: Auctus to $100k MRR by Dec 2027. A productized retainer is the only version of Auctus that reaches that number without hiring.

## The wedge (three load-bearing claims)

1. **It runs without you.** No review to run, no planner to open. Push, never prompt.
2. **It shows its work and asks.** Every irreversible action waits in an approve / hold / kill queue.
3. **It knows one vertical deeply.** Horizontal assistants compete with free; a system that knows how your deals close does not.

## Definition of done

The project ships when Phase 3 passes, or is killed at any gate. Either is a finish line.

- [ ] **Phase 0 (30d)** — 12 conversations with fitting operators. Gate: ≥4 of 12 accept passive observation of their work. Also: run one week through Microsoft's bundled Autopilots and record exactly what it already does free.
- [ ] **Phase 1 (6wk)** — read-only instrumentation of ONE operator who is not Kenneth. Calendar + mail metadata + CRM/repo activity. Produces a morning push and a weekly drift number. No actions, no agents. Gate: opened 5 of 7 mornings unprompted for 4 straight weeks.
- [ ] **Phase 2 (8wk)** — add the approval queue. Drafts and stages only; nothing sends. Connector-first — no computer-use, no desktop daemon, no app store. Gate: approval rate >60% and **zero** unauthorized sends. One unauthorized send resets to Phase 1.
- [ ] **Phase 3 (90d)** — 3 paying installs through the existing Auctus pipeline, one vertical, $1,750–2,500/mo. Gate: 3 installs **and** cost-to-serve under 15% of revenue.

## Kill condition

**Kill check: 2026-11-28.** Kill if any one is true:
- Fewer than 4 of 12 Phase-0 operators accept passive observation (the trust barrier *is* the business); or
- The Phase-1 operator opens the morning push fewer than 5 of 7 mornings by week four; or
- Cost-to-serve exceeds **$150/user/month** at Phase 2 — above what the market clears, below what a retainer needs.

## Hard constraints (from research, not preference)

- **The phone is a console, never an executor.** Google Play bans apps that "autonomously initiate, plan, and execute actions"; Apple 4.2.7 confines remote-desktop clients to the same LAN. Ship web-first — the app-store problem disappears.
- **No unattended computer-use.** Verified completion is 12.2% / 19.5% vs ~73% human. The 81–85% leaderboard figures are self-reported on vendor-revised harnesses. The approval gate is the product.
- **Connector-first architecture only.** The one path that is legitimate, cheap, and buildable solo in a semester.
- **JARVIS's architecture is not the product's architecture.** Measured 2026-08-28: $2,036.45 / 31 days = ~$1,970/mo to serve one user (962 calls, 13.7% error). A sellable product needs $5–15. Keel is a fraction of the fleet, not a copy of it.
- **Price against the human, not the app.** Only surviving tier in the category is EA-as-a-service (~$3,000/mo). Every disclosed shutdown was $20–50/mo. Auctus's existing retainer already sits in the surviving band.

## Current state

Research complete, nothing built. Four briefs in the vault (156 KB), prototype published, no code written and no operator contacted.

**Next concrete move:** Phase 0 — draft the 12-operator question script and pull the candidate list from the existing Auctus pipeline. This costs nothing and can kill the project.

**Do not start Phase 1 before Phase 0's gate is scored.** The order exists so the cheap disconfirming test runs before the expensive build.

## Open questions

- **Name.** "Keel" is a recommendation, not a decision. Trademark and domain are **unverified** — clear both before any external use. Alternates: Bearing, Plumb.
- **Which vertical.** The pipeline is 61% real-estate brokerage and 25% GLBA-covered. RE is the largest and warmest; GLBA-covered is the more defensible (compliance depth is the barrier). Not resolved.
- **Retainer add-on or standalone SKU.** Changes the pricing story and whether it needs its own brand at all.
- **Does this reach `/board`?** If it advances past Phase 1 into real build spend, yes — architecture plus capital plus attention against a compass that names Alt. Ego first.

## Log

- 2026-08-28 — Project opened under Auctus. Four research passes run (mercedes: landscape + graveyard; vision: phone/desktop feasibility; berkshire: sizing + bear case; aston: positioning territories), all in `JARVIS/wiki/raw/agents/*/2026-08-28-*.md`, ready to `/ingest`. Prototype published: https://claude.ai/code/artifact/846ecf39-4417-49bc-abad-8ce0b94c51be
- 2026-08-28 — Decided against a third company. Kenneth's call: keep as a separate project under Auctus.
- 2026-08-28 — Load-bearing finding, measured from this repo: the attention layer is the differentiated half and has essentially never been used. 92 days → 1 of 43 daily notes with human writing, 0 weekly reviews, 0 focus contracts, against 621 auto-generated briefs. Rituals lose to entropy even with the system's own author. Product rule that follows: **push, never prompt.**
- 2026-09-11 — Phase-0 dial-window closed. Scorecard: 2 tagged conversations (Librett Day-7 09-08, KeyVest Day-7 09-08); 2 emails sent (Lenin Paredes + Raymond Loffredo 09-10); 1 dial block planned 09-10 9:30-11:30am ET. Outcomes not logged yet. Yes/maybe count: 0 confirmed in log. Gate UNSCORED — Kenneth reviews Mon 09-14. Log outcomes before gate decision.
- 2026-09-14 — **PHASE-0 GATE FAILS. KEEL TITLE-AGENCY VERTICAL KILLED.**
  - Gate threshold: ≥4 yes / 12 operator conversations.
  - Final tally: yes = 0, maybe = 0, unconfirmed = full dial block 09-10 (treated as non-yes per honesty bar — Kenneth did not confirm outcomes by gate day).
  - Conversations logged: Librett Real Estate Group (Day-7 09-08), KeyVest LLC (Day-7 09-08) — both outcomes unlogged. Emails: Lenin Paredes + Raymond Loffredo 09-10. Dial block 09-10 9:30–11:30am ET — outcomes never surfaced.
  - Kill condition met (fewer than 4 of 12 accepted). The trust barrier *is* the business; 0/12 is not a signal of pitch quality, it is a signal that the title-agency vertical is the wrong beachhead.
  - Convergent verdict: Mercedes 09-12 arithmetic agrees independently — full cold sweep of NJ+NY 5–49-agent title (~310 reachable) yields 2–3 clients max. Market is too thin.
  - **Status: KILLED.** Project box stays open; vertical is dead.
  - **Next beachhead: Property Management (PM).** Per Rolls W37 + Mercedes 09-12 convergence. PM vertical is larger, higher-frequency ops pain, and not title-shop GLBA-constrained.
  - **Action for Kenneth:** confirm PM as next beachhead and point BMW at PM firms (NJ/NY, 50–300 units, non-PE-backed, owner-operated) before the next lead run.
