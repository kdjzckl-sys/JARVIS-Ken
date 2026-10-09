# The Pitch Council

Seven founder lenses judge a startup idea after it has been prototyped. A majority INVEST is a **GREENLIGHT**. Anything less is a **KILL**, and Kenneth doesn't spend his time on it.

Front door: `/greenlight <venture-id | "new idea in a sentence">`. From the terminal: `anvil`, pick the venture on the wheel, press `g`.
Owned by **forge** (ANVIL). Forge incubates the products that have no OS yet, so the incubation gate lives here.
Roster and vote rule: `council.json`. Seat lenses: `seats/<id>.md`. Vote counter: `tally.py` (Class C, no model).

---

## 1. What a verdict means, and what it doesn't

Read this before trusting a vote.

- **A KILL is cheap and worth a lot.** If seven different founder frameworks can't find four reasons to put time in, the idea has failed the easiest test it will ever face. Park it. That is the time the council exists to save.
- **A GREENLIGHT means the idea has earned a 14-day test, not conviction.** Every seat names the cheapest experiment that would prove it wrong. The verdict picks one and dates it. The council has never met a customer. Customers outrank the council in both directions:
  - a real customer signal (money, a signed LOI, a pre-order, a pilot) overrides a KILL, and
  - no signal by the test date overrides a GREENLIGHT.
- **Seven seats on one model are not seven independent experts.** They share training, blind spots and a lean toward agreeing with the pitch. The mechanisms below push against that: isolation, a separate function per seat, a falsifier on every vote, code doing the count. They reduce the correlation. They don't remove it. A 4-3 GREENLIGHT is a coin flip with extra steps, and the verdict has to say so.

## 2. Why famous founders, when the Decision Board refuses celebrity seats

`board/BOARD.md` §2 seats agents by function rather than celebrity, because a persona "can only be wrong in a plausible way." The Board decides Kenneth's commitments on his live data. This council screens ideas, and for that job these founders' published frameworks *are* the expertise: Thiel's seven questions, Graham's essays, Bezos's PR/FAQ, Andreessen's market-first rule.

So each seat is bound the way a Board seat is:
- **A lens, not an impersonation.** Each seat file is built from named, published work. Seats paraphrase and cite. They never invent a quote and never claim to speak for the person.
- **One function per seat** (`council.json`), so seven seats look at seven different things.
- **Evidence and a falsifier on every vote.** A vote missing either is void, and code voids it, not the chair.

## 3. Jurisdiction

| The council judges | It does not |
|---|---|
| A new idea, before Kenneth spends a week on it | Kill or fund a live business line. That's `/board` |
| An incubating forge product (PropSignal, Wall Street OS, Holdfast, WARRANT) | Edit `decisions/`, `compass.md`, or another OS's state |
| A pivot inside a venture | Override a ratified decision. A ratified kill check stands |
| A venture owned by another OS, **advisory only** | Send, post, or contact anyone |

A KILL on a live or ratified venture (Alt. Ego, Auctus, WARRANT) is an input to `/board`, not an action. `tally.py --apply` changes the stage only for ventures at `idea`, `research` or `prototype`.

## 4. Procedure

The chair is the ANVIL session. It runs the steps, writes the verdict and **does not vote**.

**0. Intake.** Resolve the venture in `os/forge/ventures/registry.json`. A new idea gets an entry (stage `idea`) and a folder `os/forge/ventures/<id>/`. The run directory is `os/forge/ventures/<id>/council/YYYY-MM-DD/` (add `-2`, `-3` on a same-day rerun).

**1. Pitch.** The chair writes `PITCH.md` in the run dir, under 300 words: problem, who has it, the product, why now, how it makes money, the ask. Kenneth's words win. If he gave a sentence, the chair asks at most three questions (who's the user, what do they do today, why him) and then writes the pitch. Unknowns are written as `UNKNOWN`, never guessed.

**2. Prototype.** "Prototype everything" is the rule. Seats judge a thing, not a paragraph.
- No prototype yet: dispatch **stark** to build one into `os/forge/ventures/<id>/prototype/`. One self-contained `index.html` showing the core user moment: the first screen, the one action, the result. React/TS/Tailwind/Framer feel, dark, no backend, no real data, no PII. A services idea prototypes the deliverable or the offer page. Cap: one stark pass, roughly an hour of build.
- A prototype or live product already exists: point at it (`home` in the registry). Don't rebuild.
- `--no-proto` skips this step. The verdict then says the council judged a paragraph.

