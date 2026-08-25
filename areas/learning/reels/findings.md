# Reels audit — findings

Measured 2026-08-25 from `areas/reels/queue` (209 specs) via `bin/reels/audit.py`.
Every number below is reproducible by re-running that script. Nothing here is
estimated.

---

## 1. The distribution gap is the whole story

209 reels, 28 production days, 2026-06-28 → 2026-08-25. **Zero posted.**

The queue is not a backlog waiting on quality. Nothing in it has ever been
rejected on quality either — only 5 of 209 carry `changes_requested`. It has
simply never been drained. The production loop (`bin/loops/run-reels-today.ps1`,
Auctus goal, 5/brand/day gate) fired again on the morning of this audit.

Ledger context: content agents (aston/ferrari/midas/pagani) show **$69.41 over
24 calls** in the window `runtime/agent-usage.log` covers (2026-07-28 → 08-24).
That window covers roughly half the corpus and the ledger is known-incomplete
(see `project_jarvis_usage_control`), so treat the true figure as low hundreds of
dollars, not thousands. **The dollars are not the cost.** The cost is 59 days of
daily production that generated zero distribution and therefore zero learning —
the factory has run its entire life with the feedback wire cut.

---

## 2. Four independent breaks in the attribution chain

Why the `[GT]` store is empty is not one bug. It is four, in series. Fixing any
one alone would have changed nothing.

| # | Break | Effect | State |
|---|---|---|---|
| 1 | Nothing is ever approved or posted | No rows at all | **OPEN — this is Kenneth's call, not a code fix** |
| 2 | `extractCtaKeyword` matched `reply "X"`; generators emit `(//workflow)` | Every posted reel logs `cta_keyword: ""` | **FIXED** |
| 3 | Keyword read from caption; authored in outro (132/168 outros vs 4/209 captions) | Same — empty field | **FIXED** |
| 4 | 132 of 168 Auctus reels share the keyword `workflow` | A call traces to the batch, never to a reel | **OPEN — generator change, see playbook §5** |

Breaks 2–4 were invisible precisely *because* of break 1. Posting would have
surfaced them within a day. This is the failure mode `.claude/commands/posted.md`
already names: "two commands days apart is a design defect, not a discipline
problem."

---

## 3. The render gate — text that never reached the screen

`INTRO_SECONDS = 2.2` at 30fps = 66 frames. `RisingText` staggered word *i* by
`3i` frames. So at most **22 words** could even begin animating before the intro
cut away.

| | Alt. Ego (n=41) | Auctus (n=168) |
|---|---|---|
| Median hook length | 7 words | **23 words** |
| Hooks truncated mid-sentence | 0 (0%) | **94 (56.0%)** |
| Words never displayed | — | median 4, **worst 26** |
| Last hook word starts at | 0.60s | **2.20s** (intro ends 2.20s) |

Read the last row twice. The median Auctus hook's final word begins its entrance
animation on the exact frame the scene cuts. The median case was never a near
miss — it was a dead heat that the cut wins.

This is the format spec's **first non-negotiable** ("all hook text appears at 0s,
instantly — no word-by-word fade-in"), and it was unsatisfiable in code. No
author could have written their way out of it. Fixed 2026-08-25.

It also collides directly with the only ranking number that matters early: a
3-second hold rate above 60% outperforms one below 40% by **5–10x in reach**, and
~50% of viewers drop inside those 3 seconds. A hook still assembling itself at
2.2s cannot win a decision made at 3s.

---

## 4. Auctus — one note, played 168 times

**Format monoculture.** 78% of hooks are a single archetype (C, number/stat).
Send-native hooks — the only kind that reliably drive the sends-per-reach signal —
are **2.4%**.

```
C   number/stat              131   78.0%  #######################
-   unclassified              30   17.9%  #####
A   2nd-person reframe         4    2.4%
```

**Visual monoculture.** Across 166 image prompts: `cinematic` appears in **100%**,
`dark` in 134% (more than once per prompt), `overhead` 107%, `minimal` 93%.
Only **13%** depict a screen, dashboard, UI, or product of any kind.

Auctus sells AI operations systems. Its entire visual corpus is empty desks in
dramatic lighting. **There is no proof anywhere in 168 reels.**

**And the repo already knew.** `areas/auctus/pattern-library.jsonl` holds four
competitor decodes. Every one is proof-led:

- **Nate Herk (n8n)** — screen-record the real pipeline node-by-node, flash a real
  client ROI number. The record's own note: *"This is the format Auctus should own
  natively as its PRIMARY pillar."*
- **Lobo Brothers** — "I built an AI system that answers every call for a [niche]"
  → 20s of it working → DM keyword.
- **Sabrina Ramonov** — greenscreen over a known framework, overlay real client math.
- **Sean Purvis / Sureflow** — graphic-led, and the record explicitly marks that as
  his *weakness*: *"lacks the proof-by-mechanism the build-demo operators get."*

Auctus is currently running Sureflow's weakest trait as its only strategy, while
holding a written recommendation to do the opposite.

**Other Auctus failures:**
- **0 of 168** carry a branded hashtag. No branded corpus is accumulating at all.
- **11.3%** carry the correct tag count (149 of 168 use 5 tags; the ladder is 4).
- **72%** run under 10 seconds — median 8.4s, and 111 are single-card.
- **132 reels share one CTA keyword** (`workflow`), which makes per-reel
  attribution impossible even once posting starts.

