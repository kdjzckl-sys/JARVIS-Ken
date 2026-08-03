---
agent: maybach
type: rollup
domain: alt-ego
date: 2026-07-29
week: 2026-W31
fleet_fresh: 3/4
tags: [alt-ego, rollup, maybach, positioning, brotherhood, distribution]
sources_read:
  - JARVIS/wiki/raw/agents/bugatti/2026-07-28-verification-layer-cohort-sweep.md
  - JARVIS/wiki/raw/agents/ferrari/2026-07-28-finch-cross-platform-decode.md
  - JARVIS/wiki/raw/agents/midas/2026-07-28-finch-decode-five-platform-cuts.md
  - JARVIS/wiki/raw/agents/pagani/2026-06-20-altego-production-package-reel-c1-creator-kit.md
  - JARVIS/wiki/raw/agents/chairman/2026-07-29-executive-brief.md
  - areas/alt-ego/{state,bugatti/state,ferrari/state,midas/state,pagani/state}.md
  - areas/alt-ego/bugatti/watchlist.md, areas/alt-ego/ferrari/queue.md
  - runtime/agent-replies/20260712-183623-maybach-0.md
---

# Alt. Ego weekly rollup — 2026-07-29 (W31)

## The one thing

**Kenneth answered the blocker on July 12. Nobody read it. The IG handle is `@altdotego`, it has been confirmed for 17 days, and in that window the Chairman escalated "IG handle unconfirmed" as a P0 five weeks running — including today.**

The answer is sitting in `runtime/agent-replies/20260712-183623-maybach-0.md`, verbatim:

> "ok the Ig account exists, @altdotego that is the handle, review the notes that the marketing agents have on the startups they're following"

I grepped the entire repo. The string `altdotego` appears in exactly one file — that reply. It never reached `areas/alt-ego/state.md`, never reached the ferrari queue, never reached ig-format-spec.md, never reached the Chairman. Two Midas batches (07-15, 07-28) are marked "blocked-final on unconfirmed IG handle." They are not blocked. They have not been blocked since July 12.

This is the **second consecutive relay failure on a Maybach question** — the identical break happened on the 06-21 Brotherhood question, where Kenneth's Jul-3 answer had to be reconstructed from log fragments. The failure mode is now confirmed as structural, not incidental: the reply file gets written, and nothing reads it. Every week that runs on the assumption that Kenneth is the bottleneck is a week the fleet spent researching instead of shipping. **The bottleneck was the mailbox.**

Second-order, and the reason this matters beyond one handle: the research half of the fleet has produced excellent work for six straight weeks while the execution half produced nothing for five. That is not a coincidence — research has no external dependency and execution does. The fleet drifted toward the work it could do alone.

---

## Fleet status

| Worker | Newest brief | Age | State | Verdict |
|---|---|---|---|---|
| **bugatti** | `2026-07-28-verification-layer-cohort-sweep.md` | 1d | Fresh | **Best brief of the week.** Tripwire fired in the direction nobody predicted. Honest about its own weakest source. |
| **ferrari** | `2026-07-28-finch-cross-platform-decode.md` | 1d | Fresh | Fresh and strong. Correctly labelled itself a bugatti follow-on. Killed a piece of Alt. Ego's own copy on evidence. |
| **midas** | `2026-07-28-finch-decode-five-platform-cuts.md` | 1d | Fresh | Produced. **Not rendered** — 2 batches deep in the queue with zero output downstream. |
| **pagani** | `2026-06-20-altego-production-package-reel-c1-creator-kit.md` | **39d** | **Dark** | **The binding constraint.** One brief, ever. No bus dispatch records. Two ready Midas batches unrendered. |

Fleet: **3/4 fresh.** But the 3 fresh are all upstream of the 1 dark, which means the week's real output is zero posted assets.

Note on the window: 07-16 → 07-28 was the repo-restore blackout, so the 07-19 and 07-26 weekly runs never fired. This is the first Maybach run in 17 days, and it covers a fortnight, not a week. Pagani's 39 days includes that outage — but the outage does not explain 39 days, and pagani has no dispatch record in `runtime/agent-bus.jsonl` either side of it. **(inference)** Pagani is not failing; it is not being called.

### Chain coherence

**bugatti → ferrari → midas fired cleanly, same day, on the same wedge — the tightest chain this fleet has ever produced.** Bugatti's verification sweep landed 07-28; Ferrari picked up Finch as an explicit "bugatti verification-sweep follow-on" the same day; Midas executed Ferrari's Finch decode into five platform cuts the same day. Three agents, one thread, no drift, no re-litigating. That is the machine working.

**midas → pagani is the broken link, and it is the only broken link.** Everything upstream of pagani is compounding. Nothing downstream of midas exists.

### Companion-lane drift check

**Zero drift this week.** Ferrari decoded Finch — a self-care pet companion, the exact adjacent lane Alt. Ego is deliberately not in — and drew the line explicitly and correctly: *copy Finch's structures, never its targeting; its buyer is 75% women 25-35 who are specifically avoiding exposure, which is the precise thing Alt. Ego sells.* That is the sharpest anti-drift sentence the fleet has written. Midas welded every one of its five cuts to a Prove action. Bugatti's sweep was entirely accountability, no persona, no companion.

