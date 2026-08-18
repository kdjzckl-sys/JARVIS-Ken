# CRM depth — three specs derived from Twenty

Written 2026-08-17. Source: a feature diff of Twenty CRM (self-hosted, `~/twenty`,
`twentycrm/twenty:latest`, currently stopped) against Rev Engine
(`Downloads\saas-lead-gen-enterprise`) and the Lambo pipeline
(`jarvis-ui/apps/web` + `areas/*/lambo/`).

**Verdict that produced these: do not migrate to Twenty.** It has no sourcing, no evidence
gate, no verification, no work-rank, no channel routing — it is an empty box you would have
to fill from the system you already own. What it *does* have is the back half of a GTM stack:
a real object graph, a self-populating activity timeline, and data-change triggers. These
three specs take those ideas into the stack we run, without standing up a Docker + Postgres +
Redis tenant on a box that is currently at ~5 GB free.

Order matters. **1 before 3** (a trigger table wants a stable entity to key on). **2 is
independent** and is the highest value per hour — do it first if only one gets built.

**Status.** Spec 2 is **built** (2026-08-17, `bin/crm/`, 26/26 gate green, dry-run by default,
blocked only on a Gmail app password). Specs 1 and 3 are specified, not built.

---

## Spec 1 — Companies and People as real entities

### The problem

`public.leads` (Rev Engine, `supabase/migrations/0001_init.sql`) is one row per
decision-maker with `company` as a plain `text` column. There is no companies table. The
cross-run dedupe key (`0003_lead_dedupe.sql`) is a unique expression index on
`(org_id, lower(company), domain)` — a string, standing in for an entity.

`Deal` (`jarvis-ui/apps/web/config/pipelines.ts`) is worse: `title` is the company,
`subtitle` is *the* contact. Exactly one contact per company, structurally.

Three costs already being paid:

1. **No multi-contact accounts.** Two decision-makers at one brokerage are two unrelated
   rows that will both get routed by dyno, to the same firm, as if they were strangers.
2. **`segment` / `brand` are string-matched at read time** (`lib/segment.ts`, overlaid the
   same way as `withActivity`). Franchise-vs-corporate classification is re-derived from the
   brand name on every board read because there is nowhere durable to put it.
3. **Company-level rollup is impossible.** "Everything we have ever done with this firm"
   requires a `lower(company)` join across two stores and a CSV.

### The design

Split into three tables. `leads` survives as the **opportunity** row and keeps its `text`
primary key — nothing that references a lead id breaks.

```
companies   1 ──< people
     │                │
     └────< leads >───┘        (leads.company_id, leads.person_id)
```

**Phase A — migration `0007_company_person_split.sql`. Additive only, zero read-path change.**

```sql
create table public.companies (
  id            uuid primary key default uuid_generate_v4(),
  org_id        uuid not null references public.orgs(id) on delete cascade,
  name          text not null,
  domain        text not null default '',
  website       text not null default '',
  linkedin      text not null default '',   -- from leads.company_linkedin (0005)
  industry      text not null default '',
  location      text not null default '',
  segment       text not null default '',   -- corporate | franchisee | independent
  brand         text not null default '',
  est_employees integer not null default 0,
  est_revenue   bigint  not null default 0,
  firmographic_confidence text not null default '',
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now()
);

create table public.people (
  id               uuid primary key default uuid_generate_v4(),
  org_id           uuid not null references public.orgs(id) on delete cascade,
  company_id       uuid not null references public.companies(id) on delete cascade,
  name             text not null,
  title            text not null default '',
  email            text not null default '',
  email_verified   boolean not null default false,
  email_confidence integer not null default 0,
  phone            text not null default '',
  phone_verified   boolean not null default false,
  phone_confidence integer not null default 0,
  linkedin         text not null default '',
  owner_evidence   text not null default '',  -- the verbatim span; provenance travels with the person
  is_primary       boolean not null default false,
  created_at       timestamptz not null default now()
);

alter table public.leads
  add column if not exists company_id uuid references public.companies(id) on delete set null,
  add column if not exists person_id  uuid references public.people(id)    on delete set null;
```

