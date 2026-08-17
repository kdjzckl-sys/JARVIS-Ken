# The Decision Board

The body that deliberates **consequential, hard-to-reverse calls** — capital, strategy, commitments, architecture, anything that closes a door — and produces exactly one artifact: a `decisions/YYYY-MM-DD-slug.md` entry Kenneth ratifies.

It exists because the decision layer was single-player. `/decide` walks one call through one head. That is fine for a reversible call and dangerous for an expensive one — the failure mode of one head is that it never meets a position it didn't already hold.

The Board is the general body. **The Routing Council is its standing committee** for model/provider routing (`routing/COUNCIL.md`), and keeps its own seats, cadence, and artifact.

---

## 1. Jurisdiction

The Board convenes for a call that is **consequential and hard to reverse**. Both, not either.

| Goes to the Board | Goes elsewhere |
|---|---|
| Capital allocation, pricing, an offer change | A reversible experiment → just run it |
| Taking on a client, a partner, an obligation | A task → external task tool (`CLAUDE.md` §8) |
| Killing or funding a business line | A routing table edit → `/council` (config, not a decision) |
| Architecture that's expensive to unwind | A one-off judgement call → `/decide` |
| Changing a hard rule anywhere in the stack | Research → `/deep`, `/scout`, `/gap-scan` |
| A commitment that costs months to exit | Anything already decided → `/decision-retro` |

**The seam with the Routing Council:** a routing *table* edit is config — Council. A change to a routing *hard rule* — the sensitivity gate, the no-global-base-URL rule — is a decision. Board. This seam already existed in `COUNCIL.md` §6; the Board is the other side of it.

**Escalation floor.** If the call is genuinely reversible in under a week and costs under ~$500 or ~5 hours to unwind, do not convene. Convening a board for a cheap decision is a way to feel rigorous while getting slower.

---

## 2. Seats

Diversity of *function*, not of celebrity. Every seat is a real agent reading real files in Kenneth's repo — which beats simulated Jobs and Munger for one reason: **a grounded seat can be wrong in a checkable way.** A famous-person persona can only be wrong in a plausible way.

| Seat | Agent | Archetype | The question it owns | Reads |
|---|---|---|---|---|
| **Chair** | JARVIS main thread | — *(no vote)* | What did the board actually establish, and what did it fail to settle? | Everything; holds the pen |
| **Operator** | `chairman` | Pragmatist | Does this survive contact with the real calendar, fleet, and ramp? | goals/, area KPIs, the bus, loop-health |
| **Capital** | `kenny` | Economist | What does the math say — cost, return, sensitivity, what dominates the outcome? | The numbers, live market context |
| **Bear** | `berkshire` | Risk Assessor | What breaks this? State the kill condition before the upside. | Thesis discipline, prior bear cases |
| **Adversary** | `ultron` | Skeptic | What's the blast radius, the security exposure, the irreversibility? | The surface, secrets, auth, dependencies |
| **Domain** | `rolls` *or* `maybach` | Insider | Does this help or hurt my business specifically? | Auctus / Alt. Ego loops and output quality |
| **Fresh Eyes** | `ford` | Cold validator | Reviewing the verdict with zero deliberation context — what's wrong with it? | The verdict only. **Never the transcript.** |

The Domain seat is seated only when a business is in scope. Both chiefs seat when the call spans both.

**The Chair does not vote.** It synthesizes, enforces procedure, and writes. A chair that votes stops being able to hear the room.

**Kenneth ratifies.** The Board decides nothing. It hands him a decision with the dissent still attached.

---

## 3. Where diversity comes from (the Class A constraint)

Every public multi-model council framework buys its cognitive diversity the same way: **route the seats across different vendors** — Claude, GPT, Gemini, Llama, Ollama. Perplexity's Model Council, the AI Counsel, the Council of High Intelligence all do this, and the polarity-pairs-on-different-providers rule exists precisely because one model wearing two hats converges on itself.

**Kenneth cannot buy diversity that way.** A board deliberating a real decision has client PII, Alt. Ego source, personal financials, and Auctus pipeline data in the prompt body. That is Class A. Class A never leaves Anthropic — `COUNCIL.md` §2, not up for a vote, and the Board does not get to relitigate it because it finds the constraint inconvenient.

So diversity is manufactured structurally instead:

- **Different source files.** Each seat is handed a different slice of reality and denied the others'. `kenny` gets numbers, `ultron` gets the attack surface, `berkshire` gets the thesis. A seat that reads everything has no distinct view to offer.
- **Different effort tiers.** Adversary and Bear run `effort: high`. Operator runs standard. The judge/verify seats get the reasoning budget, per routing law.
- **Isolated context.** Seats are dispatched in parallel and never see each other in Round 1. This is the single highest-value mechanism in the entire survey and it costs nothing.
- **Adversarial role assignment.** The Bear is *instructed* to find the kill condition, not asked whether one exists. A neutral prompt to a helpful model returns a helpful answer.

