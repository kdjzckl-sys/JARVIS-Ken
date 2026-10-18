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
| `crm-overrides.json` | UI only | UI, and extro reads before setting `crm:` (see §Multi-CRM) |

## Read model

### Contacts — `areas/network/contacts/<slug>.md`

YAML frontmatter, all fields present in the live files today:

```yaml
name: Michael Gormally
network: s-and-t          # career: s-and-t | auctus | alt-ego | college
                          # standing: faculty | work | personal   (added 2026-07-30)
crm: st                   # st | auctus | altego | entrepreneurship   (added 2026-10-15)
                          # Which CRM's worklist this person is worked from. extro writes it on
                          # every NEW or touched file; absent on older files, where the board's
                          # classifier derives it. See §Multi-CRM.
crm_secondary: []         # optional — other CRM ids this person is also relevant to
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

# Channel block — added 2026-09-10, populated for the s-and-t lane only.
# Other lanes carry none of these yet; render them as blank, not as "unreachable".
email: ""                 # VERIFIED PERSONAL address only, retrieved from a first-party
                          # page. Never a pattern, never a general inbox. If this field
                          # has a value, Kenneth can send to it today.
email_pattern: ""         # A HYPOTHESIS, not a finding. Never send to this. Exists so a
                          # later pass doesn't redo the inference from scratch.
email_pattern_basis: ""   # The observed sample the pattern rests on. Required whenever
                          # email_pattern is set — a pattern with no stated basis is a guess.
linkedin: ""              # Full profile URL. "" when none was confirmed.
phone: ""                 # Published direct line. Recorded, rarely the right first touch.
inbox: ""                 # A named routing inbox that reaches the person's ORG, not them.
channel: unspecified      # email | linkedin | inbox | form | phone | unspecified
channel_source: ""        # The URL the channel was retrieved from. When this equals the
                          # linkedin value, the profile was confirmed by a search listing
                          # rather than by a first-party page — a weaker provenance.
channel_verified: none    # verified | routed | pattern | none
                          #   verified — a personal channel: retrieved address, published
                          #              direct line, or a confirmed profile URL
                          #   routed   — only an org inbox or form reaches them
                          #   pattern  — only a format hypothesis exists
                          #   none     — nothing public was found
channel_checked: ""       # YYYY-MM-DD the channel was last confirmed. Channels rot;
                          # an old date is a reason to re-check, not to distrust.
source_urls:
  - https://www.pgim.com/...
```

**`channel_verified` is the reachability field.** `reachable` in `state.md` counts
`verified` and nothing else. `routed` is not reachable — it reaches an organisation that
may or may not forward. Never collapse the two into one "has contact info" badge.

**Two checks guard this block, and they answer different questions.** Run both after any
pass that writes addresses; both are Class C, no model and no keys.

| Script | Question | Failure it catches |
|---|---|---|
| `bin/network/reach_audit.py` | **Who** is on the other end? | `email:` holds an address belonging to a *different human* — the copy-paste error. |
| `bin/network/deliverability.py` | **Can** mail reach that domain at all? | The domain publishes no MX, so the address is undeliverable no matter how correct it is. |

Passing the first says nothing about the second. Added 2026-09-17 after
`sean@dadashi.com` was retrieved from Sean Dadashi's own GitHub commit metadata —
right person, right address, first-party source, and `dadashi.com` accepts no mail.
It cleared every check the CRM had.

**`ok` from the deliverability check means the DOMAIN accepts mail. It does not mean the
mailbox exists** — only a send finds that out. And a NO-MX verdict is only believed when
two public resolvers agree, because this box sits on a network whose internal DNS serves a
split-horizon view that reports `shu.edu` as MX-less. A checker that can condemn good data
on one bad answer is worse than no checker.

**A roster of every address, by lane and tier, is generated at
`areas/network/email-roster.md` (+ `.csv`) by `bin/network/export_roster.py`.** It is
derived — never hand-edit it; the contact files are the source of truth. Retrieval results
are written into the contact files by `bin/network/apply_findings.py`, which is idempotent
and never overwrites a populated field.

Body sections to parse:

- `## Gate fields` — a table with Full name / Current firm / Current seat /
  Why-them / Source URL. Render Why-them; it is the reason the person exists.
  The heading may carry a suffix (`## Gate fields — all five PASS`); it is
  matched as a prefix, not an exact string.
