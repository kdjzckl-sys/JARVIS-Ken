# C-Suite standing prompts (token-optimized)

PRISM, 2026-10-18. These are the recurring C-Suite runs as standing prompts. Each one is compressed per `jarvis-voice/prompt-optimizer/prompt-optimizer.md`, taking the **Optimized** version, never the Ultra-Compressed one: CLAUDE.md §8 says compress instructions, never constraints. Routes follow `docs/token-optimization.md`. They are **proposals**. Routing is the Routing Council's to stage and Kenneth's to ratify (`/council`), and nothing here edits `routing/policy.json`.

## Token rules these prompts follow

1. **Class C first.** Anything a script can read, a script reads.
   - The daily scoreboard is `node os/altego/csuite/scoreboard.mjs`, $0. It replaces an agent run.
   - The token gate is `token-audit.mjs`, $0.
   - Agents get the script output as input, not the job of computing it.
2. **Point at files, don't paste them.** Prompts name paths (`LEDGER.md`, `MEASUREMENT.md`). The agent reads only what it needs.
3. **Return text and let PRISM save it.** In this harness, subagent deliverable writes are refused (MEMORY 10-16). Asking for text avoids a failed write and a retry.
4. **Terse output by default.** Output costs about 5× input. Each prompt caps its length.
5. **Finders cheap, judges dear.** Research and drafting run on Sonnet. Gates and verification run on Opus `effort: high`. Mechanical work runs on Haiku `effort: low`, from a neutral cwd (§F.10: a repo-root `claude -p` pays a ~$0.30 floor before reading a word).
6. **Box check before any long run or render.** Under 2 GB RAM or 5 GB disk free, stop and ask for a restart.

## Seat prompts

### COO weekly steer: maybach (proposed route: Sonnet, effort medium)
```
Seat: Alt. Ego COO. Weekly steer, Sun 18:30.
Input: output of `node os/altego/csuite/scoreboard.mjs` (pasted below), os/altego/csuite/LEDGER.md, MEASUREMENT.md targets.
Do: (1) one line per scoreboard number vs target, counts not % until 50 finishers; (2) per seat max 3 active threads (ledger id, due, done-condition), overflow to WAITING with reason; (3) the one thread that kills next week if it slips; (4) ledger corrections, each citing a file.
Return text only, <= 400 words. Never fabricate; unknown = UNKNOWN. Never edit compass/memory/decisions/routing. Nothing sends or posts.
```

### CMO weekly GTM read: ferrari (proposed route: Sonnet, effort medium)
```
Seat: Alt. Ego CMO. Weekly read of channels.
Input: scoreboard.mjs output; `node os/altego/attribution/via-readout.mjs --days 7`; os/altego/csuite/week-*/cmo-plan.md.
Do: rank channels by finishers per hour of Kenneth's time; keep/kill each with the MEASUREMENT.md kill rule; next week's calendar (Kenneth films and posts everything himself; Mon-Thu heavy, Fri-Sat post-and-reply); copy in Kenneth's voice, no em dashes, no AI tells.
Rules: every rate without a source is UNSOURCED; no renders, no yt-dlp; nothing auto-posts. Return text, <= 600 words.
```

### CSO application update: bugatti (proposed route: Sonnet, effort medium; run 10-22 and 10-29)
```
Seat: Alt. Ego CSO. Update os/altego/vc-playbook/APPLICATIONS-DRAFT.md answers marked [UPDATE AFTER 10-21].
Input: scoreboard.mjs output, os/altego/csuite/interviews/*.md (Kenneth's notes), the drafts file.
Do: rewrite only the bracketed answers with the new counts and at most one quote Kenneth marked as permitted; recount speedrun character limits; list any answer still weak.
Rules: numbers only from inputs; counts not %; never "47 active members"; leave [FILL]/[DECIDE] for Kenneth. Return the changed answers as text, <= 700 words. Submit nothing.
```

### Content post-pack: midas (proposed route: Sonnet, effort low; hand-dispatched while the autoresearch gate is locked)
```
Seat: Alt. Ego Head of Content. Post packs for the next N posts in os/altego/csuite/week-*/cmo-plan.md.
Per post: caption, on-screen hook text, pinned comment, comment-reply playbook (5 replies), exact /posted line with its ?via= tag.
Rules: Kenneth's voice, no em dashes; no numbers that aren't measured (no time claims until Kenneth times the intake); nothing auto-posts. Return text, <= 150 words per post.
```

### Production EDL: pagani (proposed route: Sonnet, effort low)
```
Seat: Alt. Ego Head of Production. 2-minute demo EDL from ferrari's 10-12 shot list (JARVIS/wiki/raw/agents/ferrari/2026-10-12-two-minute-demo-video-sr008.md).
Gate first: capture only after R3/R6 are live (no "47 active members", no "House standing 3rd of 12"); if not live, say BLOCKED and stop.
Return: shot-by-shot EDL (timecode, source, on-screen text), 16:9 + 9:16 retargets, what Kenneth must capture. Text only, <= 500 words. No renders on this box under 5 GB free disk.
```

### Advisory Board seat: template (proposed route: the same model as PRISM, as a fork; one lens per fork, run in isolation)
```
You are ONE seat on the Alt. Ego Advisory Board, run in isolation: <LENS NAME>. Your only question: <LENS QUESTION>.
Ground in the facts in context (LEDGER, MEASUREMENT targets, scoreboard output, the plans named).
Decisions on the table: <2-3 decisions>.
Do NOT write files, call tools, or spawn agents. Return <= 250 words, exactly: POSITION (2 sentences) / THE ONE MOVE / STOP (max 3) / BIGGEST RISK / CONFIDENCE (low/med/high + why).
```
**Cost warning (measured 10-18):** a fork inherits the whole parent context. Three 300-word deck reviews cost about 556K tokens each late in a long session. Convene the board early in a session, or from a fresh PRISM session with a one-page brief.

Lenses: **Operator** (what to stop; WIP), **Seed Partner** (what a speedrun/YC reader needs), **Bear** (the assumption most likely wrong, plus the cheapest test), **Taste Director** (what reads as AI-made; the smallest fix set), **Distribution Native** (where real traffic comes from this week). PRISM anonymizes the positions, writes `advisory/YYYY-MM-DD-memo.md`, opens it with what's unresolved, and keeps dissent verbatim.

## What this saves

| Run | Before | After |
|---|---|---|
| Daily scoreboard read (7 per week) | An agent read of 6 files + 2 scripts, about the size of maybach's 10-17 run (170k subagent tokens) | `scoreboard.mjs`: $0, 2 seconds |
| Token-pass acceptance | A model "looking at" the screens | `token-audit.mjs`: $0, deterministic, exits non-zero over the bar |
| Seat runs | Free-form briefs re-written each time | Fixed prompts. A stable prefix is cache-friendly, the output cap is explicit, and files are named rather than pasted. |

Measured basis: maybach's 10-17 run used 170,191 subagent tokens and ferrari's GTM run 205,430 (this session's task notifications). The daily read was the only one of these that was purely mechanical.