Indexes mirror the existing conventions: `(org_id)`, `(org_id, created_at desc)`. The
`gin_trgm_ops` indexes move from `leads.company` to `companies.name` and from `leads.dm_name`
to `people.name`. The dedupe key **moves up a level**:

```sql
create unique index companies_dedupe_key on public.companies (org_id, lower(name), domain);
```

`leads_dedupe_key` on `leads` stays through Phase A (belt and braces), drops in Phase B.

**Backfill runs inside the same migration** — `insert … select distinct` from `leads` into
`companies`, then `people`, then `update leads set company_id/person_id`. Deterministic, no
LLM, re-runnable.

**RLS: copy the existing pattern exactly.** Both new tables get `enable row level security`
and four policies each — select/insert/update/delete, `org_id = public.current_org_id()` on
**both** `using` and `with check`. This is the shape Ultron certified in PG-5. Do not invent
a new one.

**Phase B — migration `0008`. Read-path switch.**

Create a `leads_flat` view reproducing the old flat column shape by join, so
`lib/leads/{localStore,neonStore,supabaseStore,csv}.ts` and `LeadsTable.tsx` keep working
unchanged while they migrate one at a time:

```sql
create view public.leads_flat with (security_invoker = true) as
  select l.*, c.name as company, c.industry, c.location, c.segment, c.brand,
         p.name as dm_name, p.title as dm_title, p.email, p.phone
  from public.leads l
  left join public.companies c on c.id = l.company_id
  left join public.people    p on p.id = l.person_id;
```

> **`security_invoker = true` is not optional and is the single audit item in this spec.**
> Without it the view executes as its owner and every RLS policy underneath is bypassed —
> the exact class of bug Ultron caught in the original `serviceClient()` read path. A view
> that silently ignores `org_id` is a cross-tenant leak wearing a convenience wrapper.
> Requires Postgres 15+ (Supabase and Neon both satisfy this).

Then drop the denormalized columns from `leads` and the old `leads_dedupe_key`.

**UI side (`config/pipelines.ts`).** `Deal` gains:

```ts
export interface Contact {
  name: string;
  title?: string;
  channels?: DealChannels;   // per-contact handles — dyno routes per person, not per company
  primary?: boolean;
}

export interface Deal {
  // …existing…
  company_id?: string;       // FK once a companies store exists on this side
  contacts?: Contact[];      // absent on v1 deals
}
```

`subtitle` stays, re-derived from the primary contact for display back-compat. `deals.json`
gets a `version: 2` field; the reader upgrades v1 → v2 **in memory on read and never rewrites
the file on a read path** — that discipline is why the rename-drop and BOM-wipe bugs were
survivable. v2 is written only on a genuine mutation.

### Gates

- Existing gates green (`check:ssrf`, `check:scrapling`, `sidecar:check`, smoke).
- **Reconciliation assertion, mandatory:** `count(distinct (org_id, lower(company), domain))`
  before the migration must equal `count(*)` from `companies` after. Same for people. A
  backfill that silently loses or duplicates rows is the only way this spec goes badly.
- **Live impersonated-role isolation test on `companies` + `people` + `leads_flat`**, run the
  way PG-5 was: two seeded orgs, assert User A sees only A, cross-org insert/update/delete all
  42501, forged `org_id` JWT claim leaks zero. `leads_flat` gets its own case.
- Ultron audit before Phase B ships.

### Effort

Phase A ≈ one session (migration + backfill + RLS + reconciliation gate). Phase B ≈ one
session. UI `contacts[]` ≈ half. Phase A is safe to ship alone and leaves the system in a
working state indefinitely.

### Non-goals

No merge/dedupe UI. No company detail page in Phase A. No change to the funnel, the evidence
gate, or the scoring model — this is a storage shape change, not a logic change.

---

## Spec 2 — Mail activity linker (self-populating touchpoints)

### The problem