One adjacency to watch: **Tomo** self-describes as an "AI accountability companion," carries $5M from Bain Capital Ventures, and gates its companion layer behind 20+ days/month of engagement. Accountability mechanic, companion vocabulary, venture money. It is not drift on our side — it is a competitor blurring the boundary from theirs, which is harder to hold. Queued to both bugatti (product) and ferrari (social).

---

## What connects

**Both fresh briefs independently arrived at the same conclusion from opposite ends: the moat is distribution, not the feature.**

Bugatti came at it from the product side — verification is commoditized. On-device AI photo verification shipped free in June 2026 (Habit Doom "Anti-Cheat", sub-0.5s, free at all tiers). Verified-plus-group is already live from two unrelated indie devs. "We verify what others self-report" is table stakes now, not a wedge. Bugatti's own framing was unsparing: commoditized by hobbyists *before* anyone capitalized it "reads less like an opening."

Ferrari came at it from the marketing side and found the mirror image — that same verified-accountability cohort (Habit Doom, Proofs, Jrive, FineStreak, proov, Forfeit/Overlord) has **zero content operation**. No campaign, no cadence, no owned audience, appears in no social decode. And the men's-brotherhood lane — Brotherhood's literal target market — is 100% small paid communities, zero venture, zero breakout marketing.

Put together: **everyone who can build the feature cannot market it, and nobody who can market has built it.** That is a real asymmetry and it is the only one Alt. Ego still has. It is also, uncomfortably, precisely the capability that has been dark for 39 days.

There is a third thing here that is easy to miss. Ferrari's Finch finding — no share artifact at 2M DAU, only a bare-text friend code travels, because the payoff is a *relationship* not a brag — independently corroborates Ferrari's own 07-10 send-first read from three weeks earlier, arrived at by a completely different route. When two independent decodes converge, that is the closest thing to proof this fleet generates. **Build the invite around a relationship, not an artifact.**

---

## Wedge watch

The wedge has now been re-cut three times in six weeks, and it is worth being honest about the shape of that:

| Date | Wedge claim | Killed by |
|---|---|---|
| 06-21 | Identity made **social + provable** (not solo self-dev) | Habitica — shipped the exact group loop, free, 4.5M users (07-11) |
| 07-12 | **Verification** — verified/real-identity/ranked/owned-graph | Indie cohort — shipped verification free (07-28) |
| 07-29 | **Peer attestation** at scale, with real identity, stake routed to the group | *(open)* |

Each re-cut has been narrower than the last, and each was forced by a competitor shipping the prior one. That pattern has two readings and I am not going to pretend it only has one. The generous reading is sharpening — each pass discards a claim that was never defensible and moves toward one that is. The unforgiving reading is erosion — a wedge that has to be redefined every three weeks is a wedge that is being outrun, and the fleet keeps finding a narrower place to stand rather than finding a reason the ground holds.

The tell that separates them: **is the current cut defended by something structural, or just by being unoccupied?** On the evidence, one component is genuinely structural and one is not.

- **Not structural:** "peer attestation" as a mechanic. proov reportedly ships exactly this — peer-attested group voting, streak counts only after group confirmation. If proov is real, the mechanic is already taken, and this cut lasts about as long as the last one. Bugatti flagged proov as simultaneously "the sharpest find" *and* opaque/single-sourced/unverified. **That is the single most load-bearing unverified claim on the board and it is why proov is now top of the bugatti watchlist.**
- **Structural:** distribution, plus one specific unbuilt mechanic — **a forfeited stake that routes to the group rather than the platform.** Bugatti's sweep found nobody doing this across the entire cohort. It is also the only mechanic in play that gets *stronger* with real identity and a real relationship, which is the one thing an indie dev with no audience cannot bootstrap. Combined with Ferrari's Finch read (relationship pull beats artifact polish) and Kenneth's own Jul-3 Brotherhood spec (invite-only inner circle, feed builds your score), these all point at the same object.

**Maybach's read: the durable claim is not "we verify." It is that Alt. Ego is the only player in this lane with an audience, and the group-routed stake is the mechanic that turns that audience into something a competitor cannot clone by shipping a feature.** The positioning shift the Chairman escalated is correct, but it should not stop at "peer attestation" — that is a mechanic anyone can copy, and possibly already has.

One more from Ferrari, and this one is not optional: **"best version of yourself" is dead copy.** Three competitors across three separate runs now own the phrase — Momo (06-26), Habitica (07-06), and Finch, whose *own* TikTok captions read "Going in to 2026 as the best version of myself thanks to this little self care game." Used as a differentiator, that phrase now actively positions Alt. Ego as a self-care app. This one is not a judgment call; the evidence is one-sided. I am treating it as retired and told Midas to source replacement language, subject to Kenneth's veto.

---

## This week's 3 priorities

