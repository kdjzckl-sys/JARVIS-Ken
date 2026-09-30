# Connect: the path layer under networking

**Owner:** `career` OS. **Class C.** Deterministic and offline, with no model, no keys and no egress. It reads the Class A CRM and Kenneth's own LinkedIn export, and nothing leaves the box. **Front door:** `/connect`.

```
py -3 connect.py status        # the network by rung, and what the tape says
py -3 connect.py week          # this week's moves, capped, warmest first
py -3 connect.py who --rung connected --n 40
py -3 connect.py why sarah-hart
py -3 connect.py learn         # what converts, with n and bounds
py -3 connect.py benchmark     # score a published template through /pitch's gate
py -3 test_connect.py          # 26 tests, synthetic contacts, no network
```

`/pitch` asks whether a message can be told apart from the mass. This layer asks the question upstream of it: **is there a path to this person that isn't a cold email at all?** On Kenneth's own tape, the second question decides more than any wording does.

---

## Why it exists: the reel, and what the tape said about it

On 2026-09-29 Chase Enloe, CFA (@chase_enloe, 54.9K followers, sells Wall Street Alpha coaching) posted *"LinkedIn hack to get any IB job you want."* The caption says "Comment IB for the full guide." The method in the video (55s, read frame by frame) has four parts:

1. Claude Cowork pulls a bank's people off LinkedIn.
2. It writes each email from one template.
3. It books coffee chats on your calendar.
4. It runs follow-ups on a schedule.

The template is in `benchmarks/chase-enloe-ib.md`.

It is the standard IB template, with automation added for volume. The layer ran it through three checks.

**The /pitch gate.** Filled in the way Kenneth would send it, to five recipients, **0/5 clear**:

| measure | result |
|---|---|
| boilerplate (5-grams shared across the batch) | 88–94% |
| MASS | 64–66 |
| length | 116–120 words, over the 100-word cap |
| ask | none the gate can detect |
| false claim | "your time in PE" goes to people who never did PE |

**Kenneth's own history.** His January 2026 batch had the same shape: 96% boilerplate, **1 reply from 40 delivered, and that reply was a decline**. Across both lanes, cold email produced **0 calls from 66 delivered** (`history.json`, from `sent-history-2026-09-30.md`).

**The house rules.** Automating LinkedIn is banned (CLAUDE.md §6, account risk). Automating the follow-up is the one idea in the reel that is right, and it's the one the tape shows was missing: **0 follow-ups across 50 finance cold emails.**

What the tape does show working is people Kenneth has already met, or already connected with:

| path | outcome | source |
|---|---|---|
| LinkedIn threads Kenneth opened | **89/213 replied (42%, 95% CI 35–48%)** | own export, 2026-09-06 |
| same, markets seats | **4/10 (40%)** | same |
| cold email, delivered | 4/66 replied, **0 calls** | sent-history backfill |
| named intro | the only booked Auctus call | sent-history |
| LinkedIn senior-bank replies | one office visit (30 Rock), one phone call, one call booked **and cancelled by Kenneth** | CRM + export |

**The gap is the path, not the prose.** Better wording on a cold email is a second-order fix. The first-order fix is to stop starting at the bottom of the ladder.

---

## The ladder

Every person gets exactly one **rung**, the warmest one their record supports. The rung sets the order. Lane, seniority, channel and hooks only sort people *within* a rung, and they never lift someone past a warmer rung. A blended score would let a polished cold message outrank a clumsy warm one, which is the exact trade this layer exists to refuse.

| # | rung | what qualifies | the move |
|---|---|---|---|
| 0 | **known** | met, spoke, or replied (CRM status or LinkedIn reply) | **report back**: what you did with their advice, and what happened |
| 1 | **intro** | someone known sits at the same *non-megabank* firm, or a referral path is on file | **ask for a named, double-opt-in intro** |
| 2 | **connected** | LinkedIn 1st-degree, never messaged or no reply yet | **hand-sent note**, under 60 words, one question about their seat |
| 3 | **institution** | Seton Hall alum, SHU faculty/staff, Hall Street Fund, Acquisition Network, *in their record* | alum: **Stillman Exchange feature** · staff: **walk in** (office hours) |
| 4 | **affinity** | a shared thing in their record that is also in Kenneth's profile | open on it (verify first), then one question only they can answer |
| 5 | **substance** | no bridge, but a real artifact fits their seat | **give first**: FOMC call → rates · HSF pitch → ER/PM · Tempo → RE |
| 6 | **cold** | none of the above | **park**, or enrich through bosch/extro. Don't send. |

**Override:** an **MD** with no rung-0/1 path goes to `pirate` as a **Hall Street Fund invitation**: same person, opposite transaction (`outreach/levels.json`). The senior-bank LinkedIn band replied 1/10.

**Hooks sit on top of the rung and never change it.** There are two. The **improbable academic path** is a history, sociology or chemical-engineering degree under a markets seat; it was the measured winner in `project_st_personal_hook_yield`. The **inside contact** is someone Kenneth knows at the same megabank, which is a question to ask them, not an intro.