`touchpoints` and `last_contacted` are derived in `readActivity()` (`lib/deals.ts`) from
`areas/auctus/lambo/log.csv`. They are therefore only as true as what got manually logged.
Meanwhile hermes-mail reads the inbox every day — and writes a triage log, not a deal event.
The two systems know about the same emails and have never been introduced.

### The design, and the constraint that shapes all of it

**hermes-mail does not participate in this.** Its profile carries an explicit hard gate: the
dispatch tool allowlist is exactly seven Gmail read/label/draft verbs, and granting it any
write outside its own wiki subtree escalates the standing injection finding **P1 → P0**,
because a crafted inbound email becomes an autonomous action trigger. Wiring it into the
pipeline would be the single worst change available in this repo.

So the linker is a **separate, deterministic, no-LLM process** — Class C, zero model spend:

`bin/crm/mail-activity.ps1` (PowerShell preferred — it joins the existing cron fleet).

**Step 1 — read metadata only.** From, To, Date, message id, thread id, direction. **Never
the body. Never the subject.** Subject and display name are attacker-controlled by
hermes-mail's own threat model, so excluding them means the only attacker-influenced value
reaching the write path is the counterparty address — which is the join key, and which a
legitimate email supplies identically.

**Step 2 — match, with shape validation.** Counterparty address → deal via `channels.email`;
registrable domain → company as fallback.

> `channels.email` **may hold a status word rather than a mailbox** — a known live defect in
> `deals.json`. Validate with an address regex before matching, reject anything that fails,
> and count rejects as `skipped_bad_shape` in the run summary. A linker that trusts that field
> will happily match the string `pending` against nothing forever and report success.

**Step 3 — append to `log.csv`, and nothing else.** One row per newly seen message:

```
date,company,event,from_stage,to_stage,acv,source,notes
2026-08-17,MNS Real Estate,email-sent,,,,gmail:<threadId>,auto: msg <messageId>
```

- Outbound → `email-sent`; inbound → `reply`. **Both are already in `OUTREACH_EVENTS`**
  (`lib/deals.ts:269`), so `rowIsTouch()` counts them and `touchpoints` / `last_contacted`
  populate with **zero code change to the read path.** That is the whole trick.
- `notes` is a fixed literal with an id interpolated. No free text from an email ever reaches
  a file.
- `from_stage` / `to_stage` stay empty. This writer **never emits `stage-change`** — that
  would feed `reconcileStagesFromLog()` and move cards. Stage movement is Spec 3's job or
  Kenneth's, never a mail matcher's.
- `deals.json` is never written. Append-only to a CSV sidesteps the rename-drop and BOM-wipe
  failure modes entirely.

**Step 4 — idempotency, two independent guards.** A checkpoint file
`runtime/mail-activity-seen.jsonl` keyed on Gmail message id, *plus* a scan of the log tail
for that id in the `source` column. Either one alone is a re-run away from double-counting
every touchpoint in the pipeline.

**Step 5 — dry-run by default.** `-WhatIf` prints the rows it would append. Ship it in
dry-run for a week, eyeball the matches, then flip.

### Threat model, stated plainly

Worst case: someone who knows a prospect's address emails you, and a touchpoint row appears
on that prospect's deal. That is indistinguishable from the prospect emailing you, and it is
what would happen anyway. No body text is stored, no instruction is ever read, no privilege is
conferred. Compare to the rejected design (hermes-mail writes deals): P1 → P0.

### The one open input

**Which mailbox actually sends Auctus outbound?** The Gmail MCP connector is `astanwa@`;
drafts land in `kenneth.lionel73@` over raw CDP; the Option-B migration to a self-hosted
two-inbox `gmail-mcp` is in flight. The linker must read the mailbox where Auctus mail really
lives. Not guessing at this one — name it and the rest is mechanical.

### Gates

Unit test on the shape validator seeded with the real status-string defect; idempotency test
(run twice, assert the log is byte-identical); dry-run diff reviewed once by hand. Ultron
review before it runs unattended.

### Effort

