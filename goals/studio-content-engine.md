# Goal: The studio turns transcripts into render-ready edit specs for Alt. Ego + Auctus
owner: pagani
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/studio-engine.ps1` exits 0
require_checklist: true
status: active
review: once

Kenneth's directive (2026-07-28): *"the video editing for wow brand instead create that for me."*
The content-intelligence + edit-spec engine now serves HIS brands. Decision record:
`decisions/2026-07-28-studio-redirect-wow-to-kenneth.md`.

Surface: **jarvis-ui `/studio`** (the cockpit on :3001). Store: flat JSON in
`areas/studio/<brand>/` — no Supabase, no credentials, so a lost key can never take it out
(the lesson from the 2026-07-28 restore that blanked the WOW cockpit).

## What it does, in three stages

1. **Corpus** — references. `source:"own"` = Kenneth's posts (what his voice IS);
   `source:"competitor"` = material to mine structurally. URL enrichment is best-effort
   (YouTube oEmbed + public timedtext, universal oEmbed elsewhere) behind an SSRF-guarded
   fetch, and degrades to "stored what you gave me" rather than fabricating.
2. **Learn** — style profile derived from the OWN posts only (deriving his voice from
   competitors would train the brand toward someone else), plus a scored hook library mined
   from the whole corpus.
3. **Spec** — paste a transcript, get an EDL of ranked clip picks, an SRT caption track,
   styled-caption JSON, title options, per-platform variants (IG Reel / YT Short / TikTok)
   and a thumbnail brief. Then hand it to the Remotion reel factory.

## Honest physics (do not paper over — these are limits, not TODOs)

- **No ASR.** The builder consumes an EXISTING transcript. SRT/VTT gives real timestamps;
  raw text gets clearly-ESTIMATED ones. It never invents a transcript from audio.
- **No rendering.** The output is the PLAN, not the pixels. Remotion or a human renders.
- **No Instagram API** (a FB Page was declined — see `project_connectors_own_identity`).
  IG captions/metrics are pasted. Nothing is scraped.
- **Heuristic by default.** Profile/hook/spec generation are deterministic with zero keys
  (`mode:"heuristic"`). A model key upgrades quality; it does not gate the feature.
- **Never auto-posts.** Queueing a spec writes `status:"queued"` into the reel queue —
  deliberately NOT `"rendered"`, because `content-drop.ps1` only counts rendered reels and
  writing "rendered" here would green the content gates with plans instead of videos.

## Checklist

- [x] Port the five pure compute libs verbatim (spec / hooks / profile / ingest / safeFetch)
- [x] Brand-scoped types (`altego` | `auctus`) replacing the Supabase `user_id` scoping
- [x] Flat-file store with atomic writes + rename retry + BOM-tolerant reads
- [x] API: references (GET/POST/DELETE), profile (GET/POST), hooks (GET/POST), specs (GET/POST/PATCH)
- [x] API: `specs/queue` — push a `ready` spec into `areas/reels/queue/<id>/`
- [x] UI: `/studio` three-pane desk + brand switcher, linked from the main header
- [x] **Scoped** typecheck clean — `npx tsc -p tsconfig.studio.json --noEmit`, **exit 0 verified**.
      **Verify by EXIT CODE, not by empty output.** On 2026-07-28 a run was read as "clean"
      because it printed nothing; it had actually been OOM-killed (exit 134, "Ineffective
      mark-compacts near heap limit"), and `next build` then caught a real TS2367 in
      `profile.ts` (a leftover `r.source === 'wow'` from the WOW-era enum). Silence is not
      success. `studio-engine.ps1` checks `$LASTEXITCODE` for exactly this reason.
- [x] FULL-project `tsc --noEmit` — **clean, `FULL_TSC_EXIT=0` verified 2026-07-29.**
      Was blocked for two passes at 0.5–2.1 GB free (the box reached `VirtualAlloc failed`
      and PowerShell itself could not start the CLR). **Unblocked by stopping the node dev
      server** — that alone moved free memory 1.05 GB → 4.39 GB, after which the cold-cache
      full check completed with no diagnostics. The blocker was never the code.
      **How to reproduce:** `taskkill /F /IM node.exe`, then
      `cd jarvis-ui/apps/web && rm -f tsconfig.tsbuildinfo && npx tsc --noEmit`, then restart
      the cockpit. Do not run tsc or `next build` with the dev server up on this box.
- [x] Route reachable on :3001 — `studio-engine.ps1` green (17/17 files, `/api/studio/references` 200)
- [x] One real end-to-end pass: reference → profile → hooks → spec → queued reel entry.
      Verified 2026-07-29 against the live dev server: 2 refs in, profile derived
      (tone=conversational, contrarian pattern detected), **2 hooks mined — one competitor,
      one own** (proving the whole-corpus fix), spec built from a 4-cue SRT, queued to
      `areas/reels/queue/`. Guards confirmed: queue-before-ready refused, double-queue
      refused, traversal 400. `content-drop.ps1` still reported **0 reels** with the entry
      present — the false-green guard holds. Synthetic test data was removed afterwards so
      it cannot pollute the real corpus or style profile.
- [x] Ultron audit of the outbound surface — **PASS for the stated threat model** (localhost,
      single-user, self-supplied URLs). Brief:
      `JARVIS/wiki/raw/agents/ultron/2026-07-29-studio-outbound-surface-audit.md`.
      Two REAL P1s found and fixed:
      **(a) `maxBytes` was advisory** — enforced only against the `content-length` header,
      then callers `.text()`/`.json()`d the body unbounded. Any server omitting the header
      (chunked encoding suffices) could stream unlimited data into memory. Named parameter
      made the code look protected. Fixed with a streaming `readCapped()`.
      **(b) DNS check validated only ONE address** — `dns.lookup()` returns a single result,
      so a round-robin host with one public and one private A record could pass on the public
      one and connect to the private one. Fixed with `{ all: true }` + empty-set reject.
      P3 (misleading `WOW-Brand-Studio` User-Agent) fixed. **One accepted risk, documented in
      the source, with an expiry condition: DNS-rebinding TOCTOU** — real fix needs IP pinning
      via a custom undici agent; acceptable only while this is localhost + self-supplied URLs.
      Verified-good: per-hop redirect revalidation (the control most SSRF guards get wrong),
      169.254 metadata blocking, traversal confinement, input bounds, no secrets on the path.

## Kenneth's hands (not loop-blockers)

- Feeding the corpus. The engine can only learn from references that exist — it will not
  invent Kenneth's voice, and an empty corpus honestly returns "add your own posts first".
- Rendering and posting. The studio plans; Remotion renders; Kenneth posts.
