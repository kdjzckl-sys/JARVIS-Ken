# JARVIS Web — Next.js + Tailwind + Supabase

The web UI for the markdown JARVIS Life OS. Dark, Linear-style, dense. CRUD-first in v1; a chat panel is wired as a v2 slot.

## Stack

- Next.js 15 (App Router, React 19)
- TypeScript
- Tailwind CSS 3.4 (custom dark palette, no theme toggle)
- Supabase (auth + data) — adapter is stubbed, ready for you to wire
- Server Components by default; Server Actions for writes
- lucide-react for icons, react-markdown for body rendering

## Run

```bash
cd web
npm install
cp .env.local.example .env.local
npm run dev
```

The app boots on `http://localhost:3000` against **mock data**. Every page renders empty-state messaging so you can see the shape before you connect anything.

## Wiring Supabase

The data layer is a single seam at [src/lib/data/index.ts](src/lib/data/index.ts). It re-exports either `./mock` or `./supabase` based on `process.env.DATA_SOURCE`. **Pages only ever import from `@/lib/data`** — never from `./mock` or `./supabase` directly.

To switch on Supabase:

1. Fill `.env.local`:
   ```
   NEXT_PUBLIC_SUPABASE_URL=...
   NEXT_PUBLIC_SUPABASE_ANON_KEY=...
   SUPABASE_SERVICE_ROLE_KEY=...
   DATA_SOURCE=supabase
   ```
2. Create the schema in Supabase (suggested shape lives in the comment block at the top of [src/lib/data/supabase.ts](src/lib/data/supabase.ts)).
3. Implement each `nyi(...)` function in `supabase.ts`. The return types are pinned by [src/lib/data/types.ts](src/lib/data/types.ts) — TypeScript will tell you when a query is shaped wrong.
4. Restart `npm run dev`.

## Schema (suggested)

The TS types in `src/lib/data/types.ts` are the contract. Mirror them in Supabase:

| Table | Purpose |
| --- | --- |
| `compass` | One row per refresh; sacred, never updated in place |
| `cadence` | Block structure with `anchors`/`blocks` as JSONB |
| `focus_contracts` | One row per day (today.md replacement) |
| `inbox_items` | Capture stream |
| `areas` (+ `area_threads`, `area_state`, `area_parked`) | Per-area state & parking |
| `decisions` | Append-only; supersedes via `supersedes_slug` |
| `daily_notes` | Body as markdown + parsed top3 / compass-serve |
| `weekly_reviews` | Markdown body |
| `memory` | Single growing markdown blob |

Free-form markdown bodies (daily notes, parked dumps, area state) stay as TEXT columns. Structured fields (compass bullets, contract on/off lists, decision sections) get their own columns or JSONB.

## Hybrid model

> Structured data in Supabase, free-form in markdown.

The compass, cadence, today's contract, and decision metadata live as structured rows. Daily notes, parked dumps, area state, and memory are TEXT columns holding markdown — rendered through `react-markdown` with GFM. The web UI never authors the compass; it's read-only there. You still run `/compass refresh` in Claude Code CLI to write it.

## Routes

| Route | Purpose |
| --- | --- |
| `/` | Dashboard — compass age, inbox count, open loops, today snapshot |
| `/today` | Focus contract: ON, OFF, return dates |
| `/compass` | Read-only compass viewer |
| `/cadence` | Read-only cadence viewer with bet/non-negotiable/hours checks |
| `/areas` | All 11 areas with open-thread counts |
| `/areas/[slug]` | Area state + open threads + parked dump |
| `/inbox` | Capture form + items |
| `/decisions` | Append-only list |
| `/decisions/[slug]` | Single decision |
| `/journal` | Daily notes + weekly reviews |
| `/journal/daily/[date]` | One daily note |
| `/journal/weekly/[isoweek]` | One weekly review |
| `/memory` | Long-term continuity |
| `/settings` | Env status + data-source toggle visibility |

## The v2 chat slot

[src/components/layout/ChatSlot.tsx](src/components/layout/ChatSlot.tsx) is a no-op component reserved in the root layout. When you build the chat panel, render it there — width is already accounted for and the topbar already shows the disabled "Chat · v2" affordance.

## Design tokens

Defined in [tailwind.config.ts](tailwind.config.ts):

- `bg`, `bg-surface`, `bg-elevated`, `bg-hover`
- `border`, `border-strong`
- `text`, `text-muted`, `text-faint`, `text-dim`
- `accent` (`#5E6AD2`), `accent-hover`, `accent-fg`
- `success`, `warn`, `danger`

Type: Inter (sans), JetBrains Mono (mono accents). Tight tracking on headings, dense spacing throughout.

## Conventions

- Server Components are the default. Client components are marked `"use client"` only when they need interactivity (forms, hover state with timing).
- Server Actions live in `src/lib/data/actions.ts`. They call the data layer and `revalidatePath`.
- Empty states are first-class. Every page renders something useful before any data exists.
- No mutations to compass, cadence, or decisions from the web in v1. Those rituals stay in Claude Code CLI.