---

## 5. Alt. Ego — a good spec the factory never read

The hook work here is genuinely better. Archetype mix is real (24% send-native A,
5 distinct archetypes), 98% structural uniqueness, only 1 of 41 hooks over the
9-word limit. Copy is not the problem.

The problem is that **41 of 41 reels use a CTA rule the spec killed on 2026-07-10.**

```
save-only (DEAD RULE)    41   100.0%
```

`ig-format-spec.md` retains that rule in a collapsed block labelled *"DEAD RULE —
do not use"*, superseded by the send-first two-verb outro, because save-first
"optimizes the mid-funnel return signal while the account's actual constraint is
cold reach." Every reel in the queue does the superseded thing. Zero use the
send-first construction the spec has mandated for six weeks.

Also: **41 of 41 carry two branded tags** (`#altego` + `#identityintelligence`),
which the spec explicitly calls off-ladder and names `#identityintelligence` as
the one to drop. 56% carry 5 tags instead of 4. 3 use `#brotherhood`, named in
the spec as a banned mass-generic pool.

**Account state:** `@altdotego`, 7 followers, **0 posts**, bio live, waitlist link
live. Nothing has ever shipped.

---

## 6. The only real outcome data that exists

16 posts from March–April 2026 in `areas/content/auctus/performance.jsonl`, with
real URLs and like counts scraped back by Aston:

| Platform | n | Mean likes | Median | Range |
|---|---|---|---|---|
| Instagram | 12 | **1.9** | 2 | 1–3 |
| LinkedIn | 4 | **1.0** | 0.5 | 0–3 |

Zero replies. Zero recorded calls. Every hook is corporate abstraction:

> "Many underperforming businesses are not lacking in capability."
> "Effort increases output, but often only incrementally."
> "Most bottlenecks are addressed at the surface."

Now compare what sits unposted in the queue:

> "$16,400 in disputed invoices last quarter. Every single one traced back to a
> timesheet nobody approved."
> "11 hours a week. That is how long a 150-contractor staffing agency back office
> spends chasing timesheet approvals before the Friday payroll cutoff."

**The reel factory solved the STRUCTURE of the copy problem.** Specific,
industry-named, operator-recognisable - a real improvement in shape over the
abstraction that shipped in March.

**But see 6b: the numbers in those hooks are fabricated.** The form was right
and the substance was invented, which is worse than the March copy, not better -
vague-but-true survives a prospect's question in a way specific-but-false does
not. It is a large improvement on the only
content that ever actually shipped — and none of it has been posted.

That is the finding to sit with. The system's output quality is not what is
holding this back. The output has been strictly better than the shipped baseline
since June, and the shipped baseline is what the market has been judging.

---

## 6b. The figures are fabricated - standing risk on the other 157

Found 2026-08-25 while rewriting the 11 copy-ready reels. **The Auctus dollar
amounts are not measured client data.**

- **42 distinct dollar figures across 95 hooks**, all clustered in a $2,400-$6,200
  band with no source anywhere in the repo.
- **27 of those figures are reused across unrelated verticals.** `$3,800` is
  simultaneously a dentist practice, a fitness studio, a 7-person insurance firm,
  a commercial landscaping company, a corporate event manager and an outplacement
  service. `$4,400` is a boutique hotel, an optometry group, a specialty pharmacy
  and a 3PL.
- `$6,200` traces to a **real** Aston case study (2026-08-09, email routing, a
  part-time employee handling 140 emails/day) - but in the reel corpus it was
  re-attached to a **roofing contractor** chasing insurance adjusters. The number
  is real; the context it is now presented in is not.

Auctus sells to skeptical owner-operators on a two-person trust sale. One
prospect asking *"where's that number from?"* ends the conversation. The exposure
scales with distribution, so this is a blocker on posting, not a cleanup item.

**Fixed for the 11 rebuilt reels**: every unsourced figure is now a second-person
mechanism claim the viewer verifies against their own week - which needs no
citation and, separately, converts the hook to the archetype that drives sends.
The one number kept is **60.8% of leasing calls unanswered**, which traces to the
2026-06-22 Mercedes brief and NAA industry data, with attribution now in the caption.

**NOT fixed on the other 157.** Any reel pulled from the queue outside the
rebuilt 11 carries this defect until its hook is rewritten.

The generator prompt in `goals/auctus-content.md` still produces them, so this
recurs every day the loop runs. That is the real fix and it has not been made.

---

## 7. What the audit does not know

Stated plainly so nothing here reads as more certain than it is.

- **No engagement data exists for any reel.** Every recommendation in
  `playbook.md` is a prior drawn from published platform behaviour, not from
  Kenneth's audience. The first ten posts replace priors with evidence.
- **Auctus follower count is unverified** — it gates Trial Reels eligibility.
- **Archetype classification is regex-based.** It resolves negation-reframe by
  grammatical subject, which is a defensible proxy for the send/argue split but
  is not a semantic judgment. 18–49% of hooks land unclassified; that is a
  classifier limit, not a corpus property.
- **Competitor patterns are from the repo's existing decodes** (23 Alt. Ego, 11
  Auctus records, July–August 2026), not freshly scraped in this pass. They are
  recent and detailed, but they are secondhand as of today.
- **The render fix is verified by typecheck, not by a rendered frame.** No mp4 was
  re-rendered to confirm the hook now appears whole. Re-render one before trusting it.
