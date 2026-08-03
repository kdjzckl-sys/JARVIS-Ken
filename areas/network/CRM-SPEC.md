---
type: build-contract
owner: stark
consumers: [extro, pirate]
created: 2026-07-29
supersedes: the 2026-07-17 crm.json-primary design (lost in the 2026-07-28 15:19 clone)
---

# Network CRM dashboard — build contract

The `/network` cockpit route. Stark builds against this file; extro and pirate
write the data it reads.

## Why this replaces the crm.json design

The 2026-07-17 build made `areas/network/crm.json` the single source of truth
and treated `contacts/*.md` as a secondary narrative layer. That build was
destroyed by the 2026-07-28 15:19:40 clone from `JARVIS-Ken.git`, along with
`crm.json`, `jobs.json`, `draft-queue.jsonl`, and the previous copy of this
file. None of it is in git history on any branch — it is a rebuild, not a
restore.

The inversion is deliberate. Since 07-17 the markdown *became* the real CRM:
extro writes `contacts/<slug>.md` on every daily pass, pirate writes
`alumni/pipeline.md`, both are git-tracked, and both survived. A rebuilt
`crm.json` would duplicate data the agents write daily and drift from it —
the same failure class as the `deals.json` BOM wipe and the writeDeals rename
drop. So:

**Markdown is the source of truth. The UI derives its read model from it and
never writes to it.** Kenneth's decisions live in a separate file the agents
never touch. Single writer per file, no lock protocol needed.

| File | Writer | Reader |
|---|---|---|
| `contacts/<slug>.md` | extro only | UI (read-only) |
| `alumni/{pipeline,events,unverified}.md` | pirate only | UI (read-only) |
| `decisions.json` | UI only | UI, and agents may read for context |
| `draft-queue.jsonl` | UI only (append) | the CDP Gmail flow |

## Read model

### Contacts — `areas/network/contacts/<slug>.md`

YAML frontmatter, all fields present in the live files today:

```yaml
name: Michael Gormally
network: s-and-t          # career: s-and-t | auctus | alt-ego | college
                          # standing: faculty | work | personal   (added 2026-07-30)
entry: sourced            # sourced | known — which verification gate applied
how_kenneth_knows: ""     # required when entry: known, "" when sourced
role: Credit Executive Director, Portfolio Manager and Trader — PGIM Credit
firm: PGIM (Prudential)
how_met: cold
status: cold
sourced: 2026-07-28
first_touch: ""           # "" = not yet
planned_first_touch: 2026-08-17
last_touch: ""
next_touch: 2026-08-17
priority: high            # high | medium | low
pirate_overlap: false
source_urls:
  - https://www.pgim.com/...
```

Body sections to parse:

- `## Gate fields` — a table with Full name / Current firm / Current seat /
  Why-them / Source URL. Render Why-them; it is the reason the person exists.
- `## Draft — <label>` — **each `## Draft` heading is one draft.** Count them
  literally. The blockquote (`>`) inside is the message body; the bolded
  `**Channel:**` line and a character count may precede it.
- `## Follow-up trigger` — conditional next message, with its trigger date.
- `## Touchpoints` — dated bullets, the interaction history.
- `## Cadence`, `## Notes`, `## Why this person matters` — render as prose.

`README.md` in that directory is the index, not a contact. Skip it.

### Alumni — `areas/network/alumni/pipeline.md`

A markdown table under `## Pipeline`, not frontmatter:

`| Name | Firm | Seat | SHU tie | Status | Last touch | Next touch | Source |`

Status legend: `sourced → drafted → sent → replied → confirmed | declined | quiet`.

`unverified.md` holds rows that failed the five-field gate — render as a
separate, visually-demoted list with the reason each is blocked. `events.md`
holds the event roster; it is currently empty by design (no real Hall Street
Fund date exists yet) and the UI must show that emptiness honestly, not hide it.

### Run state

`areas/network/extro/state.md` and `areas/network/pirate/state.md` — one line
per run, newest last, each ending with `<!-- draft-count: N -->`. Surface the
last run's date, sourced count, and draft count per lane.

**Do not trust the agent's own prose count.** The 2026-07-29 extro pass
self-reported "12 draft messages" when 7 discrete `## Draft` blocks existed.
The UI's count is the number of `## Draft` headings it actually parsed. Where
the parsed count disagrees with `<!-- draft-count: N -->`, show the parsed
number and flag the mismatch.

## Write model

### `areas/network/decisions.json`

The only file the UI writes. Keyed **`"<slug>:<draft_index>"`** — one verdict per
DRAFT, not per contact.

```json
{
  "updated": "2026-07-29T11:04:00-04:00",
  "decisions": {
    "michael-gormally:0": {
      "decision": "yes",              // yes | no | hold  (absent key = undecided)
      "decided_at": "2026-07-29",
      "note": "send as written",
      "kpi": { "sent_at": null, "replied_at": null, "call_booked_at": null }
    },
    "emily-wood:0": { "decision": "yes",  "decided_at": "2026-07-29", "note": "", "kpi": { "sent_at": null, "replied_at": null, "call_booked_at": null } },
    "emily-wood:1": { "decision": "hold", "decided_at": "2026-07-29", "note": "wait for the accept", "kpi": { "sent_at": null, "replied_at": null, "call_booked_at": null } }
  }
}
```

