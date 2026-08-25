# Reels playbook — corrected for 2026

Supersedes nothing by itself. `areas/alt-ego/ig-format-spec.md` remains the Alt. Ego
authority; this file refreshes its external assumptions to August 2026, adds the
Auctus half that never existed, and states the brand direction for both.

Citations: `sources.md`.

---

## 1. What the platform actually rewards now

The spec's core thesis **survives 2026 and got stronger**. Mosseri's sends-per-reach
claim from January 2025 is still the load-bearing signal, and DM shares are now
reported as the most heavily weighted reel signal for *unconnected* reach — above
likes, comments, and watch time. For reaching people who already follow you, likes
edge ahead; for Explore and the Reels feed, sends win. Both accounts here are
cold-reach problems, so sends is the metric.

Four things the spec does not have:

**The 3-second gate is quantified.** ~50% of viewers drop inside the first three
seconds. A 3-second hold rate above 60% outperforms one below 40% by **5–10x in
total reach**. This is the single number that makes the render fix (§ findings 3)
urgent rather than cosmetic — a hook that finishes assembling at 2.2s is spending
its entire hold-rate budget on its own entrance animation.

**Retention beats duration, but duration is not neutral.** A 20-second reel watched
to the end beats a 90-second one abandoned at second 12. That said, in a 2026
analysis of ~140,000 business-account reels, the **45–60 second bracket** posted the
highest engagement rate and highest median views (~10,374). The practical read:
7–30s for pure reach, 30–90s for education, and let retention — not a target
length — decide.

Auctus's median is **8.4 seconds with 72% under 10s**. That is the reach bracket,
which is defensible, but it is being run with unreadable text and no proof. Short
and empty is worse than short.

**Hashtags are demoted; caption keywords are not.** Users can no longer follow new
hashtags, and Instagram now leans on **caption keywords for search discovery**.
Recommendation is 3–5 tags max. The spec's 4-tag ladder is still fine — keep it —
but the ladder is no longer where discovery is won. **Write captions with the words
your buyer would type.** For Auctus that means literally "restaurant P&L", "timesheet
approvals", "staffing agency payroll". For Alt. Ego, "ego development", "adult
development stage".

**Trial Reels exist — and neither account can use them yet.** Launched late 2025:
publish to non-followers only, stays off your grid, metrics after 24 hours, then
promote it to the feed or bin it. It is a purpose-built answer to "I have 209 reels
and I'm afraid to post the wrong one." **Eligibility floor: public account, 1,000
followers.** Alt. Ego has 7. Auctus is unverified but averages 1.9 likes across 12
posts. **Neither qualifies.** Note it as the thing that unlocks at 1k and move on —
do not build a plan around it.

**Benchmarks to set expectations against.** Instagram Reels engagement fell to 0.48%
in Q2 2026. B2B/tech accounts run 1.2–2.8%. Accounts at 1K–10K followers average
2.19–6.23% — small accounts out-engage large ones on every platform. At Kenneth's
account sizes, **the correct early metric is sends and saves per reel, not follower
count**, and virality is not the plan.

---

## 2. The ship decision — before any of the craft advice

None of the rest of this file matters until reels post. The honest framing:

**The queue is not an asset. It is inventory with a shelf life.** 168 Auctus reels
built on 2026 operational specifics decay as the examples age. Holding them costs
more than posting a mediocre one.

The recommendation, and it is not a close call:

1. **Pause the production loop.** `run-reels-today.ps1` is adding 5/day to a queue
   with a zero drain rate. Producing more inventory is currently the only thing the
   system does well and the only thing it does not need.
2. **Ship 10 reels over 2 weeks** — one a day, weekdays. **The readability pass
   inverted which brand is ready**, so this step changed on 2026-08-25: measured
   against the word budgets the renderer can actually deliver, **Alt. Ego has 37
   copy-ready reels and Auctus has 3.** 164 Auctus hooks are over the 9-word
   budget at a median of 23 words, and no re-render fixes that — it needs a person
   to cut words.

   So: **lead with Alt. Ego**, which can post immediately, and run the Auctus hook
   rewrite in parallel. Ranked list in `ship-shortlist.md`
   (`python bin/reels/shortlist.py`). Every mp4 in the queue predates the fixes and
   needs one re-render first — cheap, and it is what un-truncates the hooks and
   moves the chrome out from under Instagram's UI.
3. **Give each one a unique CTA keyword** before posting (§5). Without that the
   whole exercise produces no attributable data.
4. **Mark each posted in the cockpit** so `logPostedReel` fires. That is now the
   only manual step, and it is the step the entire learning layer waits on.
5. **After 10 posts, run `bin/loops/gt-status.ps1`.** The auctus lane needs 2
   winners + 2 duds to emit its first `[GT]` lesson. Ten posts should clear it.

The point of the first ten is not reach. It is to convert this layer from priors to
evidence. Ten mediocre posted reels are worth more than 209 unposted good ones.

---

## 3. Auctus — build the brand on proof, not atmosphere

**The positioning problem.** Auctus sells AI operations systems to skeptical
owner-operators. 100% of its reel imagery is `cinematic`, 93% `minimal`, and 13%
show a screen. A broker-owner watching an empty desk in dramatic lighting learns
nothing about whether Kenneth can build anything. **Atmosphere is what you use when
you have no proof. Auctus has proof and is hiding it.**

**The direction, straight from the repo's own competitor library:** the primary
pillar is **proof-of-mechanism**. Screen-record the actual pipeline. Walk it
node-by-node. Show a real client number. The Nate Herk record already says this
verbatim and it was never adopted.

