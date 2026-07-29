# Goal: WOW Podcast Studio — a content-intelligence + edit-spec engine that grows the WOW Brand podcast audience
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/wow-podcast-studio-smoke.ps1` exits 0
require_checklist: true
status: paused
review: once

<!-- REDIRECTED 2026-07-28 (Kenneth: "the video editing for wow brand instead create that for me"):
     PAUSED, not cancelled. The engine is 8/9 done on wow-cockpit branch feat/podcast-studio and stays
     there untouched; only the Ultron audit was outstanding. The capability now serves Kenneth's own
     brands via jarvis-ui /studio (goals/studio-content-engine.md). Paused so the overnight loop stops
     spending iterations on a WOW deliverable Kenneth redirected. See
     decisions/2026-07-28-studio-redirect-wow-to-kenneth.md. To resume: set status: active. -->


Repo: `C:\Users\lionelke\Downloads\wow-cockpit` (the go-forward Next.js wow-cockpit — NOT the
local `bin/wow-cockpit.js` cockpit, and NOT inside JARVIS). Work on a NEW branch
`feat/podcast-studio` off current HEAD. Stack: Next.js 15 App Router + React 19 + TS + Tailwind
v4 + Supabase (SSR magic-link auth, RLS). Same Supabase project as the guest cockpit
(**wow-brand** `chjcmezyezlwuoteaicx`).

**This is a DIFFERENT product from the guest-acquisition cockpit.** That surface finds owners to
invite ON the podcast. This surface is the content/growth engine FOR the podcast: it studies the
WOW Brand Instagram to learn WOW's own style, studies other podcasts to mine what makes their
hooks / captions / formats work, and outputs render-ready edit specs (clip picks, caption tracks,
hook + title options) that grow WOW's audience. It bolts on as a `/studio` surface inside the same
app — do NOT touch the guest-pipeline files (`Cockpit.tsx`, the `/api/leads|outreach|work|lead-requests`
routes, `verticals.ts`); build alongside them.

Run model: unattended overnight loop driven by the goal-runner. **Commit each verified increment
locally on branch `feat/podcast-studio`. Never push, never deploy, never auto-post.**

## Honest physics (do not paper over — no fabrication, ever)
- **No transcription (ASR) overnight.** The spec builder consumes an EXISTING transcript — pasted,
  or an uploaded VTT/SRT with timestamps. It never invents a transcript from raw audio/video.
- **No rendering.** Output is specs + SRT + styled-caption JSON + an EDL. A human, or the existing
  Remotion reel factory (see JARVIS `project_reel_factory`), renders the MP4. This engine produces
  the *plan*, not the pixels.
- **Instagram has no free API** (a FB Page was declined — see JARVIS `project_connectors_own_identity`).
  So WOW IG references are **manual-seed / paste** (URL + caption + metrics pasted, or a best-effort
  public oEmbed that DEGRADES to `[]` on block). No scraping that violates a platform's ToS.
- **Competitor podcast study** = YouTube public captions (timedtext / oEmbed) + public web via a
  guarded fetch — best-effort, politeness-bounded, degrades gracefully, never fabricates a transcript
  or a metric. The engine can only study references that are actually provided.
- **The LLM steps degrade to deterministic heuristics.** Style-profile derivation, hook scoring, and
  spec generation run server-side when a model key is configured; with NO key they return a
  deterministic heuristic result tagged `mode:"heuristic"`. A key upgrades quality — it does not gate.
  The whole loop must go green with ZERO keys.

## Hard architecture rules (Ultron gates these)
- **Every** `/api/studio/*` route calls `requireUser()` (mirror `src/app/api/leads/route.ts`). No
  route reads or writes without an allow-listed, cookie-bound session.
- **All new `studio_*` tables get RLS** `user_id = auth.uid()` (+ the email-allow predicate the
  existing tables use). No anon SELECT/INSERT/UPDATE/DELETE grants. Mirror the `wow_leads` policy
  exactly — this is single-user private data.
- **Reference-URL ingestion is the #1 SSRF surface.** Any fetch of a user/competitor-supplied URL
  routes through one guarded fetch helper (`src/lib/studio/safeFetch.ts`): scheme allowlist
  (http/https only), block private / loopback / link-local / metadata (169.254.169.254) IPs, block
  redirects to private ranges, cap response size + time. NEVER call global `fetch()` on a discovered
  URL. A single bypass fails the whole audit — Ultron greps for it.
- **Untrusted text is fenced user-role data.** Competitor captions / transcripts / page text are
  UNTRUSTED web content. When they reach a model they go in as fenced, nonce-guarded USER-role data,
  never the system prompt (mirror the hermes-mail sanitizer discipline). Prompt-injection defense.
- Pure logic (profile aggregator, hook scorer, EDL builder, SRT serializer, the SSRF url-guard) lives
  in framework-free modules under `src/lib/studio/` so the offline verifier can test them with no
  network and no DB.

## Checklist (all code-only; NOTHING here waits on Kenneth — see "Kenneth's hands" below)
- [x] **Branch + studio scaffold** — new branch `feat/podcast-studio`. Add the `/studio` route
      (`src/app/studio/page.tsx`) with a nav link from the existing shell; leave every guest-pipeline
      file untouched. Add npm scripts `typecheck` (`tsc --noEmit`) and `test:studio`
      (`tsx scripts/studio-check.ts`) + `tsx` as a devDep. `next build` + `tsc --noEmit` green.
- [x] **Schema + RLS migration** — `supabase/migrations/<ts>_studio.sql`: tables `studio_references`
      (source `wow|competitor`, platform, url, handle, title, caption/transcript text, metrics jsonb,
      tags), `studio_style_profile` (one row/user: tone, pacing, caption_style, hook_patterns,
      dos_donts jsonb, updated_at), `studio_hooks` (hook text, pattern enum, source_ref, score,
      why_it_works), `studio_specs` (episode label, input transcript ref, edl jsonb, caption_srt,
      title_options, platform_variants jsonb, status `draft`). RLS `user_id = auth.uid()` + email-allow
      on all four, NO anon grants — mirror `wow_leads`. Types in `src/lib/studio/types.ts`. Apply via
      the Supabase admin MCP against the wow-brand project.
- [x] **Reference ingestion** — `POST/GET /api/studio/references`. Ingest a WOW IG post/reel or a
      competitor podcast clip: given a URL, pull public metadata via `safeFetch` (oEmbed / YouTube
      timedtext where free), DEGRADE to the pasted caption/transcript+metrics on block; store `source`,
      `platform`, text, metrics. `requireUser()`. Untrusted text stored as data, never executed.
- [x] **WOW style-profile engine** — pure `src/lib/studio/profile.ts`: deterministic aggregator over
      `source='wow'` references → tone, pacing, caption style, recurring hook patterns, dos/donts.
      `POST /api/studio/profile/rebuild` recomputes + persists; returns `mode:'heuristic'|'model'`.
      `/studio` renders the WOW "style-DNA" card. No key required for the heuristic path.
- [x] **Hook + caption mining** — pure `src/lib/studio/hooks.ts`: extract + score hooks from
      `source='competitor'` references into the `studio_hooks` library (pattern-typed:
      question / stat / contrarian / story / open-loop), each with a "why it works". Extract
      caption-style cues (position, pacing, emphasis) from provided caption tracks.
      `POST /api/studio/hooks/mine`, `GET` sortable by score. Grounded only in provided refs.
- [x] **Spec builder (the core payload)** — pure `src/lib/studio/spec.ts`: input = an episode
      transcript + timestamps (paste, or uploaded VTT/SRT — NO ASR). Output an edit spec: an EDL
      (ranked clip in/out picks by hook-fit against the library), a caption track (`SRT` + styled JSON
      grounded in the WOW style profile), title + hook options drawn from the library, per-platform
      variants (IG Reel / YT Short / TikTok aspect + length), and a thumbnail brief.
      `POST /api/studio/specs` is dry-run-safe (heuristic without a key). The SRT serializer is a pure,
      tested function.
- [x] **Studio UI** — 4-pane `/studio` (premium / cinematic / minimal dark, Kenneth's content
      defaults): **References** (add WOW IG + rival podcasts), **Style Profile** (the DNA card),
      **Hook Library** (sortable), **Spec Builder** (paste a transcript → downloadable SRT + spec
      JSON, copy title/hook options). Honest empty states — never fabricate sample data.
- [x] **Offline verifier** — `scripts/studio-check.ts` (run via `tsx`, NO network / NO DB): asserts
      the profile aggregator, hook scorer, EDL builder, and SRT serializer against bundled fixtures,
      AND asserts the SSRF url-guard blocks localhost / 127.0.0.1 / 169.254.169.254 / a redirect to a
      private IP while allowing a normal https host. This is what the gate runs; it must exit 0.
- [ ] **Ultron audit** — every new outbound surface (reference-URL `safeFetch`, oEmbed/timedtext
      egress) reviewed for SSRF; RLS on all four `studio_*` tables re-checked (no anon, per-user
      isolation proven); prompt-injection on untrusted competitor text confirmed fenced user-role;
      `requireUser()` on every `/api/studio/*` route confirmed. Verdict GO recorded in a brief under
      `JARVIS/wiki/raw/agents/ultron/`. (Ultron is the `verify` agent; this box IS loopable — Ultron
      runs it, not Kenneth.)

## Kenneth's hands — NOT loopable (plain bullets so they never gate; do NOT make these checkboxes)
- Add a server-side model key to upgrade profile / hook / spec generation from the heuristic path to
  full LLM quality. The engine ships dry-run-safe and green without it.
- Seed real references via the UI: a handful of WOW IG posts/reels (paste URL + caption + metrics —
  IG has no free API) and 3–5 rival podcast clips (URL, or upload the caption/transcript file). The
  engine can only study what's provided; nothing is scraped in violation of a platform's ToS.
- Deploy branch `feat/podcast-studio` to Vercel and run the `studio` migration against the wow-brand
  Supabase project when ready. The local build proves the whole surface; deploy is the go-live step.