**Why per-draft, superseding the contact-keyed shape.** Emily Wood carries two
`## Draft` blocks — a first touch and a post-accept DM — and they are decided at
different times for different reasons. A contact-keyed store can hold only one
verdict for her, so recording the second silently erases the record of the
first. The draft index therefore lives in the key.

It deliberately does **not** also live in the record body. Two copies of the same
fact can disagree, and a record keyed `emily-wood:0` whose body claims
`draft_index: 1` has no correct interpretation. The key is the single source of
truth; consumers split on the last colon. A key that does not parse as
`<safe-slug>:<0-99>` is dropped on read rather than surfaced.

Deciding is per draft; **"awaiting decision" is per draft too** — a contact stays
in that panel while any of its drafts is undecided, and the panel shows one card
per undecided draft.

Setting a decision to `null` deletes that key (clears the verdict).

Atomic write (temp + rename with a retry on Windows sharing violations — see
the writeDeals rename-drop fix). Strip a BOM on read; never write one. An
unparseable file is a hard error surfaced in the UI, never a silent reset to
`{}` — that is how `deals.json` lost its verified phone numbers.

### `areas/network/draft-queue.jsonl`

Append-only. A `yes` appends exactly one line; the CDP Gmail flow consumes it
and drafts into `kenneth.lionel73@`. Appending is the *only* outbound action
the UI can take.

```json
{"ts":"2026-07-29T11:04:00-04:00","slug":"michael-gormally","channel":"linkedin","subject":"","body":"...","source":"ui"}
```

## Hard constraints

These are not preferences. Each one has a documented reason.

1. **Never auto-sends.** `yes` = queue a draft. Nothing in this surface may
   send an email or perform a LinkedIn action. LinkedIn is manual-only, always
   — account risk, and no API exists.
2. **No open-tracking.** KPI is `sent / replied / call_booked` only. There is
   no pixel infrastructure and a fabricated "opened" metric is worse than none.
3. **Never writes to `contacts/*.md` or `alumni/*.md`.** Those are agent-owned.
   A UI write there would collide with a daily extro/pirate pass.
4. **Never invents an email address.** If a contact has no email, the UI shows
   "no email" and the LinkedIn channel — it does not guess a pattern.
5. **Read-only for unverified rows.** Anything in `unverified.md` or carrying
   an unresolved gate field gets a CONFIRM-IDENTITY badge and **no approve
   action** at all.
6. **`pirate_overlap` contacts show both lanes.** Four contacts are in both
   CRMs. The split is by ask, not by person: extro owns the 1:1 career
   relationship, pirate owns the institutional Hall Street Fund invitation.
   Show which ask is live so Kenneth doesn't double-touch.

## The view

Route `/network`, added to the header nav. Matches the existing cockpit —
dark, dense, terminal-adjacent; same visual language as `/pipeline`.

Server component reads the markdown and renders; a client component handles
decisions and polls. Follow the `/pipeline` pattern exactly: `page.tsx` does
`readNetwork()` server-side, hands `initial` to a client component, which
persists through `/api/network/*`.

Panels, in priority order:

1. **Due now** — the top panel and the reason to open the page. Contacts whose
   `next_touch` or `planned_first_touch` is today or overdue, plus anyone past
   their cadence ceiling with no touch logged. This is the daily action list.

   > **Exclude `work` and `personal` from this panel entirely** (added 2026-07-30).
   > Those lanes carry no `next_touch` and no cadence ceiling by design — Kenneth
   > sees those people in real life, and a due-now card telling him to contact his
   > teammate turns the board into a nag. `faculty` *is* included, but only when a
   > semester trigger has fired, not on elapsed days. Rationale in
   > `contacts/README.md`.
2. **Awaiting decision** — contacts with an unreviewed `## Draft`. Each card
   shows the draft verbatim with its character count, the why-them line, the
   source URL, and Yes / No / Hold.
3. **Pipeline by lane** — career lanes `s-and-t`, `auctus`, `alt-ego`, `college`
   with each lane's cadence ceiling shown as the governing rule, then the standing
   lanes `faculty`, `work`, `personal` rendered **without** a ceiling (they don't
   have one). Lane identity lives in `components/network/lane.ts`; a lane missing
   from `LANE_META` renders as "Unassigned", which is a lie when the frontmatter
   *did* set it — add new lanes there in the same change.
4. **Alumni (Hall Street Fund)** — pirate's table, with the event roster's
   emptiness stated plainly as the binding constraint it is.
5. **Run health** — last extro run, last pirate run, sourced/drafted counts,
   parsed-vs-reported draft mismatch if any, and the goal gate's current
   standing (`>= 20 contacts` AND `>= 2 drafts dated today`).

Cadence ceilings, from `contacts/README.md` — these drive "gone quiet":

| Lane | Ceiling | Game |
|---|---|---|
| `s-and-t` | 4–8 weeks, never faster | Be remembered when they hire |
| `auctus` | 2–4 weeks | Earn the meeting |
| `alt-ego` | 6–12 weeks | Genuine peer network, not pitches |
| `college` | weekly to quarterly | Relational base for the decade |

## Definition of done

- `/network` renders all five panels against the real files — 10 contacts,
  8 alumni, 8 unverified — with zero hardcoded or placeholder data.
- Yes appends to `draft-queue.jsonl` and records in `decisions.json`; both
  survive a reload.
- An unverified contact cannot reach the approve action. Verify by trying.
- `npx tsc --noEmit` exits 0.
- The page is confirmed rendering against a running dev server, not assumed.
