# Three workflows: staged 2026-11-06, launch on the resource gate

**Kenneth's ask (2026-11-06):**
- Build the new AI-job-security channel and AI Baby Reels "now instead" of overnight, each in its own workflow.
- Run a third workflow on Keel. His priorities, in order: "Working on the product, & understand the competitors and what we can do better than them & figure out our angle."
- Mid-turn he added: **"Use free video generation for now."**
- Store output in a local folder. If there's no space, put it in Claude.

**Why it's staged, not running:**
- At staging: RAM 1272 MB free (floor 1500), commit 93%, C: 0.2 GB free.
- Higgsfield: 1.64 credits, free plan (checked 11-06), so paid generation is out regardless.

## Gates (all workflows)
- **Launch:** free RAM ≥ 2.5 GB **and** commit < 88% (the catchup shepherd stops at 88%).
- **Order:** run WF-C and WF-B first (text only). WF-A renders go last. At most 8 agents per workflow.
- **Renders, `next build`, `npm install`:** only with C: ≥ 5 GB. Below that, stop at render-ready specs and say so.
- **Model routing** (`docs/token-optimization.md`):
  - Finder and production lanes: Sonnet, `effort: low`/`medium`.
  - Synthesis, judge and audit: Opus, `effort: high`.
  - Never Fable, never `max`.
- **Nothing posts, sends, buys or creates an account.** Accounts, purchases and OAuth stay Kenneth's.

## WF-A: Nap Time Network (`os/forge/ventures/ai-baby-reels/`)
Read first: `RESUME.md`, `LAUNCH.md`, `STRATEGY.md`, `contracts/`, `decisions/2026-11-04-ai-baby-reels-autonomous.md`.

**Free stack only:**
- Stills: Cloudflare Workers AI FLUX.1-schnell (`jarvis-reels/still-cli.mjs`, per the pagani lane; check it exists and has a key).
- Motion, captions and the AI tag: Remotion (`jarvis-reels/src/NapReel.tsx`).
- Voice: a free TTS path. ElevenLabs isn't bought.
- No Higgsfield, no paid vendor. `spend.log` stays $0.

**Lanes:**
1. **Gate lane.** Write `build/gate/`, the Sonnet compliance judge that moves a reel from scripted → gated.
2. **Ultron fix pass:**
   - P1: bind approval to the spec.
   - P2: an ambiguous upload holds instead of re-posting.
   - P2: move the ledger to `%LOCALAPPDATA%`.
   - P2: the live switch can only be thrown from `secrets.env`.
   - P2: a read-only analytics token.
   - Stark builds, then Ultron re-audits (Opus).
3. **Creative:**
   - Draft (do not file) a Barry re-anchor decision note for Kenneth. He reads as a studio-franchise lookalike.
   - Trim dialog in all 20 scripts to 1.8 words/s.
   - Write a long-term library: 30 more schema-valid scripts, plus long-form formats per STRATEGY.md.
4. **Free render of 6 reels.** Only if C: ≥ 5 GB. Kenneth reviews them, and first posts go out by hand.

## WF-B: AI Job Security Channel (`os/forge/ventures/ai-job-security-channel/BRIEF.md`)
1. **Research: 3 Sonnet lanes in parallel, primary sources, every stat cited:**
   - (a) Labor-market evidence on AI exposure and the measured skill premiums: WEF Future of Jobs, the Anthropic Economic Index, OECD, BLS, Lightcast/LinkedIn/Indeed skills data, academic exposure papers.
   - (b) Learner demand and competing channels in the niche, from public signals only.
   - (c) An inventory of teachable tasks by job family that fit the manual → AI → verify format.
2. **Synthesis (Opus):**
   - A ranked topic list with the evidence behind each rank.
   - Positioning against the competing channels.
   - A 12-episode season plan.
3. **Production (Sonnet):**
   - 3 pilot long-form scripts, about 10–15 min each, built on the three-pass structure.
   - Per script, a clip cut sheet of 4–6 shorts: in/out points from the script, hook, caption.
4. **Judge (Opus):**
   - Every number has a source.
   - Run the deterministic `/slop` check on all copy.
   - Flag anything YPP "inauthentic content" would catch.
5. **Output:** C: is below 2 GB, so the deliverables go to a **Claude Docs project, "AI Job Security Channel"** (Kenneth's "put it into Claude"). Small source files can also stay in the venture folder. Videos use the WF-A free stack, and only once C: ≥ 5 GB.

## WF-C: Keel (`os/forge/ventures/keel/`, `projects/keel.md`)
**Context, not re-litigated:**
- Council KILL 0-7, held by Kenneth.
- Founder test is 0/10 so far. The kill check is **2026-11-28**: fewer than 3 of 10 founders asking to keep it, run it on their inbox, or pay $20+/mo.
- Class A: his real Gmail sits in the app, so it stays on Anthropic, as workflows already do.

**Priorities, in order:**
1. **Product.**
   - Finish V11-6/9/10 per `v1/STARK-V11-6-9-BRIEF.md`.
   - Do the verification run that's owed: typecheck + vitest. No `next build` under 5 GB.
   - Then the Ultron re-gate (Opus).
   - Deploy steps (Supabase project, OAuth client, Vercel) stay Kenneth's.
2. **Competitors.** Refresh the 2026-08-28 landscape (`JARVIS/wiki/raw/agents/{mercedes,vision,berkshire,aston}/2026-08-28-*`, `council/2026-10-29/FACTS.md`): what shipped since August, pricing, and the gaps they leave.
3. **Angle.**
   - One angle statement that builds on "push, never prompt" and "every action approval-gated".
   - What exactly the 10-founder test has to show to prove or kill that angle by 11-28.

**Output:** briefs into `os/forge/ventures/keel/` (text, KB-scale), plus a copy in the Claude Docs project if C: is still full.