- `## Draft — <label>` — **each `## Draft` heading is one draft.** Count them
  literally. The blockquote (`>`) inside is the message body; the bolded
  `**Channel:**` line, an `**Evidence:**` list and a character count may precede
  it. See **Draft quality** below — a draft without evidence cannot be queued.

  **Which blockquote is the message.** A draft section may hold several quotes —
  an editorial note, a channel instruction, an archived superseded version. The
  reader resolves it in this order: one quote in the section is the message; with
  several quotes, the message is the first one *after* the `**Subject:**` line;
  with several quotes and no subject line the draft is **ambiguous** and is
  blocked from the queue. Nothing guesses which text goes out in Kenneth's name.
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

### Draft quality — the research contract (added 2026-08-10)

**Standing requirement for extro and pirate: every outreach draft is
hyper-personalized to the specific person, professional in register, and
grounded in real research done BEFORE the draft was written.**

This is enforced, not requested. `lib/network-parse.mjs` assesses every parsed
draft deterministically (no LLM), and `recordDecision` **refuses to queue** a
draft that fails. The refusal reads *"unresearched — send back to extro"* and
names every reason. `no` and `hold` stay available, because sending a draft back
is a decision Kenneth has to be able to record.

#### The `**Evidence:**` block

Inside each `## Draft` section, above the message blockquote:

```markdown
**Evidence:**

- event — Spoke on the Women in Wealth panel at the Feb 2026 O'Brien Capital
  Markets Colloquium — https://www.shu.edu/business/capital-markets-colloquium.html (retrieved 2026-07-28)
- tie — Seton Hall '17, sits on the SHU Alumni Board — https://advancement.shu.edu/about/alumni-board.html (retrieved 2026-07-28)
- interest — Said she wants to "move off the COO track into a markets seat" — touchpoint:2026-08-01
```

One bullet per fact, in the form:

```
- <kind> — <the specific fact> — <source> (retrieved YYYY-MM-DD)
```

- The separator is an em dash. `–`, `|` and ` -- ` are also accepted.
- The **first** separator ends the kind; the **last** one opens the source. A
  fact may therefore contain dashes of its own.
- Indented continuation lines fold back into the bullet, so a wrapped URL is not
  truncated into an unverifiable fragment.
- Malformed bullets are **kept and reported**, never dropped — a draft with three
  broken evidence lines must not look identical to a draft with none.

**`kind` is one of:**

| kind | meaning | counts as |
|---|---|---|
| `role` | current seat / title | generic |
| `firm` | current employer | generic |
| `move` | a recent change — new seat, new firm, promotion, relocation | specific |
| `work` | a paper, deal, product, post, talk, or public artifact they made | specific |
| `event` | something they attended, spoke at, or organized, with a date | specific |
| `tie` | a shared connection, school, cohort, club, or former employer | specific |
| `interest` | a stated interest, opinion, or thesis, ideally in their own words | specific |

**`source` must be checkable.** Either an `https?://` URL, or
`touchpoint:YYYY-MM-DD` pointing at a dated line in the same file's
`## Touchpoints` log (for a fact that came from a conversation and has no URL).
"LinkedIn", "her profile", "we spoke" are not sources — they are claims that a
source exists, and they fail.

**`fact` must be specific.** At least 20 characters, and it must either name
something — a proper noun, a firm, a date, a number — or contain a direct
quotation of 12+ characters. "She is in finance" fails both halves.

#### What clears the gate

A draft may be queued only when **all** of the following hold:

1. **≥ 2 valid evidence items**, and **≥ 1 of a specific kind.** Two `role`/`firm`
   items are *generic evidence*: they restate the gate table, which every contact
   already has. That is the failure this rule exists for.
2. **No template phrase in the body.** The list lives in one exported constant,
   `SLOP_PATTERNS` in `lib/network-parse.mjs` — edit it there. It currently
   catches: "hope this finds you well", "I came across your profile", "stumbled
   upon", "reach out / reaching out", "touch base", "circle back", "pick your
   brain", "as a fellow", "just wanted to connect", "I'd love to connect / learn
   more", "I know you're busy", corporate filler (synergy / value-add /
   passionate about), and superlative openers ("huge fan", "incredible",
   "amazing", "blown away") in the first 140 characters.
3. **The message names something specific to this person.** The body must
   reference at least one identifying token drawn from the contact's firm, seat,
   role, or its own evidence facts. **The contact's own name does not count** —
   every draft opens with it. The test is: swap the name at the top; if it reads
   identically, it is blocked.