This is weaker than true cross-vendor diversity. Say so in the brief when a verdict is close. Do not pretend structural diversity is the same thing.

---

## 4. Procedure

Six steps. Adapted from `focuslead/ai-council-framework` (the strongest mechanism set published), with anonymized peer review from `the-ai-counsel` and the restate gate from the Council of High Intelligence.

### Step 0 — Restate gate

Before any analysis, each seat restates the decision in one sentence, independently.

**If the restatements diverge materially, stop.** The question is malformed. Re-scope and reconvene. A board that deliberates the wrong question with perfect procedure produces a confident wrong answer — and the restate gate is the cheapest place in the whole process to catch it.

### Step 1 — Independent positions (isolation enforced)

All seats dispatched **in parallel**, none seeing another's response. Each returns:

- **Position** — one of `PROCEED` / `PROCEED WITH CONDITIONS` / `DEFER` / `DO NOT PROCEED`
- **Confidence** — HIGH / MEDIUM / LOW, with the reason for the level
- **Evidence** — a named file, number, run, or observed failure. Not an intuition.
- **Falsifier** — *"what evidence would change my position"*. A seat that cannot name one is asserting, not reasoning, and its vote is downweighted.

### Step 2 — Anonymized cross-read

The Chair strips seat identity — positions become A, B, C, D — and returns the anonymized set to every seat for ranking.

Anonymization is load-bearing. With names attached, seats defer to whichever seat sounds most authoritative on the topic; `ultron`'s security view wins a capital argument it has no business winning. Strip the names and only the argument is left.

### Step 3 — Debate, capped at 3 rounds

Seats respond to the positions they disagree with.

- **A position change requires citing new evidence.** "On reflection, I agree with B" is void. Agreement without new information is capitulation, and capitulation is what a board exists to prevent.
- **Hard cap: 3 rounds.** Past that, accuracy degrades — deliberation stops adding information and starts amplifying whoever spoke last (Xiong et al., 2025).
- **Dissent quota.** If agreement exceeds ~70% by the end of Round 1, the Chair assigns a seat to argue the strongest opposing case. Fast unanimity on a hard decision is evidence of a shallow read, not a clear answer.

### Step 4 — Fresh eyes

`ford` receives the synthesized verdict **and nothing else** — no transcript, no positions, no knowledge that a board convened. It is asked what's wrong with the conclusion.

Groupthink is invisible from inside the deliberation. This seat is the only one positioned to see it.

### Step 5 — Verdict

The Chair writes the decision. It **opens with what the board could not resolve**, before anything it settled.

That ordering is deliberate. A verdict that leads with its conclusion buries the part Kenneth actually needs — the open question is where the risk lives, and it is the first thing that gets skimmed past if it's at the bottom.

Structure:

1. **Unresolved** — what the board could not settle, and what evidence would settle it
2. **The call** — the recommendation, with conditions
3. **Vote** — per seat, with confidence. Split decisions stay split; do not average them into false consensus.
4. **Protected dissent** — every minority position, **verbatim, attributed, never paraphrased.** A lone dissenter holding evidence outranks an unchallenged unanimous room.
5. **Kill condition** — what would mean this was wrong, checkable, with a date
6. **What was rejected and why** — the rejections are what stop the same bad idea returning in a month

---

## 5. Depth modes

Convening the full board for every call is how a decision layer dies of ceremony.

| Mode | Seats | Rounds | Fresh eyes | Use when |
|---|---|---|---|---|
| `--quick` | 3 (Operator, Bear, Capital) | 0 | no | Leaning one way, want the bear case named |
| *(default)* | 5 + Chair | 1 | yes | A real decision with real cost |
| `--full` | All + both chiefs | 3 | yes | Irreversible. Capital, a business line, a multi-month commitment. |

Default is default for a reason. `--full` is for calls that genuinely close a door.

---

## 6. Output

1. **`decisions/YYYY-MM-DD-slug.md`** — the artifact that matters. Follows the existing convention.
2. **A deliberation brief** to `JARVIS/wiki/raw/agents/board/YYYY-MM-DD-slug.md` — the transcript, the votes, the rejected paths.
3. **A kill-condition line** carried into the relevant area state, so the condition is checkable later rather than forgotten.

`decisions/` is append-only. **A decision is never edited retroactively** (`CLAUDE.md` §2) — a superseding decision cites the one it replaces, and both stay on the record. The record of having been wrong is the most valuable thing in the directory.

### Machine-readable fields