**1. Render something. Anything.** Pagani takes Midas's 07-28 five cuts and produces actual files against `@altdotego`. The handle is confirmed, the shot lists exist, the free stack is specified in Pagani's own 06-20 production package. There is no remaining input. If the manual Colab-LTX step is genuinely what stops it, Pagani must say so explicitly in the brief — an honest "this needs Kenneth at a keyboard for 20 minutes" is worth more than a sixth silent week. Six weeks of strategy with zero posted assets is not a research program, it is avoidance.

**2. Verify proov or retract the finding.** Bugatti, top of watchlist. The entire 07-29 positioning re-anchor rests on peer attestation still being vacant; proov is the one data point that falsifies it, and it currently rests on a single opaque source. Confirm from a second independent primary source — listing, TestFlight, founder identity, funding record — or downgrade it and say so. Do not carry an unverified claim into a positioning decision.

**3. Close the relay hole.** Two Maybach questions, two silent failures, ~40 combined agent-days burned working around answers that already existed. The fix is not a better question format; it is that something must *read* `runtime/agent-replies/` and propagate the answer into area state. Flagged below — this is infrastructure, and it belongs to Kenneth or to Stark, not to me.

### Steers written this run

- **`areas/alt-ego/bugatti/watchlist.md`** — 3 entries added at top: **proov** (verify-or-retract, the wedge-falsifier), **Tomo** (product read; ferrari has the social decode), **FineStreak** (7 verified ranks — do not adopt its tiered ladder off a one-line sweep read). Nothing deleted, nothing uncommented.
- **`areas/alt-ego/ferrari/queue.md`** — 2 entries added to the Maybach steer section: **live-ingest @altdotego** (the unblock, carries Kenneth's verbatim instruction including the "review the notes the marketing agents have" clause — Ferrari proposes reference accounts from the fleet's own decodes rather than escalating to Kenneth a sixth time), and the **men's-brotherhood-lane decode** (MANDEM / MenUp365 / Evolved Men — the distribution thesis under test). The 07-12 verified-proof-rendering steer stays uncommented: it was dispatched 07-15 and never delivered a file, so it is undelivered, not consumed.
- **`areas/alt-ego/maybach/directives.md`** — per-worker steer for the week appended.

---

## Flags for Kenneth

**1. [INFRASTRUCTURE — P0] Your answers are not reaching the fleet.** You answered the IG handle question on July 12. It reached nothing. The same thing happened to your June 21 Brotherhood answer, which had to be reconstructed from log fragments two weeks later. Two for two. Everything the Chairman has escalated as "blocked on Kenneth" for the last five weeks was actually blocked on a file nobody reads. Worth 30 minutes of Stark's time: something needs to watch `runtime/agent-replies/` and write the answer into area state. I have folded `@altdotego` through by hand this run, but hand-carrying does not scale and I only run weekly.

**2. [DECISION — blocks the next content batch] Copy register: aspirational → unflinching?** Ferrari's finding: H1-2026 brand marketing flipped from aspirational to honest across the board, with Finch's May-2026 campaign as the in-category proof point. This cuts against Alt. Ego's standing premium/cinematic/aspirational default. Ferrari's recommendation, which I endorse: **keep the cinematic production grade** — it is the actual differentiator against a cohort of solo devs with no content operation — but **swap the copy register**. Honest is not the same as soft. "Here is exactly what it costs" is honest and high-status. "It's okay if you didn't" is honest and low-status. Alt. Ego takes the first. Your call, and it gates Midas.

**3. [DECISION — bet-shift, question posted] Positioning: does the wedge re-anchor from "verified" to peer-attested + group-routed stake?** Verification is commoditized and free. The narrower claim available is peer attestation with real identity — but see the wedge-watch section: that mechanic may already be taken by proov, and the genuinely unbuilt piece is the *stake that routes to the group*, backed by the fact that Alt. Ego is the only player in the lane with distribution. If you take this, it is the third wedge re-cut in six weeks and it touches the compass line for Alt. Ego — **suggest running `/compass refresh` once you decide**, rather than letting the compass and the fleet's working positioning drift apart. Posted as a question so you can answer on your own time.

**4. [FYI — treating as decided unless you veto] "Best version of yourself" is retired from Alt. Ego copy.** Three competitors own it in three separate decode runs, including Finch using it in its own captions. Evidence is one-sided; I did not think this needed a decision from you. Midas is sourcing replacement language. Say the word if you disagree.

**5. [FYI] Reach north-star is still 0/wk and the Jul-22 1k checkpoint was missed.** Not a new failure — it is the same one thing: nothing has been posted, because nothing has been rendered. It resolves when priority 1 resolves. The Aug/fall beta window is unchanged and I am not going to pretend the ramp is intact; it is not, and the honest recovery path starts with one posted asset, not a revised target.

---

*Fleet: 3/4 fresh (pagani dark 39d). Chain bugatti→ferrari→midas coherent; midas→pagani broken. No companion-lane drift. Steers written to bugatti watchlist, ferrari queue, maybach directives.*