## What makes a touch "meaningful" here

These are the five rules the moves encode. They are not preferences; each one comes from something on the tape.

1. **Start where a relationship already exists.** Rungs 0–2 hold 209 people. The CRM was built almost entirely from rungs 5–6: 224 of 293 files are cold-sourced.
2. **Give before asking, with something real.** Every give in `profile.json` is an artifact Kenneth actually has: the FOMC engine, the HSF pitchbook, a Stillman Exchange byline, a Tempo read, an HSF invitation. There are no generic "happy to help" offers.
3. **Ask inside the seat.** An analyst can answer a question. An MD can accept an invitation. Neither can be asked for a referral by a stranger (`levels.json`).
4. **Close the loop.** The report-back is the most underused move in finance networking and the only one that proves the first conversation mattered. Kenneth has 12 people on rung 0, and one of them had a booked call that Kenneth cancelled and never rescheduled.
5. **One person, one message, by hand.** Nothing in this layer drafts or sends. It picks the door. extro drafts, `/pitch` gates the words, and Kenneth sends.

## What it reads, and what it refuses to read

Bridges come only from text that **describes the contact**:

- frontmatter seat fields
- the Gate-fields table
- Kenneth's own talking point
- source URLs and notes
- `**Personal hook:**` lines that extro files inside a draft

It never reads draft prose, touchpoints or extro's `headline:` (that's Kenneth's framing of the person). It drops every sentence that names Kenneth, and every match inside a negation, his own class year, or a geography phrase.

Without those rules, "Seton Hall" matched **234 of 293** files. The calibration run on the real CRM (2026-09-30) found every false-positive class listed below, and each is now a pinned test:

| false positive | example |
|---|---|
| leading negation | *"No Seton Hall tie found"* |
| trailing negation | *"Seton Hall tie: none"* |
| Kenneth's own class year | *"a Seton Hall '29"* |
| geography | *"nearest quant shop to Seton Hall"* |
| surname | *Philosophos* matching "philosophy" |
| a school's programme | *"Siena is a MAAC basketball school"* |
| another school's fund | a Hofstra SMIF advisor matching the Hall Street Fund |
| alumni-page URL | advancement.shu.edu read as staff |
| extro's framing | a headline read as a fact |
| megabank intro | one JPMorgan analyst treated as an intro to all of JPMorgan |

## The background loop (runs without Kenneth)

| when | what | model | writes |
|---|---|---|---|
| 09:30 | `JARVIS-Connect-Queue` → `daily.py queue` | none | `areas/network/connect/queue.json`: today's capped moves (≤8), 14-day cooldown, due follow-ups minus bounces |
| 10:00 | `JARVIS-Agent-Extro` (existing) drafts the queue **first**, part 0 of `bin/agents/prompts/extro-daily.md` | extro's existing route | `areas/network/connect/drafts/<date>.md`, one `## <id>` section per move; new contact files for LinkedIn people |
| 12:30, 17:00 | `JARVIS-Connect-Sheet` → `daily.py sheet` | none | `areas/network/connect/today.md` (paste-ready send sheet) + a `JARVIS:CONNECT` block in `journal/daily/<date>.md` |

Kenneth's only step is the send, and then `mark_sent.py <slug>`, which freezes the rung for `learn`. Sending stays manual by rule (CLAUDE.md §6: nothing auto-sends, LinkedIn is never automated). The daily cap exists because sends are the constraint, not drafts: 373 unsent drafts were already on file.

Installer: `bin/loops/install-connect-cron.ps1` (idempotent). Log: `runtime/logs/connect-daily.log`. No new LLM spend. Extro's pass was already scheduled, and part 0 replaces half of its cold sourcing (10 people cut to 3–5).

## The learning seam

`bin/network/mark_sent.py` already freezes the copy score when a send is recorded. It now also calls `connect.freeze()`, which writes the person's rung and move to `areas/network/learning/paths.jsonl` at that moment. The first freeze wins; a later one would describe a different relationship. `learn` joins this to `outcomes.jsonl` and prints per-rung reply and call rates, with the Wilson interval, or the rule of three at zero events.

**The only thing allowed to reorder the ladder** is data: a colder rung whose reply-rate *lower* bound clears a warmer rung's *upper* bound, with n ≥ 20 on both sides. Until then, the order is a prior taken from the backfill, and `learn` says so.

## The honest limits

- **The LinkedIn 42% is self-selected.** Kenneth picked every recipient, and a reply isn't a call. The comparison with email mixes channel with relationship, and this layer can't separate the two. It only claims that the pair (connected + LinkedIn) beats the pair (stranger + email) on his tape.
- **Warm paths have no denominator.** One booked call and one warm reply, out of an unknown number of attempts. No rate is printed.
- **A bridge is a lead to check, not a fact to send.** Every rung-3/4 evidence line cites the text it came from. Anything that goes into a message is verified against the source first. The Ryuta Makino fabrication (`project_st_personal_hook_yield`) is the reason.
- **`profile.json` is Kenneth's side of every bridge.** Each fact names its source (memory.md, CLAUDE.md). Nothing in it is inferred.