Every board decision carries three lines the ledger parses. Legacy decisions predate them and read as unscored — that's correct, not a bug.

```
**Status:** accepted | active | superseded | rejected
**Kill condition:** <one line, checkable against a file or a number>
**Kill check:** YYYY-MM-DD
```

A kill condition must be checkable by someone who wasn't in the room. *"If Auctus underperforms"* is not one. *"If verified pipeline is under 40 by the check date"* is. The difference is whether a retro can score it without relitigating what the board meant.

---

## 6a. The ledger (how a decision actually gets scored)

`board/ledger.ps1` scans `decisions/` and buckets every call:

| Bucket | Meaning |
|---|---|
| `OVERDUE` | Kill check date has passed with no retro after it. **The loudest signal in the system.** |
| `DUE SOON` | Kill check lands within 14 days |
| `UNSCORED` | Older than 30 days, no kill condition on file, never retro'd |
| `TRACKED` | Kill check is in the future, or already scored after it fired |
| `CLOSED` | Superseded or rejected |

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File board/ledger.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File board/ledger.ps1 -Json   # machine read
```

**No LLM.** This is Class C — "which decisions are due for scoring" has a deterministic right answer, and the cheapest route in the catalog is a script (`COUNCIL.md` §3, rule 1).

It runs inside `/weekly`, which reports `OVERDUE` and `DUE SOON` verbatim and prints the `/decision-retro <slug>` lines. **`/weekly` does not run the retros** — it surfaces them and Kenneth chooses. A review that silently absorbs three retros stops being a review.

An `OVERDUE` line means a bet was placed, the date to check it came, and nobody looked. That is the specific failure this whole layer exists to prevent, which is why it prints above the area scores.

---

## 7. Hard rules

- **The Board decides nothing.** It stages a decision; Kenneth ratifies. No seat commits, sends, posts, spends, or executes.
- **Class A never leaves Anthropic.** Every seat runs on Claude. No seat may be routed off-vendor for cost or diversity, and a proposal to do so is overruled without discussion.
- **The Board never edits `compass.md`.** It is sacred; only `/compass refresh` touches it (`CLAUDE.md` §5). The Board may recommend a compass change — Kenneth runs it.
- **The Board never edits a past `decisions/` entry.** Append and supersede.
- **Never fabricate a number.** An unmeasured cost is reported as unmeasured and the board decides conservatively. A fabricated figure in a decision record poisons every retro that reads it later.
- **Protected dissent is never dropped for length.** If the brief must be cut, cut the agreement.
- **Not a task manager.** The Board produces decisions, not tracked work (`CLAUDE.md` §8).
- **No coursework.** Unchanged (`CLAUDE.md` §9).

---

## 8. Cadence

Convened **on trigger, never on schedule** — a calendar-driven board manufactures decisions to justify the meeting.

Triggers:

- Kenneth calls `/board <decision>`
- A `chairman` daily run flags a gap-to-ramp that needs a call, not more work
- `board/ledger.ps1` reports an `OVERDUE` kill check inside `/weekly`
- A hard rule anywhere in the stack is proposed for change
- `/weekly` surfaces the same open loop three weeks running — that's an undecided decision wearing a task's clothes

Every ratified decision gets a `/decision-retro` at its kill-condition date, and the ledger is what makes that happen without depending on anyone remembering. A board with no scoring loop is theater; a scoring loop that runs on memory is theater with extra steps.

---

## 9. Provenance

Synthesized from a survey of published AI council/board frameworks (2026-08-16). What was taken, and from where:

- **`focuslead/ai-council-framework`** — the six-step spine, Round-1 isolation, evidence-gated position change, protected dissent, the fresh-eyes validator, the 3-round cap, depth modes. The strongest mechanism set published, and the only one grounding its choices in peer-reviewed work (ReConcile, Chen et al. ACL 2024; Du et al. 2023; Xiong et al. 2025).
- **`the-ai-counsel`** (jacob-bd) — anonymized peer review before ranking, and archetype personas (Skeptic, Contrarian, Risk Assessor) over celebrity personas.
- **Council of High Intelligence** — the problem-restate gate, the dissent quota above 70% agreement, and leading the verdict with what it cannot resolve.
- **Perplexity Model Council** — the non-voting chair that reports agreement, disagreement, unique insight, and evidence strength separately.
- **MIT Sloan "MVP Board"** — the one good idea in the persona lane: define the *domains* you need covered first, then seat them. Never start from a list of impressive names.
- **Rejected: the Instagram/Threads persona-prompt lane entirely.** One model role-playing five famous people in a single prompt has no isolation, no evidence gate, and no dissent protection — it produces one voice in five costumes and reports the agreement as consensus. It is the most-shared version of this idea and the least functional.