Four content pillars, in priority order:

| # | Pillar | Format | Why |
|---|---|---|---|
| **1** | **Proof-of-mechanism** | Screen-record the real system running. Node-by-node. Real number at the end. | The only format that answers "can this kid actually build it" — the sole objection that matters cold |
| 2 | **The seam teardown** | The current stat reels, but repaired: readable hook, unique keyword, one industry | Already built, already good copy, 168 in inventory |
| 3 | **Borrowed-authority** | Greenscreen over a known ops/AI framework, overlay Auctus's real client math | Cheap, founder-native, dodges the AI-tell penalty because the voice and numbers are real |
| 4 | **Build-in-public** | The JARVIS fleet itself — the loops, the dashboards, the agent roster | Kenneth's actual differentiator. Nobody else in NJ/NY B2B AI consulting has a 22-agent stack running nightly |

Pillar 4 deserves emphasis. Auctus's competitors sell AI automation with graphics.
Kenneth *runs* a 22-agent autonomous fleet with a cockpit, a ledger, and a decision
board. That is not a content idea, it is an unfair advantage he is not spending.

**The faceless rule should break here.** It is correct for Alt. Ego and wrong for
Auctus. B2B services are bought from a person. The competitor set that wins — Nate
Herk, Sabrina Ramonov, Lobo Brothers — all put a human and a screen in frame.
Auctus is a two-person-trust sale, and 168 faceless empty-desk reels are actively
working against the thing being sold.

**Fix the mechanical failures:**
- Add a branded tag. Currently **0 of 168**. `#auctussystems` on every post, forever;
  that is how a branded corpus starts existing.
- Cut to 4 tags (149 currently run 5).
- Rewrite captions around **buyer search terms**, not a bare `→ @auctussystemsandops`.
- Hooks: cut to ≤12 words on the card, move the qualifying detail to card 1. The
  render fix now shows a long hook whole, but 23 words is still not a hook — it is
  a paragraph that happens to be first.

---

## 4. Alt. Ego — the grid is the brand, and it is still empty

Alt. Ego's copy is in good shape. Its problems are three mechanical ones and a
strategic one.

**Mechanical, all fixable in a batch pass:**
- **41/41 use the dead save-first outro.** Replace with the send-first two-verb
  construction the spec has mandated since 2026-07-10:
  `Send this to the [specific person] who [tension]. Save it for [the moment it applies]. Waitlist in bio.`
  The send clause must name a **relationship, not a number** — "send to the one
  you'd build with", never "share with 5 friends" (that is engagement-bait and gets
  suppressed).
- **41/41 carry 2 branded tags.** Drop `#identityintelligence`.
- **23/41 carry 5 tags.** Cut to 4.

**Strategic: 0 posts is an asset, not a deficit.** The spec's grid-architecture
decision is right and untested — at 0 posts, the **first nine posts are the brand**,
because the follow decision happens on the profile after a reel sends someone there.
Export each reel's hook card as its custom cover so the grid reads as a deliberate
system from post 1 rather than a wall of mid-motion thumbnails. This costs nothing;
the hook card is already frame 0 of every reel.

**Hold the line on the palette.** Finch is the structural reference — one message
per tile, template-consistent, legible at thumbnail size — and its pastel
hand-illustrated look is explicitly rejected. Dark, cinematic, minimal, serif,
faceless stands. Faceless is right *here*: Alt. Ego sells an identity system, and a
founder's face anchors the viewer to Kenneth's identity instead of their own.

**Retire "best version of yourself."** Three competitors in three separate Ferrari
runs own the phrase — Momo, Habitica, and Finch, whose own captions use it. Used as
a differentiator it now reads as a self-care app.

---

## 5. The unique-keyword change (open — needs a generator edit)

**132 of 168 Auctus reels carry the keyword `workflow`.** Attribution is
keyword-based: a prospect comments or DMs the keyword, and that is the thread from
content to booked call. One keyword across 132 reels means a booked call is
traceable to *the batch* and never to *a reel*. The learning layer would produce
lessons about "Auctus reels" as a genus and never learn which seam, which industry,
or which hook converts.

**The change:** the Auctus content goal's prompt template must coin a keyword from
the *reel's own subject*, not a constant. `//timesheet`, `//pnl`, `//comps`,
`//intake` — the industry-or-seam word already present in every hook.

**Two constraints:**
- The keyword must be unique within a batch, and ideally within a quarter.
- It must appear in the **caption**, not only the outro end-card. The card shows for
  2.4 seconds; the caption persists and is what someone actually types. The code now
  reads both (caption wins), but caption-first is the correct authoring habit.

Not applied here — it edits an agent prompt template that drives live spend, and
CLAUDE.md §8 routes prompt-template changes through the optimizer. Specified so it
can be made deliberately.

---

## 6. Standing rules — the short version

1. **Post before you polish.** A posted mediocre reel outranks an unposted good one,
   because only one of them produces data.
2. **The hook resolves at frame 0.** Now true in code. Keep it true.
3. **Sends are the metric.** Not likes, not followers. Write the CTA for a
   relationship, never a count.
4. **Every reel gets a unique keyword, in the caption.** No keyword, no attribution,
   no lesson.
5. **One branded tag, every post, forever.** Four tags total.
6. **Auctus shows the machine. Alt. Ego shows the idea.** Proof vs atmosphere is the
   line between the two brands, and it is currently drawn in the wrong place for both.
7. **Caption keywords are the new hashtags.** Write what the buyer would search.
8. **Re-run the audit after every batch:**
   `python bin/reels/audit.py --json areas/learning/reels/corpus.jsonl`