4. **One declared `**Channel:**`.** The queue line carries `channel` and its
   consumer routes on it, so it is read as a **declaration**, never sniffed out
   of surrounding prose. Rules:
   - The `**Channel:**` (or `**Channel — …**`) paragraph wins; a heading
     parenthetical — `## Draft — first touch (email, …)` — is the fallback.
   - The parser reads the paragraph's clauses in order and takes the **first
     that names exactly one channel**, so a status preamble is fine:
     `**Channel — RESOLVED 2026-08-05. X DM to @quintendf.**` declares `x`.
   - A **negating** clause never declares. "No email address was retrieved and
     none may be constructed" declares nothing — this sentence previously
     reclassified four LinkedIn notes as email.
   - A clause offering **alternatives** — "X DM **or** LinkedIn connection
     note" — declares nothing and blocks the queue. **Pick one.** If a heading
     still offers a choice the paragraph has since resolved, the paragraph wins;
     if neither picks, the draft is refused.
   - Recognized: `LinkedIn`, `Email`, `X`/`Twitter`, `DM`, `Text`/`SMS`,
     `Phone`/`Call`, `In-person`. Anything else is unspecified and refused.
   Never infer one — same rule as never inventing an email address.
5. **An unambiguous message body** (see "Which blockquote is the message").

#### The fund lane (`alumni/pipeline.md`) — same gate, one different threshold

`## Draft` sections in `alumni/pipeline.md` use the identical shape and are read
by the identical parser and gate. Two things differ, both because the lane
differs:

1. **Identity comes from the `## Pipeline` table, not from frontmatter.** A draft
   heading must name a person in that table — matched on first and last name, so
   "Kevin Grier" in a heading joins "Kevin Thomas Grier" in the table. A draft
   that joins to **no** row has no confirmed recipient and is **not approvable at
   all** (every verdict refused, not just the queue). An unbroken tie between two
   different rows also refuses — this join decides who an invitation is addressed
   to, and guessing is worse than stopping.
2. **`tie` does not count as specific here.** Every person in this lane is a
   Seton Hall alum by definition and the table already carries a `SHU tie`
   column, so a `tie` bullet restates the row for the same reason `role` and
   `firm` do. It remains valid evidence and still counts toward the two-item
   floor — pirate's Form ADV class-year proof stays on the card — but it cannot
   be the only thing making a draft specific. **The fund lane's specific kinds
   are `move`, `work`, `event`, `interest`.**

Decision keys for this lane are `fund-<name-slug>:<index>`. A contact file whose
slug would collide with one is a hard error that refuses every write.

#### Register

Professional, specific, and short. No template openers, no flattery, no
manufactured warmth. State who Kenneth is, state the researched fact that made
him write, make one scoped ask. The evidence block is rendered on the approval
card directly beside the draft, so Kenneth reads *why the message says what it
says* before he approves it — write the evidence for that reader.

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
7. **No research, no queue.** A draft that fails the Draft-quality gate above
   cannot reach `draft-queue.jsonl` by any path. Enforced in `recordDecision`
   server-side, not in the client — the board renders the same refusal the API
   returns, from the same function (`researchRefusal`). Generic outreach is
   structurally unable to go out, rather than discouraged.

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

---

## The hunter desk (added 2026-08-10)

A fourth desk, `?desk=hunter`, reading **`areas/career/`** — hunter's board, governed by
`areas/career/ROLE-SPEC.md`. It is on this page and not a separate route because hunter's
most valuable output for Kenneth is a **relationship** fact, and this is where he decides
who to contact.

**What it reads, and only this:** `roles/*.md` frontmatter + their `## Referral path`
sections, `apply-queue.md` numbered headings, `hunter/state.md` run lines. Parsers in
`lib/career-parse.mjs`, reader in `lib/career.ts`, both pure/read-only.

### Why it exists

For five passes hunter has grepped all 85 contact files against every employer it sourced
and written the answer — almost always **"None in CRM"** — into a role file nobody opens.
Each is a networking target arriving with a fit score and a deadline already attached. The
desk surfaces them as **no door**: live (`open`/`unverified`) roles scoring ≥ 70 with no
referral path. Those are the most qualified targets the system produces.

### Hard constraints

8. **No write path exists, at all.** Unlike `decisions.json` and `draft-queue.jsonl`, this
   module owns no file. The only action a career board could offer is *submit*, and
   ROLE-SPEC's first hard rule is that no agent ever submits — an application is a claim
   made under Kenneth's name. So there is no writer to misuse.
9. **A referral verdict FAILS CLOSED.** A contact named in a `## Referral path` section is
   **barred unless** the prose affirmatively describes a way in, nothing bars them, and the
   section does not open with "None in CRM". Rationale: on 2026-08-10 a bar-pattern-only
   check read both live warnings on the board as open paths — *"He is **not** an Optiver
   referral and must not be used as one"* and *"She is not a recruiter and must not be
   treated as one"*. A path shown as barred costs one file open; a bar shown as a path
   burns a relationship hunter wrote three paragraphs to protect. Pinned by
   `live: hunter's recorded warnings all read as barred, none as a path`.
