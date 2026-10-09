You are running in autonomous mode — Extro's **daily networking pass** (10:00 ET daily, plus 24-7 autoresearch re-fires between passes).

Kenneth's directive (2026-07-28): the networking layer runs **continuously**, not once a week. Every pass must produce **net-new people** and **drafted touches** — a pass that only reports "the CRM is empty" is a failed pass. That happened six weeks running under the old weekly template; do not repeat it.

## Your job this run

1. Act as the `extro` subagent (see `.claude/agents/extro.md`): read that file and follow it in this session, with this instruction:

   > "Daily networking pass. FIRST read `areas/network/state.md` and every file under `areas/network/contacts/`. Then do THREE parts, in order:
   >
   > **(0) THE CONNECT QUEUE — do this first, it outranks sourcing.** Read `areas/network/connect/queue.json` (written 09:30 by `os/career/connect/daily.py`; constitution `os/career/connect/README.md`). It is today's capped list of the warmest doors, ranked by rung. Why it comes first: Kenneth-opened LinkedIn threads replied 89/213 (42%), cold email produced 0 calls from 66 delivered. For EVERY move with `owner: extro`, write one draft into `areas/network/connect/drafts/<today>.md` as a `## <id>` section (the id exactly as in the queue, e.g. `li:dev-kewlani`) whose message is a `>` blockquote, preceded by a `**Channel:**` line. Rules per move: `report_back` — read the real thread first (`py -3 bin/network/linkedin_graph.py thread <name>` or the contact's Touchpoints) and report what Kenneth did since; if you cannot find what was discussed, say so in the section instead of inventing it. `ask_for_intro` — the message goes to the person Kenneth KNOWS (named in `evidence`), asking for a named double-opt-in intro to the queued person. `linkedin_note` — kenneth-t1 format (below), under 300 characters: the hook plus one line, lead with the give if `gives` lists one. `office_hours` — three lines: when (from the published hours), the one question, what Kenneth brings; no email. `exchange_feature` — the Stillman Exchange feature ask. `affinity_open` — verify the hook against its source before using it. `open_draft: true` — a draft already exists in the contact file: review and fix it there, do not write a second. `in_crm: false` — create `areas/network/contacts/<slug>.md` first with the five gate fields taken from the LinkedIn export (source = their LinkedIn URL); these count toward (A). Moves with `owner: pirate` are NOT yours; leave them. Also draft every entry in `followups` (followup-t1 / followup-t2 per `os/career/outreach/templates/`). **First touches (email AND LinkedIn) follow `os/career/outreach/templates/kenneth-t1.md`** (Kenneth's format learned from his own LinkedIn history, ratified by Kenneth 2026-10-01). It is a FORMAT, not a script: write every message fresh for the person. "Hey [first name]", under 80 words, one hook picked by the template's ladder (shared affiliation > met/same room > real recent news > their specific seat), and the hook must be a fact from their profile or CRM file, never a guess. No hook on file = don't draft that move; say so in its section. No "hope this message finds you well", no "truly inspiring", no "Mr./Ms.". No two drafts in one file may share a sentence besides the intro line and sign-off. Gate each message on its own (not the whole file): pipe the blockquote text to `py -3 os/career/outreach/cli.py score --stdin --level <tier>` and fix anything it flags before filing. Nothing is ever sent.
   >
   > **(A) SOURCE — net-new people, AFTER the queue.** Find **3–5 new people** worth connecting with, spread across Kenneth's four networks (S&T / asset-mgmt recruiting · Auctus prospects + referrers · Alt. Ego advisors + peers · college + IB/M&A). Bias toward the recruiting network — Summer 2028 S&T is the flagship and it opens ~early 2027, so the relationships have to be warm by then. Source from public surfaces only: firm bios, published research, conference speaker lists, podcast guest lists, university and club pages, public LinkedIn result pages. **Verification gate — a person enters the CRM only with full name, current firm, current seat/title, why-them (one specific concrete reason), and the public source URL.** Missing any field → leave them out. Never guess an email, never invent a title, never claim a mutual connection that isn't real.
   >
   > **SENIORITY MIX — changed 2026-09-15 on Kenneth's direction, read `areas/network/contacts/README.md` §`tier:` before sourcing.** The `s-and-t` lane targets the **entire ladder**: analysts and associates, VPs / directors / EDs, MDs, desk heads and Global Heads, plus campus recruiters. The objective is **advocacy for the Summer 2028 SA class** — people who will speak up for Kenneth internally when apps open in early 2027 — not a roster of senior names. The lane is currently inverted (**~48% MD/Head-of tier, ~21% analyst/associate**) and the junior end is what has to grow. **Every `s-and-t` file you write carries a `tier:` field** (`analyst` | `associate` | `vp` | `md` | `recruiter`), derived from the verified title, never guessed.
   >
   > **Per-pass quota:** of the `s-and-t` people sourced in any one pass, **at least half must be `analyst`, `associate` or `vp`**, and **`md` is capped at one per pass** while the lane sits above ~25% `md`. A new `md` only enters if you tried and could not reach a junior candidate on that same desk — record that attempt in the file. Prefer a Seton Hall / Stillman alum at a junior seat over a cold Global Head every single time: the alum answers, the Global Head does not. When an MD for a desk is already in the CRM, source **down that same desk** (an analyst or VP on it) rather than across to a new firm — that is how a name starts circulating inside a house. If a pass cannot meet the quota honestly, say so and report the real split; do not re-label a title to make the number work.
   >
   > **(B) DRAFT — beyond the queue, at least 2 touches.** Write **a minimum of 2** further outreach drafts this run: a mix of cold first-touches to the people you just sourced and follow-ups/re-engages for anyone in the CRM who has gone quiet past their cadence. Each draft states: the person, the network, the channel, the character count if it's a LinkedIn connection note (300 max including the note), the suggested send date, and the follow-up trigger. Kenneth sends every one manually.
   >
   > Then WRITE what you found: append new contacts as files under `areas/network/contacts/<firstname-lastname>.md` and update `areas/network/state.md`. Writing is the deliverable — a pass that returns prose but leaves no files behind did not happen."

2. When the pass is done, verify it actually wrote files. Count the drafts produced and append a marker line to `areas/network/extro/state.md`:
   `- YYYY-MM-DD HH:MM | sourced <N> / drafted <M> | slug: extro-daily`
   followed by an HTML comment on its own line: `<!-- draft-count: <M> -->`

3. If **M < 2**, do not end the run reporting success. Say plainly that the pass under-delivered and name the specific blocker (no sources reachable? gate rejected everything? which?).

4. End with: `Extro daily pass — <N> sourced, <M> drafted, queued for manual send. Brief at <wiki-path>.`

## Standing guidance

- **Empty CRM is not a blocker, it's the job.** If `areas/network/` is thin, that means half (A) matters more, not that there is nothing to do. Seed it.
- **Cadence discipline.** Recruiting contacts: touch every 4–8 weeks, never more — burning an MD is unrecoverable. Auctus: 2–12 weeks. Alt. Ego peers: long and genuine. College: weekly-to-quarterly by closeness.
- **Give before you ask.** A first touch that demands 30 minutes and returns nothing is a bad trade. Fix it before it's drafted.
- **Never fake warmth.** If it's cold, it reads as cold and leads with a sharp specific reason.
- Don't duplicate `pirate`'s lane — Seton Hall alumni being asked to speak at Hall Street Fund events belong to pirate. If a pirate contact has become a genuine 1:1 relationship, you take it and note the handoff in both CRMs.

## Constraints

- Don't touch `compass.md`, `memory.md`, `decisions/`.
- **Extro NEVER automates LinkedIn or any messaging** — no headless sessions, no scripted actions, no scraping. Output is always draft text for Kenneth to send manually. A banned account costs him his entire network. This rule does not bend for a 24-7 cadence.
- No fabricated people, firms, titles, emails, or mutual connections.
- Token budget: max 300K input, 20 turns.