**3. Fact pack.** Dispatch **one** `pitch-seat` in CLERK mode. It writes `FACTS.md`: competitors with links, market-size evidence with sources, the closest failed attempt, and **The founder**, meaning Kenneth's real bandwidth and track record from `compass.md` and the registry (Alt. Ego is the biggest bet, Auctus the cashflow business, plus school and S&T recruiting). It reports facts, gives no opinion, and marks every unsourced line `UNSOURCED`. One clerk instead of seven seats each searching keeps cost down and puts every seat on the same facts.

**4. Round 1, isolated.** Dispatch all seven `pitch-seat` instances **in parallel**, one per seat, none seeing another. Each reads its lens, `PITCH.md`, `FACTS.md` and the prototype, then writes `r1-<seat>.md` ending in a fenced `vote` block (format in §6). A seat may run up to three web searches, only to check a claim its vote hinges on.

**5. Restate check.** Each vote opens with a one-sentence restatement of the idea. If the restatements describe different products, the pitch is malformed: stop, fix `PITCH.md`, rerun. (Board step 0.)

**6. Round 2, only when it's close.** If round-1 INVEST is 3 or 4 (or `--full`), the chair writes `CROSSREAD.md` with all seven positions **anonymized** (A–G, seat names stripped) and dispatches each seat again. A seat may change its vote only by citing evidence it didn't have in round 1. `tally.py` voids a flip with no `new_evidence` and keeps the round-1 vote. A wide split (0–2 or 5–7) skips round 2. Another round wouldn't add information, only pressure to conform.

**7. Count.** `py -3 os/forge/ventures/council/tally.py <run-dir>`. **Code counts. The chair never does.** It validates every block, voids the incomplete ones, applies the vote rule and writes `tally.json`.

**8. Verdict.** The chair writes `VERDICT.md` in this order:
1. **Unresolved:** what the council couldn't settle, and which evidence would settle it. This goes first.
2. **The call:** GREENLIGHT or KILL, the tally (e.g. 5-2), and how close it was.
3. **The 14-day test** (GREENLIGHT only): the single experiment the INVEST seats converged on, with the number that passes, the number that kills, and the date.
4. **Votes:** one line per seat with vote, confidence and the deciding reason.
5. **Protected dissent:** every minority position, verbatim from its vote file, attributed, never paraphrased or trimmed.
6. **Opportunity cost** (the chair's own, non-voting): what this would displace among Kenneth's live bets, read from `compass.md`. A great startup can still be the wrong use of this month.
7. **Kill condition / kill check:** one checkable line and a date, in the Board's format.

Then `tally.py <run-dir> --apply` writes the result to the registry.

## 5. Modes

| Mode | What runs | Use when |
|---|---|---|
| *(default)* | prototype if missing → clerk → 7 seats → round 2 if close | A real idea you might spend weeks on |
| `--quick` | clerk → 7 seats, no prototype, no round 2 | Triage a raw idea in one sitting |
| `--full` | everything, round 2 always | A pivot or a forge product deciding whether to graduate |

## 6. The vote block

Every seat file ends with exactly one block, fenced as `vote`:

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "One sentence: what the product is and for whom.",
  "vote": "INVEST",
  "confidence": "MEDIUM",
  "evidence": ["FACTS.md: <the line>", "prototype: <what it shows>"],
  "falsifier": "What evidence would flip this vote.",
  "kill_condition": "What, by a date, would mean this idea is dead.",
  "test": "The cheapest 14-day experiment that could prove this vote wrong, with a pass number.",
  "changed": false,
  "new_evidence": ""
}
```

- `vote`: `INVEST` or `PASS`. No abstain, and no conditional INVEST. Conditions go in `test`.
- `confidence`: `HIGH`, `MEDIUM` or `LOW`.
- `evidence`: at least one item that points at a line in `FACTS.md`, `PITCH.md`, the prototype or a URL. "It feels like" isn't evidence.
- Missing or empty `restatement`, `evidence` or `falsifier` voids the vote. In round 2, `changed: true` with an empty `new_evidence` voids the flip.

## 7. Hard rules

1. **Class A.** Pitches carry Kenneth's proprietary ideas. Every seat runs on Claude, in-session. No open-lane routing, ever.
2. **Nothing external.** No seat contacts anyone, posts, or signs anything up. The prototype has no backend and is never deployed by this procedure.
3. **Write walls.** Seats write only inside their run directory. Stark writes only inside the venture's `prototype/`.
4. **The count is code.** The chair never edits a vote file, recounts by hand, or "reads the room."
5. **No fabricated founders.** No invented quotes, no "Elon would say…" color. Paraphrase the framework, cite the work.
6. **Re-pitching a KILL needs new evidence.** A new customer fact or a changed product, named in the new `PITCH.md`. Re-rolling the same pitch until it passes is forum shopping, and the chair refuses it.