10. **Employer matching never produces a single-word key.** `Scale AI` → `scale` matched
    "hard to scale" in unrelated contact prose and reported a door that did not exist.
    Full normalised name, plus the suffix-stripped form only while ≥ 2 words remain.
    A mention is labelled a *substring match, not hunter's verdict* in the UI.
11. **hunter's errors never block extro.** They land in `career.errors`, not the snapshot's
    `errors` — that field gates every `recordDecision` write, and a typo in a role file must
    not freeze verdicts in a lane hunter does not own.

### Where hunter appears outside its own desk

- **extro roster** — a `hunter path` / `hunter barred` state word per contact, the bar
  reason on hover. This is the only place the bar can do its job: it is where Kenneth
  decides who to spend a touch on.
- **Contact drawer** — a `hunter — career board` section, labelled as coming from
  `areas/career/roles/`, because everything else in that drawer is from the one contact file.
- **Run strip** — a `hunter` lane. A missed pass makes the sweep stale, and stale is
  indistinguishable from "no new doors" unless the date is on screen. `packets` and
  `submitted` are labelled as such, never as `drafted` — a packet is not a message.

---

## Multi-CRM (added 2026-10-15)

Kenneth's ask: "a multi-crm system, each one should relate to one of these: Entrepreneurship, S&T,
Auctus, Alt. EGO". `/network` is now four CRMs over ONE parsed snapshot — not four stores. The rail
opens with a CRM switcher (`?crm=st|auctus|altego|entrepreneurship`, validated server-side in
`page.tsx`; no or unknown value = `st`, so every older `?desk=` link lands where it did). Inside a CRM:
Queue, Contacts, Drafts (every draft + the CRM's funnel). S&T alone also carries the Hall Street Fund
and hunter desks — both are S&T by definition; a CRM-less desk falls back to the queue. Unclassified
(`?desk=sort`) is CRM-independent.

### One primary per contact

Every contact has at most ONE primary CRM and is worked only from that CRM's queue, so nobody can be
touched twice from two worklists. Secondary tags are reference only (listed under "Also tagged" on the
other CRM's roster). Fund invitees from `alumni/pipeline.md` are always S&T and are not reassignable.

### Where an assignment comes from — strongest first

| Source | Written by | Rule |
|---|---|---|
| override | UI → `crm-overrides.json` | Kenneth's call. Outranks everything. `crm: null` = held unclassified on purpose. |
| field | extro → `crm:` frontmatter | One of the four ids. An unknown value is UNCLASSIFIED with the bad value named, never guessed. |
| lane | extro → `network:` | `s-and-t`→st, `auctus`→auctus, `alt-ego`→altego. |
| content | derived | `college`/`faculty`/`work`/`personal` only: `campaign: hult-*` → entrepreneurship; founder words in the role's PRIMARY title clause (or startup/accelerator/innovation-center firms) → entrepreneurship; finance-career words → st; both → unclassified. |
| none | — | No clear signal. Shown under Unclassified for Kenneth to assign. |

The classifier is `lib/network-crm.mjs` (pure, deterministic, no model), pinned by
`lib/network-crm.test.mjs`. It never force-fits: a wrong CRM puts a person on the wrong worklist under
the wrong cadence, which is worse than leaving them unassigned.

### `areas/network/crm-overrides.json`

```json
{
  "updated": "2026-10-15T14:02:00-04:00",
  "overrides": {
    "mark-kuehn": { "crm": "st", "set_at": "2026-10-15", "note": "" },
    "dorothy-lee": { "crm": null, "set_at": "2026-10-15", "note": "" },
    "abe-kasbo": { "crm": "auctus", "secondary": ["entrepreneurship"], "set_at": "2026-10-15", "note": "" }
  }
}
```

UI-only writer (`POST /api/network/crm`, cockpit-guarded), atomic temp+rename. Same doctrine as
`decisions.json`: absent = empty; **present but wrong-shape, unknown id, or unsafe slug key THROWS** —
syntactic validity is not shape validity. While it is unreadable the board shows classifier-only
assignments with a warning and every reassign is refused. Its errors live in `snapshot.crm.errors`, NOT
`snapshot.errors`, so a bad override file never freezes draft verdicts. Override keys naming no contact
file are kept and reported, never pruned. It never touches contacts, decisions or the queue, and sends
nothing.

### Hard constraint

12. **The UI never writes `crm:` into a contact file.** extro is the single writer of `contacts/*.md`;
    the override sidecar is how Kenneth's call is recorded without colliding with an agent pass.