≈ half a session once the mailbox is named. Highest value per hour of the three.

---

## Spec 3 — Stage-change triggers

### The problem

`POST /api/lambo/move` → `moveDeal()` patches `deals.json` and appends a `stage-change` row.
Then nothing happens. Dyno runs when the "Run Dyno" button is pressed
(`/api/outbound/run` → `runDyno`) or on a schedule. Nothing in the stack fires because a field
changed. Twenty's worker does exactly this, and it is the cheapest capability here to
replicate, because the execution half — the agent bus, `Send-AgentDispatch`, `/api/dispatch` —
already exists and is already guarded.

### The design

A declarative rule table plus a post-commit hook. **Placed in the route, not in `moveDeal()`.**

```
app/api/lambo/move/route.ts   →  after moveDeal() returns ok
      └── lib/pipeline-triggers.ts   onStageChange({pipeline, deal, from, to, actor})
              └── config/triggers.ts   the rule table
```

> **Why the route and not `moveDeal()`:** `reconcileStagesFromLog()` replays the latest logged
> stage per company on the board's read path to recover drift. If triggers lived anywhere
> reachable from that replay, every historical stage change in `log.csv` would re-dispatch
> agents on the next poll. That is the agent-bus staleness failure — a downtime backlog
> replaying on restart — with a spend meter attached. The interactive move route is the only
> call site that represents a real, new, human decision.

**Rule table v1, deliberately three lines:**

| from → to | action | why |
|---|---|---|
| `sourced → contacted` | `runDyno(business)` | re-route the outbound window now instead of waiting for cron |
| `* → replied` | dispatch `lambo` with the deal id | lambo is the response front door; the lead has left the outbound window |
| `* → meeting` | none in v1 | calendar is a separate lane, do not over-reach |

**The five guardrails. All v1, none optional:**

1. **No send verb is reachable from a trigger.** `runDyno` writes `outbound.json` and mutates
   nothing else; cruise/apex/paddock draft and never send, enforced at the send verb in each
   channel agent. This spec does not touch that boundary and must not be read as softening it.
2. **Debounce.** `runtime/trigger-state.json`, keyed `(deal id, to stage)`, cooldown 6h. The
   existing `log.csv` literally contains `sourced→meeting` on 06-10 and `meeting→sourced` on
   06-11 for the same company — a bounced drag is a real, observed event, and without a
   cooldown it dispatches an agent twice.
3. **Loop guard.** A triggered agent that moves the deal fires another trigger. Add
   `actor: "ui" | "agent:<code>"` to the move payload and fire **only on `actor === "ui"`**.
   This is the difference between a feature and a runaway.
4. **Kill switch, default off.** `TRIGGERS_ENABLED=0` in `.env.local` disables the table. Ship
   in **shadow mode** first — log what would have fired to `runtime/trigger-shadow.jsonl` for
   one week, diff against what you actually did by hand, then enable.
5. **Never blocking.** The trigger is fire-and-forget with a `.catch()`; a failed trigger
   appends to the shadow log and the drag-and-drop still returns 200. A CRM that refuses to
   move a card because an agent is down is worse than one that does not automate.

**Dispatch path:** call the bus helper server-side directly rather than having the route
self-HTTP `/api/dispatch`. `requireCockpitRequest` guards that route against hostile tailnet
origins by design, and a server calling itself through its own CSRF gate is a pattern that
gets "fixed" by weakening the gate.

### Gates

Shadow-mode diff for one week before enabling. Unit test the debounce (fire twice inside the
window, assert one dispatch) and the loop guard (`actor: "agent:lambo"` fires nothing). Assert
no trigger fires from a `reconcileStagesFromLog()` run.

### Effort

≈ half a session to build, one week of shadow before it is armed.

---

## What none of this does

It does not add attachments, custom objects, saved views, ⌘K, or a GraphQL layer — the
remaining Twenty features, which are real but worth less than these three to a single
operator. It does not move any data into Twenty. It does not create a second task system
(CLAUDE.md §3 rule 8). It changes no send boundary anywhere.
